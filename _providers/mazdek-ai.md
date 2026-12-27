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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Mazdek AI Agentic Access
  operation_count: 41
  slug: mazdek-ai-agentic-access
  summary_line: 41 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: 'Read-only helpers for an integration: the limits and prices that apply to your key, and the delivery log of your job webhooks. The webhook signing secret itself is shown only in Settings › API › Webho'
  name: Mazdek AI Account, limits & webhooks API
  slug: mazdek-ai-account-limits-webhooks-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: 'Generate original songs with Kurdish lyrics. Two modes: standard (our own hardware) and kurdi (Awaza Kurdî, premium engine, best for Kurdish idioms). With an API key both modes bill per song from your'
  name: Mazdek AI Songs (Stran) API
  slug: mazdek-ai-songs-stran-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: 'Transcribe audio/video with fine-tuned Kurmancî/Soranî models or the multilingual model (90+ languages). Pipeline: Upload → Vocal Separation → Noise Reduction → Transcription → Translation (optional) '
  name: Mazdek AI Speech-to-Text (ASR) API
  slug: mazdek-ai-speech-to-text-asr-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: 'Kurdish spell checking (Kurmancî, Soranî, Kirmanckî) plus 90+ other languages. Spelling, diacritics and the personal dictionary are free with an API key; grammar suggestions (AI) are billed from your '
  name: Mazdek AI Spell check (Rastnivîs) API
  slug: mazdek-ai-spell-check-rastniv-s-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: 'Generate speech from text: native Kurmancî and Soranî voices (1220+) or the multilingual engine (32 languages). Short text: POST /api/tts/generate (synchronous). Long text: POST /api/tts/jobs (async, '
  name: Mazdek AI Text-to-Speech (TTS) API
  slug: mazdek-ai-text-to-speech-tts-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: Translate text between ~255 languages (GET /api/translate/languages). Kurdish — Kurmancî (ku), Soranî (ckb), Kirmanckî (zza) — uses dedicated high-quality engines. Billed per source character at the t
  name: Mazdek AI Translation API
  slug: mazdek-ai-translation-api
- baseURL: https://api.mazdek.ai
  baseurl_source: declared
  description: AI chat completion with mazdek AI.
  name: Mazdek AI Chat Completions API
  slug: mazdek-ai-chat-completions-api
artifact_total: 13
asyncapis:
- description: ''
  name: Mazdek Ai Webhooks
  slug: mazdek-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mazdek-ai/capabilities/mazdek-ai-capability-edges.yml
  title: Mazdek AI Business Capability Map
  type: CapabilityMap
  url: capabilities/mazdek-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mazdek-ai/agentic-access/mazdek-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mazdek-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/rules/mazdek-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mazdek-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/json-ld/mazdek-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mazdek-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mazdek-ai/vocabulary/mazdek-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mazdek-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/asyncapi/mazdek-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mazdek-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/data-model/mazdek-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mazdek-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/conventions/mazdek-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mazdek-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/conventions/mazdek-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mazdek-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/errors/mazdek-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mazdek-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mazdek-ai/conformance/mazdek-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mazdek-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mazdek-ai/llms/mazdek-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mazdek-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mazdek-ai/well-known/mazdek-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mazdek-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mazdek-ai/hosts/mazdek-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mazdek-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mazdek-ai/vendors/mazdek-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mazdek-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mazdek.ai/ku/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://mazdek.ai/ku/press
- group: start
  title: ''
  type: Login
  url: https://mazdek.ai/ku/login
- group: company
  title: ''
  type: Blog
  url: https://mazdek.ai/ku/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mazdek.ai/en/docs/keyboard
- group: docs
  title: ''
  type: APIReference
  url: https://mazdek.ai/ku/docs
- group: auth
  href: https://artifacts.apis.io/mazdek-ai/authentication/mazdek-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mazdek-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mazdek-ai/security/mazdek-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mazdek-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mazdek.ai/
created: '2026-11-18'
description: Mazdek AI is an AI platform purpose‑built for the Kurdish language, offering speech recognition, text‑to‑speech, translation, and AI chat across Kurdish dialects (Kurmanji, Sorani, Kirmanckî, Hewramî) and over 255 languages. It provides custom‑trained models, thousands of synthetic voices, and tools such as a Kurdish keyboard, spell‑checker, and document translation, aiming to break language barriers and ensure no language is left behind in the AI revolution.
image: https://mazdek.ai/og-image.png
jsonld:
- class_count: 4
  name: Mazdek Ai Context
  property_count: 14
  slug: mazdek-ai-context
layout: provider
modified: '2026-11-18'
name: Mazdek AI
nav: Providers
network: true
overview: 'Mazdek AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account, limits & webhooks API, Songs (Stran) API, Speech-to-Text (ASR) API, and 4 more. Tagged areas include Artificial Intelligence, Kurdish, Translation, Speech, and Voice.


  The Mazdek AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mazdek AI''s developer surface includes pricing, engineering blog, getting-started guide, API reference, authentication, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Mazdek AI API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 1
  slug: mazdek-ai-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mazdek-ai/mazdek-ai-2026-12-08T230405.png
security:
- kind: authentication
  name: Mazdek AI Authentication
  slug: mazdek-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mazdek AI Domain Security
  slug: mazdek-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mazdek-ai
tags:
- Artificial Intelligence
- Kurdish
- Translation
- Speech
- Voice
website: https://mazdek.ai/
---
