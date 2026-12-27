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
    agent_card: flavored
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
    mcp_server: platform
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Jonas Construction ERP software, referenced from the company's website.
  name: Jonas Construction API
  slug: jonas-construction-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/jonasconstructionsoftware/a2a/jonasconstructionsoftware-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jonasconstructionsoftware-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jonasconstructionsoftware/mcp/jonasconstructionsoftware-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jonasconstructionsoftware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jonasconstructionsoftware/well-known/jonasconstructionsoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jonasconstructionsoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/jonasconstructionsoftware/hosts/jonasconstructionsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jonasconstructionsoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/jonasconstructionsoftware/vendors/jonasconstructionsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jonasconstructionsoftware-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jonasconstructionsoftware/security/jonasconstructionsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jonasconstructionsoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/jonasconstructionsoftware
created: '2026-12-04'
description: 'Jonasconstructionsoftware is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.jonasconstruction.com.
  name: Jonasconstructionsoftware MCP Server
  slug: jonasconstructionsoftware-mcp-yml
modified: '2026-12-04'
name: Jonasconstructionsoftware
nav: Providers
network: true
overview: Jonasconstructionsoftware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 17
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.1
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jonasconstructionsoftware/jonasconstructionsoftware-2026-12-08T221958.png
security:
- kind: domain-security
  name: Jonasconstructionsoftware Domain Security
  slug: jonasconstructionsoftware-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jonasconstructionsoftware
tags:
- Company
website: https://equityzen.com/company/jonasconstructionsoftware
---
