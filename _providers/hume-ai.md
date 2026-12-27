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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Hume AI Agentic Access
  operation_count: 49
  slug: hume-ai-agentic-access
  summary_line: 49 operations · 28 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_batch API from Hume AI — 4 operation(s) for subpackage_batch.
  name: Hume AI Subpackage Batch API
  slug: hume-ai-subpackage-batch-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_chatGroups API from Hume AI — 4 operation(s) for subpackage_chatgroups.
  name: Hume AI Subpackage Chat Groups API
  slug: hume-ai-subpackage-chatgroups-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_chats API from Hume AI — 3 operation(s) for subpackage_chats.
  name: Hume AI Subpackage Chats API
  slug: hume-ai-subpackage-chats-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_configs API from Hume AI — 3 operation(s) for subpackage_configs.
  name: Hume AI Subpackage Configs API
  slug: hume-ai-subpackage-configs-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_controlPlane API from Hume AI — 1 operation(s) for subpackage_controlplane.
  name: Hume AI Subpackage Control Plane API
  slug: hume-ai-subpackage-controlplane-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_prompts API from Hume AI — 3 operation(s) for subpackage_prompts.
  name: Hume AI Subpackage Prompts API
  slug: hume-ai-subpackage-prompts-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_tools API from Hume AI — 3 operation(s) for subpackage_tools.
  name: Hume AI Subpackage Tools API
  slug: hume-ai-subpackage-tools-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The subpackage_voices API from Hume AI — 1 operation(s) for subpackage_voices.
  name: Hume AI Subpackage Voices API
  slug: hume-ai-subpackage-voices-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The Speech To Speech (EVI) API from Hume AI — 0 operation(s) for speech to speech (evi).
  name: Hume AI Speech To Speech (EVI) API
  slug: hume-ai-speech-to-speech-evi-api
- baseURL: https://api.hume.ai
  baseurl_source: declared
  description: The Tts API from Hume AI — 6 operation(s) for tts.
  name: Hume AI Tts API
  slug: hume-ai-tts-api
artifact_total: 31
asyncapis:
- description: 'Consolidated AsyncAPI definition for Hume AI''s two production WebSocket surfaces: - **Empathic Voice Interface (EVI)** — bidirectional speech-to-speech voice conversation at `wss://api.hume.ai/v0/evi/'
  name: Hume AI WebSocket APIs
  slug: hume-ai-asyncapi
collections:
- collection_type: open
  name: Speech-to-speech (EVI)  API
  slug: open-hume-ai-default-api
- collection_type: open
  name: Speech-to-speech (EVI)
  slug: open-hume-ai-evi
- collection_type: open
  name: Expression Measurement API
  slug: open-hume-ai-expression
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_batch API
  slug: open-hume-ai-subpackage-batch-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_chatGroups API
  slug: open-hume-ai-subpackage-chatgroups-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_chats API
  slug: open-hume-ai-subpackage-chats-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_configs API
  slug: open-hume-ai-subpackage-configs-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_controlPlane API
  slug: open-hume-ai-subpackage-controlplane-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_prompts API
  slug: open-hume-ai-subpackage-prompts-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_tools API
  slug: open-hume-ai-subpackage-tools-api
- collection_type: open
  name: Speech-to-speech (EVI) subpackage_voices API
  slug: open-hume-ai-subpackage-voices-api
- collection_type: open
  name: Text-to-Speech (TTS)
  slug: open-hume-ai-tts
- collection_type: open
  name: Voices
  slug: open-hume-ai-voices
common:
- group: agent
  href: https://artifacts.apis.io/hume-ai/agentic-access/hume-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hume-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hume-ai/security/hume-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hume-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hume-ai/authentication/hume-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hume-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HumeAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hume-ai
- group: company
  title: ''
  type: Website
  url: https://www.hume.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hume.ai/
- group: commercial
  href: https://artifacts.apis.io/hume-ai/plans/hume-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hume-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hume-ai/rate-limits/hume-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hume-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hume-ai/finops/hume-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/hume-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hume.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/humeai/hume-audio-decisions-skills
created: '2026-05-08'
description: 'Hume AI builds empathic voice and emotional AI models. The platform exposes four published APIs: Voices, Octave Text-to-Speech, Empathic Voice Interface (EVI / speech-to-speech), and Expression Measurement (multimodal emotion analysis). REST + WebSocket interfaces are documented with public OpenAPI and AsyncAPI specifications at https://dev.hume.ai/.'
finops:
- has_sources: true
  method: generated
  name: Hume AI Finops
  primary_unit: ''
  service_category: AI
  slug: hume-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hume-ai.png
layout: provider
modified: '2026-05-29'
name: Hume AI
nav: Providers
network: true
overview: 'Hume AI publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Subpackage Batch API, Subpackage Chat Groups API, Subpackage Chats API, and 7 more. Tagged areas include Artificial Intelligence, Voice, Empathic, Emotion, and Multi-Modal.


  The Hume AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hume AI''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Hume AI Plans Pricing
  plan_count: 8
  slug: hume-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Hume AI Rate Limits
  slug: hume-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Hume AI — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: hume-ai-asyncapi-spectral-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 17.9
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 11.4
    contract_quality: 59.3
    developer_ergonomics: 29.5
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 10.0
      total: 10
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hume-ai/hume-ai-2026-06-20T183040.png
security:
- kind: authentication
  name: Hume AI Authentication
  slug: hume-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hume AI Domain Security
  slug: hume-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hume-ai
tags:
- Artificial Intelligence
- Voice
- Empathic
- Emotion
- Multi-Modal
- Conversational AI
- Real-Time
website: https://www.hume.ai/
---
