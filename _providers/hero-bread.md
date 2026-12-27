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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce interface for the Hero Bread online store. An MCP server at https://shop.hero.co/api/ucp/mcp implements the Universal Commerce Protocol shopping service (dev.ucp.shopping) wi
  name: Hero Bread Storefront Agent Commerce (UCP/MCP)
  slug: hero-bread-ucp-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.hero.co/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.hero.co/agents.md
- group: operate
  title: ''
  type: Support
  url: https://www.hero.co/contact
- group: company
  title: ''
  type: Blog
  url: https://www.hero.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hero.co/products
- group: start
  title: ''
  type: Login
  url: https://shop.hero.co/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hero.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hero.co/privacy
- group: agent
  href: https://artifacts.apis.io/hero-bread/mcp/hero-bread-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hero-bread-mcp.yml
- group: build
  href: https://artifacts.apis.io/hero-bread/mcp/hero-bread-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hero-bread-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hero-bread/llms/hero-bread-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hero-bread-llms.txt
- group: agent
  href: https://artifacts.apis.io/hero-bread/well-known/hero-bread-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hero-bread-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hero-bread/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/hero-bread/authentication/hero-bread-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hero-bread-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hero-bread/scopes/hero-bread-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hero-bread-scopes.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/conventions/hero-bread-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hero-bread-conventions.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/conventions/hero-bread-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hero-bread-conventions.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/errors/hero-bread-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hero-bread-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/data-model/hero-bread-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hero-bread-data-model.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/conformance/hero-bread-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hero-bread-conformance.yml
- group: design
  href: https://artifacts.apis.io/hero-bread/lifecycle/hero-bread-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hero-bread-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/hero-bread/plans/hero-bread-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hero-bread-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hero-bread/rate-limits/hero-bread-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hero-bread-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/hero-bread/packages/hero-bread-packages.yml
  title: ''
  type: Packages
  url: packages/hero-bread-packages.yml
- group: auth
  href: https://artifacts.apis.io/hero-bread/security/hero-bread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hero-bread-domain-security.yml
created: '2026-08-22'
description: 'Hero Bread is an American food-technology company that makes low-net-carb, high-fiber, zero-sugar baked goods — sliced breads, tortillas, buns, rolls and bagels — sold direct-to-consumer from hero.co and through grocery and foodservice retail. It is not a developer-tools company and publishes no developer portal, OpenAPI description or API documentation. It does, however, operate a live agent-commerce surface on its own storefront subdomain: shop.hero.co serves an llms.txt and an agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an unauthenticated MCP endpoint at /api/ucp/mcp exposing thirteen catalog, cart, checkout and order tools — a Shopify platform capability exposed on the merchant''s own host against the merchant''s own catalog.'
image: https://cdn.sanity.io/images/85daklna/production/028e6f6b81bdfad5074d500c93636f8f18866203-2000x1670.webp
layout: provider
mcp_servers:
- description: Remote MCP server at shop.hero.co; 13 tools listed.
  name: Hero Bread MCP Server
  slug: hero-bread-mcp-yml
modified: '2026-08-22'
name: Hero Bread
nav: Providers
network: true
overview: 'Hero Bread is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Retail, and E-Commerce.


  Hero Bread''s developer surface includes documentation, support, engineering blog, pricing, authentication, and 20 more developer resources.'
plans:
- name: Hero Bread Plans Pricing
  plan_count: 0
  slug: hero-bread-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Hero Bread Rate Limits
  slug: hero-bread-rate-limits
scopes:
- name: Hero Bread Scopes
  scope_count: 4
  slug: hero-bread-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/hero-bread/hero-bread-2026-09-02T145725.png
security:
- kind: authentication
  name: Hero Bread Authentication
  slug: hero-bread-authentication
  summary_line: none/http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Hero Bread Domain Security
  slug: hero-bread-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read the Hero Bread catalog without transacting
  slug: hero-bread-browse-catalog
  url: https://artifacts.apis.io/hero-bread/skills/hero-bread-browse-catalog.md
- name: Buy Hero Bread products as an agent
  slug: hero-bread-buy-hero-bread
  url: https://artifacts.apis.io/hero-bread/skills/hero-bread-buy-hero-bread.md
slug: hero-bread
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Retail
- E-Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- Direct to Consumer
website: https://www.hero.co/
---
