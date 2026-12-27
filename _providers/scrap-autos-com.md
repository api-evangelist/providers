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
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page for Scrap Autos, providing endpoints for quotes and vehicle data.
  name: Scrap Autos API
  slug: scrap-autos-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/scrap-autos-com/llms/scrap-autos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrap-autos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scrap-autos-com/a2a/scrap-autos-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scrap-autos-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scrap-autos-com/mcp/scrap-autos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrap-autos-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scrap-autos-com/well-known/scrap-autos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrap-autos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrap-autos-com/hosts/scrap-autos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrap-autos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrap-autos-com/vendors/scrap-autos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrap-autos-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scrap-autos-com/security/scrap-autos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrap-autos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrap-autos.com/
coverage:
  checked: '2026-11-24'
  detail: API reference page returns HTML with no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://scrap-autos.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scrap Autos provides cash for scrap cars across Canada with free pickup, same‑day service, and eco‑friendly recycling in all ten provinces. Customers can receive an instant quote by phone within two minutes, and the company handles towing at no cost. The service aims to turn unwanted vehicles into immediate cash while promoting environmental responsibility through proper recycling practices.
layout: provider
mcp_servers:
- description: Remote MCP server at scrap-autos.com.
  name: Scrap Autos MCP Server
  slug: scrap-autos-com-mcp-yml
modified: '2026-11-23'
name: Scrap Autos
nav: Providers
network: true
overview: Scrap Autos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include scrap car removal, cash for cars, Metal Recycling, catalytic converter recycling, and free towing.
random_paper: 22
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Scrap Autos Domain Security
  slug: scrap-autos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: scrap-autos-com
tags:
- scrap car removal
- cash for cars
- Metal Recycling
- catalytic converter recycling
- free towing
- Canada
website: https://scrap-autos.com/
---
