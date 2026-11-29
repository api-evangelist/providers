---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Fish Audio Agentic Access
  operation_count: 63
  slug: fish-audio-agentic-access
  summary_line: 63 operations · 33 acting
api_count: 1
apis:
- description: The Fish Audio API provides RESTful access to text-to-speech, speech-to-text, voice cloning, and voice management capabilities backed by the Fish Audio S2-Pro model. Endpoints support streaming low-la
  name: Fish Audio API
  slug: fish-audio-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  conformant_ops: 0
  description: The Model API from Fish Audio — 2 operation(s) for model.
  name: Fish Audio Model API
  slug: fish-audio-model-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Wallet API from Fish Audio — 2 operation(s) for wallet.
  name: Fish Audio Wallet API
  slug: fish-audio-wallet-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Sessions API from Fish Audio — 4 operation(s) for agent sessions.
  name: Fish Audio Agent Sessions API
  slug: fish-audio-agent-sessions-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Tests API from Fish Audio — 9 operation(s) for agent tests.
  name: Fish Audio Agent Tests API
  slug: fish-audio-agent-tests-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Tools API from Fish Audio — 3 operation(s) for agent tools.
  name: Fish Audio Agent Tools API
  slug: fish-audio-agent-tools-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agents API from Fish Audio — 7 operation(s) for agents.
  name: Fish Audio Agents API
  slug: fish-audio-agents-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Knowledge Sources API from Fish Audio — 3 operation(s) for knowledge sources.
  name: Fish Audio Knowledge Sources API
  slug: fish-audio-knowledge-sources-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The OpenAPI v1 API from Fish Audio — 5 operation(s) for openapi v1.
  name: Fish Audio OpenAPI v1 API
  slug: fish-audio-openapi-v1-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Phone Calls API from Fish Audio — 1 operation(s) for phone calls.
  name: Fish Audio Phone Calls API
  slug: fish-audio-phone-calls-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Phone Numbers API from Fish Audio — 3 operation(s) for phone numbers.
  name: Fish Audio Phone Numbers API
  slug: fish-audio-phone-numbers-api
artifact_total: 24
collections:
- collection_type: open
  name: Fish Audio Asr API
  slug: open-fish-audio-asr-api
- collection_type: open
  name: Fish Audio Asr Model API
  slug: open-fish-audio-model-api
- collection_type: open
  name: Fish Audio Asr Tts API
  slug: open-fish-audio-tts-api
- collection_type: open
  name: Fish Audio Asr Wallet API
  slug: open-fish-audio-wallet-api
- collection_type: open
  name: Fish Audio API
  slug: open-fish-audio
common:
- group: other
  href: https://artifacts.apis.io/fish-audio/capabilities/fish-audio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fish-audio-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fish-audio/plans/fish-audio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fish-audio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fish-audio/rate-limits/fish-audio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fish-audio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fish-audio/finops/fish-audio-finops.yml
  title: ''
  type: FinOps
  url: finops/fish-audio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fish.audio/blog/
- group: agent
  href: https://artifacts.apis.io/fish-audio/agentic-access/fish-audio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fish-audio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fish-audio/security/fish-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fish-audio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fish-audio/authentication/fish-audio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fish-audio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fish.audio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fish.audio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fish.audio/go-api
- group: other
  title: ''
  type: Playground
  url: https://fish.audio/discovery
- group: commercial
  title: ''
  type: Pricing
  url: https://fish.audio/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fishaudio
- group: other
  title: ''
  type: OpenSourceModel
  url: https://github.com/fishaudio/fish-speech
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Es5qTB9BcN
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FishAudio
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fish.audio/llms.txt
created: '2026-05-23'
description: Fish Audio is an AI voice platform offering text-to-speech, voice cloning, speech-to-text, voice changing, and audio storytelling capabilities. The platform hosts a library of over two million voices across 30+ languages and is built around the Fish Speech open-source TTS model and the proprietary Fish Audio S2-Pro model. Fish Audio exposes a public REST API at api.fish.audio with first-party Python, Go, and TypeScript SDKs and supports voice cloning from as little as fifteen seconds of reference audio. The developer surface emphasizes ultra-low latency streaming, emotion control, and pay-as-you-go pricing for both prototype and production workloads.
finops:
- has_sources: false
  method: generated
  name: Fish Audio Finops
  primary_unit: ''
  service_category: API
  slug: fish-audio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fish-audio.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.fish.audio over HTTP.
  name: Fish Audio MCP Server
  slug: fish-audio
modified: '2026-10-06'
name: Fish Audio
nav: Providers
network: true
overview: 'Fish Audio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Model API, Wallet API, Agent Sessions API, and 8 more. Tagged areas include Voice, Text-to-Speech, Speech-to-Text, Voice Cloning, and Audio.


  The Fish Audio catalog on APIs.io includes 1 Spectral governance ruleset.


  Fish Audio''s developer surface includes engineering blog, authentication, documentation, pricing, and 14 more developer resources.'
plans:
- name: Fish Audio Plans Pricing
  plan_count: 1
  slug: fish-audio-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Fish Audio Rate Limits
  slug: fish-audio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fish Audio API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 8
    warn: 12
  slug: fish-audio-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 17.9
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 59.2
    developer_ergonomics: 52.4
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fish-audio/fish-audio-2026-06-20T181249.png
security:
- kind: authentication
  name: Fish Audio Authentication
  slug: fish-audio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fish Audio Domain Security
  slug: fish-audio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fish-audio
tags:
- Voice
- Text-to-Speech
- Speech-to-Text
- Voice Cloning
- Audio
- Generative AI
- Multilingual
- Streaming
- SDK
- Open Source
website: https://fish.audio
---
