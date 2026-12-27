---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://wrogn.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/uspl-wrogn/security/uspl-wrogn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uspl-wrogn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wrogn.com/
- group: agent
  href: https://artifacts.apis.io/uspl-wrogn/mcp/uspl-wrogn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uspl-wrogn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uspl-wrogn/well-known/uspl-wrogn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uspl-wrogn-well-known.yml
- group: agent
  href: https://artifacts.apis.io/uspl-wrogn/llms/uspl-wrogn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uspl-wrogn-llms.txt
- group: agent
  href: https://artifacts.apis.io/uspl-wrogn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/uspl-wrogn/authentication/uspl-wrogn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uspl-wrogn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uspl-wrogn/scopes/uspl-wrogn-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uspl-wrogn-scopes.yml
- group: design
  href: https://artifacts.apis.io/uspl-wrogn/conformance/uspl-wrogn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uspl-wrogn-conformance.yml
- group: operate
  href: https://artifacts.apis.io/uspl-wrogn/rate-limits/uspl-wrogn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uspl-wrogn-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://wrogn.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://wrogn.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wrogn.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wrogn.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://wrogn.com/account/login
created: '2026-07-17'
description: 'USPL (Universal Sportsbiz Pvt. Ltd.) is an Accel-backed Indian celebrity-fashion company whose flagship brand Wrogn — founded in 2014 by Anjana and Vikram Reddy and co-created with cricketer Virat Kohli — sells men''s casual wear, footwear, and accessories at wrogn.com (usplworld.com redirects there). The store runs on Shopify and exposes a genuinely agent-ready commerce surface: a public storefront MCP server at /api/mcp, a Universal Commerce Protocol merchant profile at /.well-known/ucp with a UCP MCP endpoint, published agent instructions at /agents.md and /llms.txt, Shopify Customer Accounts OIDC discovery on its own host, and unauthenticated product JSON endpoints.'
image: https://wrogn.com/cdn/shop/files/WROGN-LOGO-1.jpg?v=1704889508
layout: provider
mcp_servers:
- description: Wrogn (USPL / Universal Sportsbiz) runs its store on Shopify, which exposes the storefront's native MCP server publicly. POST https://wrogn.com/api/mcp answered MCP tools/list unauthenticated at probe
  name: USPL Wrogn MCP Server
  slug: wrogn-storefront
modified: '2026-10-06'
name: USPL Wrogn
nav: Providers
network: true
overview: 'USPL Wrogn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Apparel, and E-Commerce.


  USPL Wrogn''s developer surface includes authentication, engineering blog, support, and 13 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 0
  name: USPL Wrogn Rate Limits
  slug: uspl-wrogn-rate-limits
scopes:
- name: USPL Wrogn Scopes
  scope_count: 4
  slug: uspl-wrogn-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uspl-wrogn/uspl-wrogn-2026-09-02T165257.png
security:
- kind: authentication
  name: USPL Wrogn Authentication
  slug: uspl-wrogn-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: USPL Wrogn Domain Security
  slug: uspl-wrogn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uspl-wrogn
tags:
- Company
- Consumer
- Fashion
- Apparel
- E-Commerce
- Retail
- India
- Agentic Commerce
- MCP
website: https://wrogn.com/
---
