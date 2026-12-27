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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Camb.AI Agentic Access
  operation_count: 1
  slug: camb-ai-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: The FastAPI API from Camb.AI — 1 operation(s) for fastapi.
  name: Camb.AI Fast API
  slug: camb-ai-fastapi-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: End-to-end video and audio dubbing across languages.
  name: Camb.AI Dubbing API
  slug: camb-ai-dubbing-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: Supported source and target languages.
  name: Camb.AI Languages API
  slug: camb-ai-languages-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: Convert text to speech with the MARS voice models.
  name: Camb.AI Text To Speech API
  slug: camb-ai-text-to-speech-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: Speech-to-text transcription with timestamps.
  name: Camb.AI Transcription API
  slug: camb-ai-transcription-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: Neural text translation via the BOLI model.
  name: Camb.AI Translation API
  slug: camb-ai-translation-api
- baseURL: https://client.camb.ai/apis
  baseurl_source: declared
  description: Discover, clone, design, and manage voices.
  name: Camb.AI Voices API
  slug: camb-ai-voices-api
artifact_total: 22
asyncapis:
- description: 'Camb.AI exposes public WebSocket channels for real-time voice AI in addition to its REST API. Three streaming surfaces are documented: live text-to-speech (stream text in, receive synthesized audio an'
  name: Camb.AI Realtime WebSocket API
  slug: camb-ai-asyncapi
collections:
- collection_type: open
  name: Camb.AI Dubbing API
  slug: open-camb-ai-dubbing-api
- collection_type: open
  name: Camb.AI Dubbing Languages API
  slug: open-camb-ai-languages-api
- collection_type: open
  name: Camb.AI Dubbing Text-to-Speech API
  slug: open-camb-ai-text-to-speech-api
- collection_type: open
  name: Camb.AI Dubbing Transcription API
  slug: open-camb-ai-transcription-api
- collection_type: open
  name: Camb.AI Dubbing Translation API
  slug: open-camb-ai-translation-api
- collection_type: open
  name: Camb.AI Dubbing Voices API
  slug: open-camb-ai-voices-api
- collection_type: open
  name: Camb.AI API
  slug: open-camb-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.camb.ai/pricing
- group: agent
  href: https://artifacts.apis.io/camb-ai/agentic-access/camb-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/camb-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/camb-ai/security/camb-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camb-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/camb-ai/authentication/camb-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camb-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/camb-ai
- group: company
  title: ''
  type: Website
  url: https://www.camb.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.camb.ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Camb-ai
- group: commercial
  href: https://artifacts.apis.io/camb-ai/plans/camb-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camb-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/camb-ai/rate-limits/camb-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/camb-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/camb-ai/finops/camb-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/camb-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.camb.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/camb-ai/agent-skill
created: '2026-07-11'
description: Camb.AI is a generative voice AI platform for translation, dubbing, and speech. Its research models - MARS (text-to-speech and voice cloning) and BOLI (neural translation) - power an API covering text-to-speech, end-to-end video and audio dubbing, text translation across 140+ languages, voice discovery and custom voice cloning, and speech-to-text transcription. The REST API lives at https://client.camb.ai/apis, is authenticated with an x-api-key header, and follows an asynchronous create-and-poll pattern (POST to start a task, GET the task by id until it succeeds, then fetch the result). Camb.AI also exposes public WebSocket surfaces for real-time streaming TTS, live transcription, and realtime speech-to-speech translation.
finops:
- has_sources: true
  method: generated
  name: Camb.AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: camb-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/camb-ai.png
layout: provider
modified: '2026-07-11'
name: Camb.AI
nav: Providers
network: true
overview: 'Camb.AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Fast API, Dubbing API, Languages API, and 4 more. Tagged areas include Artificial Intelligence, Text-to-Speech, Dubbing, Translation, and Transcription.


  The Camb.AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Camb.AI''s developer surface includes pricing, authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Camb.AI Plans Pricing
  plan_count: 7
  slug: camb-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Camb.AI Rate Limits
  slug: camb-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 37
  extends:
  - spectral:asyncapi
  name: Camb.AI — asyncapi rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 9
  slug: camb-ai-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 17.9
      score: 6.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 11.4
    contract_quality: 46.3
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 14.3
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/camb-ai/camb-ai-2026-07-25T204253.png
security:
- kind: authentication
  name: Camb.AI Authentication
  slug: camb-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Camb.AI Domain Security
  slug: camb-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: camb-ai
tags:
- Artificial Intelligence
- Text-to-Speech
- Dubbing
- Translation
- Transcription
- Voice Cloning
- Speech
- Real-Time
website: https://www.camb.ai
---
