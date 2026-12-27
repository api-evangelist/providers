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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Adrenaline Shoc Agentic Access
  operation_count: 13
  slug: adrenalineshoc-agentic-access
  summary_line: 13 operations · 7 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: An anonymous Model Context Protocol endpoint implementing the Universal Commerce Protocol (UCP) shopping service on the Accelerator Active Energy storefront host. tools/list returns thirteen tools wit
  name: Accelerator Active Energy UCP Commerce MCP API
  slug: adrenalineshoc-ucp-commerce-mcp
- description: The Shopify Storefront GraphQL API as deployed on the Accelerator Active Energy domain. Anonymous full introspection is open and returns 428 types, 34 query root fields and 41 mutations covering produ
  name: Accelerator Active Energy Storefront GraphQL API
  slug: adrenalineshoc-storefront-graphql
- description: The read-only JSON surface the store's own agent instructions document for agents that only need to browse catalog data without transacting - product JSON by handle, collection product listings, and p
  name: Accelerator Active Energy Storefront JSON Endpoints
  slug: adrenalineshoc-storefront-json
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/adrenalineshoc/security/adrenalineshoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adrenalineshoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drinkaccelerator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.drinkaccelerator.com/agents.md
- group: agent
  href: https://artifacts.apis.io/adrenalineshoc/llms/adrenalineshoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adrenalineshoc-llms.txt
- group: agent
  href: https://artifacts.apis.io/adrenalineshoc/well-known/adrenalineshoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adrenalineshoc-well-known.yml
- group: other
  href: https://artifacts.apis.io/adrenalineshoc/well-known/adrenalineshoc-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/adrenalineshoc-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/adrenalineshoc/authentication/adrenalineshoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adrenalineshoc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adrenalineshoc/scopes/adrenalineshoc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adrenalineshoc-scopes.yml
- group: design
  href: https://artifacts.apis.io/adrenalineshoc/conventions/adrenalineshoc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adrenalineshoc-conventions.yml
- group: design
  href: https://artifacts.apis.io/adrenalineshoc/conformance/adrenalineshoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adrenalineshoc-conformance.yml
- group: design
  href: https://artifacts.apis.io/adrenalineshoc/errors/adrenalineshoc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adrenalineshoc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adrenalineshoc/lifecycle/adrenalineshoc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adrenalineshoc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adrenalineshoc/data-model/adrenalineshoc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adrenalineshoc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/adrenalineshoc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/adrenalineshoc/agentic-access/adrenalineshoc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adrenalineshoc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adrenalineshoc/plans/adrenalineshoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adrenalineshoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adrenalineshoc/rate-limits/adrenalineshoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adrenalineshoc-rate-limits.yml
- group: start
  title: ''
  type: Login
  url: https://www.drinkaccelerator.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://www.drinkaccelerator.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.drinkaccelerator.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drinkaccelerator.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drinkaccelerator.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/adrenalineshoc/terms/adrenalineshoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adrenalineshoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adrenalineshoc/privacy/adrenalineshoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adrenalineshoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adrenalineshoc/eligibility/adrenalineshoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adrenalineshoc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adrenalineshoc/ai-preferences/adrenalineshoc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adrenalineshoc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adrenalineshoc/data-license/adrenalineshoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adrenalineshoc-data-license.yml
created: '2026-09-07'
description: 'Adrenaline Shoc (A SHOC) is the performance energy drink brand of A Shoc Beverage, LLC, trading today as Accelerator Active Energy and headquartered in Newport Beach, California. Founded in 2019 by beverage entrepreneur Lance Collins, the company sells zero-sugar 16oz energy drinks built on a plant-based caffeine blend of green coffee bean, yerba mate, coffee fruit extract and guarana with electrolytes and amino acids, distributed nationally through Keurig Dr Pepper and sold in roughly 80,000 US retail doors. It is not a software company and publishes no developer program, OpenAPI, SDK or API reference. Its entire public machine-readable surface is its direct-to-consumer storefront at drinkaccelerator.com (ashoc.com redirects there): a Shopify-hosted store that serves agent instructions at /agents.md and /llms.txt, a Universal Commerce Protocol merchant profile at /.well-known/ucp, an anonymous Model Context Protocol endpoint exposing thirteen catalog, cart, checkout and order
  tools, and an openly introspectable Storefront GraphQL API. The storefront catalog itself is currently empty — /products.json returns zero products and the sitemap index carries no product sitemap — so the commerce protocol is live over a store that sells nothing online; purchase is directed to Amazon and physical retail.'
image: https://www.drinkaccelerator.com/cdn/shop/files/email-template-header2.png?v=1698185358
layout: provider
mcp_servers:
- description: Remote MCP server at www.drinkaccelerator.com over HTTP; 13 tools listed.
  name: Adrenaline Shoc MCP Server
  slug: adrenalineshoc-ucp-shopping
modified: '2026-09-07'
name: Adrenaline Shoc
nav: Providers
network: true
overview: 'Adrenaline Shoc is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Energy Drinks, Consumer Packaged Goods, and Retail.


  Adrenaline Shoc''s developer surface includes documentation, authentication, support, and 24 more developer resources.'
plans:
- name: Adrenaline Shoc Plans Pricing
  plan_count: 0
  slug: adrenalineshoc-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Adrenaline Shoc Rate Limits
  slug: adrenalineshoc-rate-limits
scopes:
- name: Adrenaline Shoc Scopes
  scope_count: 4
  slug: adrenalineshoc-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.15
  coverage:
    artifact_dirs: 24
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 27.3
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 28.2
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adrenalineshoc/adrenalineshoc-2026-10-11T092840.png
security:
- kind: authentication
  name: Adrenaline Shoc Authentication
  slug: adrenalineshoc-authentication
  summary_line: none/oauth2/openIdConnect/apiKey · 6 schemes
- kind: domain-security
  name: Adrenaline Shoc Domain Security
  slug: adrenalineshoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse the Accelerator Active Energy catalog
  slug: adrenalineshoc-browse-catalog
  url: https://artifacts.apis.io/adrenalineshoc/skills/adrenalineshoc-browse-catalog.md
- name: Build and maintain an Accelerator Active Energy cart
  slug: adrenalineshoc-build-cart
  url: https://artifacts.apis.io/adrenalineshoc/skills/adrenalineshoc-build-cart.md
- name: Complete an Accelerator Active Energy checkout with buyer approval
  slug: adrenalineshoc-checkout-with-buyer-approval
  url: https://artifacts.apis.io/adrenalineshoc/skills/adrenalineshoc-checkout-with-buyer-approval.md
slug: adrenalineshoc
tags:
- Company
- Beverages
- Energy Drinks
- Consumer Packaged Goods
- Retail
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- Shopify
- Sports Nutrition
website: https://www.drinkaccelerator.com/
---
