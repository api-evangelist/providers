---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Houndify platform provides HTTP and WebSocket APIs that accept text or audio queries and return actionable JSON responses. Built on SoundHound's Speech-to-Meaning and Deep Meaning Understanding te
  name: Houndify Voice AI API
  slug: houndify-voice-ai-api
- description: A high-accuracy music recognition API capable of identifying copyrighted music from as little as 2 to 10 seconds of audio with sub-second latency for streamed requests. Designed for enterprise integra
  name: SoundHound Music Fingerprint Identification API
  slug: soundhound-music-fingerprint-identification-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/soundhound/plans/houndify-voice-ai.yml
  title: ''
  type: Plans
  url: plans/houndify-voice-ai.yml
- group: operate
  href: https://artifacts.apis.io/soundhound/rate-limits/houndify-voice-ai.yml
  title: ''
  type: RateLimits
  url: rate-limits/houndify-voice-ai.yml
- group: company
  title: ''
  type: Website
  url: https://soundhound.com
- group: auth
  href: https://artifacts.apis.io/soundhound/security/soundhound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundhound-domain-security.yml
- group: other
  title: ''
  type: Developer Platform
  url: https://www.soundhound.com/voice-ai-products/developer/
- group: company
  title: ''
  type: Blog
  url: https://www.soundhound.com/voice-ai-resources/
- group: company
  title: ''
  type: Newsroom
  url: https://www.soundhound.com/newsroom/press-releases/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/soundhound
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.houndify.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.soundhound.com/contact/
- group: start
  title: ''
  type: Signup
  url: https://www.houndify.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.houndify.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/soundhound-status
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.soundhound.com/news-releases
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/soundhound/refs/heads/main/finops/soundhound.yml
- group: commercial
  href: https://artifacts.apis.io/soundhound/terms/soundhound-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soundhound-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soundhound/eligibility/soundhound-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soundhound-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/soundhound/ai-preferences/soundhound-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/soundhound-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/soundhound/data-license/soundhound-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soundhound-data-license.yml
created: '2026-06-13'
description: SoundHound AI is a voice AI and audio intelligence platform offering the Houndify conversational voice assistant API and a music fingerprint identification API. Developers can build voice-enabled applications using HTTP and WebSocket endpoints that accept audio or text queries and return structured JSON, powered by SoundHound's proprietary Speech-to-Meaning and Deep Meaning Understanding technologies.
finops:
- has_sources: false
  method: generated
  name: Soundhound
  primary_unit: ''
  service_category: ''
  slug: soundhound
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundhound.png
layout: provider
modified: '2026-09-16'
name: SoundHound
nav: Providers
network: true
overview: 'SoundHound is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Voice AI, Conversational AI, Music Recognition, Audio Intelligence, and Speech Recognition.


  SoundHound''s developer surface includes engineering blog, GitHub presence, signup flow, and 16 more developer resources.'
plans:
- name: Houndify Voice Ai
  plan_count: 2
  slug: houndify-voice-ai
- name: Music Id
  plan_count: 2
  slug: music-id
random_paper: 15
rate_limits:
- limit_count: 0
  name: Houndify Voice Ai
  slug: houndify-voice-ai
- limit_count: 0
  name: Music Id
  slug: music-id
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 17.9
      score: 5.9
      weight: 0.15
    base: 22.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soundhound/soundhound-2026-06-20T194221.png
security:
- kind: domain-security
  name: SoundHound Domain Security
  slug: soundhound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soundhound
tags:
- Voice AI
- Conversational AI
- Music Recognition
- Audio Intelligence
- Speech Recognition
- Natural Language Processing
- Music
website: https://soundhound.com
---
