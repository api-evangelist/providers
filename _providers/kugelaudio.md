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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  description: The Dictionaries API from KugelAudio — 5 operation(s) for dictionaries.
  name: KugelAudio Dictionaries API
  slug: kugelaudio-dictionaries-api
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from KugelAudio — 1 operation(s) for models.
  name: KugelAudio Models API
  slug: kugelaudio-models-api
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  description: The Voices API from KugelAudio — 6 operation(s) for voices.
  name: KugelAudio Voices API
  slug: kugelaudio-voices-api
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  conformant_ops: 1
  description: The ElevenLabs compatible API from KugelAudio — 5 operation(s) for elevenlabs compatible.
  name: KugelAudio ElevenLabs compatible API
  slug: kugelaudio-elevenlabs-compatible-api
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  description: The Projects API from KugelAudio — 4 operation(s) for projects.
  name: KugelAudio Projects API
  slug: kugelaudio-projects-api
- baseURL: https://api.kugelaudio.com
  baseurl_source: declared
  description: The Text to Speech API from KugelAudio — 1 operation(s) for text to speech.
  name: KugelAudio Text to Speech API
  slug: kugelaudio-text-to-speech-api
artifact_total: 27
asyncapis:
- description: API Evangelist description of KugelAudio's documented WebSocket streaming surface. KugelAudio publishes no AsyncAPI document of its own; this file is GENERATED from the provider's own published wire-f
  name: KugelAudio TTS Streaming API
  slug: kugelaudio-tts-asyncapi
collections:
- collection_type: open
  name: KugelAudio TTS 11labs API
  slug: open-kugelaudio-11labs-api
- collection_type: open
  name: KugelAudio TTS 11labs Audio API
  slug: open-kugelaudio-audio-api
- collection_type: open
  name: KugelAudio TTS 11labs billing API
  slug: open-kugelaudio-billing-api
- collection_type: open
  name: KugelAudio TTS 11labs Dictionaries API
  slug: open-kugelaudio-dictionaries-api
- collection_type: open
  name: KugelAudio TTS 11labs Health API
  slug: open-kugelaudio-health-api
- collection_type: open
  name: KugelAudio TTS 11labs license API
  slug: open-kugelaudio-license-api
- collection_type: open
  name: KugelAudio TTS 11labs Models API
  slug: open-kugelaudio-models-api
- collection_type: open
  name: KugelAudio TTS 11labs Normalize API
  slug: open-kugelaudio-normalize-api
- collection_type: open
  name: KugelAudio TTS 11labs Post Overrides API
  slug: open-kugelaudio-post-overrides-api
- collection_type: open
  name: KugelAudio TTS 11labs Predict API
  slug: open-kugelaudio-predict-api
- collection_type: open
  name: KugelAudio TTS 11labs Ready API
  slug: open-kugelaudio-ready-api
- collection_type: open
  name: KugelAudio 11labs Tts API
  slug: open-kugelaudio-tts-api
- collection_type: open
  name: KugelAudio TTS 11labs Vapi API
  slug: open-kugelaudio-vapi-api
- collection_type: open
  name: KugelAudio TTS 11labs Voices API
  slug: open-kugelaudio-voices-api
common:
- group: commercial
  href: https://artifacts.apis.io/kugelaudio/plans/kugelaudio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kugelaudio-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kugelaudio.com/en/articles
- group: other
  href: https://artifacts.apis.io/kugelaudio/capabilities/kugelaudio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/kugelaudio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kugelaudio/mcp/kugelaudio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kugelaudio-mcp.yml
- group: other
  href: https://artifacts.apis.io/kugelaudio/overlays/kugelaudio-tts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kugelaudio-tts-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kugelaudio/security/kugelaudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kugelaudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kugelaudio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kugelaudio.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kugelaudio.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kugelaudio.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kugelaudio.com/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:hello@kugelaudio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kugelaudio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kugelaudio.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.kugelaudio.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://www.kugelaudio.com/en/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kugelaudio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kugelaudio.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.kugelaudio.com/status
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.kugelaudio.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/kugelaudio/authentication/kugelaudio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kugelaudio-authentication.yml
- group: design
  href: https://artifacts.apis.io/kugelaudio/errors/kugelaudio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kugelaudio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kugelaudio/conventions/kugelaudio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kugelaudio-conventions.yml
- group: design
  href: https://artifacts.apis.io/kugelaudio/lifecycle/kugelaudio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kugelaudio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kugelaudio/conformance/kugelaudio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kugelaudio-conformance.yml
- group: build
  href: https://artifacts.apis.io/kugelaudio/packages/kugelaudio-packages.yml
  title: ''
  type: Packages
  url: packages/kugelaudio-packages.yml
- group: build
  href: https://artifacts.apis.io/kugelaudio/packages/kugelaudio-packages.yml
  title: ''
  type: SDKs
  url: packages/kugelaudio-packages.yml
- group: agent
  href: https://artifacts.apis.io/kugelaudio/well-known/kugelaudio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kugelaudio-well-known.yml
- group: other
  href: https://artifacts.apis.io/kugelaudio/well-known/kugelaudio-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/kugelaudio-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/kugelaudio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kugelaudio/llms/kugelaudio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kugelaudio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kugelaudio/terms/kugelaudio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kugelaudio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kugelaudio/privacy/kugelaudio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kugelaudio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/kugelaudio/deprecation/kugelaudio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/kugelaudio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/kugelaudio/eligibility/kugelaudio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kugelaudio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kugelaudio/ai-preferences/kugelaudio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kugelaudio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kugelaudio/data-license/kugelaudio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kugelaudio-data-license.yml
created: '2026-07-17'
description: KugelAudio is a Y Combinator-backed, Germany-based voice AI company (KugelAudio GmbH) offering low-latency text-to-speech built, trained, and hosted entirely in the European Union. Its kugel-3 and kugel-2-turbo models produce natural speech in 26+ languages with accent and dialect coverage, voice cloning from a short reference sample, per-project pronunciation dictionaries with IPA support, word-level timestamps, and inline break, spell, and prosody tags. The platform positions EU data sovereignty as its core differentiator, operating outside the reach of the US CLOUD Act and offering a direct EU endpoint plus on-premise and dedicated deployment. The developer surface is a REST API for generation, voices, models, and dictionaries plus three WebSocket streaming channels tuned for real-time voice agents, including token-by-token input, barge-in, and up to 20 concurrent contexts per connection. Drop-in compatibility surfaces let ElevenLabs-compatible SDKs, LiveKit, PipeCat, and
  Vapi integrations point at KugelAudio without rewrites.
finops:
- has_sources: true
  method: derived
  name: KugelAudio Finops
  primary_unit: audio minute
  service_category: ''
  slug: kugelaudio-finops
  template: false
image: https://www.kugelaudio.com/icon.png
layout: provider
modified: '2026-10-06'
name: KugelAudio
nav: Providers
network: true
overview: 'KugelAudio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Dictionaries API, Models API, Voices API, and 3 more. Tagged areas include Voice, Text-to-Speech, Speech Synthesis, Voice AI, and Voice Cloning.


  The KugelAudio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  KugelAudio''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: KugelAudio Plans Pricing
  plan_count: 3
  slug: kugelaudio-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: KugelAudio API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: kugelaudio-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 17.9
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 64.7
    developer_ergonomics: 71.4
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 59.5
  provenance:
    conformance: derived
    contracts:
      callable: 30.0
      derived: 0
      marker_coverage: 30.0
      total: 20
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kugelaudio/kugelaudio-2026-07-25T224326.png
security:
- kind: authentication
  name: KugelAudio Authentication
  slug: kugelaudio-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: KugelAudio Domain Security
  slug: kugelaudio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: kugelaudio-api
  slug: kugelaudio-api
slug: kugelaudio
tags:
- Voice
- Text-to-Speech
- Speech Synthesis
- Voice AI
- Voice Cloning
- Audio
- Artificial Intelligence
- Machine Learning
- Streaming
- Real-Time
- Conversational AI
- Europe
- Data Sovereignty
- GDPR
- Company
website: https://www.kugelaudio.com
---
