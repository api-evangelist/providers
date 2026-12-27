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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: .wave Agentic Access
  operation_count: 13
  slug: dotwave-ai-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 2
apis:
- baseURL: wss://api.dotwave.ai/v1/live/sessions
  baseurl_source: declared
  description: Full-duplex speech-to-speech conversations with nemotron-voicechat over a WebSocket session socket at wss://api.dotwave.ai/v1/live/sessions, opened with a client secret from POST /v1/live/client_secre
  name: .wave Live API
  slug: dotwave-ai-live-api
- description: Streaming transcription in the OpenAI Realtime format over a WebSocket at wss://api.dotwave.ai/v1/realtime, opened with a client secret from POST /v1/realtime/client_secrets.
  name: .wave Realtime API
  slug: dotwave-ai-realtime-api
- description: Streaming transcription for Deepgram clients over a WebSocket at wss://api.dotwave.ai/v1/listen.
  name: .wave Deepgram-compatible API
  slug: dotwave-ai-deepgram-compatible-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The models API from .wave, for models.
  name: .wave Models API
  slug: dotwave-ai-models-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The operations API from .wave, for operations.
  name: .wave Operations API
  slug: dotwave-ai-operations-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The projects API from .wave, for projects.
  name: .wave Projects API
  slug: dotwave-ai-projects-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The sessions API from .wave, for sessions.
  name: .wave Sessions API
  slug: dotwave-ai-sessions-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The transcription API from .wave, for transcription.
  name: .wave Transcription API
  slug: dotwave-ai-transcription-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The usage API from .wave, for usage.
  name: .wave Usage API
  slug: dotwave-ai-usage-api
- baseURL: https://api.dotwave.ai
  baseurl_source: declared
  description: The Chat Completions API from .wave, for chat completions.
  name: .wave Chat Completions API
  slug: dotwave-ai-chat-completions-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/dotwave-ai/agentic-access/dotwave-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotwave-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dotwave-ai/rate-limits/dotwave-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dotwave-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dotwave-ai/plans/dotwave-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotwave-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/rules/dotwave-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/dotwave-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/json-ld/dotwave-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dotwave-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/dotwave-ai/vocabulary/dotwave-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dotwave-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dotwave-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/data-model/dotwave-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotwave-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/conventions/dotwave-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dotwave-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dotwave-ai/authentication/dotwave-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotwave-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/lifecycle/dotwave-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dotwave-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/errors/dotwave-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dotwave-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dotwave-ai/conformance/dotwave-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotwave-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/dotwave-ai/overlays/dotwave-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotwave-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dotwave-ai/llms/dotwave-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotwave-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dotwave-ai/well-known/dotwave-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotwave-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotwave-ai/hosts/dotwave-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dotwave-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/dotwave-ai/integrations/dotwave-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dotwave-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dotwave-ai/vendors/dotwave-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dotwave-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/dotwave-ai/packages/dotwave-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/dotwave-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/dotwave-ai/packages/dotwave-ai-packages.yml
  title: ''
  type: Packages
  url: packages/dotwave-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/dotwave-ai/security/dotwave-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotwave-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dotwave.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dotwave.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dotwave.ai/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://dotwave.ai/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://dotwave.ai/docs/pricing-and-limits/
- group: operate
  title: ''
  type: Support
  url: https://dotwave.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dotwave.ai/terms/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://dotwave.ai/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dotwaveai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dotwaveai/
created: '2026-12-15'
description: '.wave (listed on Y Combinator as .Wave, based in Paris, France) provides inference for real-time AI: dedicated and serverless inference with guaranteed latency for streaming speech and conversation models. Its public-beta APIs cover full-duplex speech-to-speech voice conversations (Live API), streaming transcription in the OpenAI Realtime format (Realtime API), a Deepgram-compatible live transcription API, and LLM chat completions, served over WebSocket and REST at api.dotwave.ai, with models such as NVIDIA Nemotron VoiceChat, Nemotron ASR Streaming and Gemma.'
image: https://dotwave.ai/apple-touch-icon.png
json_schemas:
- name: ClientSecretRequest
  property_count: 3
  slug: dotwave-ai-client-secret-request
- name: ClientSecretResponse
  property_count: 3
  slug: dotwave-ai-client-secret-response
- name: ModelListResponse
  property_count: 2
  slug: dotwave-ai-model-list-response
- name: ProjectResponse
  property_count: 7
  slug: dotwave-ai-project-response
- name: SessionListResponse
  property_count: 4
  slug: dotwave-ai-session-list-response
- name: SessionResponse
  property_count: 16
  slug: dotwave-ai-session-response
- name: UsageListResponse
  property_count: 3
  slug: dotwave-ai-usage-list-response
jsonld:
- class_count: 35
  name: Dotwave Ai Context
  property_count: 84
  slug: dotwave-ai-context
layout: provider
modified: '2026-12-15'
name: .wave
nav: Providers
network: true
overview: '.wave publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Live API, Models API, Operations API, and 7 more. Tagged areas include Company, Artificial Intelligence, Inference, Speech Recognition, and Speech to Speech.


  The .wave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  .wave''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, support, and 26 more developer resources.'
plans:
- name: .wave Plans Pricing
  plan_count: 2
  slug: dotwave-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: .wave Rate Limits
  slug: dotwave-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: .wave API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 4
  slug: dotwave-ai-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 17.9
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.3
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: .wave Authentication
  slug: dotwave-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: .wave Domain Security
  slug: dotwave-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: chat-completion
  slug: dotwave-ai-chat-completion
  url: https://artifacts.apis.io/dotwave-ai/skills/dotwave-ai-chat-completion.md
- name: review-usage
  slug: dotwave-ai-review-usage
  url: https://artifacts.apis.io/dotwave-ai/skills/dotwave-ai-review-usage.md
- name: start-live-voice-session
  slug: dotwave-ai-start-live-voice-session
  url: https://artifacts.apis.io/dotwave-ai/skills/dotwave-ai-start-live-voice-session.md
- name: stream-transcription
  slug: dotwave-ai-stream-transcription
  url: https://artifacts.apis.io/dotwave-ai/skills/dotwave-ai-stream-transcription.md
slug: dotwave-ai
tags:
- Company
- Artificial Intelligence
- Inference
- Speech Recognition
- Speech to Speech
- Transcription
- Voice AI
- Real-Time
- WebSocket
website: https://dotwave.ai/
---
