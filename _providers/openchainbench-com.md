---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenChainBench provides benchmark data via a public API documented at https://openchainbench.com/docs. The site lists endpoints but no machine‑readable contract was found.
  name: OpenChainBench API
  slug: openchainbench-api
- description: 'OpenChainBench API as documented publicly: 35 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenChainBench API
  slug: openchainbench-com-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/openchainbench-com/rate-limits/openchainbench-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openchainbench-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/openchainbench-com/rules/openchainbench-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openchainbench-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openchainbench-com/json-ld/openchainbench-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openchainbench-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openchainbench-com/vocabulary/openchainbench-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openchainbench-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openchainbench-com/data-model/openchainbench-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openchainbench-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/openchainbench-com/conformance/openchainbench-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openchainbench-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openchainbench-com/llms/openchainbench-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openchainbench-com-llms.txt
- group: other
  href: https://artifacts.apis.io/openchainbench-com/hosts/openchainbench-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openchainbench-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openchainbench-com/vendors/openchainbench-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openchainbench-com-vendors.yml
- group: auth
  href: https://github.com/ChainBench/OpenChainBench/security/advisories/new
  title: ''
  type: Security
  url: https://github.com/ChainBench/OpenChainBench/security/advisories/new?utm_source=openchainbench
- group: company
  title: ''
  type: Newsroom
  url: https://openchainbench.com/press
- group: other
  title: ''
  type: Leadership
  url: https://openchainbench.com/team
- group: auth
  href: https://artifacts.apis.io/openchainbench-com/security/openchainbench-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openchainbench-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openchainbench.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openchainbench.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openchainbench.com/api/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openchainbench.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openchainbench.com/terms
- group: company
  title: ''
  type: About
  url: https://openchainbench.com/about
created: '2026-11-19'
description: OpenChainBench provides open benchmarks for crypto infrastructure, offering continuous, reproducible performance measurements for RPC providers, bridges, price feeds, and data APIs. The platform runs open methodology harnesses, delivering live data on benchmarks such as RPC speed, bridge latency, token deployment costs, and staking yields across multiple blockchain networks. It aims to increase transparency and reliability in the on‑chain ecosystem by publishing detailed reports, methodology docs, and open APIs for developers and researchers.
image: https://openchainbench.com/opengraph-image?338dc31962d5ff95
json_schemas:
- name: GetNetworkStatusStatuidResponse
  property_count: 1
  slug: openchainbench-com-get-network-status-statuid-response
- name: GetV1ReturnsResponse
  property_count: 1
  slug: openchainbench-com-get-v1-returns-response
- name: GetV2StatusResponse
  property_count: 1
  slug: openchainbench-com-get-v2-status-response
- name: PostApiV3Request
  property_count: 4
  slug: openchainbench-com-post-api-v3-request
- name: PostApiV3Response
  property_count: 4
  slug: openchainbench-com-post-api-v3-response
jsonld:
- class_count: 5
  name: Openchainbench Com Context
  property_count: 9
  slug: openchainbench-com-context
layout: provider
modified: '2026-11-19'
name: OpenChainBench
nav: Providers
network: true
overview: 'OpenChainBench is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Benchmarking, Open Source, and Infrastructure.


  The OpenChainBench catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenChainBench''s developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 4
  name: OpenChainBench Rate Limits
  slug: openchainbench-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: OpenChainBench API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: openchainbench-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 27.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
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
  name: OpenChainBench Domain Security
  slug: openchainbench-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openchainbench-com
tags:
- Company
- Cryptocurrency
- Benchmarking
- Open Source
- Infrastructure
website: https://openchainbench.com/
---
