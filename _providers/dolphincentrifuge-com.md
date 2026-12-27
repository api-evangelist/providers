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
    agent_skills: documented
    agentic_access: false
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine Control Protocol (MCP) server for Dolphin Centrifuge API access.
  name: Dolphin Centrifuge MCP
  slug: dolphin-centrifuge-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/dolphincentrifuge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dolphincentrifuge-com/llms/dolphincentrifuge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dolphincentrifuge-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dolphincentrifuge-com/mcp/dolphincentrifuge-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dolphincentrifuge-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dolphincentrifuge-com/hosts/dolphincentrifuge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dolphincentrifuge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dolphincentrifuge-com/vendors/dolphincentrifuge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dolphincentrifuge-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dolphincentrifuge-com/security/dolphincentrifuge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dolphincentrifuge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dolphincentrifuge.com/
created: '2026-11-05'
description: Dolphin Centrifuge is the independent specialist in Alfa Laval centrifuges, offering remanufactured machines, turnkey systems, parts, and service. Based in Warren, Michigan, the company leverages over 40 years of Alfa Laval experience to provide solutions for oil, fuel, wastewater, and industrial applications worldwide.
image: https://dolphincentrifuge.com/images/homepage/alfa-laval-industrial-centrifuge-dolphin-centrifuge-1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at dolphincentrifuge.com.
  name: Dolphin Centrifuge MCP Server
  slug: dolphincentrifuge-com-mcp-yml
modified: '2026-11-05'
name: Dolphin Centrifuge
nav: Providers
network: true
overview: Dolphin Centrifuge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Centrifuge, Alfa-Laval, Remanufacturing, Industrial, and Michigan.
random_paper: 22
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dolphin Centrifuge Domain Security
  slug: dolphincentrifuge-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dolphincentrifuge-com
tags:
- Centrifuge
- Alfa-Laval
- Remanufacturing
- Industrial
- Michigan
website: https://dolphincentrifuge.com/
---
