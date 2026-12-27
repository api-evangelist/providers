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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: documented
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Bespoken Spirits Agentic Access
  operation_count: 18
  slug: bespoken-spirits-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Universal Commerce Protocol (UCP) shopping service for the Bespoken Spirits storefront, exposed over MCP as a JSON-RPC 2.0 endpoint. An anonymous tools/list returns 13 tools covering catalog searc
  name: Bespoken Spirits UCP Commerce MCP
  slug: bespoken-spirits-ucp-commerce-mcp
- description: The Shopify storefront-renderer MCP endpoint for bespokenspirits.com. An anonymous tools/list returns 5 tools — search_catalog, get_cart, update_cart, search_shop_policies_and_faqs and get_product_det
  name: Bespoken Spirits Storefront MCP
  slug: bespoken-spirits-storefront-mcp
- description: 'The public, unauthenticated Shopify storefront product JSON surface documented in the store''s own llms.txt and agents.md: /products.json for the catalog (30 by default, 47 with ?limit=250 at probe tim'
  name: Bespoken Spirits Storefront Catalog JSON
  slug: bespoken-spirits-storefront-catalog-json
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://bespokenspirits.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bespokenspirits.com/agents.md
- group: agent
  href: https://artifacts.apis.io/bespoken-spirits/llms/bespoken-spirits-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bespoken-spirits-llms.txt
- group: agent
  href: https://artifacts.apis.io/bespoken-spirits/mcp/bespoken-spirits-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bespoken-spirits-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bespoken-spirits/well-known/bespoken-spirits-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bespoken-spirits-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bespoken-spirits/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/bespoken-spirits/authentication/bespoken-spirits-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bespoken-spirits-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bespoken-spirits/scopes/bespoken-spirits-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bespoken-spirits-scopes.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/conventions/bespoken-spirits-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bespoken-spirits-conventions.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/conventions/bespoken-spirits-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bespoken-spirits-conventions.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/errors/bespoken-spirits-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bespoken-spirits-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/conformance/bespoken-spirits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bespoken-spirits-conformance.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/lifecycle/bespoken-spirits-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bespoken-spirits-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bespoken-spirits/data-model/bespoken-spirits-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bespoken-spirits-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bespoken-spirits/agentic-access/bespoken-spirits-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bespoken-spirits-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/bespoken-spirits/examples/bespoken-spirits-products-sample.json
  title: ''
  type: Examples
  url: examples/bespoken-spirits-products-sample.json
- group: auth
  href: https://artifacts.apis.io/bespoken-spirits/security/bespoken-spirits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bespoken-spirits-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://bespokenspirits.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://bespokenspirits.com/blogs/news.atom
- group: operate
  title: ''
  type: Support
  url: https://bespokenspirits.com/pages/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://bespokenspirits.com/collections/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bespokenspirits.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bespokenspirits.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://bespokenspirits.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://bespokenspirits.com/policies/shipping-policy
- group: other
  title: ''
  type: Sitemap
  url: https://bespokenspirits.com/sitemap.xml
- group: company
  title: ''
  type: About
  url: https://bespokenspirits.com/pages/our-story
- group: company
  title: ''
  type: Press
  url: https://bespokenspirits.com/pages/in-the-news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bespoken-spirits-inc
- group: commercial
  href: https://artifacts.apis.io/bespoken-spirits/terms/bespoken-spirits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bespoken-spirits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bespoken-spirits/privacy/bespoken-spirits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bespoken-spirits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bespoken-spirits/eligibility/bespoken-spirits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bespoken-spirits-eligibility.yml
created: '2026-08-07'
description: 'Bespoken Spirits is a Lexington, Kentucky beverage-alcohol technology company that uses a patented, data-driven precision maturation process — micro staves plus machine learning over tasting-panel data — to finish whiskey, bourbon and other spirits in days rather than years, and to produce custom private-label and one-of-one barrel expressions for brands, distillers and retailers. Its public technical surface is not a developer program but an agentic-commerce one: the bespokenspirits.com storefront runs on Shopify and publishes an llms.txt, an agents.md, a Universal Commerce Protocol (UCP) discovery document at /.well-known/ucp, and two anonymous, live MCP endpoints that expose catalog search, cart, checkout and order tools to AI shopping agents.'
examples:
- key_count: 1
  name: Bespoken Spirits Products Sample
  slug: bespoken-spirits-products-sample
image: https://bespokenspirits.com/cdn/shop/files/HERO_IMAGE_0808cb9f-0b04-48f3-851a-6f6bd2307ad4.png?v=1749075439
layout: provider
mcp_servers:
- description: Remote MCP server at bespokenspirits.com.
  name: Bespoken Spirits MCP Server
  slug: bespoken-spirits-mcp-yml
modified: '2026-08-07'
name: Bespoken Spirits
nav: Providers
network: true
overview: 'Bespoken Spirits is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spirits, Beverage Alcohol, E-Commerce, and Agentic Commerce.


  Bespoken Spirits'' developer surface includes documentation, authentication, code examples, engineering blog, support, pricing, and 26 more developer resources.'
random_paper: 2
scopes:
- name: Bespoken Spirits Scopes
  scope_count: 4
  slug: bespoken-spirits-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 34.9
    discoverability: 81.7
    operational_transparency: 0.0
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/bespoken-spirits/bespoken-spirits-2026-08-07T162314.png
security:
- kind: authentication
  name: Bespoken Spirits Authentication
  slug: bespoken-spirits-authentication
  summary_line: none/openIdConnect/oauth2 · 4 schemes
- kind: domain-security
  name: Bespoken Spirits Domain Security
  slug: bespoken-spirits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Browse the Bespoken Spirits catalog without credentials
  slug: bespoken-spirits-browse-catalog-anonymously
  url: https://artifacts.apis.io/bespoken-spirits/skills/bespoken-spirits-browse-catalog-anonymously.md
- name: Buy a bottle from Bespoken Spirits
  slug: bespoken-spirits-buy-a-bottle
  url: https://artifacts.apis.io/bespoken-spirits/skills/bespoken-spirits-buy-a-bottle.md
slug: bespoken-spirits
tags:
- Company
- Spirits
- Beverage Alcohol
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Retail
- Manufacturing
website: https://bespokenspirits.com/
---
