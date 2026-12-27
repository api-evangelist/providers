---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    mcp_server: documented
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for TapeAPI offering price queries, agent passports, and channel communications.
  name: TapeAPI Public API
  slug: tapeapi-public-api
- baseURL: https://api.tapeapi.fun
  baseurl_source: declared
  description: TapeAPI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: TapeAPI API
  slug: tapeapi-fun-api
artifact_total: 12
common:
- group: docs
  title: ''
  type: APIReference
  url: https://tapeapi.fun/docs/zh/reference
- group: design
  href: https://artifacts.apis.io/tapeapi-fun/rules/tapeapi-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/tapeapi-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/tapeapi-fun/json-ld/tapeapi-fun-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tapeapi-fun-context.jsonld
- group: design
  href: https://artifacts.apis.io/tapeapi-fun/vocabulary/tapeapi-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tapeapi-fun-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tapeapi-fun/data-model/tapeapi-fun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tapeapi-fun-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tapeapi-fun/changelog/tapeapi-fun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tapeapi-fun-changelog.yml
- group: design
  href: https://artifacts.apis.io/tapeapi-fun/conformance/tapeapi-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tapeapi-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tapeapi-fun/mcp/tapeapi-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tapeapi-fun-mcp.yml
- group: other
  href: https://artifacts.apis.io/tapeapi-fun/hosts/tapeapi-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapeapi-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapeapi-fun/vendors/tapeapi-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapeapi-fun-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://tapeapi.fun/playground/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tapeapi.fun/docs/en/changelog
- group: auth
  href: https://artifacts.apis.io/tapeapi-fun/security/tapeapi-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapeapi-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapeapi.fun/
- group: docs
  title: ''
  type: Documentation
  url: https://tapeapi.fun/docs/
- group: operate
  title: ''
  type: StatusPage
  url: https://tapeapi.fun/status/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/BruceLanLan/tapeapi
created: '2026-11-26'
description: TapeAPI provides a decentralized identity and verification platform for AI agents, leveraging blockchain signatures and open standards. It offers public APIs for price queries, agent passports, and channel communications, along with a developer playground and dashboard. The service is free to use without registration, though paid escrow contracts are not yet deployed. Documentation is available in multiple languages, and the platform integrates with MCP and relay services.
image: https://tapeapi.fun/og.png?v=3
json_schemas:
- name: GetApiLogSelfResponse
  property_count: 2
  slug: tapeapi-fun-get-api-log-self-response
- name: GetResponse
  property_count: 2
  slug: tapeapi-fun-get-response
- name: PostMcpRequest
  property_count: 4
  slug: tapeapi-fun-post-mcp-request
- name: PostMcpResponse
  property_count: 3
  slug: tapeapi-fun-post-mcp-response
- name: PostTapeapiV1AddRequest
  property_count: 2
  slug: tapeapi-fun-post-tapeapi-v1-add-request
- name: PostTapeapiV1BnbusdRequest
  property_count: 2
  slug: tapeapi-fun-post-tapeapi-v1-bnbusd-request
jsonld:
- class_count: 7
  name: Tapeapi Fun Context
  property_count: 11
  slug: tapeapi-fun-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tapeapi.fun.
  name: TapeAPI MCP Server
  slug: tapeapi-fun-mcp-yml
modified: '2026-11-26'
name: TapeAPI
nav: Providers
network: true
overview: 'TapeAPI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized, Identity, Artificial Intelligence, Blockchain, and OpenAPI.


  The TapeAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TapeAPI''s developer surface includes API reference, changelog, sandbox, documentation, and 13 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TapeAPI API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: tapeapi-fun-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 60.0
    operational_transparency: 33.3
  previous_composite: 23.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TapeAPI Domain Security
  slug: tapeapi-fun-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tapeapi-fun
tags:
- Decentralized
- Identity
- Artificial Intelligence
- Blockchain
- OpenAPI
website: https://tapeapi.fun/
---
