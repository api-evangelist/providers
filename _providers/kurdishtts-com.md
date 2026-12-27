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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Kurdish TTS Agentic Access
  operation_count: 5
  slug: kurdishtts-com-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.kurdishtts.com
  baseurl_source: declared
  description: Speech-to-text
  name: Kurdish TTS STT API
  slug: kurdishtts-com-stt-api
- baseURL: https://www.kurdishtts.com
  baseurl_source: declared
  description: Text-to-speech
  name: Kurdish TTS TTS API
  slug: kurdishtts-com-tts-api
- baseURL: https://www.kurdishtts.com
  baseurl_source: declared
  description: Voice catalog
  name: Kurdish TTS Voices API
  slug: kurdishtts-com-voices-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/kurdishtts-com/capabilities/kurdishtts-com-capability-edges.yml
  title: Kurdish TTS Business Capability Map
  type: CapabilityMap
  url: capabilities/kurdishtts-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kurdishtts-com/agentic-access/kurdishtts-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kurdishtts-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kurdishtts-com/plans/kurdishtts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kurdishtts-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/rules/kurdishtts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kurdishtts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/json-ld/kurdishtts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kurdishtts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/vocabulary/kurdishtts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kurdishtts-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/data-model/kurdishtts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kurdishtts-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kurdishtts-com/authentication/kurdishtts-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kurdishtts-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/errors/kurdishtts-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kurdishtts-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kurdishtts-com/conformance/kurdishtts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kurdishtts-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kurdishtts-com/llms/kurdishtts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kurdishtts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kurdishtts-com/well-known/kurdishtts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kurdishtts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kurdishtts-com/hosts/kurdishtts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kurdishtts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kurdishtts-com/vendors/kurdishtts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kurdishtts-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kurdishtts.com/privacyterms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kurdishtts.com/plans
- group: docs
  title: ''
  type: APIReference
  url: https://www.kurdishtts.com/docs/api
- group: auth
  href: https://artifacts.apis.io/kurdishtts-com/security/kurdishtts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kurdishtts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kurdishtts.com/
created: '2026-11-14'
description: Kurdish TTS provides a free AI-powered text‑to‑speech, speech‑to‑text and voice‑chat platform for Kurdish languages (Sorani, Kurmanji, Badini). It offers accessible tools for blind and low‑vision users, supports 124+ languages, and includes translation, transcription and conversational AI features, all hosted at www.kurdishtts.com.
image: https://www.kurdishtts.com/og-image.png
json_schemas:
- name: Speaker
  property_count: 5
  slug: kurdishtts-com-speaker
- name: StreamConnectResponse
  property_count: 9
  slug: kurdishtts-com-stream-connect-response
- name: SttResponse
  property_count: 7
  slug: kurdishtts-com-stt-response
- name: TtsRequest
  property_count: 16
  slug: kurdishtts-com-tts-request
- name: TtsStreamRequest
  property_count: 9
  slug: kurdishtts-com-tts-stream-request
- name: TtsTimestampsResponse
  property_count: 5
  slug: kurdishtts-com-tts-timestamps-response
jsonld:
- class_count: 8
  name: Kurdishtts Com Context
  property_count: 42
  slug: kurdishtts-com-context
layout: provider
modified: '2026-11-14'
name: Kurdish TTS
nav: Providers
network: true
overview: 'Kurdish TTS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: STT API, TTS API, and Voices API. Tagged areas include Kurdish, Text-to-Speech, Speech-to-Text, Voice Chat, and Artificial Intelligence.


  The Kurdish TTS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kurdish TTS''s developer surface includes authentication, pricing, API reference, and 16 more developer resources.'
plans:
- name: Kurdish TTS Plans Pricing
  plan_count: 6
  slug: kurdishtts-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Kurdish TTS API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 6
    warn: 2
  slug: kurdishtts-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 17.9
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kurdishtts-com/kurdishtts-com-2026-12-08T223621.png
security:
- kind: authentication
  name: Kurdish TTS Authentication
  slug: kurdishtts-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kurdish TTS Domain Security
  slug: kurdishtts-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kurdishtts-com
tags:
- Kurdish
- Text-to-Speech
- Speech-to-Text
- Voice Chat
- Artificial Intelligence
website: https://www.kurdishtts.com/
---
