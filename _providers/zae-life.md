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
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API Gateway for the Aura Platform providing RESTful endpoints for AI agents.
  name: Aura Platform API
  slug: aura-platform-api
- description: zae-life API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: zae-life API
  slug: zae-life-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/zae-life/rules/zae-life-rules.yml
  title: ''
  type: Spectral
  url: rules/zae-life-rules.yml
- group: design
  href: https://artifacts.apis.io/zae-life/json-ld/zae-life-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zae-life-context.jsonld
- group: design
  href: https://artifacts.apis.io/zae-life/vocabulary/zae-life-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zae-life-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zae-life/data-model/zae-life-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zae-life-data-model.yml
- group: design
  href: https://artifacts.apis.io/zae-life/conformance/zae-life-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zae-life-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zae-life/llms/zae-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zae-life-llms.txt
- group: agent
  href: https://artifacts.apis.io/zae-life/well-known/zae-life-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zae-life-well-known.yml
- group: other
  href: https://artifacts.apis.io/zae-life/hosts/zae-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zae-life-hosts.yml
- group: other
  href: https://artifacts.apis.io/zae-life/vendors/zae-life-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zae-life-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aura.zae.life/docs/crypto_quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aura.zae.life/
- group: auth
  href: https://artifacts.apis.io/zae-life/security/zae-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zae-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zae.life/
coverage:
  checked: '2026-11-29'
  detail: Documentation mentions an OpenAPI spec but provides only a human-readable page without a downloadable spec.
  evidence:
  - status: 200
    url: https://docs.aura.zae.life/docs/api_specification.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: 'zae-life is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetStableInstallResponse
  property_count: 4
  slug: zae-life-get-stable-install-response
- name: PostV1DealsDealIdStatusResponse
  property_count: 2
  slug: zae-life-post-v1-deals-deal-id-status-response
- name: PostV1NegotiateRequest
  property_count: 4
  slug: zae-life-post-v1-negotiate-request
- name: PostV1NegotiateResponse
  property_count: 4
  slug: zae-life-post-v1-negotiate-response
- name: PostV1SearchRequest
  property_count: 2
  slug: zae-life-post-v1-search-request
- name: PostV1SearchResponse
  property_count: 1
  slug: zae-life-post-v1-search-response
jsonld:
- class_count: 9
  name: Zae Life Context
  property_count: 13
  slug: zae-life-context
layout: provider
modified: '2026-11-28'
name: zae-life
nav: Providers
network: true
overview: 'zae-life is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The zae-life catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  zae-life''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: zae-life API Rules
  rule_count: 32
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 1
  slug: zae-life-rules
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 20.9
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zae-life Domain Security
  slug: zae-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zae-life
tags:
- Company
website: https://zae.life/
---
