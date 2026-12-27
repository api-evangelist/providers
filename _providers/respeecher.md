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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Respeecher Agentic Access
  operation_count: 54
  slug: respeecher-agentic-access
  summary_line: 54 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.respeecher.com/v1/public/tts/en-rt
  baseurl_source: declared
  description: Low-latency real-time text-to-speech that begins streaming audio in under 200ms via three transports - one-shot bytes (POST /tts/bytes, up to ~5,000 characters), HTTP SSE chunks (POST /tts/sse), and a
  name: Respeecher Space Real-Time TTS API
  slug: respeecher-space-realtime-tts-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The accents API from Respeecher — 1 operation(s) for accents.
  name: Respeecher Accents API
  slug: respeecher-accents-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The auth API from Respeecher — 3 operation(s) for auth.
  name: Respeecher Auth API
  slug: respeecher-auth-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The calibration API from Respeecher — 3 operation(s) for calibration.
  name: Respeecher Calibration API
  slug: respeecher-calibration-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The credits API from Respeecher — 1 operation(s) for credits.
  name: Respeecher Credits API
  slug: respeecher-credits-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The folders API from Respeecher — 2 operation(s) for folders.
  name: Respeecher Folders API
  slug: respeecher-folders-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  conformant_ops: 1
  description: The healtz API from Respeecher — 1 operation(s) for healtz.
  name: Respeecher Healtz API
  slug: respeecher-healtz-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The models API from Respeecher — 1 operation(s) for models.
  name: Respeecher Models API
  slug: respeecher-models-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The narration-styles API from Respeecher — 1 operation(s) for narration-styles.
  name: Respeecher Narration Styles API
  slug: respeecher-narration-styles-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The notes API from Respeecher — 1 operation(s) for notes.
  name: Respeecher Notes API
  slug: respeecher-notes-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The orders API from Respeecher — 2 operation(s) for orders.
  name: Respeecher Orders API
  slug: respeecher-orders-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The projects API from Respeecher — 4 operation(s) for projects.
  name: Respeecher Projects API
  slug: respeecher-projects-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The recordings API from Respeecher — 9 operation(s) for recordings.
  name: Respeecher Recordings API
  slug: respeecher-recordings-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The stats API from Respeecher — 3 operation(s) for stats.
  name: Respeecher Stats API
  slug: respeecher-stats-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The storage API from Respeecher — 1 operation(s) for storage.
  name: Respeecher Storage API
  slug: respeecher-storage-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The tts API from Respeecher — 1 operation(s) for tts.
  name: Respeecher Tts API
  slug: respeecher-tts-api
- baseURL: https://gateway.respeecher.com
  baseurl_source: declared
  description: The voices API from Respeecher — 4 operation(s) for voices.
  name: Respeecher Voices API
  slug: respeecher-voices-api
artifact_total: 89
asyncapis:
- description: AsyncAPI description of the Respeecher Space real-time text-to-speech WebSocket channel. A single persistent WebSocket connection carries multiple concurrent text-to-speech generations, differentiated
  name: Respeecher Space Real-Time TTS WebSocket API
  slug: respeecher-asyncapi
collections:
- collection_type: open
  name: Voice Markertplace accents API
  slug: open-respeecher-accents-api
- collection_type: open
  name: Voice Markertplace accents auth API
  slug: open-respeecher-auth-api
- collection_type: open
  name: Voice Markertplace accents calibration API
  slug: open-respeecher-calibration-api
- collection_type: open
  name: Voice Markertplace accents credits API
  slug: open-respeecher-credits-api
- collection_type: open
  name: Voice Markertplace accents folders API
  slug: open-respeecher-folders-api
- collection_type: open
  name: Voice Markertplace accents healtz API
  slug: open-respeecher-healtz-api
- collection_type: open
  name: Voice Markertplace accents models API
  slug: open-respeecher-models-api
- collection_type: open
  name: Voice Markertplace accents narration-styles API
  slug: open-respeecher-narration-styles-api
- collection_type: open
  name: Voice Markertplace accents notes API
  slug: open-respeecher-notes-api
- collection_type: open
  name: Voice Markertplace accents orders API
  slug: open-respeecher-orders-api
- collection_type: open
  name: Voice Markertplace accents projects API
  slug: open-respeecher-projects-api
- collection_type: open
  name: Voice Markertplace accents recordings API
  slug: open-respeecher-recordings-api
- collection_type: open
  name: Voice Markertplace accents stats API
  slug: open-respeecher-stats-api
- collection_type: open
  name: Voice Markertplace accents storage API
  slug: open-respeecher-storage-api
- collection_type: open
  name: Voice Markertplace accents tts API
  slug: open-respeecher-tts-api
- collection_type: open
  name: Voice Markertplace accents voices API
  slug: open-respeecher-voices-api
common:
- group: design
  href: https://artifacts.apis.io/respeecher/rules/respeecher-rules.yml
  title: ''
  type: Spectral
  url: rules/respeecher-rules.yml
- group: design
  href: https://artifacts.apis.io/respeecher/rules/respeecher-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/respeecher-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/respeecher/json-ld/respeecher-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/respeecher-context.jsonld
- group: design
  href: https://artifacts.apis.io/respeecher/vocabulary/respeecher-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/respeecher-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/respeecher/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/respeecher/data-model/respeecher-data-model.yml
  title: ''
  type: DataModel
  url: data-model/respeecher-data-model.yml
- group: auth
  href: https://artifacts.apis.io/respeecher/authentication/respeecher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/respeecher-authentication.yml
- group: design
  href: https://artifacts.apis.io/respeecher/errors/respeecher-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/respeecher-problem-types.yml
- group: design
  href: https://artifacts.apis.io/respeecher/conformance/respeecher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/respeecher-conformance.yml
- group: other
  href: https://artifacts.apis.io/respeecher/overlays/respeecher-calibration-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/respeecher-calibration-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/respeecher/llms/respeecher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/respeecher-llms.txt
- group: agent
  href: https://artifacts.apis.io/respeecher/well-known/respeecher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/respeecher-well-known.yml
- group: other
  href: https://artifacts.apis.io/respeecher/hosts/respeecher-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/respeecher-hosts.yml
- group: build
  href: https://artifacts.apis.io/respeecher/integrations/respeecher-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/respeecher-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/respeecher/vendors/respeecher-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/respeecher-vendors.yml
- group: build
  href: https://artifacts.apis.io/respeecher/packages/respeecher-packages.yml
  title: ''
  type: SDKs
  url: packages/respeecher-packages.yml
- group: build
  href: https://artifacts.apis.io/respeecher/packages/respeecher-packages.yml
  title: ''
  type: Packages
  url: packages/respeecher-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.respeecher.com/marketplace/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.respeecher.com/
- group: start
  title: ''
  type: Sandbox
  url: https://space.respeecher.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.respeecher.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.respeecher.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://space.respeecher.com/docs/space/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/respeecher
- group: agent
  href: https://artifacts.apis.io/respeecher/agentic-access/respeecher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/respeecher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/respeecher/security/respeecher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respeecher-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/respeecher
- group: company
  title: ''
  type: Website
  url: https://www.respeecher.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.respeecher.com/
- group: docs
  title: ''
  type: Documentation
  url: https://space.respeecher.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://marketplace.respeecher.com/account
- group: commercial
  href: https://artifacts.apis.io/respeecher/plans/respeecher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respeecher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/respeecher/rate-limits/respeecher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/respeecher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/respeecher/finops/respeecher-finops.yml
  title: ''
  type: FinOps
  url: finops/respeecher-finops.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://gateway.respeecher.com/api/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://www.respeecher.com/blog
coverage:
  checked: '2026-12-22'
  detail: Documentation is served as a JavaScript‑rendered SPA, preventing machine‑readable extraction.
  evidence:
  - status: 200
    url: https://space.respeecher.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-11'
description: Respeecher is an AI voice company known for high-fidelity speech-to-speech (STS) voice conversion and text-to-speech (TTS) used across film, television, games, and advertising. It exposes two documented, self-service public APIs. The Voice Marketplace API (gateway.respeecher.com) provides voice discovery, speech-to-speech conversion orders, text-to-speech synthesis, calibration, recordings, projects/folders, credits, and statistics, secured with an API key. The newer Respeecher Space real-time TTS API (api.respeecher.com) streams lifelike audio in under 200ms via one-shot bytes, HTTP SSE, and a WebSocket channel, with English (en-rt) and Ukrainian (ua-rt) models, official Python and TypeScript SDKs, and LiveKit, Pipecat, Ultravox, and VAPI integrations. Bespoke, high-touch voice cloning for studios is delivered through the enterprise AI Voice Lab.
finops:
- has_sources: true
  method: generated
  name: Respeecher Finops
  primary_unit: ''
  service_category: ''
  slug: respeecher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/respeecher.png
json_schemas:
- name: AccentSamples
  property_count: 1
  slug: respeecher-accent-samples
- name: Body_calibrate_api_calibration_post
  property_count: 2
  slug: respeecher-body-calibrate-api-calibration-post
- name: Body_recording_create_api_recordings_post
  property_count: 4
  slug: respeecher-body-recording-create-api-recordings-post
- name: CalibrationListResponse
  property_count: 2
  slug: respeecher-calibration-list-response
- name: CalibrationRename
  property_count: 1
  slug: respeecher-calibration-rename
- name: CalibrationResponse
  property_count: 12
  slug: respeecher-calibration-response
- name: ConversionRequest
  property_count: 3
  slug: respeecher-conversion-request
- name: CreditsResponse
  property_count: 2
  slug: respeecher-credits-response
- name: DefaultSuccessResponse
  property_count: 1
  slug: respeecher-default-success-response
- name: FavoriteUpdate
  property_count: 1
  slug: respeecher-favorite-update
- name: FolderCreate
  property_count: 2
  slug: respeecher-folder-create
- name: FolderListResponse
  property_count: 2
  slug: respeecher-folder-list-response
- name: FolderResponse
  property_count: 6
  slug: respeecher-folder-response
- name: FolderStats
  property_count: 2
  slug: respeecher-folder-stats
- name: FolderUpdate
  property_count: 1
  slug: respeecher-folder-update
- name: LoginCreds
  property_count: 3
  slug: respeecher-login-creds
- name: LoginResponse
  property_count: 2
  slug: respeecher-login-response
- name: ModelListResponse
  property_count: 2
  slug: respeecher-model-list-response
- name: NarrationStyleSamples
  property_count: 1
  slug: respeecher-narration-style-samples
- name: NoteCreate
  property_count: 2
  slug: respeecher-note-create
- name: NoteDelete
  property_count: 1
  slug: respeecher-note-delete
- name: NoteResponse
  property_count: 4
  slug: respeecher-note-response
- name: NoteUpdate
  property_count: 2
  slug: respeecher-note-update
- name: OK
  property_count: 1
  slug: respeecher-ok
- name: OrderRequest
  property_count: 4
  slug: respeecher-order-request
- name: OrderResponse
  property_count: 13
  slug: respeecher-order-response
- name: ProjectCreate
  property_count: 3
  slug: respeecher-project-create
- name: ProjectDeleteResp
  property_count: 1
  slug: respeecher-project-delete-resp
- name: ProjectListResponse
  property_count: 2
  slug: respeecher-project-list-response
- name: ProjectRename
  property_count: 1
  slug: respeecher-project-rename
- name: ProjectResponse
  property_count: 9
  slug: respeecher-project-response
- name: ProjectUpdate
  property_count: 1
  slug: respeecher-project-update
- name: RecordingCreateTTS
  property_count: 4
  slug: respeecher-recording-create-tts
- name: RecordingCreateTTSV2
  property_count: 4
  slug: respeecher-recording-create-ttsv2
- name: RecordingListResponse
  property_count: 2
  slug: respeecher-recording-list-response
- name: RecordingResponse
  property_count: 31
  slug: respeecher-recording-response
- name: StatsFolderRequest
  property_count: 1
  slug: respeecher-stats-folder-request
- name: StatsProjectRequest
  property_count: 1
  slug: respeecher-stats-project-request
- name: StatsProjectResponse
  property_count: 3
  slug: respeecher-stats-project-response
- name: StatsUserResponse
  property_count: 3
  slug: respeecher-stats-user-response
- name: TTSVoicePublic
  property_count: 5
  slug: respeecher-ttsvoice-public
- name: User
  property_count: 9
  slug: respeecher-user
- name: VoiceListResponse
  property_count: 2
  slug: respeecher-voice-list-response
- name: VoicePublic
  property_count: 24
  slug: respeecher-voice-public
- name: VoiceSettingsUpdate
  property_count: 4
  slug: respeecher-voice-settings-update
jsonld:
- class_count: 107
  name: Respeecher Context
  property_count: 189
  slug: respeecher-context
layout: provider
modified: '2026-07-11'
name: Respeecher
nav: Providers
network: true
overview: 'Respeecher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Space Real-Time TTS API, Accents API, Auth API, and 14 more. Tagged areas include Voice AI, Voice Cloning, Speech to Speech, Text-to-Speech, and Voice Conversion.


  The Respeecher catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Respeecher''s developer surface includes authentication, sandbox, getting-started guide, documentation, signup flow, engineering blog, and 30 more developer resources.'
plans:
- name: Respeecher Plans Pricing
  plan_count: 6
  slug: respeecher-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Respeecher Rate Limits
  slug: respeecher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Respeecher — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 1
  slug: respeecher-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Respeecher API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: respeecher-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 17.9
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.96
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 21.4
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/respeecher/respeecher-2026-09-02T153756.png
security:
- kind: authentication
  name: Respeecher Authentication
  slug: respeecher-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Respeecher Domain Security
  slug: respeecher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: respeecher-stats-fetch
  slug: respeecher-stats-fetch
  url: https://artifacts.apis.io/respeecher/skills/respeecher-stats-fetch.md
slug: respeecher
tags:
- Voice AI
- Voice Cloning
- Speech to Speech
- Text-to-Speech
- Voice Conversion
- Real-Time
- Media and Entertainment
website: https://www.respeecher.com
---
