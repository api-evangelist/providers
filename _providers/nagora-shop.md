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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Nagora marketplace (no public machine‑readable contract found)
  name: Nagora API
  slug: nagora-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nagora-shop/llms/nagora-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nagora-shop-llms.txt
- group: agent
  href: https://artifacts.apis.io/nagora-shop/mcp/nagora-shop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nagora-shop-mcp.yml
- group: other
  href: https://artifacts.apis.io/nagora-shop/hosts/nagora-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nagora-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/nagora-shop/vendors/nagora-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nagora-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nagora-shop/security/nagora-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nagora-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nagora.shop/
- group: docs
  title: ''
  type: Documentation
  url: https://nagora.shop/help/
- group: docs
  title: ''
  type: APIReference
  url: https://nagora.shop/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nagora.shop/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nagora.shop/privacy/
- group: company
  title: ''
  type: Blog
  url: https://nagora.shop/blog/
- group: operate
  title: ''
  type: Support
  url: https://nagora.shop/help/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.nagora.shop/openapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nagora Ltd operates a peer‑to‑peer marketplace enabling buying and selling of goods using the Nano (XNO) cryptocurrency. Based in London, UK, the platform offers escrow‑protected transactions, a flat 4% seller fee, and zero fees for buyers. It provides a help centre, blog, and comprehensive terms and privacy policies, and is registered in England and Wales (company number 17184667).
image: https://nagora.shop/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.nagora.shop.
  name: Nagora Ltd MCP Server
  slug: nagora-shop-mcp-yml
modified: '2026-11-19'
name: Nagora Ltd
nav: Providers
network: true
overview: 'Nagora Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Cryptocurrency, Nano, and United Kingdom.


  Nagora Ltd''s developer surface includes documentation, API reference, engineering blog, support, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nagora Ltd Domain Security
  slug: nagora-shop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nagora-shop
tags:
- Company
- Marketplace
- Cryptocurrency
- Nano
- United Kingdom
website: https://nagora.shop/
---
