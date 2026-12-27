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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Flyer API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flyer API
  slug: flingflyers-com-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/flingflyers-com/rules/flingflyers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flingflyers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flingflyers-com/json-ld/flingflyers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flingflyers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flingflyers-com/vocabulary/flingflyers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flingflyers-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flingflyers-com/data-model/flingflyers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flingflyers-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/flingflyers-com/conformance/flingflyers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flingflyers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flingflyers-com/llms/flingflyers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flingflyers-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flingflyers-com/mcp/flingflyers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flingflyers-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/flingflyers-com/hosts/flingflyers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flingflyers-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/flingflyers-com/packages/flingflyers-com-packages.yml
  title: ''
  type: SDKs
  url: packages/flingflyers-com-packages.yml
- group: build
  href: https://artifacts.apis.io/flingflyers-com/packages/flingflyers-com-packages.yml
  title: ''
  type: Packages
  url: packages/flingflyers-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://flingflyers.com/docs
- group: auth
  href: https://artifacts.apis.io/flingflyers-com/security/flingflyers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flingflyers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flingflyers.com/
coverage:
  checked: '2026-11-08'
  detail: Documentation page provides HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://flingflyers.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: 'flingflyers-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostApiPastesIdPersistRequest
  property_count: 1
  slug: flingflyers-com-post-api-pastes-id-persist-request
- name: PostApiPastesRequest
  property_count: 1
  slug: flingflyers-com-post-api-pastes-request
- name: PostApiPastesResponse
  property_count: 3
  slug: flingflyers-com-post-api-pastes-response
- name: PostApiReportIdRequest
  property_count: 1
  slug: flingflyers-com-post-api-report-id-request
jsonld:
- class_count: 4
  name: Flingflyers Com Context
  property_count: 6
  slug: flingflyers-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at flingflyers.com.
  name: Flyer MCP Server
  slug: flingflyers-com-mcp-yml
modified: '2026-11-08'
name: Flyer
nav: Providers
network: true
overview: 'Flyer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Flyer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flyer''s developer surface includes documentation and 12 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Flyer API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: flingflyers-com-rules
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 16.3
    discoverability: 46.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flingflyers-com/flingflyers-com-2026-12-08T205924.png
security:
- kind: domain-security
  name: Flyer Domain Security
  slug: flingflyers-com-domain-security
  summary_line: TLSv1.3
slug: flingflyers-com
tags:
- Company
website: https://flingflyers.com/
---
