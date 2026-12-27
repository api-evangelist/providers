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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PlayHT Agentic Access
  operation_count: 13
  slug: playht-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- description: The PlayAI Text-to-Speech API converts text into natural, human-like speech using the PlayDialog 1.0, Dialog 1.0 Turbo, and Play 3.0 Mini models. It supports streaming, voice cloning, and a large cata
  name: PlayAI Text-to-Speech API
  slug: tts-api
- description: The PlayAI Voice Agents API lets developers create, configure, and run conversational AI agents that process voice input and respond with generated speech, with optional tool use and external integrat
  name: PlayAI Voice Agents API
  slug: agents-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Voice agent management.
  name: PlayHT Agents API
  slug: playht-agents-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Agent conversation retrieval.
  name: PlayHT Conversations API
  slug: playht-conversations-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Tool definitions for voice agents.
  name: PlayHT External Functions API
  slug: playht-external-functions-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Document-to-audio PlayNote jobs.
  name: PlayHT PlayNote API
  slug: playht-playnote-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Text-to-speech generation, streaming, and async jobs.
  name: PlayHT TTS API
  slug: playht-tts-api
- baseURL: https://api.play.ai
  baseurl_source: declared
  description: Prebuilt voice catalog.
  name: PlayHT Voices API
  slug: playht-voices-api
artifact_total: 23
asyncapis:
- description: AsyncAPI 2.6 description of the PlayAI (formerly PlayHT) realtime WebSocket APIs. Covers the Text-to-Speech (TTS) streaming WebSocket used to synthesize audio from text in real time, and the Voice Age
  name: PlayAI Realtime WebSocket APIs
  slug: playht-asyncapi
collections:
- collection_type: open
  name: PlayAI Agents API
  slug: open-playht-agents-api
- collection_type: open
  name: PlayAI Agents Conversations API
  slug: open-playht-conversations-api
- collection_type: open
  name: PlayAI Agents External Functions API
  slug: open-playht-external-functions-api
- collection_type: open
  name: PlayAI Agents PlayNote API
  slug: open-playht-playnote-api
- collection_type: open
  name: PlayAI Agents TTS API
  slug: open-playht-tts-api
- collection_type: open
  name: PlayAI Agents Voices API
  slug: open-playht-voices-api
- collection_type: open
  name: PlayAI API
  slug: open-playht
common:
- group: commercial
  href: https://artifacts.apis.io/playht/plans/playht-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playht-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/playht/rate-limits/playht-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playht-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/playht/finops/playht-finops.yml
  title: ''
  type: FinOps
  url: finops/playht-finops.yml
- group: agent
  href: https://artifacts.apis.io/playht/agentic-access/playht-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/playht-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/playht/security/playht-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playht-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/playht/authentication/playht-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playht-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://play.ht
- group: docs
  title: ''
  type: Documentation
  url: https://docs.play.ai
- group: company
  title: ''
  type: Blog
  url: https://play.ht/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/playht
- group: commercial
  title: ''
  type: Pricing
  url: https://play.ht/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://play.ht/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://play.ht/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/VuP4nXVA9M
- group: other
  title: ''
  type: X
  url: https://x.com/play_ht
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/playht
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.play.ai/llms.txt
created: '2026-05-23'
description: PlayHT, now operating as PlayAI, is a generative voice platform offering realistic text-to-speech models, AI voice agents, and a podcast generation tool called PlayNote. The platform centers on the PlayDialog and Play 3.0 Mini models, providing more than 200 prebuilt voices across multiple languages and accents with sub-second latency suited to conversational applications. PlayAI exposes REST and streaming endpoints for text-to-speech, voice listing, voice cloning, and voice agent management. It ships Python and Node.js SDKs and a hosted playground, and integrates with the major voice agent infrastructure stacks. The product is widely used to build voice assistants, IVRs, narration pipelines, and content production workflows.
finops:
- has_sources: false
  method: generated
  name: PlayHT Finops
  primary_unit: ''
  service_category: API
  slug: playht-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playht.png
layout: provider
modified: '2026-05-29'
name: PlayHT
nav: Providers
network: true
overview: 'PlayHT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including PlayAI Text-to-Speech API, PlayAI Voice Agents API, Agents API, and 5 more. Tagged areas include Voice, Text-to-Speech, Voice Cloning, Voice Agents, and Streaming.


  The PlayHT catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PlayHT''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: PlayHT Plans Pricing
  plan_count: 1
  slug: playht-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: PlayHT Rate Limits
  slug: playht-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: PlayHT — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: playht-asyncapi-spectral-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlayHT Authentication
  slug: playht-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: PlayHT Domain Security
  slug: playht-domain-security
  summary_line: DMARC
slug: playht
tags:
- Voice
- Text-to-Speech
- Voice Cloning
- Voice Agents
- Streaming
- Play Dialog
- Play 3.0
- Play Note
- Multilingual
- Real-Time
- Defunct
website: https://play.ht
---
