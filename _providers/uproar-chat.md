---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for building bots and interacting with Uproar Chat platform.
  name: Uproar Chat API
  slug: uproar-chat-api-2
- baseURL: https://uproar.chat
  baseurl_source: declared
  description: Uproar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Uproar API
  slug: uproar-chat-api
artifact_total: 12
asyncapis:
- description: ''
  name: Uproar Chat Webhooks
  slug: uproar-chat-webhooks
common:
- group: design
  href: https://artifacts.apis.io/uproar-chat/rules/uproar-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/uproar-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/uproar-chat/json-ld/uproar-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uproar-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/uproar-chat/vocabulary/uproar-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uproar-chat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/uproar-chat/asyncapi/uproar-chat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uproar-chat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uproar-chat/data-model/uproar-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uproar-chat-data-model.yml
- group: design
  href: https://artifacts.apis.io/uproar-chat/conformance/uproar-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uproar-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uproar-chat/llms/uproar-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uproar-chat-llms.txt
- group: agent
  href: https://artifacts.apis.io/uproar-chat/well-known/uproar-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uproar-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/uproar-chat/hosts/uproar-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uproar-chat-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uproar.chat/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uproar.chat
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uproar.chat/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://uproar.chat/docs/building-bots
- group: auth
  href: https://artifacts.apis.io/uproar-chat/security/uproar-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uproar-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uproar.chat/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://uproar.chat/docs/building-bots
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'uproar-chat is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://uproar.chat/og-image.png
json_schemas:
- name: GetApiBotsResponse
  property_count: 20
  slug: uproar-chat-get-api-bots-response
- name: GetApiServersIdBotsResponse
  property_count: 20
  slug: uproar-chat-get-api-servers-id-bots-response
- name: PatchApiBotsBotidRequest
  property_count: 9
  slug: uproar-chat-patch-api-bots-botid-request
- name: PatchApiServersIdBotsBotidRequest
  property_count: 10
  slug: uproar-chat-patch-api-servers-id-bots-botid-request
- name: PostApiBotsIdTokenRequest
  property_count: 6
  slug: uproar-chat-post-api-bots-id-token-request
- name: PostApiServersIdBotsResponse
  property_count: 21
  slug: uproar-chat-post-api-servers-id-bots-response
jsonld:
- class_count: 29
  name: Uproar Chat Context
  property_count: 49
  slug: uproar-chat-context
layout: provider
modified: '2026-11-27'
name: Uproar
nav: Providers
network: true
overview: 'Uproar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Live Chat, Streaming, Spaces, and Permissions.


  The Uproar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Uproar''s developer surface includes documentation and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Uproar API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: uproar-chat-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uproar Domain Security
  slug: uproar-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uproar-chat
tags:
- Live Chat
- Streaming
- Spaces
- Permissions
website: https://uproar.chat/
---
