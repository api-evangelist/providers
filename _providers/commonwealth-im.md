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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Commonwealth platform as documented.
  name: Commonwealth API
  slug: commonwealth-api
- description: Commonwealth API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Commonwealth API
  slug: commonwealth-im-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/commonwealth-im/rules/commonwealth-im-rules.yml
  title: ''
  type: Spectral
  url: rules/commonwealth-im-rules.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-im/json-ld/commonwealth-im-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commonwealth-im-context.jsonld
- group: design
  href: https://artifacts.apis.io/commonwealth-im/vocabulary/commonwealth-im-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commonwealth-im-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-im/data-model/commonwealth-im-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commonwealth-im-data-model.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-im/conformance/commonwealth-im-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commonwealth-im-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commonwealth-im/llms/commonwealth-im-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonwealth-im-llms.txt
- group: other
  href: https://artifacts.apis.io/commonwealth-im/hosts/commonwealth-im-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonwealth-im-hosts.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-im/vendors/commonwealth-im-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonwealth-im-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.common.xyz/commonwealth/account-overview/mobile-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.commonwealth.im/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.common.xyz/commonwealth/~gitbook/opensearch.xml
- group: auth
  href: https://artifacts.apis.io/commonwealth-im/security/commonwealth-im-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonwealth-im-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonwealth.im/
created: '2026-12-14'
description: 'Commonwealth is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by canaan-partners) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostApiV1CreatepollRequest
  property_count: 6
  slug: commonwealth-im-post-api-v1-createpoll-request
- name: PostApiV1CreatepollResponse
  property_count: 6
  slug: commonwealth-im-post-api-v1-createpoll-response
- name: PostApiV1CreatepollvoteRequest
  property_count: 4
  slug: commonwealth-im-post-api-v1-createpollvote-request
- name: PostApiV1GetpollsResponse
  property_count: 7
  slug: commonwealth-im-post-api-v1-getpolls-response
- name: PostApiV1GetpollvotesResponse
  property_count: 7
  slug: commonwealth-im-post-api-v1-getpollvotes-response
jsonld:
- class_count: 5
  name: Commonwealth Im Context
  property_count: 14
  slug: commonwealth-im-context
layout: provider
modified: '2026-12-14'
name: Commonwealth
nav: Providers
network: true
overview: 'Commonwealth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Commonwealth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commonwealth''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Commonwealth API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: commonwealth-im-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 30.2
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 18.3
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
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Commonwealth Domain Security
  slug: commonwealth-im-domain-security
  summary_line: TLSv1.3 · DMARC
slug: commonwealth-im
tags:
- Company
website: https://commonwealth.im/
---
