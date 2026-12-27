---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://realtime.agioneos.com
  baseurl_source: declared
  description: AGI One Realtime API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: AGI One Realtime API
  slug: agioneos-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/agioneos-com/plans/agioneos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agioneos-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agioneos-com/rules/agioneos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agioneos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agioneos-com/json-ld/agioneos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agioneos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agioneos-com/vocabulary/agioneos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agioneos-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agioneos-com/data-model/agioneos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agioneos-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/agioneos-com/authentication/agioneos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agioneos-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agioneos-com/conformance/agioneos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agioneos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agioneos-com/llms/agioneos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agioneos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agioneos-com/hosts/agioneos-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agioneos-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realtime.agioneos.com/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://realtime.agioneos.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realtime.agioneos.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://realtime.agioneos.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://realtime.agioneos.com/developers
- group: auth
  href: https://artifacts.apis.io/agioneos-com/security/agioneos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agioneos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realtime.agioneos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://realtime.agioneos.com/docs
coverage:
  checked: '2026-12-25'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://realtime.agioneos.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: AGI One Realtime provides a full‑duplex realtime voice API that enables browsers, mobile apps, and servers to exchange audio streams over WebRTC and WebSocket. The service supports short‑lived credentials, session setup, interruption handling, and tool calling, and is compatible with the OpenAI Realtime API by swapping the base URL and key. Pricing is per‑minute with tiered plans, and documentation includes API reference, quickstart, and a playground for testing live conversations.
json_schemas:
- name: GetV1UsageResponse
  property_count: 3
  slug: agioneos-com-get-v1-usage-response
- name: GetV1VoicesIdPreviewResponse
  property_count: 1
  slug: agioneos-com-get-v1-voices-id-preview-response
- name: GetV1VoicesResponse
  property_count: 2
  slug: agioneos-com-get-v1-voices-response
- name: PostV1RealtimeClientSecretsRequest
  property_count: 3
  slug: agioneos-com-post-v1-realtime-client-secrets-request
jsonld:
- class_count: 4
  name: Agioneos Com Context
  property_count: 9
  slug: agioneos-com-context
layout: provider
modified: '2026-12-25'
name: AGI One Realtime
nav: Providers
network: true
overview: 'AGI One Realtime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voice API, AI Voice, WebRTC, SDK, and Public Place Mode.


  The AGI One Realtime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AGI One Realtime''s developer surface includes authentication, sandbox, pricing, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: AGI One Realtime Plans Pricing
  plan_count: 3
  slug: agioneos-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AGI One Realtime API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: agioneos-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 39.5
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AGI One Realtime Authentication
  slug: agioneos-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AGI One Realtime Domain Security
  slug: agioneos-com-domain-security
  summary_line: TLSv1.3
slug: agioneos-com
tags:
- Voice API
- AI Voice
- WebRTC
- SDK
- Public Place Mode
website: https://realtime.agioneos.com/
---
