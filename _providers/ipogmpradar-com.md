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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live grey market premium (GMP) data via MCP JSON-RPC tools endpoint.
  name: IPO Radar MCP
  slug: ipo-radar-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ipogmpradar-com/llms/ipogmpradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipogmpradar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipogmpradar-com/mcp/ipogmpradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ipogmpradar-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ipogmpradar-com/hosts/ipogmpradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipogmpradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipogmpradar-com/vendors/ipogmpradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipogmpradar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ipogmpradar-com/security/ipogmpradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipogmpradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipogmpradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ipogmpradar.com/mcp-server
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://ipogmpradar.com/mcp
  - status: 200
    url: https://ipogmpradar.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: IPO Radar provides live Indian IPO grey market premium (GMP) data, including mainboard, SME, upcoming and subscription information. The site offers real‑time updates, AI‑driven analysis, and detailed listings of IPO dates, pricing, and market sentiment, helping investors track premium trends and make informed decisions.
image: https://ipogmpradar.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at ipogmpradar.com.
  name: IPO Radar MCP Server
  slug: ipogmpradar-com-mcp-yml
modified: '2026-11-05'
name: IPO Radar
nav: Providers
network: true
overview: 'IPO Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IPO, Grey-Market, Finance, India, and Data.


  IPO Radar''s developer surface includes documentation and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ipogmpradar-com/ipogmpradar-com-2026-12-08T221226.png
security:
- kind: domain-security
  name: IPO Radar Domain Security
  slug: ipogmpradar-com-domain-security
  summary_line: TLSv1.3
slug: ipogmpradar-com
tags:
- IPO
- Grey-Market
- Finance
- India
- Data
website: https://ipogmpradar.com/
---
