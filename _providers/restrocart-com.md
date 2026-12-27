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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RestroCart Agentic Access
  operation_count: 4
  slug: restrocart-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Read‑only catalogue of product categories, items, photos and buying guides for RestroCart.
  name: RestroCart Catalogue API
  slug: restrocart-catalogue-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/restrocart-com/agentic-access/restrocart-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restrocart-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/restrocart-com/rules/restrocart-com-rules.yml
  title: ''
  type: Spectral
  url: rules/restrocart-com-rules.yml
- group: design
  href: https://artifacts.apis.io/restrocart-com/conformance/restrocart-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restrocart-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restrocart-com/llms/restrocart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restrocart-com-llms.txt
- group: build
  href: https://artifacts.apis.io/restrocart-com/mcp/restrocart-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/restrocart-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/restrocart-com/mcp/restrocart-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restrocart-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/restrocart-com/well-known/restrocart-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/restrocart-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/restrocart-com/hosts/restrocart-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/restrocart-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/restrocart-com/vendors/restrocart-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/restrocart-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/restrocart-com/security/restrocart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restrocart-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restrocart.com
- group: docs
  title: ''
  type: APIReference
  url: https://restrocart.com/openapi.json
- group: other
  title: ''
  type: ServiceDescription
  url: https://restrocart.com/openapi.json
- group: agent
  title: ''
  type: LLMS
  url: https://restrocart.com/llms.txt
- group: agent
  title: ''
  type: MCP
  url: https://restrocart.com/mcp
created: '2026-12-06'
description: RestroCart is a New Delhi based supplier of restaurant and hotel uniforms and tableware, offering chef coats, aprons, crockery, and cutlery. Its public catalogue API provides product categories and items for hospitality buyers, enabling programmatic access to its inventory and details.
layout: provider
mcp_servers:
- description: Remote MCP server at restrocart.com.
  name: RestroCart MCP Server
  slug: restrocart-com-mcp-yml
modified: '2026-12-06'
name: RestroCart
nav: Providers
network: true
overview: 'RestroCart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Uniforms, Tableware, and Hospitality.


  The RestroCart catalog on APIs.io includes 1 Spectral governance ruleset.


  RestroCart''s developer surface includes API reference and 14 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: RestroCart API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: restrocart-com-rules
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RestroCart Domain Security
  slug: restrocart-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: restrocart-com
tags:
- Company
- Uniforms
- Tableware
- Hospitality
website: https://restrocart.com
---
