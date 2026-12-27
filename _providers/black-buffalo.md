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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Black Buffalo Agentic Access
  operation_count: 0
  slug: black-buffalo-agentic-access
  summary_line: 0 operations
api_count: 3
apis:
- description: The Shopify Storefront GraphQL API as served from Black Buffalo's own domain. Introspection is anonymous — the full schema (424 types, 35 query fields, 41 mutations, 28 Relay connections) was retrieve
  name: Black Buffalo Storefront GraphQL API
  slug: storefront-graphql
- description: A live Model Context Protocol server on Black Buffalo's storefront host. An anonymous JSON-RPC tools/list returned five tools with full JSON Schema input contracts — search_catalog, get_product_detail
  name: Black Buffalo Storefront MCP Server
  slug: storefront-mcp
- description: Black Buffalo implements the Universal Commerce Protocol for agent-driven commerce. The merchant profile at /.well-known/ucp declares UCP 2026-04-08 and 2026-01-23, the dev.ucp.shopping MCP service en
  name: Black Buffalo UCP Agentic Commerce API
  slug: ucp-commerce
artifact_total: 12
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blackbuffalo.com/blogs/stories.atom
- group: company
  title: ''
  type: Website
  url: https://blackbuffalo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://blackbuffalo.com/agents.md
- group: agent
  href: https://artifacts.apis.io/black-buffalo/llms/black-buffalo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/black-buffalo-llms.txt
- group: agent
  href: https://artifacts.apis.io/black-buffalo/well-known/black-buffalo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/black-buffalo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/black-buffalo/mcp/black-buffalo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/black-buffalo-mcp.yml
- group: build
  href: https://artifacts.apis.io/black-buffalo/mcp/black-buffalo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/black-buffalo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/black-buffalo/agentic-access/black-buffalo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/black-buffalo-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/black-buffalo/graphql/black-buffalo-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/black-buffalo-storefront.graphql
- group: design
  href: https://artifacts.apis.io/black-buffalo/data-model/black-buffalo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/black-buffalo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/black-buffalo/authentication/black-buffalo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/black-buffalo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/black-buffalo/scopes/black-buffalo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/black-buffalo-scopes.yml
- group: design
  href: https://artifacts.apis.io/black-buffalo/conventions/black-buffalo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/black-buffalo-conventions.yml
- group: design
  href: https://artifacts.apis.io/black-buffalo/errors/black-buffalo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/black-buffalo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/black-buffalo/lifecycle/black-buffalo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/black-buffalo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/black-buffalo/conformance/black-buffalo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/black-buffalo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/black-buffalo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/black-buffalo/security/black-buffalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/black-buffalo-domain-security.yml
- group: operate
  title: ''
  type: FAQ
  url: https://blackbuffalo.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://blackbuffalo.com/blogs/stories
- group: company
  title: ''
  type: About
  url: https://blackbuffalo.com/pages/our-story
- group: operate
  title: ''
  type: ContactUs
  url: https://blackbuffalo.com/pages/contact
- group: operate
  title: ''
  type: Support
  url: https://blackbuffalo.com/pages/contact
- group: other
  title: ''
  type: StoreLocator
  url: https://blackbuffalo.com/a/locator/
- group: start
  title: ''
  type: SignUp
  url: https://blackbuffalo.com/account/register
- group: start
  title: ''
  type: Login
  url: https://blackbuffalo.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackbuffalo.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackbuffalo.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://blackbuffalo.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://blackbuffalo.com/policies/shipping-policy
- group: other
  title: ''
  type: LoyaltyProgram
  url: https://blackbuffalo.com/pages/rewards
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/blackbuffalo/
- group: commercial
  href: https://artifacts.apis.io/black-buffalo/terms/black-buffalo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/black-buffalo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/black-buffalo/privacy/black-buffalo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/black-buffalo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/black-buffalo/eligibility/black-buffalo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/black-buffalo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/black-buffalo/ai-preferences/black-buffalo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/black-buffalo-ai-preferences.yml
created: '2026-08-07'
description: 'Black Buffalo Inc. is an American smokeless tobacco alternative company founded in 2015 and headquartered in Chicago, Illinois, selling nicotine pouches, long cut dip and its nicotine-free ZERO line direct to adult consumers at blackbuffalo.com and through convenience and fuel retailers. Imperial Brands'' U.S. subsidiary ITG Brands acquired the company in May 2026. Black Buffalo runs no developer program and publishes no OpenAPI, but its Shopify-hosted storefront exposes a substantial machine-readable surface from its own domain: an anonymously introspectable Storefront GraphQL API, TWO live Model Context Protocol servers whose tools/list both answer anonymously, a Universal Commerce Protocol merchant profile at /.well-known/ucp, OpenID Connect and RFC 8414 discovery for customer accounts, and a provider-authored /agents.md and /llms.txt that tell AI agents which surface to use, what claims they may not make about a regulated nicotine product, and that no agent may finalize
  payment without contemporaneous human approval.'
image: https://cdn.shopify.com/s/files/1/2258/8521/files/Black-Buffalo-Social-Sharing-Image.jpg?v=1738521407
layout: provider
mcp_servers:
- description: 'Black Buffalo serves TWO live MCP endpoints from its own storefront host, and — unlike most Shopify merchants profiled in this catalog — BOTH answer an anonymous JSON-RPC tools/list with HTTP 200 and '
  name: Black Buffalo MCP Server
  slug: black-buffalo-mcp-yml
modified: '2026-10-06'
name: Black Buffalo
nav: Providers
network: true
overview: 'Black Buffalo is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Nicotine Pouches, Smokeless Tobacco Alternative, and E-Commerce.


  Black Buffalo''s developer surface includes documentation, authentication, FAQ, engineering blog, support, signup flow, and 30 more developer resources.'
random_paper: 9
scopes:
- name: Black Buffalo Scopes
  scope_count: 4
  slug: black-buffalo-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.8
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/black-buffalo/black-buffalo-2026-08-07T162610.png
security:
- kind: authentication
  name: Black Buffalo Authentication
  slug: black-buffalo-authentication
  summary_line: none/openIdConnect/oauth2/agentProfile · 7 schemes
- kind: domain-security
  name: Black Buffalo Domain Security
  slug: black-buffalo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Answer a Black Buffalo policy, FAQ or "where to buy" question
  slug: black-buffalo-answer-store-and-policy
  url: https://artifacts.apis.io/black-buffalo/skills/black-buffalo-answer-store-and-policy.md
- name: Build a Black Buffalo cart
  slug: black-buffalo-build-cart
  url: https://artifacts.apis.io/black-buffalo/skills/black-buffalo-build-cart.md
- name: Hand off a Black Buffalo checkout to a human
  slug: black-buffalo-complete-checkout
  url: https://artifacts.apis.io/black-buffalo/skills/black-buffalo-complete-checkout.md
- name: Find and compare Black Buffalo products
  slug: black-buffalo-find-product
  url: https://artifacts.apis.io/black-buffalo/skills/black-buffalo-find-product.md
slug: black-buffalo
tags:
- Company
- Consumer Packaged Goods
- Nicotine Pouches
- Smokeless Tobacco Alternative
- E-Commerce
- Direct to Consumer
- Retail
- Agentic Commerce
- Shopify
- GraphQL
- MCP
- Universal Commerce Protocol
website: https://blackbuffalo.com/
---
