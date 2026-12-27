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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Monero & Zcash payment infrastructure for agents and merchants, providing view‑key payment webhooks and data services.
  name: Seneschal Privacy Payments API
  slug: seneschal-privacy-payments-api
- description: 'Seneschal API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Seneschal API
  slug: seneschal-space-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/seneschal-space/rules/seneschal-space-rules.yml
  title: ''
  type: Spectral
  url: rules/seneschal-space-rules.yml
- group: design
  href: https://artifacts.apis.io/seneschal-space/json-ld/seneschal-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seneschal-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/seneschal-space/vocabulary/seneschal-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seneschal-space-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/seneschal-space/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seneschal-space/data-model/seneschal-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seneschal-space-data-model.yml
- group: design
  href: https://artifacts.apis.io/seneschal-space/conformance/seneschal-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seneschal-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seneschal-space/llms/seneschal-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seneschal-space-llms.txt
- group: other
  href: https://artifacts.apis.io/seneschal-space/hosts/seneschal-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seneschal-space-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seneschal.space
- group: auth
  href: https://artifacts.apis.io/seneschal-space/security/seneschal-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seneschal-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seneschal.space/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seneschal.space/
- group: docs
  title: ''
  type: APIReference
  url: https://api.seneschal.space/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seneschal.space/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seneschal.space/privacy.html
created: '2026-11-24'
description: Seneschal provides Monero and Zcash payment webhooks, x402 data services, and a suite of agent‑centric tools. It offers read‑only webhook notifications when payments land, a Gopher‑style service index, and various utilities for agents and MCP developers, all without requiring accounts or API keys. The platform supports USDC, XMR, and ZEC payments, and includes documentation, status pages, and open APIs for integration.
image: https://seneschal.space/og.png
json_schemas:
- name: PostV1PrivateHistoricalRequest
  property_count: 6
  slug: seneschal-space-post-v1-private-historical-request
- name: PostV1PrivateHistoricalResponse
  property_count: 3
  slug: seneschal-space-post-v1-private-historical-response
- name: PostV1PrivateTopupCustomRequest
  property_count: 3
  slug: seneschal-space-post-v1-private-topup-custom-request
- name: PostV1PrivateTopup1Request
  property_count: 2
  slug: seneschal-space-post-v1-private-topup1-request
- name: PostV1PrivateWatchRequest
  property_count: 5
  slug: seneschal-space-post-v1-private-watch-request
- name: PostV1PrivateWatchResponse
  property_count: 5
  slug: seneschal-space-post-v1-private-watch-response
jsonld:
- class_count: 21
  name: Seneschal Space Context
  property_count: 29
  slug: seneschal-space-context
layout: provider
modified: '2026-11-24'
name: Seneschal
nav: Providers
network: true
overview: 'Seneschal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Webhook, Cryptocurrency, Agent Tools, and OpenAPI.


  The Seneschal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seneschal''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Seneschal API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: seneschal-space-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 22.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seneschal Domain Security
  slug: seneschal-space-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seneschal-space
tags:
- Payments
- Webhook
- Cryptocurrency
- Agent Tools
- OpenAPI
website: https://seneschal.space/
---
