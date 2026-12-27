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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Stellon Labs Agentic Access
  operation_count: 14
  slug: stellon-labs-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.kittenml.com/v1
  baseurl_source: declared
  description: Discover hosted model identifiers.
  name: Stellon Labs Models API
  slug: stellon-labs-models-api
- baseURL: https://api.kittenml.com/v1
  baseurl_source: declared
  description: Create short-lived browser credentials and exchange WebRTC SDP.
  name: Stellon Labs Realtime API
  slug: stellon-labs-realtime-api
- baseURL: https://api.kittenml.com/v1
  baseurl_source: declared
  description: Transcribe complete audio files.
  name: Stellon Labs Speech to text API
  slug: stellon-labs-speech-to-text-api
- baseURL: https://api.kittenml.com/v1
  baseurl_source: declared
  description: Stream generated speech.
  name: Stellon Labs Text to speech API
  slug: stellon-labs-text-to-speech-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/stellon-labs/llms/stellon-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellon-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/stellon-labs/agentic-access/stellon-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stellon-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stellon-labs/rate-limits/stellon-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stellon-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stellon-labs/plans/stellon-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stellon-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/rules/stellon-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/stellon-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/json-ld/stellon-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stellon-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/stellon-labs/vocabulary/stellon-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stellon-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stellon-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/data-model/stellon-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stellon-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/conventions/stellon-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stellon-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/lifecycle/stellon-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stellon-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/errors/stellon-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stellon-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/errors/stellon-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stellon-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stellon-labs/conformance/stellon-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stellon-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/stellon-labs/hosts/stellon-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stellon-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/stellon-labs/integrations/stellon-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stellon-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stellon-labs/vendors/stellon-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stellon-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/stellon-labs/packages/stellon-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/stellon-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/stellon-labs/packages/stellon-labs-packages.yml
  title: ''
  type: Packages
  url: packages/stellon-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/stellon-labs/authentication/stellon-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stellon-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://stellonlabs.com/
- group: auth
  href: https://artifacts.apis.io/stellon-labs/security/stellon-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellon-labs-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kittenml.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kittenml.com/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.kittenml.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://kittenml.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.kittenml.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KittenML
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kittenml.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kittenml.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kittenml.com/privacy/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://kittenml.com/terms/
created: '2026-12-23'
description: Stellon Labs Inc. is a Y Combinator-backed AI research lab building small, efficient speech models for edge and server use, sold under the KittenML brand. It runs a hosted KittenML API at api.kittenml.com for text to speech (Kitten-TTS 2 and smaller Mini, Nano and Pico models, with voice cloning and consent-bound custom voices) and speech to text (Kitten-ASR), including realtime transcription over WebSocket and WebRTC, an OpenAI-compatible request shape, and open-weight on-device KittenTTS SDKs for Python, React Native, Swift, Flutter and the web.
image: https://kittenml.com/assets/images/kittenml-mark.svg
json_schemas:
- name: InlineReferenceSpeechRequest
  property_count: 15
  slug: stellon-labs-inline-reference-speech-request
- name: Model
  property_count: 5
  slug: stellon-labs-model
- name: SpeechRequest
  property_count: 16
  slug: stellon-labs-speech-request
- name: VoiceCatalog
  property_count: 10
  slug: stellon-labs-voice-catalog
- name: VoiceConsentList
  property_count: 5
  slug: stellon-labs-voice-consent-list
- name: VoiceConsent
  property_count: 5
  slug: stellon-labs-voice-consent
jsonld:
- class_count: 28
  name: Stellon Labs Context
  property_count: 73
  slug: stellon-labs-context
layout: provider
modified: '2026-12-23'
name: Stellon Labs
nav: Providers
network: true
overview: 'Stellon Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Models API, Realtime API, Speech to text API, and 1 more. Tagged areas include Company, Artificial Intelligence, Text-to-Speech, Speech-to-Text, and Voice.


  The Stellon Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stellon Labs'' developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Stellon Labs Plans Pricing
  plan_count: 3
  slug: stellon-labs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Stellon Labs Rate Limits
  slug: stellon-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Stellon Labs API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 1
  slug: stellon-labs-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 17.9
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stellon Labs Authentication
  slug: stellon-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stellon Labs Domain Security
  slug: stellon-labs-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: stellon-labs-clone-voice
  slug: stellon-labs-clone-voice
  url: https://artifacts.apis.io/stellon-labs/skills/stellon-labs-clone-voice.md
- name: stellon-labs-generate-speech
  slug: stellon-labs-generate-speech
  url: https://artifacts.apis.io/stellon-labs/skills/stellon-labs-generate-speech.md
- name: stellon-labs-realtime-transcription
  slug: stellon-labs-realtime-transcription
  url: https://artifacts.apis.io/stellon-labs/skills/stellon-labs-realtime-transcription.md
- name: stellon-labs-transcribe-audio
  slug: stellon-labs-transcribe-audio
  url: https://artifacts.apis.io/stellon-labs/skills/stellon-labs-transcribe-audio.md
slug: stellon-labs
tags:
- Company
- Artificial Intelligence
- Text-to-Speech
- Speech-to-Text
- Voice
- Voice Cloning
- Edge AI
- Machine Learning
- Real-Time
- Open Weights
website: https://stellonlabs.com/
---
