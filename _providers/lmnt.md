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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LMNT Agentic Access
  operation_count: 14
  slug: lmnt-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- description: WebSocket-based real-time speech generation API for streaming LLM text output to synthesized audio with reset-latency support for conversational AI applications requiring interrupt handling.
  name: LMNT Speech Sessions API
  slug: lmnt-speech-sessions-api
- baseURL: https://api.lmnt.com
  baseurl_source: declared
  description: The Ai API from LMNT — 8 operation(s) for ai.
  name: LMNT Ai API
  slug: lmnt-ai-api
- baseURL: https://api.lmnt.com
  baseurl_source: declared
  description: The Health Check API from LMNT — 1 operation(s) for health check.
  name: LMNT Health Check API
  slug: lmnt-health-check-api
- baseURL: https://api.lmnt.com
  baseurl_source: declared
  description: The Speech API from LMNT — 2 operation(s) for speech.
  name: LMNT Speech API
  slug: lmnt-speech-api
artifact_total: 20
collections:
- collection_type: open
  name: LMNT Speech Ai API
  slug: open-lmnt-ai-api
- collection_type: open
  name: LMNT Speech Ai Health Check API
  slug: open-lmnt-health-check-api
- collection_type: open
  name: LMNT Ai Speech API
  slug: open-lmnt-speech-api
common:
- group: agent
  href: https://artifacts.apis.io/lmnt/agentic-access/lmnt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lmnt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lmnt/security/lmnt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lmnt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lmnt/security/lmnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lmnt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lmnt/authentication/lmnt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lmnt-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lmnt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lmnt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lmnt-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lmnt
- group: other
  title: ''
  type: X
  url: https://x.com/lmnt_com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lmnt.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lmnt.com/changelog/overview
- group: commercial
  href: https://artifacts.apis.io/lmnt/plans/lmnt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lmnt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lmnt/rate-limits/lmnt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lmnt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lmnt/finops/lmnt-finops.yml
  title: ''
  type: FinOps
  url: finops/lmnt-finops.yml
- group: docs
  href: https://artifacts.apis.io/lmnt/openapi/_original/lmnt-speech-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/lmnt-speech-openapi.yml
- group: docs
  href: https://artifacts.apis.io/lmnt/json-schema/lmnt-voice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/lmnt-voice-schema.json
- group: docs
  href: https://artifacts.apis.io/lmnt/json-schema/lmnt-speech-synthesis-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/lmnt-speech-synthesis-schema.json
- group: design
  href: https://artifacts.apis.io/lmnt/json-ld/lmnt-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/lmnt-context.jsonld
- group: design
  href: https://artifacts.apis.io/lmnt/vocabulary/lmnt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lmnt-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/lmnt/compliance/lmnt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lmnt-compliance.yml
created: 2026-06-12
description: LMNT is a text-to-speech API platform delivering ultra-low latency voice synthesis with streaming audio output designed for real-time conversational AI applications. The platform provides a Speech API for standard text-to-speech generation and a Speech Sessions API for WebSocket-based real-time streaming integrated with LLM pipelines, achieving latency under 300 milliseconds. LMNT supports 31 languages and offers voice cloning from as little as five seconds of audio, with its Blizzard 2 model optimized for accuracy, expressiveness, and pronunciation. Authentication uses API keys managed via the app dashboard, with SDKs available for Python, TypeScript, and Go.
examples:
- key_count: 7
  name: LMNT Speech Synthesis Request
  slug: lmnt-speech-synthesis-request
- key_count: 1
  name: LMNT Voice List Response
  slug: lmnt-voice-list-response
finops:
- has_sources: false
  method: generated
  name: LMNT Finops
  primary_unit: ''
  service_category: ''
  slug: lmnt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lmnt.png
json_schemas:
- name: LMNT Speech Synthesis Request
  property_count: 11
  slug: lmnt-speech-synthesis
- name: LMNT Voice
  property_count: 10
  slug: lmnt-voice
jsonld:
- class_count: 0
  name: Lmnt Context
  property_count: 24
  slug: lmnt-context
layout: provider
modified: '2026-06-12'
name: LMNT
nav: Providers
network: true
overview: 'LMNT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ai API, Health Check API, Speech API, and 1 more. Tagged areas include Text-to-Speech, Voice Synthesis, Voice Cloning, Audio Streaming, and Conversational AI.


  The LMNT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LMNT''s developer surface includes authentication, documentation, pricing, changelog, and 16 more developer resources.'
plans:
- name: LMNT Plans Pricing
  plan_count: 5
  slug: lmnt-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: LMNT Rate Limits
  slug: lmnt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LMNT — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lmnt-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 17.9
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 58.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lmnt/lmnt-2026-06-20T184626.png
security:
- kind: authentication
  name: LMNT Authentication
  slug: lmnt-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LMNT Domain Security
  slug: lmnt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: LMNT Trust Center
  slug: lmnt-trust-center
  summary_line: SOC 2
slug: lmnt
tags:
- Text-to-Speech
- Voice Synthesis
- Voice Cloning
- Audio Streaming
- Conversational AI
- Low Latency
- Real-Time Audio
website: https://www.lmnt.com/
---
