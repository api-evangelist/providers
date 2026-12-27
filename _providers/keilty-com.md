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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint providing tool list and other metadata.
  name: KEILTY MCP
  slug: mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/keilty-com/llms/keilty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keilty-com-llms.txt
- group: other
  href: https://artifacts.apis.io/keilty-com/a2a/keilty-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/keilty-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/keilty-com/mcp/keilty-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keilty-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/keilty-com/hosts/keilty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keilty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keilty-com/vendors/keilty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keilty-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keilty.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.keilty.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.keilty.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.keilty.com/blog
- group: auth
  href: https://artifacts.apis.io/keilty-com/security/keilty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keilty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keilty.com/
coverage:
  checked: '2026-11-13'
  detail: Provider docs are only available via JavaScript‑rendered pages with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.keilty.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: KEILTY is a property management company based in Ontario, Canada, offering full‑service rental management for single‑family homes, multi‑family apartments, student housing, and commercial properties. Since 2003, KEILTY provides flat‑rate pricing, owner portals, maintenance services, and a focus on transparent communication, serving over 50 property partners across 23 communities.
image: https://cdn.prod.website-files.com/6772796452d99c296b4a7f8d/6aa5ce83e62c122f97220bae_keilty-og-default-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.keilty.com.
  name: KEILTY MCP Server
  slug: keilty-com-mcp-yml
modified: '2026-11-13'
name: KEILTY
nav: Providers
network: true
overview: 'KEILTY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Real Estate, Ontario, Flat-rate Pricing, and Owner Portal.


  KEILTY''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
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
screenshot: https://apis.io/screenshots/keilty-com/keilty-com-2026-12-08T222603.png
security:
- kind: domain-security
  name: KEILTY Domain Security
  slug: keilty-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keilty-com
tags:
- Property Management
- Real Estate
- Ontario
- Flat-rate Pricing
- Owner Portal
website: https://keilty.com/
---
