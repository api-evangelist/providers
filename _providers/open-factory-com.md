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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Factory Agentic Access
  operation_count: 24
  slug: open-factory-com-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- baseURL: https://open-factory.com/api/v1
  baseurl_source: declared
  description: The free API from Open Factory — 17 operation(s) for free.
  name: Open Factory Free API
  slug: open-factory-com-free-api
- baseURL: https://open-factory.com/api/v1
  baseurl_source: declared
  description: The institutional API from Open Factory — 4 operation(s) for institutional.
  name: Open Factory Institutional API
  slug: open-factory-com-institutional-api
- baseURL: https://open-factory.com/api/v1
  baseurl_source: declared
  description: The pro API from Open Factory — 3 operation(s) for pro.
  name: Open Factory Pro API
  slug: open-factory-com-pro-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/open-factory-com/agentic-access/open-factory-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-factory-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/open-factory-com/rules/open-factory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/open-factory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/open-factory-com/json-ld/open-factory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-factory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-factory-com/vocabulary/open-factory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-factory-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/open-factory-com/data-model/open-factory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-factory-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-factory-com/errors/open-factory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-factory-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-factory-com/conformance/open-factory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-factory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-factory-com/llms/open-factory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-factory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/open-factory-com/mcp/open-factory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/open-factory-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/open-factory-com/hosts/open-factory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-factory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-factory-com/vendors/open-factory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-factory-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://open-factory.com/changelog/
- group: auth
  href: https://artifacts.apis.io/open-factory-com/authentication/open-factory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-factory-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-factory-com/security/open-factory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-factory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-factory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open-factory.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://open-factory.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://open-factory.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://open-factory.com/subscribe/
created: '2026-11-19'
description: Open Factory provides research and data on equipment used in factories and datacenters, offering articles, models, tools, and datasets that help buyers understand costs, specifications, and performance. The site publishes detailed cost tables, water usage analyses, and market comparisons, serving both free readers and paid subscribers with in‑depth industry insights.
image: https://open-factory.com/og-default.png
json_schemas:
- name: Envelope
  property_count: 9
  slug: open-factory-com-envelope
jsonld:
- class_count: 1
  name: Open Factory Com Context
  property_count: 9
  slug: open-factory-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.open-factory.com.
  name: Open Factory MCP Server
  slug: open-factory-com-mcp-yml
modified: '2026-11-19'
name: Open Factory
nav: Providers
network: true
overview: 'Open Factory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Free API, Institutional API, and Pro API. Tagged areas include Data, Research, Manufacturing, Data Center, and Equipment.


  The Open Factory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Factory''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Open Factory API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: open-factory-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 37.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Open Factory Authentication
  slug: open-factory-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Factory Domain Security
  slug: open-factory-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: open-factory-com
tags:
- Data
- Research
- Manufacturing
- Data Center
- Equipment
website: https://open-factory.com/
---
