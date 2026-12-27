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
    dynamic_client_registration: true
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Universal Commerce Protocol commerce server David serves at davidprotein.com/api/ucp/mcp, advertised in the store robots.txt and agents.md. Thirteen MCP tools cover catalog search and lookup, prod
  name: David Protein UCP Commerce MCP
  slug: david-protein-ucp-commerce-mcp
- description: 'The Shopify storefront MCP server David serves at davidprotein.com/api/mcp, declared in the storefront page as window.Shopify.MCP.mcpEndpoint and mirrored into the browser through the WebMCP adapter. '
  name: David Protein Storefront MCP
  slug: david-protein-storefront-mcp
- description: 'The customer-account MCP server David serves at account.davidprotein.com/customer/api/mcp. Four tools: get_most_recent_order_status, get_order_status, get_store_credit_balances and request_return. too'
  name: David Protein Customer Account MCP
  slug: david-protein-customer-account-mcp
- description: 'The unauthenticated read-only JSON surface David documents in agents.md for agents that only need to browse: /products.json and /collections.json store-wide, /products/{handle}.json per product, /coll'
  name: David Protein Storefront JSON
  slug: david-protein-storefront-json
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/david-protein/security/david-protein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/david-protein-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://davidprotein.com
- group: docs
  title: ''
  type: Documentation
  url: https://davidprotein.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://davidprotein.com/agents.md
- group: agent
  href: https://artifacts.apis.io/david-protein/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/david-protein/llms/david-protein-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/david-protein-llms.txt
- group: agent
  href: https://artifacts.apis.io/david-protein/well-known/david-protein-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/david-protein-well-known.yml
- group: agent
  href: https://artifacts.apis.io/david-protein/mcp/david-protein-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/david-protein-mcp.yml
- group: auth
  href: https://artifacts.apis.io/david-protein/authentication/david-protein-authentication.yml
  title: ''
  type: Authentication
  url: authentication/david-protein-authentication.yml
- group: auth
  href: https://artifacts.apis.io/david-protein/scopes/david-protein-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/david-protein-scopes.yml
- group: design
  href: https://artifacts.apis.io/david-protein/conventions/david-protein-conventions.yml
  title: ''
  type: Conventions
  url: conventions/david-protein-conventions.yml
- group: design
  href: https://artifacts.apis.io/david-protein/conventions/david-protein-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/david-protein-conventions.yml
- group: design
  href: https://artifacts.apis.io/david-protein/errors/david-protein-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/david-protein-problem-types.yml
- group: design
  href: https://artifacts.apis.io/david-protein/lifecycle/david-protein-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/david-protein-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/david-protein/conformance/david-protein-conformance.yml
  title: ''
  type: Conformance
  url: conformance/david-protein-conformance.yml
- group: operate
  href: https://artifacts.apis.io/david-protein/rate-limits/david-protein-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/david-protein-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/david-protein/plans/david-protein-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/david-protein-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/david-protein/packages/david-protein-packages.yml
  title: ''
  type: Packages
  url: packages/david-protein-packages.yml
- group: design
  href: https://artifacts.apis.io/david-protein/components/david-protein-components.yml
  title: ''
  type: Components
  url: components/david-protein-components.yml
- group: design
  href: https://artifacts.apis.io/david-protein/data-model/david-protein-data-model.yml
  title: ''
  type: DataModel
  url: data-model/david-protein-data-model.yml
- group: operate
  title: ''
  type: Support
  url: https://davidprotein.com/pages/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://davidprotein.com/pages/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://davidprotein.com/blogs/the-column
- group: company
  title: ''
  type: BlogRSS
  url: https://davidprotein.com/blogs/the-column.atom
- group: commercial
  title: ''
  type: Pricing
  url: https://davidprotein.com/collections/shop
- group: start
  title: ''
  type: SignUp
  url: https://davidprotein.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://davidprotein.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://davidprotein.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://davidprotein.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://davidprotein.com/policies/shipping-policy
- group: company
  title: ''
  type: Careers
  url: https://davidprotein.com/pages/careers
- group: company
  title: ''
  type: Investors
  url: https://www.hiive.com/securities/david-protein-stock
- group: commercial
  href: https://artifacts.apis.io/david-protein/terms/david-protein-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/david-protein-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/david-protein/eligibility/david-protein-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/david-protein-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/david-protein/ai-preferences/david-protein-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/david-protein-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/david-protein/data-license/david-protein-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/david-protein-data-license.yml
created: '2026-08-11'
description: 'David is a New York nutrition company founded in 2023 by RXBAR co-founder Peter Rahal, selling high-protein bars (28g protein, 150 calories, 0g sugar), the Bronze and Gold bar lines, and protein ice cream pints direct-to-consumer, through wholesale, and in retail. David runs no developer program and publishes no OpenAPI, but its Shopify-hosted storefront at davidprotein.com serves a complete agent-commerce surface from its own hostnames: an agents.md / llms.txt instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, OAuth 2.0 and OpenID Connect discovery documents, and three live Model Context Protocol servers covering catalog search, product lookup, cart, checkout, shop policy Q&A, order status and returns.'
image: https://davidprotein.com/cdn/shop/files/Group_524_4.png?v=1776707158
layout: provider
mcp_servers:
- description: Remote MCP server at davidprotein.com.
  name: David Protein MCP Server
  slug: david-protein-mcp-yml
modified: '2026-08-11'
name: David Protein
nav: Providers
network: true
overview: 'David Protein is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, MCP, Universal Commerce Protocol, Commerce, and E-Commerce.


  David Protein''s developer surface includes documentation, getting-started guide, authentication, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: David Protein Plans Pricing
  plan_count: 0
  slug: david-protein-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: David Protein Rate Limits
  slug: david-protein-rate-limits
scopes:
- name: David Protein Scopes
  scope_count: 4
  slug: david-protein-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 27.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/david-protein/david-protein-2026-09-02T145223.png
security:
- kind: authentication
  name: David Protein Authentication
  slug: david-protein-authentication
  summary_line: oauth2/openIdConnect/http · 4 schemes
- kind: domain-security
  name: David Protein Domain Security
  slug: david-protein-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse the David Protein catalog
  slug: david-protein-browse-catalog
  url: https://artifacts.apis.io/david-protein/skills/david-protein-browse-catalog.md
- name: Build a cart and take a David Protein order to checkout
  slug: david-protein-build-cart-and-checkout
  url: https://artifacts.apis.io/david-protein/skills/david-protein-build-cart-and-checkout.md
- name: Check a David Protein order and request a return
  slug: david-protein-order-status-and-returns
  url: https://artifacts.apis.io/david-protein/skills/david-protein-order-status-and-returns.md
slug: david-protein
tags:
- Agents
- MCP
- Universal Commerce Protocol
- Commerce
- E-Commerce
- Shopping
- Catalog
- Checkout
- Nutrition
- Food and Beverage
- Consumer Packaged Goods
- Shopify
website: https://davidprotein.com
---
