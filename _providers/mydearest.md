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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not found; website provides e‑commerce storefront only.
  name: Mydearest API
  slug: mydearest-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mydearest/mcp/mydearest-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mydearest-mcp.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydearestvr.com/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://mydearestvr.com/news
- group: agent
  href: https://artifacts.apis.io/mydearest/well-known/mydearest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mydearest-well-known.yml
- group: other
  href: https://artifacts.apis.io/mydearest/hosts/mydearest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mydearest-hosts.yml
- group: other
  href: https://artifacts.apis.io/mydearest/vendors/mydearest-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mydearest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mydearest/security/mydearest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydearest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydearestvr.com
- group: company
  title: ''
  type: Website
  url: https://mydearest.com
coverage:
  checked: '2026-12-16'
  detail: Main website renders content via JavaScript, no machine‑readable API documentation is available.
  evidence:
  - status: 200
    url: https://mydearest.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Mydearest is an e‑commerce brand that sells fashion accessories and lifestyle products through its online storefront. The site, built on Shopify, presents a curated collection of items aimed at elevating personal style and lighting up everyday moments. It offers product browsing, shopping cart functionality, and integrates with standard e‑commerce features such as payment processing and order management. The brand emphasizes modern design, quality materials, and a seamless shopping experience for customers worldwide.
image: https://mydearestvr.com/ogp.png
layout: provider
mcp_servers:
- description: Remote MCP server at mydearest.com.
  name: Mydearest MCP Server
  slug: mydearest-mcp-yml
modified: '2026-12-16'
name: Mydearest
nav: Providers
network: true
overview: Mydearest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 14
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 7.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.3
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mydearest Domain Security
  slug: mydearest-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mydearest
tags:
- Company
website: https://mydearestvr.com
---
