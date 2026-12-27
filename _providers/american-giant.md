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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/american-giant/mcp/american-giant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/american-giant-mcp.yml
- group: other
  href: https://artifacts.apis.io/american-giant/hosts/american-giant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/american-giant-hosts.yml
- group: other
  href: https://artifacts.apis.io/american-giant/vendors/american-giant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/american-giant-vendors.yml
- group: auth
  href: https://artifacts.apis.io/american-giant/security/american-giant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-giant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: 2026-09-24
  detail: American Giant's website provides only e‑commerce retail pages and no developer or API documentation.
  evidence:
  - status: 200
    url: https://www.american-giant.com
  reason: no-developer-program
  state: none
created: '2026-09-24'
description: American Giant is an American-made clothing and activewear brand offering a range of apparel including sweatshirts, hoodies, tees, and outerwear. The company emphasizes quality, domestic manufacturing, and sustainable practices, providing free shipping on orders over $150 and a focus on classic, durable designs.
layout: provider
mcp_servers:
- description: Remote MCP server at americangiant.myshopify.com; 13 tools listed.
  name: American Giant MCP Server
  slug: american-giant-mcp-yml
modified: '2026-09-24'
name: American Giant
nav: Providers
network: true
overview: American Giant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clothing, Activewear, American Made, and E-Commerce.
random_paper: 8
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.06
  coverage:
    artifact_dirs: 7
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/american-giant/american-giant-2026-10-11T093837.png
security:
- kind: domain-security
  name: American Giant Domain Security
  slug: american-giant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: american-giant
tags:
- Company
- Clothing
- Activewear
- American Made
- E-Commerce
website: https://www.nasdaqprivatemarket.com/
---
