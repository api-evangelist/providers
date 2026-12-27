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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/optiongeometry-com/conformance/optiongeometry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optiongeometry-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/optiongeometry-com/mcp/optiongeometry-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/optiongeometry-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/optiongeometry-com/mcp/optiongeometry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/optiongeometry-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/optiongeometry-com/hosts/optiongeometry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optiongeometry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/optiongeometry-com/vendors/optiongeometry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optiongeometry-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/optiongeometry-com/security/optiongeometry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optiongeometry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optiongeometry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://optiongeometry.com/mcp-server/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optiongeometry.com/privacy/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://optiongeometry.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Option Geometry provides a free, web‑based options pricing and strategy analysis workbench. Users can build single‑expiration, multi‑leg options strategies, calculate exact profit and loss at expiration, view break‑even points, model values, Greeks and scenario analyses. The tool runs entirely in the browser, offers educational insight without live market data, and includes calculators for European and American options, implied volatility and multi‑leg strategy valuation. It is operated by Cloudwards e.K. and is offered as a public MCP server with read‑only calculation endpoints.
layout: provider
mcp_servers:
- description: Remote MCP server at optiongeometry.com.
  name: Option Geometry MCP Server
  slug: optiongeometry-com-mcp-yml
modified: '2026-12-16'
name: Option Geometry
nav: Providers
network: true
overview: 'Option Geometry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Options, Trading, Analytics, and Open Source.


  Option Geometry''s developer surface includes documentation and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.52
      facet: regulatory
      mean: 20.6
      score: 10.5
      weight: 0.15
    base: 10.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Option Geometry Domain Security
  slug: optiongeometry-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: optiongeometry-com
tags:
- Finance
- Options
- Trading
- Analytics
- Open Source
website: https://optiongeometry.com/
---
