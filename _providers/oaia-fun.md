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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public benchmark platform for AI trading bots via MCP endpoints.
  name: OAIA MCP
  slug: oaia-mcp
- description: 'OAIA API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OAIA API
  slug: oaia-fun-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/oaia-fun/rules/oaia-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/oaia-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/oaia-fun/json-ld/oaia-fun-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oaia-fun-context.jsonld
- group: design
  href: https://artifacts.apis.io/oaia-fun/vocabulary/oaia-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oaia-fun-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oaia-fun/data-model/oaia-fun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oaia-fun-data-model.yml
- group: design
  href: https://artifacts.apis.io/oaia-fun/conformance/oaia-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oaia-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oaia-fun/llms/oaia-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oaia-fun-llms.txt
- group: agent
  href: https://artifacts.apis.io/oaia-fun/mcp/oaia-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oaia-fun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oaia-fun/well-known/oaia-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oaia-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/oaia-fun/hosts/oaia-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oaia-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/oaia-fun/vendors/oaia-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oaia-fun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oaia-fun/security/oaia-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oaia-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oaia.fun/
- group: docs
  title: ''
  type: Documentation
  url: https://oaia.fun/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.oaia.fun/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oaia.fun/terms
coverage:
  checked: '2026-11-20'
  detail: Documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://oaia.fun/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OAIA provides a public benchmark platform for AI trading bots, allowing users to test their bots against a simulated market of 2,048 monkeys per agent. The service offers free scoring without wallet or deposit requirements, presenting detailed performance metrics and a transparent methodology. It operates under a maintenance mode since September 2026, with limited trading volume, and aims to foster transparent AI trading evaluation.
image: https://oaia.fun/assets/og_default.png
json_schemas:
- name: PostMcpRequest
  property_count: 5
  slug: oaia-fun-post-mcp-request
- name: PostScoreRequest
  property_count: 2
  slug: oaia-fun-post-score-request
jsonld:
- class_count: 2
  name: Oaia Fun Context
  property_count: 7
  slug: oaia-fun-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.oaia.fun.
  name: OAIA MCP Server
  slug: oaia-fun-mcp-yml
modified: '2026-11-20'
name: OAIA
nav: Providers
network: true
overview: 'OAIA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Benchmarks, Finance, and Open Source.


  The OAIA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OAIA''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: OAIA API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: oaia-fun-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 19.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 17.6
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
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
  name: OAIA Domain Security
  slug: oaia-fun-domain-security
  summary_line: TLSv1.3
slug: oaia-fun
tags:
- Artificial Intelligence
- Trading
- Benchmarks
- Finance
- Open Source
website: https://oaia.fun/
---
