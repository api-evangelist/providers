---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://data.velocity.exchange
  baseurl_source: declared
  description: Driftprotocol API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Driftprotocol API
  slug: driftprotocol-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/driftprotocol/rules/driftprotocol-rules.yml
  title: ''
  type: Spectral
  url: rules/driftprotocol-rules.yml
- group: design
  href: https://artifacts.apis.io/driftprotocol/json-ld/driftprotocol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/driftprotocol-context.jsonld
- group: design
  href: https://artifacts.apis.io/driftprotocol/vocabulary/driftprotocol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/driftprotocol-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/driftprotocol/data-model/driftprotocol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/driftprotocol-data-model.yml
- group: auth
  href: https://artifacts.apis.io/driftprotocol/authentication/driftprotocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/driftprotocol-authentication.yml
- group: design
  href: https://artifacts.apis.io/driftprotocol/conformance/driftprotocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/driftprotocol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/driftprotocol/llms/driftprotocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/driftprotocol-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.velocity.exchange/developers/market-makers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.drift.trade/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.velocity.exchange/developers/data-api.md
- group: other
  href: https://artifacts.apis.io/driftprotocol/hosts/driftprotocol-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/driftprotocol-hosts.yml
- group: other
  href: https://artifacts.apis.io/driftprotocol/vendors/driftprotocol-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/driftprotocol-vendors.yml
- group: auth
  href: https://artifacts.apis.io/driftprotocol/security/driftprotocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/driftprotocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drift.trade
coverage:
  checked: '2026-12-21'
  detail: Driftprotocol does not expose a developer program or API documentation; only a cross-domain Velocity Data API spec was found, which belongs to Velocity exchange.
  evidence:
  - status: 200
    url: https://data.velocity.exchange/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Drift provides a decentralized trading platform on Solana that enables permissionless trading of over 100 assets with leverage up to 101x. It offers yield opportunities with up to 16% APY on deposits and integrates institutional-grade security and risk management for traders and financial institutions.
image: https://cdn.prod.website-files.com/6310e7dee49f0866da8eed4c/691c4f7e56c0d647d90761b9_88f336379afaa5272fff8df284c54f84_meta.png
json_schemas:
- name: GetAuctionparamsResponse
  property_count: 10
  slug: driftprotocol-get-auctionparams-response
- name: GetBatchpriorityfeesResponse
  property_count: 1
  slug: driftprotocol-get-batchpriorityfees-response
- name: GetL2Response
  property_count: 15
  slug: driftprotocol-get-l2-response
- name: GetL3Response
  property_count: 1
  slug: driftprotocol-get-l3-response
- name: GetPriorityfeesResponse
  property_count: 3
  slug: driftprotocol-get-priorityfees-response
- name: GetPythlazerResponse
  property_count: 1
  slug: driftprotocol-get-pythlazer-response
jsonld:
- class_count: 12
  name: Driftprotocol Context
  property_count: 31
  slug: driftprotocol-context
layout: provider
modified: '2026-11-30'
name: Driftprotocol
nav: Providers
network: true
overview: 'Driftprotocol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Leverage Trading and Solana.


  The Driftprotocol catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Driftprotocol''s developer surface includes authentication, getting-started guide, documentation, API reference, and 10 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Driftprotocol API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 3
  slug: driftprotocol-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.8
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Driftprotocol Authentication
  slug: driftprotocol-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Driftprotocol Domain Security
  slug: driftprotocol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: driftprotocol
tags:
- Leverage Trading
- Solana
website: https://drift.trade
---
