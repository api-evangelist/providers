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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/arcticherocore/hosts/arcticherocore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcticherocore-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcticherocore/vendors/arcticherocore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcticherocore-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcticherocore/security/arcticherocore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcticherocore-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arcticherocore/mcp/arcticherocore-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcticherocore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arcticherocore/well-known/arcticherocore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcticherocore-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/arcticherocore
created: '2026-09-25'
description: Arcticherocore is a stub company identified in the API Evangelist secondary-market harvest. It currently lacks a publicly accessible website or detailed public information. The company appears in equity and investment listings but its own domain does not resolve, and no official API documentation or developer portal is discoverable. This entry serves as a placeholder for future enrichment as more data becomes available.
layout: provider
mcp_servers:
- description: Remote MCP server at api.bouncewatch.com requiring OAuth; 10 tools listed.
  name: Arcticherocore MCP Server
  slug: arcticherocore-mcp-yml
modified: '2026-09-25'
name: Arcticherocore
nav: Providers
network: true
overview: Arcticherocore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Finance, Startups, and Arctic.
random_paper: 5
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcticherocore/arcticherocore-2026-10-11T100211.png
security:
- kind: domain-security
  name: Arcticherocore Domain Security
  slug: arcticherocore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arcticherocore
tags:
- Company
- Technology
- Finance
- Startups
- Arctic
website: https://equityzen.com/company/arcticherocore
---
