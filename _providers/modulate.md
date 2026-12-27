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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Accent Batch API from Modulate — 1 operation(s) for velma 2 accent batch.
  name: Modulate Velma 2 Accent Batch API
  phrasing_intents:
  - id: detectAccentBatch
    intent: Detect accent in an audio file
    question: How do I get a per-window accent time series from an audio file?
  phrasing_ops: 1
  slug: modulate-velma-2-accent-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Ai Music Detection Batch API from Modulate — 1 operation(s) for velma 2 ai music detection batch.
  name: Modulate Velma 2 Ai Music Detection Batch API
  phrasing_intents:
  - id: detectAIMusic
    intent: Detect AI-generated music in an audio file
    question: Does Velma 2 detect AI music in an audio file I upload?
  phrasing_ops: 1
  slug: modulate-velma-2-ai-music-detection-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Batch API from Modulate — 2 operation(s) for velma 2 batch.
  name: Modulate Velma 2 Batch API
  phrasing_intents:
  - id: velma2Batch
    intent: Analyze a batch audio recording
    question: How do I get a full conversation transcript with participant roles and topics from a recording?
  - id: velma2BatchListPresets
    intent: List behavior presets for batch analysis
    question: Which behavior presets can I use in a batch config?
  phrasing_ops: 2
  slug: modulate-velma-2-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Emotion Batch API from Modulate — 1 operation(s) for velma 2 emotion batch.
  name: Modulate Velma 2 Emotion Batch API
  phrasing_intents:
  - id: detectEmotionBatch
    intent: Detect emotion in an audio file
    question: Can I get a whole-file emotion label plus per-second emotion time series for an audio file?
  phrasing_ops: 1
  slug: modulate-velma-2-emotion-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Language Detection Batch API from Modulate — 1 operation(s) for velma 2 language detection batch.
  name: Modulate Velma 2 Language Detection Batch API
  phrasing_intents:
  - id: detectLanguageBatch
    intent: Detect the language of an audio file
    question: How do I find out what language someone spoke in an audio clip?
  phrasing_ops: 1
  slug: modulate-velma-2-language-detection-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Music Detection Batch API from Modulate — 1 operation(s) for velma 2 music detection batch.
  name: Modulate Velma 2 Music Detection Batch API
  phrasing_intents:
  - id: detectMusic
    intent: Detect music and speech in an audio file
    question: How much of my audio clip is music versus speech?
  phrasing_ops: 1
  slug: modulate-velma-2-music-detection-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Pii Phi Redaction Batch API from Modulate — 1 operation(s) for velma 2 pii phi redaction batch.
  name: Modulate Velma 2 Pii Phi Redaction Batch API
  phrasing_intents:
  - id: redactPiiPhiBatch
    intent: Transcribe and redact PII/PHI from audio
    question: How do I redact personal and sensitive information from a call recording?
  phrasing_ops: 1
  slug: modulate-velma-2-pii-phi-redaction-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Stt Batch API from Modulate — 1 operation(s) for velma 2 stt batch.
  name: Modulate Velma 2 Stt Batch API
  phrasing_intents:
  - id: transcribeMultilingualBatch
    intent: Transcribe an audio file with automatic language detection
    question: How do I transcribe a long audio file with mixed languages?
  phrasing_ops: 1
  slug: modulate-velma-2-stt-batch-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Stt Batch English Vfast API from Modulate — 1 operation(s) for velma 2 stt batch english vfast.
  name: Modulate Velma 2 Stt Batch English Vfast API
  phrasing_intents:
  - id: transcribeEnglishVfast2
    intent: Transcribe an English audio file fast
    question: How do I get a fast, punctuated transcript of an English audio file?
  phrasing_ops: 1
  slug: modulate-velma-2-stt-batch-english-vfast-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Stt Batch Multilingual Vfast API from Modulate — 1 operation(s) for velma 2 stt batch multilingual vfast.
  name: Modulate Velma 2 Stt Batch Multilingual Vfast API
  phrasing_intents:
  - id: transcribeMultilingual
    intent: Transcribe a multilingual audio file
    question: Can I transcribe an audio file in several languages at once?
  phrasing_ops: 1
  slug: modulate-velma-2-stt-batch-multilingual-vfast-api
- baseURL: https://platform.modulate.ai
  baseurl_source: declared
  description: The Velma 2 Synthetic Voice Detection Batch API from Modulate — 1 operation(s) for velma 2 synthetic voice detection batch.
  name: Modulate Velma 2 Synthetic Voice Detection Batch API
  phrasing_intents:
  - id: detectSyntheticVoice
    intent: Detect synthetic voice in an audio file
    question: Can I get per-frame synthetic voice scores for a single-speaker audio clip?
  phrasing_ops: 1
  slug: modulate-velma-2-synthetic-voice-detection-batch-api
artifact_total: 40
asyncapis:
- description: 'Real-time AI music detection over WebSocket. The client streams audio and receives per-window vocal AI verdicts as they become available, followed by a final clip-level summary including instrumental '
  name: Velma 2 AI Music Detection Streaming API
  slug: modulate-ai-music-detection-streaming-asyncapi
- description: Real-time frame-level music and speech classification over WebSocket. The client streams audio and receives per-frame probabilities as they become available, followed by a final summary on completion.
  name: Velma 2 Music Detection Streaming API
  slug: modulate-music-detection-streaming-asyncapi
- description: Real-time speech-to-text with PII/PHI redaction over WebSocket. Provides live transcription with automatic language detection, PII/PHI detection and text redaction, and a redacted MP3 audio clip along
  name: Velma 2 PII/PHI Redaction Streaming API
  slug: modulate-pii-phi-redaction-streaming-asyncapi
- description: Real-time speech-to-text over WebSocket. Provides live multilingual transcription with automatic per-utterance language detection, delivering each utterance as it is completed. Optional capabilities -
  name: Velma 2 STT Streaming API
  slug: modulate-stt-streaming-asyncapi
- description: Low-latency English speech-to-text over WebSocket. Pure transcription only - no diarization, emotion detection, accent detection, or PII/PHI tagging. Streams interim partial transcripts while audio ar
  name: Velma 2 STT Streaming English v2 API
  slug: modulate-stt-streaming-english-v2-asyncapi
- description: Real-time synthetic voice detection for single-speaker audio over WebSocket. The client streams audio and receives per-frame verdicts as they become available.
  name: Velma 2 Synthetic Voice Detection Streaming API
  slug: modulate-synthetic-voice-detection-streaming-asyncapi
- description: Streaming velma-2 over WebSocket. Transcribes and analyzes a live audio stream against a client-supplied analysis configuration, emitting JSON events that describe clips and analysis results as they a
  name: Modulate Velma-2 Streaming Server
  slug: modulate-velma-2-streaming-asyncapi
collections:
- collection_type: open
  name: Velma 2 Accent Batch API
  slug: open-modulate-velma-2-accent-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Ai Music Detection Batch API
  slug: open-modulate-velma-2-ai-music-detection-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Batch API
  slug: open-modulate-velma-2-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Emotion Batch API
  slug: open-modulate-velma-2-emotion-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Language Detection Batch API
  slug: open-modulate-velma-2-language-detection-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Music Detection Batch API
  slug: open-modulate-velma-2-music-detection-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Pii Phi Redaction Batch API
  slug: open-modulate-velma-2-pii-phi-redaction-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Stt Batch API
  slug: open-modulate-velma-2-stt-batch-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Stt Batch English Vfast API
  slug: open-modulate-velma-2-stt-batch-english-vfast-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Stt Batch Multilingual Vfast API
  slug: open-modulate-velma-2-stt-batch-multilingual-vfast-api
- collection_type: open
  name: Velma 2 Accent Batch Velma 2 Synthetic Voice Detection Batch API
  slug: open-modulate-velma-2-synthetic-voice-detection-batch-api
common:
- group: other
  href: https://artifacts.apis.io/modulate/capabilities/modulate-capability-edges.yml
  title: Modulate Business Capability Map
  type: CapabilityMap
  url: capabilities/modulate-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/modulate/plans/modulate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modulate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/modulate/overlays/modulate-velma-2-batch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modulate-velma-2-batch-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/modulate/security/modulate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/modulate-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.modulate.ai/compliance
- group: auth
  href: https://artifacts.apis.io/modulate/security/modulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modulate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/modulate/authentication/modulate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modulate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://modulate.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.modulate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modulate.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modulate.ai/api-reference/velma/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.modulate.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.modulate.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.modulate.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modulate.ai/api-pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.modulate.ai/signup-request
- group: start
  title: ''
  type: Login
  url: https://platform.modulate.ai/dashboard/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modulate.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modulate.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modulateai
- group: agent
  href: https://artifacts.apis.io/modulate/llms/modulate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modulate-llms.txt
- group: agent
  href: https://artifacts.apis.io/modulate/mcp/modulate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/modulate-mcp.yml
- group: design
  href: https://artifacts.apis.io/modulate/conventions/modulate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modulate-conventions.yml
- group: design
  href: https://artifacts.apis.io/modulate/errors/modulate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/modulate-error-codes.yml
- group: design
  href: https://artifacts.apis.io/modulate/lifecycle/modulate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modulate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modulate/conformance/modulate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modulate-conformance.yml
- group: design
  href: https://artifacts.apis.io/modulate/data-model/modulate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modulate-data-model.yml
- group: start
  href: https://artifacts.apis.io/modulate/sandbox/modulate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modulate-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/modulate/rate-limits/modulate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modulate-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/modulate/asyncapi/modulate-velma-2-streaming-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/modulate-velma-2-streaming-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/modulate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/modulate/privacy/modulate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modulate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modulate/compliance/modulate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modulate-compliance.yml
created: '2026-07-17'
description: Modulate is a voice AI company based in Cambridge, Massachusetts, building audio-native voice intelligence for trust, safety, and conversation understanding. Its Velma-2 platform exposes a suite of REST (batch) and WebSocket (streaming) model APIs — multilingual and English speech-to-text transcription with speaker diarization, deepfake (synthetic voice) detection, emotion and accent detection, PII/PHI tagging and redaction, language detection, and music/speech and AI-music detection — alongside Velma conversation analysis (behaviors, topics, sentiment, participant roles) and the ToxMod voice-safety product for gaming and social platforms. Authentication is via an X-API-Key header (an api_key query parameter for WebSocket streams), billed per hour of audio processed. Backed by Sierra Ventures.
finops:
- has_sources: true
  method: derived
  name: Modulate Finops
  primary_unit: annual commitment
  service_category: ''
  slug: modulate-finops
  template: false
image: https://cdn.prod.website-files.com/67ed675f8e30d86d14c51adb/6a0c34c788a0bb22111adc3a_Modulate%20Thumbnail%20master.png
layout: provider
modified: '2026-07-20'
name: Modulate
nav: Providers
network: true
overview: 'Modulate publishes 11 API contracts indexed on the [APIs.io](https://apis.io/) network, including Velma 2 Accent Batch API, Velma 2 Ai Music Detection Batch API, Velma 2 Batch API, and 8 more. Tagged areas include Company, Artificial Intelligence, Voice AI, Speech-to-Text, and Transcription.


  The Modulate catalog on APIs.io includes 7 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Modulate''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Modulate Plans Pricing
  plan_count: 18
  slug: modulate-plans-pricing
- name: Modulate Price Estimates
  plan_count: 0
  slug: modulate-price-estimates
random_paper: 19
rate_limits:
- limit_count: 3
  name: Modulate Rate Limits
  slug: modulate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Modulate API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 9
  slug: modulate-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 17.9
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.17
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/modulate/modulate-2026-08-07T184031.png
security:
- kind: authentication
  name: Modulate Authentication
  slug: modulate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Modulate Domain Security
  slug: modulate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Modulate Trust Center
  slug: modulate-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Analyze a voice conversation with Velma-2
  slug: modulate-analyze-conversation
  url: https://artifacts.apis.io/modulate/skills/modulate-analyze-conversation.md
- name: Detect deepfake (synthetic) voice
  slug: modulate-detect-deepfake
  url: https://artifacts.apis.io/modulate/skills/modulate-detect-deepfake.md
- name: Transcribe audio and redact PII/PHI
  slug: modulate-transcribe-and-redact
  url: https://artifacts.apis.io/modulate/skills/modulate-transcribe-and-redact.md
slug: modulate
tags:
- Company
- Artificial Intelligence
- Voice AI
- Speech-to-Text
- Transcription
- Deepfake Detection
- Content Moderation
- Trust and Safety
- Audio
- Machine Learning
- PII Redaction
- Voice Intelligence
- Real-Time
website: https://modulate.ai/
---
