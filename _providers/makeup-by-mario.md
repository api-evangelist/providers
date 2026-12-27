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
    error_semantics: documented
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
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Makeup by Mario Agentic Access
  operation_count: 3
  slug: makeup-by-mario-agentic-access
  summary_line: 3 operations
api_count: 3
apis:
- description: The Shopify Storefront GraphQL API as served from MAKEUP BY MARIO's own domain. Introspection is anonymous — the full schema (416 types, 34 query fields, 41 mutations, 28 Relay connections, 49 depreca
  name: MAKEUP BY MARIO Storefront GraphQL API
  slug: storefront-graphql
- description: A live Model Context Protocol server on the MAKEUP BY MARIO storefront host. An anonymous JSON-RPC tools/list returned five tools with full JSON Schema input contracts — search_catalog, get_product_de
  name: MAKEUP BY MARIO Storefront MCP Server
  slug: storefront-mcp
- description: 'MAKEUP BY MARIO implements the Universal Commerce Protocol for agent-driven commerce. The merchant profile at /.well-known/ucp declares UCP 2026-04-08 and 2026-01-23, the dev.ucp.shopping MCP service '
  name: MAKEUP BY MARIO UCP Agentic Commerce API
  slug: ucp-commerce
artifact_total: 14
common:
- group: company
  title: ''
  type: Website
  url: https://www.makeupbymario.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.makeupbymario.com/agents.md
- group: agent
  href: https://artifacts.apis.io/makeup-by-mario/llms/makeup-by-mario-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makeup-by-mario-llms.txt
- group: agent
  href: https://artifacts.apis.io/makeup-by-mario/well-known/makeup-by-mario-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makeup-by-mario-well-known.yml
- group: agent
  href: https://artifacts.apis.io/makeup-by-mario/mcp/makeup-by-mario-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makeup-by-mario-mcp.yml
- group: build
  href: https://artifacts.apis.io/makeup-by-mario/mcp/makeup-by-mario-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/makeup-by-mario-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/makeup-by-mario/agentic-access/makeup-by-mario-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makeup-by-mario-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/makeup-by-mario/graphql/makeup-by-mario-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/makeup-by-mario-storefront.graphql
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/data-model/makeup-by-mario-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makeup-by-mario-data-model.yml
- group: auth
  href: https://artifacts.apis.io/makeup-by-mario/authentication/makeup-by-mario-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makeup-by-mario-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makeup-by-mario/scopes/makeup-by-mario-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makeup-by-mario-scopes.yml
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/conventions/makeup-by-mario-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makeup-by-mario-conventions.yml
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/conventions/makeup-by-mario-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makeup-by-mario-conventions.yml
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/errors/makeup-by-mario-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makeup-by-mario-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/lifecycle/makeup-by-mario-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makeup-by-mario-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makeup-by-mario/conformance/makeup-by-mario-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makeup-by-mario-conformance.yml
- group: auth
  href: https://artifacts.apis.io/makeup-by-mario/conformance/makeup-by-mario-conformance.yml
  title: ''
  type: Compliance
  url: conformance/makeup-by-mario-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makeup-by-mario/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/makeup-by-mario/rate-limits/makeup-by-mario-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/makeup-by-mario-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/makeup-by-mario/plans/makeup-by-mario-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makeup-by-mario-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/makeup-by-mario/security/makeup-by-mario-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeup-by-mario-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.makeupbymario.com/pages/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.makeupbymario.com/pages/frequently-asked-questions
- group: operate
  title: ''
  type: Support
  url: https://www.makeupbymario.com/pages/contact-us
- group: operate
  title: ''
  type: ContactUs
  url: https://www.makeupbymario.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.makeupbymario.com/blogs/education
- group: other
  title: ''
  type: LoyaltyProgram
  url: https://www.makeupbymario.com/pages/rewards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makeupbymario.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makeupbymario.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.makeupbymario.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://www.makeupbymario.com/policies/shipping-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.makeupbymario.com/pages/cookies
- group: other
  title: ''
  type: DoNotSell
  url: https://www.makeupbymario.com/pages/do-not-sell-my-data
- group: commercial
  href: https://artifacts.apis.io/makeup-by-mario/terms/makeup-by-mario-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/makeup-by-mario-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/makeup-by-mario/privacy/makeup-by-mario-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/makeup-by-mario-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/makeup-by-mario/eligibility/makeup-by-mario-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/makeup-by-mario-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/makeup-by-mario/ai-preferences/makeup-by-mario-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/makeup-by-mario-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/makeup-by-mario/data-license/makeup-by-mario-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/makeup-by-mario-data-license.yml
created: '2026-08-25'
description: 'MAKEUP BY MARIO is a New York-based prestige colour-cosmetics brand founded by celebrity makeup artist Mario Dedivanovic and launched direct-to-consumer in October 2020, selling face, eye, lip, brow, blush and tool products at makeupbymario.com and through Sephora. Self-funded for its first two and a half years, it took a $40M minority growth investment from Provenance and Silas Capital in January 2023. It runs no developer program and publishes no OpenAPI, but its Shopify-hosted storefront exposes a substantial machine-readable surface from its own domain: an anonymously introspectable Storefront GraphQL API, TWO live Model Context Protocol servers whose tools/list both answer anonymously, a Universal Commerce Protocol merchant profile at /.well-known/ucp declaring cart, checkout, fulfillment, discount, order and catalog capabilities plus three payment handlers, OpenID Connect and RFC 8414 discovery for customer accounts, and a provider-authored /agents.md and /llms.txt that
  tell AI agents which surface to use and that no agent may finalize payment without contemporaneous human approval.'
image: https://cdn.shopify.com/s/files/1/0275/4822/1505/files/MakeupByMario_Logo.png?height=628&pad_color=fff&v=1632760838&width=1200
layout: provider
mcp_servers:
- description: 'MAKEUP BY MARIO serves TWO live MCP endpoints from its own storefront host, and BOTH answer an anonymous JSON-RPC tools/list with HTTP 200 and full JSON Schema input contracts. The Shopify Storefront '
  name: Makeup by Mario MCP Server
  slug: makeup-by-mario-mcp-yml
modified: '2026-08-25'
name: Makeup by Mario
nav: Providers
network: true
overview: 'Makeup by Mario is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, Consumer Packaged Goods, and E-Commerce.


  Makeup by Mario''s developer surface includes documentation, authentication, FAQ, support, engineering blog, and 33 more developer resources.'
plans:
- name: Makeup by Mario Plans Pricing
  plan_count: 0
  slug: makeup-by-mario-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Makeup by Mario Rate Limits
  slug: makeup-by-mario-rate-limits
scopes:
- name: Makeup by Mario Scopes
  scope_count: 4
  slug: makeup-by-mario-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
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
  previous_composite: 29.2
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
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makeup-by-mario/makeup-by-mario-2026-09-02T150420.png
security:
- kind: authentication
  name: Makeup by Mario Authentication
  slug: makeup-by-mario-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Makeup by Mario Domain Security
  slug: makeup-by-mario-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Answer a MAKEUP BY MARIO policy, shipping or returns question
  slug: makeup-by-mario-answer-policy
  url: https://artifacts.apis.io/makeup-by-mario/skills/makeup-by-mario-answer-policy.md
- name: Build a MAKEUP BY MARIO cart
  slug: makeup-by-mario-build-cart
  url: https://artifacts.apis.io/makeup-by-mario/skills/makeup-by-mario-build-cart.md
- name: Hand off a MAKEUP BY MARIO checkout to a human
  slug: makeup-by-mario-complete-checkout
  url: https://artifacts.apis.io/makeup-by-mario/skills/makeup-by-mario-complete-checkout.md
- name: Find a MAKEUP BY MARIO product and pin the right shade
  slug: makeup-by-mario-find-shade
  url: https://artifacts.apis.io/makeup-by-mario/skills/makeup-by-mario-find-shade.md
slug: makeup-by-mario
tags:
- Company
- Beauty
- Cosmetics
- Consumer Packaged Goods
- E-Commerce
- Direct to Consumer
- Retail
- Agentic Commerce
- Shopify
- GraphQL
- MCP
- Universal Commerce Protocol
website: https://www.makeupbymario.com/
---
