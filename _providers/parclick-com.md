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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/parclick-com/llms/parclick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parclick-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parclick-com/mcp/parclick-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parclick-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parclick-com/well-known/parclick-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parclick-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parclick-com/hosts/parclick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parclick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parclick-com/vendors/parclick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parclick-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.parclick.com/en/kb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parclick.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://parclick.com/user/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parclick
- group: auth
  href: https://artifacts.apis.io/parclick-com/security/parclick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parclick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parclick.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://mcp.parclick.com/mcp
  - status: 403
    url: https://help.parclick.com/mcp
  - status: 200
    url: https://parclick.com/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Parclick provides an online parking reservation service, allowing users to book parking spots in city centres, airports, stations and beaches across Europe. The platform offers up to 70% discount off official prices, secure payment processing, and real‑time availability. It aims to simplify parking for drivers and reduce traffic congestion by enabling advance reservations through its website and mobile apps.
image: https://static.parclick.com/assets/images/meta/logotipo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.parclick.com.
  name: Parclick MCP Server
  slug: parclick-com-mcp-yml
modified: '2026-11-20'
name: Parclick
nav: Providers
network: true
overview: 'Parclick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Parking, Travel, Mobility, Europe, and Discounts.


  Parclick''s developer surface includes support and 10 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parclick Domain Security
  slug: parclick-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parclick-com
tags:
- Parking
- Travel
- Mobility
- Europe
- Discounts
- Company
website: https://parclick.com/
---
