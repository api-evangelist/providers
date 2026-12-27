---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://layercode.com'', ''status'': 301, ''note'': ''declared website redirects to https://toyo.ai/ — a different registrable domain (layercode.com -> toyo.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Layercode Agentic Access
  operation_count: 8
  slug: layercode-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: wss://api.layercode.com/v1/agents/web/websocket
  baseurl_source: declared
  description: Bidirectional realtime WebSocket transport that streams base64 PCM microphone audio from the browser to Layercode and streams synthesized speech, transcripts, and structured data back, authorized with
  name: Layercode Realtime Voice API
  slug: layercode-realtime-voice-api
- baseURL: https://docs.layercode.com/api-reference/webhook-sse-api
  baseurl_source: declared
  description: 'HMAC-signed webhook Layercode POSTs to your backend with session and transcript events (session.start, message, data, session.update, session.end); your backend streams response.tts / response.data / '
  name: Layercode Webhooks API
  slug: layercode-webhooks-api
- baseURL: https://api.layercode.com/v1
  baseurl_source: declared
  description: The Agents API from Layercode — 2 operation(s) for agents.
  name: Layercode Agents API
  slug: layercode-agents-api
- baseURL: https://api.layercode.com/v1
  baseurl_source: declared
  description: The Calls API from Layercode — 1 operation(s) for calls.
  name: Layercode Calls API
  slug: layercode-calls-api
- baseURL: https://api.layercode.com/v1
  baseurl_source: declared
  description: The Sessions API from Layercode — 3 operation(s) for sessions.
  name: Layercode Sessions API
  slug: layercode-sessions-api
artifact_total: 17
asyncapis:
- description: AsyncAPI 2.6 description of Layercode's **realtime voice transport**, a genuine bidirectional WebSocket documented at https://docs.layercode.com/api-reference/frontend-ws-api. Unlike one-way HTTP SSE,
  name: Layercode Realtime Voice WebSocket API
  slug: layercode-asyncapi
collections:
- collection_type: open
  name: Layercode REST Agents API
  slug: open-layercode-agents-api
- collection_type: open
  name: Layercode REST Agents Calls API
  slug: open-layercode-calls-api
- collection_type: open
  name: Layercode REST Agents Sessions API
  slug: open-layercode-sessions-api
- collection_type: open
  name: Layercode REST API
  slug: open-layercode
common:
- group: company
  title: ''
  type: Blog
  url: https://toyo.ai/blog
- group: agent
  href: https://artifacts.apis.io/layercode/agentic-access/layercode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/layercode-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/layercode/security/layercode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layercode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/layercode/authentication/layercode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layercode-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/layercodedev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/layercode
- group: company
  title: ''
  type: Website
  url: https://layercode.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layercode.com
- group: commercial
  href: https://artifacts.apis.io/layercode/plans/layercode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layercode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/layercode/rate-limits/layercode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/layercode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/layercode/finops/layercode-finops.yml
  title: ''
  type: FinOps
  url: finops/layercode-finops.yml
created: '2026-06-21'
description: Layercode provides voice-AI agent infrastructure - low-latency voice pipelines that turn any LLM or text-based agent into a conversational voice agent for web, mobile, and phone. A REST API manages agents, sessions, and outbound calls, while a realtime WebSocket transport streams audio to the browser and a signed webhook delivers transcripts to your backend, which streams text-to-speech responses back over Server-Sent Events.
finops:
- has_sources: true
  method: generated
  name: Layercode Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: layercode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/layercode.png
layout: provider
modified: '2026-10-06'
name: Layercode
nav: Providers
network: true
overview: 'Layercode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Realtime Voice API, Webhooks API, Agents API, and 2 more. Tagged areas include Artificial Intelligence, Voice, Voice Agents, Real-Time, and Low Latency.


  The Layercode catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Layercode''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Layercode Plans Pricing
  plan_count: 1
  slug: layercode-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Layercode Rate Limits
  slug: layercode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Layercode — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: layercode-asyncapi-spectral-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 17.9
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 50.5
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/layercode/layercode-2026-07-25T224657.png
security:
- kind: authentication
  name: Layercode Authentication
  slug: layercode-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Layercode Domain Security
  slug: layercode-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: layercode
tags:
- Artificial Intelligence
- Voice
- Voice Agents
- Real-Time
- Low Latency
website: https://layercode.com
---
