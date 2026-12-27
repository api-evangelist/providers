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
    mcp_server: documented
    mcp_tool_quality: half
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bbb3/hosts/bbb3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bbb3-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bbb3/security/bbb3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbb3-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bbb3/mcp/bbb3-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bbb3-mcp.yml
- group: other
  href: https://artifacts.apis.io/bbb3/vendors/bbb3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bbb3-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/bbb3
created: '2026-09-27'
description: Bbb3 is a placeholder company identified during the API Evangelist harvest process from secondary-market sources. It currently exists as a stub entry within the network, awaiting comprehensive profiling and enrichment. No public-facing website, documentation, or API endpoints have been discovered for Bbb3 at this time, and further investigation is required to determine its actual digital presence and offerings.
layout: provider
mcp_servers:
- description: Remote MCP server at www.bb3advertising.com; 10 tools listed.
  name: Bbb3 MCP Server
  slug: bbb3-mcp-yml
modified: '2026-09-27'
name: Bbb3
nav: Providers
network: true
overview: Bbb3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Finance, and Data.
random_paper: 25
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.07
  coverage:
    artifact_dirs: 7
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
    discoverability: 40.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/bbb3/bbb3-2026-10-11T101632.png
security:
- kind: domain-security
  name: Bbb3 Domain Security
  slug: bbb3-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bbb3
tags:
- Company
- Technology
- Finance
- Data
website: https://equityzen.com/company/bbb3
---
