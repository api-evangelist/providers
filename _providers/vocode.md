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
  - '{''url'': ''https://www.vocode.dev'', ''status'': 301, ''note'': ''declared website redirects to https://github.com/vocodedev — a different registrable domain (vocode.dev -> github.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Vocode Agentic Access
  operation_count: 28
  slug: vocode-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- description: Real-time, bidirectional streaming conversation pipeline (StreamingConversation) in the open-source library that wires transcription, agent response, and synthesis together; the hosted platform consum
  name: Vocode Realtime Streaming Conversation
  slug: vocode-realtime-streaming
- description: 'vocode-core, the MIT-licensed Python library for building voice-based LLM agents with pluggable STT, LLM, and TTS providers and Twilio/Vonage telephony, self-hosted and free, distinct from the hosted '
  name: Vocode Open Source Library
  slug: vocode-oss-library
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Actions API from Vocode — 4 operation(s) for actions.
  name: Vocode Actions API
  slug: vocode-actions-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Agents API from Vocode — 4 operation(s) for agents.
  name: Vocode Agents API
  slug: vocode-agents-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Calls API from Vocode — 5 operation(s) for calls.
  name: Vocode Calls API
  slug: vocode-calls-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Numbers API from Vocode — 6 operation(s) for numbers.
  name: Vocode Numbers API
  slug: vocode-numbers-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Usage API from Vocode — 1 operation(s) for usage.
  name: Vocode Usage API
  slug: vocode-usage-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Voices API from Vocode — 4 operation(s) for voices.
  name: Vocode Voices API
  slug: vocode-voices-api
- baseURL: https://api.vocode.dev/v1
  baseurl_source: declared
  description: The Webhooks API from Vocode — 4 operation(s) for webhooks.
  name: Vocode Webhooks API
  slug: vocode-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Vocode Hosted Actions API
  slug: open-vocode-actions-api
- collection_type: open
  name: Vocode Hosted Actions Agents API
  slug: open-vocode-agents-api
- collection_type: open
  name: Vocode Hosted Actions Calls API
  slug: open-vocode-calls-api
- collection_type: open
  name: Vocode Hosted Actions Numbers API
  slug: open-vocode-numbers-api
- collection_type: open
  name: Vocode Hosted Actions Usage API
  slug: open-vocode-usage-api
- collection_type: open
  name: Vocode Hosted Actions Voices API
  slug: open-vocode-voices-api
- collection_type: open
  name: Vocode Hosted Actions Webhooks API
  slug: open-vocode-webhooks-api
- collection_type: open
  name: Vocode Hosted API
  slug: open-vocode
common:
- group: agent
  href: https://artifacts.apis.io/vocode/agentic-access/vocode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vocode-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vocode/security/vocode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vocode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vocode/authentication/vocode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vocode-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vocodedev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vocode
- group: company
  title: ''
  type: Website
  url: https://www.vocode.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vocode.dev
- group: commercial
  href: https://artifacts.apis.io/vocode/plans/vocode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vocode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vocode/rate-limits/vocode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vocode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vocode/finops/vocode-finops.yml
  title: ''
  type: FinOps
  url: finops/vocode-finops.yml
created: '2026-06-21'
description: Vocode is an open-source Python library (vocode-core, MIT licensed) for building real-time, streaming voice AI agents that run over phone calls, plus a hosted REST API at https://api.vocode.dev/v1 (Bearer API key) for placing and managing outbound and inbound phone calls, configuring agents, voices, prompts, actions, phone numbers, and webhooks without operating the streaming infrastructure yourself.
finops:
- has_sources: true
  method: generated
  name: Vocode Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: vocode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vocode.png
layout: provider
modified: '2026-06-21'
name: Vocode
nav: Providers
network: true
overview: 'Vocode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Actions API, Agents API, Calls API, and 6 more. Tagged areas include Voice AI, Voice Agents, Telephony, Conversational AI, and Phone Calls.


  The Vocode catalog on APIs.io includes 1 Spectral governance ruleset.


  Vocode''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Vocode Plans Pricing
  plan_count: 4
  slug: vocode-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Vocode Rate Limits
  slug: vocode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Vocode API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: vocode-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 17.9
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.8
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vocode/vocode-2026-09-02T170205.png
security:
- kind: authentication
  name: Vocode Authentication
  slug: vocode-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vocode Domain Security
  slug: vocode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vocode
tags:
- Voice AI
- Voice Agents
- Telephony
- Conversational AI
- Phone Calls
website: https://www.vocode.dev
---
