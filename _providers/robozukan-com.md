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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ロボ図鑑 API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: ロボ図鑑 API
  slug: robozukan-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/robozukan-com/rules/robozukan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/robozukan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/robozukan-com/json-ld/robozukan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/robozukan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/robozukan-com/vocabulary/robozukan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robozukan-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/robozukan-com/data-model/robozukan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robozukan-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/robozukan-com/conformance/robozukan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robozukan-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/robozukan-com/hosts/robozukan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robozukan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/robozukan-com/vendors/robozukan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robozukan-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://robozukan.com/guides
- group: auth
  href: https://artifacts.apis.io/robozukan-com/security/robozukan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robozukan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robozukan.com/
- group: docs
  title: ''
  type: APIReference
  url: https://robozukan.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://robozukan.com/about
- group: operate
  title: ''
  type: Support
  url: https://robozukan.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robozukan.com/privacy
created: '2026-11-23'
description: ロボ図鑑は、AI（LLM・エージェント）から接続・操作できる物理デバイスを収集するカタログサイトです。API・SDK・MCPなどの『口』を軸にデバイスを評価し、接続手順・自律運用の可否・必要なひと手間を記録します。
image: https://robozukan.com/og-default.png
json_schemas:
- name: PostMessagesRequest
  property_count: 3
  slug: robozukan-com-post-messages-request
jsonld:
- class_count: 1
  name: Robozukan Com Context
  property_count: 3
  slug: robozukan-com-context
layout: provider
modified: '2026-11-23'
name: ロボ図鑑
nav: Providers
network: true
overview: 'ロボ図鑑 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SDK, MCP, and Artificial Intelligence.


  The ロボ図鑑 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ロボ図鑑''s developer surface includes documentation, API reference, getting-started guide, support, and 10 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ロボ図鑑 API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: robozukan-com-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.2
    catalog_earned_first_party: 0.0
    catalog_gap: 76.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ロボ図鑑 Domain Security
  slug: robozukan-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: robozukan-com
tags:
- SDK
- MCP
- Artificial Intelligence
website: https://robozukan.com/
---
