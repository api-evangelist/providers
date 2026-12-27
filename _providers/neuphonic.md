---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Neuphonic Agentic Access
  operation_count: 12
  slug: neuphonic-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- description: WebSocket endpoint for continuous, low-latency text-to-speech streaming. Enables real-time voice synthesis with sub-25ms latency, supporting multiple text chunks over a single persistent connection. I
  name: Neuphonic TTS WebSocket API
  slug: neuphonic-tts-websocket-api
- description: REST API for creating and managing cloned voices. Accepts audio samples (MP3 or WAV, minimum 6 seconds, under 10MB) and generates a custom voice model. Supports creating, retrieving, updating, listing
  name: Neuphonic Voice Cloning API
  slug: neuphonic-voice-cloning-api
- description: REST API for creating and managing conversational AI voice agents. Agents combine Neuphonic TTS with GPT-4o for interactive voice applications and support Model Context Protocol (MCP) server integrati
  name: Neuphonic Agent API
  slug: neuphonic-agent-api
- baseURL: https://api.neuphonic.com
  baseurl_source: declared
  description: The Agents API from Neuphonic — 3 operation(s) for agents.
  name: Neuphonic Agents API
  slug: neuphonic-agents-api
- baseURL: https://api.neuphonic.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Ping API from Neuphonic — 1 operation(s) for ping.
  name: Neuphonic Ping API
  slug: neuphonic-ping-api
- baseURL: https://api.neuphonic.com
  baseurl_source: declared
  description: The Sse API from Neuphonic — 2 operation(s) for sse.
  name: Neuphonic Sse API
  slug: neuphonic-sse-api
- baseURL: https://api.neuphonic.com
  baseurl_source: declared
  description: The Voices API from Neuphonic — 2 operation(s) for voices.
  name: Neuphonic Voices API
  slug: neuphonic-voices-api
artifact_total: 26
collections:
- collection_type: open
  name: Neuphonic Agents API
  slug: open-neuphonic-agents-api
- collection_type: open
  name: Neuphonic Agents Ping API
  slug: open-neuphonic-ping-api
- collection_type: open
  name: Neuphonic Agents Sse API
  slug: open-neuphonic-sse-api
- collection_type: open
  name: Neuphonic Agents Voices API
  slug: open-neuphonic-voices-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.neuphonic.com/blog
- group: agent
  href: https://artifacts.apis.io/neuphonic/agentic-access/neuphonic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuphonic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neuphonic/security/neuphonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuphonic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neuphonic/authentication/neuphonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuphonic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.neuphonic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neuphonic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neuphonic
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/neuphonic
- group: other
  title: ''
  type: X
  url: https://twitter.com/neuphonicspeech
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neuphonic.com/
- group: other
  title: ''
  type: Playground
  url: https://app.neuphonic.com/
- group: commercial
  href: https://artifacts.apis.io/neuphonic/plans/neuphonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuphonic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neuphonic/rate-limits/neuphonic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neuphonic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neuphonic/finops/neuphonic-finops.yml
  title: ''
  type: FinOps
  url: finops/neuphonic-finops.yml
- group: design
  href: https://artifacts.apis.io/neuphonic/vocabulary/neuphonic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuphonic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neuphonic/json-ld/neuphonic-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/neuphonic-context.jsonld
created: 2026-06-12
description: Neuphonic is an ultra-low-latency voice AI platform specializing in real-time text-to-speech synthesis with sub-25ms latency, making it suitable for conversational AI and live applications. The platform provides both a cloud-hosted API with WebSocket streaming and Server-Sent Events (SSE), as well as open-source on-device models (NeuTTS Air, NeuTTS Nano) that run without a GPU. Neuphonic supports nine languages including English, Spanish, German, French, Urdu, Japanese, Korean, Chinese, and Portuguese, and offers instant voice cloning from short audio samples. Developers can also build conversational AI agents via the Agent API, which integrates with GPT-4o and supports Model Context Protocol (MCP) servers. Authentication uses API keys passed via the X-API-KEY header for SSE and as a query parameter for WebSocket connections.
examples:
- key_count: 5
  name: Clone Voice
  slug: clone-voice
- key_count: 4
  name: Create Agent
  slug: create-agent
- key_count: 4
  name: List Voices
  slug: list-voices
- key_count: 4
  name: Sse Speak
  slug: sse-speak
finops:
- has_sources: false
  method: generated
  name: Neuphonic Finops
  primary_unit: ''
  service_category: ''
  slug: neuphonic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neuphonic.png
json_schemas:
- name: Agent
  property_count: 7
  slug: neuphonic-agent
- name: SSE TTS Request
  property_count: 4
  slug: neuphonic-sse-request
- name: Voice
  property_count: 5
  slug: neuphonic-voice
jsonld:
- class_count: 5
  name: Neuphonic Context
  property_count: 29
  slug: neuphonic-context
layout: provider
modified: '2026-10-06'
name: Neuphonic
nav: Providers
network: true
overview: 'Neuphonic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including TTS WebSocket API, Agents API, Ping API, and 4 more. Tagged areas include Text-to-Speech, Voice AI, Audio, Streaming, and WebSocket.


  The Neuphonic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neuphonic''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Neuphonic Plans Pricing
  plan_count: 3
  slug: neuphonic-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Neuphonic Rate Limits
  slug: neuphonic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Neuphonic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: neuphonic-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 17.9
      score: 9.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 63.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neuphonic/neuphonic-2026-06-20T190223.png
security:
- kind: authentication
  name: Neuphonic Authentication
  slug: neuphonic-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Neuphonic Domain Security
  slug: neuphonic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuphonic
tags:
- Text-to-Speech
- Voice AI
- Audio
- Streaming
- WebSocket
- Voice Cloning
- Conversational AI
- Real-Time
- Multilingual
- On-Device AI
website: https://www.neuphonic.com/
---
