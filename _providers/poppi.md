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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The agent-facing commerce surface for the poppi online store. An anonymous Model Context Protocol endpoint implementing the Universal Commerce Protocol (UCP) shopping service, exposing catalog search '
  name: Poppi Agentic Commerce (UCP / MCP)
  slug: poppi-agentic-commerce
- description: The Shopify Storefront GraphQL API as deployed on poppi's own domain — 34 query fields, 41 mutations and 420 types covering products, collections, search, carts, content and customer accounts. Introsp
  name: Poppi Storefront GraphQL API
  slug: poppi-storefront-graphql
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/poppi/security/poppi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poppi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkpoppi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://drinkpoppi.com/agents.md
- group: agent
  href: https://artifacts.apis.io/poppi/mcp/poppi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poppi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poppi/llms/poppi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poppi-llms.txt
- group: agent
  href: https://artifacts.apis.io/poppi/well-known/poppi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poppi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/poppi/authentication/poppi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poppi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/poppi/scopes/poppi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/poppi-scopes.yml
- group: design
  href: https://artifacts.apis.io/poppi/conventions/poppi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poppi-conventions.yml
- group: design
  href: https://artifacts.apis.io/poppi/conventions/poppi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/poppi-conventions.yml
- group: design
  href: https://artifacts.apis.io/poppi/conformance/poppi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poppi-conformance.yml
- group: design
  href: https://artifacts.apis.io/poppi/errors/poppi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poppi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poppi/lifecycle/poppi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poppi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poppi/data-model/poppi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poppi-data-model.yml
- group: docs
  href: https://artifacts.apis.io/poppi/graphql/poppi-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/poppi-graphql.yml
- group: build
  href: https://artifacts.apis.io/poppi/mcp/poppi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/poppi-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/poppi/rate-limits/poppi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poppi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/poppi/plans/poppi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poppi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/poppi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://drinkpoppi.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://drinkpoppi.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkpoppi.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkpoppi.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://drinkpoppi.com/account/login
created: '2026-08-26'
description: 'Poppi is an American prebiotic soda brand founded in Austin, Texas by Stephen and Allison Ellsworth, originally as Mother Beverage, rebranded to poppi in 2020 after a Shark Tank investment and acquired by PepsiCo in May 2025. Poppi sells direct to consumers from drinkpoppi.com, a Shopify storefront, and that storefront is where its machine-readable surface lives: poppi publishes agent instructions at /agents.md and /llms.txt, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an anonymous remote MCP endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools with full JSON Schema input contracts. Poppi is not a software vendor and ships no developer program, SDKs or OpenAPI — its API surface is the Shopify-native agentic-commerce stack served on and scoped to its own domain.'
image: https://drinkpoppi.com/cdn/shop/files/1680_x_750_FLAVOR_FEATURE.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at drinkpoppi.com over HTTP; 13 tools listed.
  name: poppi UCP shopping (MCP)
  slug: poppi-ucp-shopping-mcp
modified: '2026-08-26'
name: Poppi
nav: Providers
network: true
overview: 'Poppi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Beverages, Food and Beverage, and E-Commerce.


  Poppi''s developer surface includes documentation, authentication, engineering blog, support, and 20 more developer resources.'
plans:
- name: Poppi Plans Pricing
  plan_count: 0
  slug: poppi-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Poppi Rate Limits
  slug: poppi-rate-limits
scopes:
- name: Poppi Scopes
  scope_count: 4
  slug: poppi-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poppi/poppi-2026-09-02T151740.png
security:
- kind: authentication
  name: Poppi Authentication
  slug: poppi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Poppi Domain Security
  slug: poppi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Buy poppi with buyer approval
  slug: poppi-buy-with-approval
  url: https://artifacts.apis.io/poppi/skills/poppi-buy-with-approval.md
- name: Browse and search the poppi catalog
  slug: poppi-shop-catalog
  url: https://artifacts.apis.io/poppi/skills/poppi-shop-catalog.md
slug: poppi
tags:
- Company
- Consumer Packaged Goods
- Beverages
- Food and Beverage
- E-Commerce
- Direct to Consumer
- Retail
- Agentic Commerce
- Shopify
- MCP
website: https://drinkpoppi.com/
---
