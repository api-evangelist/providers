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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kite Hill Agentic Access
  operation_count: 0
  slug: kite-hill-agentic-access
  summary_line: 0 operations
api_count: 3
apis:
- description: The Shopify Storefront GraphQL API as served from Kite Hill's own domain. Introspection is anonymous — the full schema (416 types, 34 query fields, 41 mutations, 28 Relay connections) was retrieved wi
  name: Kite Hill Storefront GraphQL API
  slug: storefront-graphql
- description: A live Model Context Protocol server on Kite Hill's storefront host. An anonymous JSON-RPC tools/list returned five tools with full JSON Schema input contracts — search_catalog, get_product_details, g
  name: Kite Hill Storefront MCP Server
  slug: storefront-mcp
- description: Kite Hill implements the Universal Commerce Protocol for agent-driven commerce. The merchant profile at /.well-known/ucp declares UCP 2026-04-08 and 2026-01-23, the dev.ucp.shopping MCP service endpoi
  name: Kite Hill UCP Agentic Commerce API
  slug: ucp-commerce
artifact_total: 14
common:
- group: company
  title: ''
  type: Website
  url: https://kite-hill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kite-hill.com/agents.md
- group: agent
  href: https://artifacts.apis.io/kite-hill/llms/kite-hill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kite-hill-llms.txt
- group: agent
  href: https://artifacts.apis.io/kite-hill/well-known/kite-hill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kite-hill-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kite-hill/mcp/kite-hill-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kite-hill-mcp.yml
- group: build
  href: https://artifacts.apis.io/kite-hill/mcp/kite-hill-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kite-hill-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kite-hill/agentic-access/kite-hill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kite-hill-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/kite-hill/graphql/kite-hill-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/kite-hill-storefront.graphql
- group: design
  href: https://artifacts.apis.io/kite-hill/data-model/kite-hill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kite-hill-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kite-hill/authentication/kite-hill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kite-hill-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kite-hill/scopes/kite-hill-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kite-hill-scopes.yml
- group: design
  href: https://artifacts.apis.io/kite-hill/conventions/kite-hill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kite-hill-conventions.yml
- group: design
  href: https://artifacts.apis.io/kite-hill/conventions/kite-hill-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kite-hill-conventions.yml
- group: design
  href: https://artifacts.apis.io/kite-hill/errors/kite-hill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kite-hill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kite-hill/lifecycle/kite-hill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kite-hill-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kite-hill/conformance/kite-hill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kite-hill-conformance.yml
- group: operate
  href: https://artifacts.apis.io/kite-hill/rate-limits/kite-hill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kite-hill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kite-hill/plans/kite-hill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kite-hill-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kite-hill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/kite-hill/security/kite-hill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kite-hill-domain-security.yml
- group: operate
  title: ''
  type: FAQ
  url: https://kite-hill.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://kite-hill.com/blogs/recipes
- group: company
  title: ''
  type: About
  url: https://kite-hill.com/pages/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://kite-hill.com/pages/contact
- group: operate
  title: ''
  type: Support
  url: https://kite-hill.com/pages/contact
- group: other
  title: ''
  type: StoreLocator
  url: https://kite-hill.com/pages/store-locator
- group: company
  title: ''
  type: Press
  url: https://kite-hill.com/pages/press-awards
- group: start
  title: ''
  type: SignUp
  url: https://kite-hill.com/account/register
- group: start
  title: ''
  type: Login
  url: https://kite-hill.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kite-hill.com/policies/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/kite-hill_stock/
- group: other
  href: https://artifacts.apis.io/kite-hill/privacy/kite-hill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kite-hill-privacy-policy.yml
created: '2026-08-23'
description: 'Kite Hill is an American plant-based food company founded in 2010 by chef Tal Ronnen, cheesemaker Monte Casino and Stanford biochemist Pat Brown, headquartered in Hayward, California, making almond-milk yogurts, Greek-style yogurts, cream cheese and sour cream alternatives, ricotta, dips and filled pastas sold at Whole Foods, Target, Sprouts, Publix and other grocers, and direct to consumers at kite-hill.com. Kite Hill runs no developer program and publishes no OpenAPI, but its Shopify-hosted storefront exposes a substantial machine-readable surface from its own domain: an anonymously introspectable Storefront GraphQL API, TWO live Model Context Protocol servers whose tools/list both answer anonymously, a Universal Commerce Protocol merchant profile at /.well-known/ucp, OpenID Connect and RFC 8414 discovery for customer accounts, and a provider-authored /agents.md and /llms.txt that tell AI agents which surface to use and that no agent may finalize payment without contemporaneous
  human approval.'
image: https://kite-hill.com/cdn/shop/files/OG_Image_2400x1260.png?v=1734547205
layout: provider
mcp_servers:
- description: Kite Hill serves TWO live MCP endpoints from its own storefront host, and BOTH answer an anonymous JSON-RPC tools/list with HTTP 200 and full JSON Schema input contracts. The Shopify Storefront MCP se
  name: Kite Hill MCP Server
  slug: kite-hill-mcp-yml
modified: '2026-08-23'
name: Kite Hill
nav: Providers
network: true
overview: 'Kite Hill is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Plant Based Foods, Dairy Alternatives, and Food and Beverage.


  Kite Hill''s developer surface includes documentation, authentication, FAQ, engineering blog, support, signup flow, and 26 more developer resources.'
plans:
- name: Kite Hill Plans Pricing
  plan_count: 0
  slug: kite-hill-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Kite Hill Rate Limits
  slug: kite-hill-rate-limits
scopes:
- name: Kite Hill Scopes
  scope_count: 4
  slug: kite-hill-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 26.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 29.7
    discoverability: 81.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.7
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kite-hill/kite-hill-2026-09-02T150048.png
security:
- kind: authentication
  name: Kite Hill Authentication
  slug: kite-hill-authentication
  summary_line: none/openIdConnect/oauth2/agentProfile/http · 7 schemes
- kind: domain-security
  name: Kite Hill Domain Security
  slug: kite-hill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Answer a Kite Hill policy, product or "where to buy" question
  slug: kite-hill-answer-store-and-policy
  url: https://artifacts.apis.io/kite-hill/skills/kite-hill-answer-store-and-policy.md
- name: Build a Kite Hill cart
  slug: kite-hill-build-cart
  url: https://artifacts.apis.io/kite-hill/skills/kite-hill-build-cart.md
- name: Hand off a Kite Hill checkout to a human
  slug: kite-hill-complete-checkout
  url: https://artifacts.apis.io/kite-hill/skills/kite-hill-complete-checkout.md
- name: Find and compare Kite Hill products
  slug: kite-hill-find-product
  url: https://artifacts.apis.io/kite-hill/skills/kite-hill-find-product.md
slug: kite-hill
tags:
- Company
- Consumer Packaged Goods
- Plant Based Foods
- Dairy Alternatives
- Food and Beverage
- E-Commerce
- Direct to Consumer
- Retail
- Agentic Commerce
- Shopify
- GraphQL
- MCP
- Universal Commerce Protocol
website: https://kite-hill.com/
---
