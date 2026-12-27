---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://web.voiceitt.com/socket.io
  baseurl_source: declared
  description: Socket.IO WebSockets API for real-time speech recognition. After JWT login via the HTTP API, clients set recognition options (set_options), then send recognize_audio_samples for pre-segmented speech o
  name: Voiceitt WebSockets API
  slug: voiceitt-websockets-api
- baseURL: https://api2.voiceitt.com
  baseurl_source: declared
  description: The Auth API from Voiceitt — 3 operation(s) for auth.
  name: Voiceitt Auth API
  slug: voiceitt-auth-api
- baseURL: https://api2.voiceitt.com
  baseurl_source: declared
  description: The Rec API from Voiceitt — 1 operation(s) for rec.
  name: Voiceitt Rec API
  slug: voiceitt-rec-api
artifact_total: 11
asyncapis:
- description: Socket.IO WebSockets API for real-time speech recognition of non-standard speech. Clients authenticate with a JWT (token + refresh_token in the Socket.IO auth option, obtained from the Voiceitt HTTP A
  name: Voiceitt WebSockets API
  slug: voiceitt-websockets-asyncapi
collections:
- collection_type: open
  name: REST Auth API
  slug: open-voiceitt-auth-api
- collection_type: open
  name: REST Auth Rec API
  slug: open-voiceitt-rec-api
common:
- group: company
  title: ''
  type: Website
  url: https://voiceitt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.voiceitt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://voiceitt-si-api.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://voiceitt-si-api.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://voiceitt-si-api.readme.io/reference/getting-started-with-the-voiceitt-rest-api-copy
- group: operate
  title: ''
  type: Support
  url: https://www.voiceitt.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voiceitt.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://web.voiceitt.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voiceitt.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voiceitt.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voiceitt
- group: agent
  href: https://artifacts.apis.io/voiceitt/llms/voiceitt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voiceitt-llms.txt
- group: auth
  href: https://artifacts.apis.io/voiceitt/authentication/voiceitt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voiceitt-authentication.yml
- group: agent
  href: https://artifacts.apis.io/voiceitt/well-known/voiceitt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voiceitt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/voiceitt/mcp/voiceitt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/voiceitt-mcp.yml
- group: other
  href: https://artifacts.apis.io/voiceitt/overlays/voiceitt-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/voiceitt-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/voiceitt/conformance/voiceitt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voiceitt-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.voiceitt.com/
- group: design
  href: https://artifacts.apis.io/voiceitt/errors/voiceitt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voiceitt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voiceitt/lifecycle/voiceitt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voiceitt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voiceitt/conventions/voiceitt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voiceitt-conventions.yml
- group: design
  href: https://artifacts.apis.io/voiceitt/data-model/voiceitt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voiceitt-data-model.yml
- group: docs
  href: https://artifacts.apis.io/voiceitt/asyncapi/voiceitt-websockets-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/voiceitt-websockets-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/voiceitt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/voiceitt/security/voiceitt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiceitt-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/voiceitt/terms/voiceitt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voiceitt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voiceitt/privacy/voiceitt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voiceitt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voiceitt/eligibility/voiceitt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voiceitt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voiceitt/ai-preferences/voiceitt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voiceitt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voiceitt/data-license/voiceitt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voiceitt-data-license.yml
created: '2026-07-17'
description: Voiceitt builds inclusive voice AI — automatic speech recognition designed for people with non-standard speech, including speech disabilities, aging adults, and accented speakers. Its speaker-independent and personalized speech-to-text power an AAC/dictation app, live captioning integrations for Zoom, Microsoft Teams, and WebEx, a Chrome extension, and Alexa smart-home control. Developers integrate the same engine through the Voiceitt HTTP API (JWT-authenticated audio-file transcription at api2.voiceitt.com) and a Socket.IO WebSockets API for real-time streaming recognition with partial results.
image: https://cdn.prod.website-files.com/64bcd35b2013e5d1f0557e8c/64bce732fa9c2b4c2df390a5_voiceittLogo.svg
layout: provider
modified: '2026-07-21'
name: Voiceitt
nav: Providers
network: true
overview: 'Voiceitt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: WebSockets API, Auth API, and Rec API. Tagged areas include Speech Recognition, Speech-to-Text, Voice, Accessibility, and Assistive Technology.


  The Voiceitt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Voiceitt''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 23 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Voiceitt API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: voiceitt-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 48.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 42.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/voiceitt/voiceitt-2026-08-17T082826.png
security:
- kind: authentication
  name: Voiceitt Authentication
  slug: voiceitt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Voiceitt Domain Security
  slug: voiceitt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Stream live captions over Voiceitt WebSockets
  slug: voiceitt-stream-live-captions
  url: https://artifacts.apis.io/voiceitt/skills/voiceitt-stream-live-captions.md
- name: Transcribe an audio file with Voiceitt
  slug: voiceitt-transcribe-audio-file
  url: https://artifacts.apis.io/voiceitt/skills/voiceitt-transcribe-audio-file.md
slug: voiceitt
tags:
- Speech Recognition
- Speech-to-Text
- Voice
- Accessibility
- Assistive Technology
- Artificial Intelligence
- Transcription
- Captioning
- Company
- Real-Time
website: https://voiceitt.com/
---
