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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trisport-ro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/trisport-ro/mcp/trisport-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trisport-ro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trisport-ro/well-known/trisport-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trisport-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/trisport-ro/hosts/trisport-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trisport-ro-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.trisport.ro/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trisport.ro/
- group: auth
  href: https://artifacts.apis.io/trisport-ro/security/trisport-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trisport-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trisport.ro/
coverage:
  checked: '2026-11-27'
  detail: The provider's developer portal at https://dev.trisport.ro/ offers documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://dev.trisport.ro/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Trisport.ro is Romania’s leading online store specializing in triathlon, cycling, swimming and running gear. Founded in 2015, the company offers a wide range of equipment, apparel, nutrition products and accessories for athletes, with free shipping and returns across the country. Their website provides detailed product catalogs, blog articles, and customer support, positioning them as a dedicated e‑sport retailer.
image: https://www.trisport.ro/images/og/og-trisport-blue-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at trisport.ro.
  name: Trisport.ro MCP Server
  slug: trisport-ro-mcp-yml
modified: '2026-11-27'
name: Trisport.ro
nav: Providers
network: true
overview: 'Trisport.ro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Sports, E-Commerce, and Romania.


  Trisport.ro''s developer surface includes documentation and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 9.2
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trisport.ro Domain Security
  slug: trisport-ro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trisport-ro
tags:
- Company
- Retail
- Sports
- E-Commerce
- Romania
website: https://trisport.ro/
---
