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
    error_semantics: derived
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: US grid, interconnection‑queue and data‑center intelligence. Provides endpoints for keys, maps, regions, counties, projects, loads, datacenters, policy, lobbying, sources and more.
  name: Watt Street API
  slug: watt-street-api
- baseURL: https://api.wattstreet.net
  baseurl_source: declared
  description: 'US grid, interconnection-queue and data-center intelligence. Agent-native: self-serve keys, metered credits, x402 machine payments, MCP tools. No human required at any step.'
  name: Watt Street API API
  slug: watt-street-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/wattstreet-net/rules/wattstreet-net-rules.yml
  title: ''
  type: Spectral
  url: rules/wattstreet-net-rules.yml
- group: design
  href: https://artifacts.apis.io/wattstreet-net/errors/wattstreet-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattstreet-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wattstreet-net/conformance/wattstreet-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattstreet-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wattstreet-net/llms/wattstreet-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattstreet-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/wattstreet-net/mcp/wattstreet-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wattstreet-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wattstreet-net/well-known/wattstreet-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wattstreet-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/wattstreet-net/hosts/wattstreet-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wattstreet-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/wattstreet-net/vendors/wattstreet-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wattstreet-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wattstreet-net/security/wattstreet-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattstreet-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wattstreet.net/
- group: docs
  title: ''
  type: Documentation
  url: https://wattstreet.net/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.wattstreet.net/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://wattstreet.net/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wattstreet.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wattstreet.net/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://wattstreet.net/packages
created: '2026-11-28'
description: Watt Street provides a comprehensive platform that tracks applications to connect to the U.S. power grid, including generation projects, data‑center power requests, and regulatory rules. The service aggregates daily updates from primary sources, offering a free map and detailed reports, with paid plans for deeper insights and data exports. It aims to increase transparency in grid connections and support stakeholders in planning and compliance.
image: https://wattstreet.net/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.wattstreet.net.
  name: Watt Street MCP Server
  slug: wattstreet-net-mcp-yml
modified: '2026-11-28'
name: Watt Street
nav: Providers
network: true
overview: 'Watt Street publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Energy, Grid, Data, and Transparency.


  The Watt Street catalog on APIs.io includes 1 Spectral governance ruleset.


  Watt Street''s developer surface includes documentation, API reference, pricing, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Watt Street API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: wattstreet-net-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Watt Street Domain Security
  slug: wattstreet-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wattstreet-net
tags:
- Company
- Energy
- Grid
- Data
- Transparency
website: https://wattstreet.net/
---
