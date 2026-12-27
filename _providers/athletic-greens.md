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
  score: 32.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Shopify Storefront GraphQL API as served from AG1's own storefront host, shop.drinkag1.com. Anonymous schema introspection succeeds, exposing 35 query fields, 41 mutations and 416 types covering p
  name: AG1 Storefront GraphQL API
  slug: athletic-greens-storefront-graphql
- description: Anonymous Model Context Protocol server on AG1's storefront host exposing five tools - search_catalog, get_product_details, get_cart, update_cart and search_shop_policies_and_faqs - with full JSON Sch
  name: AG1 Storefront MCP Server
  slug: athletic-greens-storefront-mcp
- description: The Universal Commerce Protocol MCP transport for AG1's store, advertised in the store's /.well-known/ucp merchant profile. Implements the dev.ucp.shopping service at UCP 2026-04-08 with cart, checkou
  name: AG1 UCP Commerce Endpoint
  slug: athletic-greens-ucp-mcp
- description: Model Context Protocol server on AG1's customer account host exposing four order-management tools - get_most_recent_order_status, get_order_status, get_store_credit_balances and request_return. tools/
  name: AG1 Customer Account MCP Server
  slug: athletic-greens-customer-account-mcp
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/athletic-greens/security/athletic-greens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athletic-greens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkag1.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/athletic-greens_stock/
- group: operate
  title: ''
  type: FAQ
  url: https://drinkag1.com/about-ag1/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkag1.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkag1.com/about-us/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:support@drinkag1.com
- group: start
  title: ''
  type: SignUp
  url: https://drinkag1.com/members
- group: docs
  title: ''
  type: Documentation
  url: https://shop.drinkag1.com/agents.md
- group: docs
  href: https://artifacts.apis.io/athletic-greens/graphql/athletic-greens-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/athletic-greens-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/athletic-greens/mcp/athletic-greens-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athletic-greens-mcp.yml
- group: build
  href: https://artifacts.apis.io/athletic-greens/mcp/athletic-greens-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/athletic-greens-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/athletic-greens/well-known/athletic-greens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athletic-greens-well-known.yml
- group: other
  href: https://artifacts.apis.io/athletic-greens/well-known/athletic-greens-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/athletic-greens-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/athletic-greens/authentication/athletic-greens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athletic-greens-authentication.yml
- group: auth
  href: https://artifacts.apis.io/athletic-greens/scopes/athletic-greens-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athletic-greens-scopes.yml
- group: design
  href: https://artifacts.apis.io/athletic-greens/conformance/athletic-greens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athletic-greens-conformance.yml
- group: design
  href: https://artifacts.apis.io/athletic-greens/conventions/athletic-greens-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athletic-greens-conventions.yml
- group: design
  href: https://artifacts.apis.io/athletic-greens/errors/athletic-greens-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athletic-greens-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athletic-greens/lifecycle/athletic-greens-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athletic-greens-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/athletic-greens/data-model/athletic-greens-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athletic-greens-data-model.yml
- group: agent
  href: https://artifacts.apis.io/athletic-greens/llms/athletic-greens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athletic-greens-llms.txt
- group: agent
  href: https://artifacts.apis.io/athletic-greens/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/athletic-greens/terms/athletic-greens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/athletic-greens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/athletic-greens/privacy/athletic-greens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/athletic-greens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/athletic-greens/eligibility/athletic-greens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/athletic-greens-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/athletic-greens/ai-preferences/athletic-greens-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/athletic-greens-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/athletic-greens/data-license/athletic-greens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/athletic-greens-data-license.yml
created: '2026-08-02'
description: 'AG1 (formerly Athletic Greens) is a direct-to-consumer health and nutrition company founded in December 2010 by Chris Ashenden and headquartered in Carson City, Nevada. It sells a single flagship product - AG1, a daily foundational nutrition powder - on a subscription model through drinkag1.com, and the brand was renamed from Athletic Greens to AG1 in December 2021. Revenue grew from roughly $160M in 2021 to approximately $600M in 2024, with a valuation near $1.2B reported in January 2025, built largely on podcast and creator affiliate marketing. AG1 is a consumer commerce business rather than a developer-facing API provider - it publishes no developer portal, no API reference and no OpenAPI - but its Shopify storefront at shop.drinkag1.com does expose a real, anonymously reachable agentic commerce surface: a Universal Commerce Protocol (UCP 2026-04-08) merchant profile at /.well-known/ucp, a Storefront MCP server at /api/mcp, a UCP/MCP commerce endpoint at /api/ucp/mcp, a
  Customer Account MCP server at account.drinkag1.com, an introspectable Shopify Storefront GraphQL API, and published agents.md / llms.txt / robots.txt agent instructions. Authentication for customer-scoped surfaces is Shopify customer accounts OAuth 2.0 + OpenID Connect with PKCE.'
image: https://cdn.shopify.com/s/files/1/1523/4600/files/pouch_original_ae887f0b-a676-4453-adba-76bc51c30214.png?v=1770236075
layout: provider
mcp_servers:
- description: Remote MCP server at shop.drinkag1.com.
  name: AG1 MCP Server
  slug: athletic-greens-mcp-yml
modified: '2026-08-02'
name: AG1
nav: Providers
network: true
overview: 'AG1 is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Health, Nutrition, and Supplements.


  AG1''s developer surface includes FAQ, support, signup flow, documentation, authentication, and 23 more developer resources.'
random_paper: 15
scopes:
- name: AG1 Scopes
  scope_count: 4
  slug: athletic-greens-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 24.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 28.7
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 27.3
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/athletic-greens/athletic-greens-2026-08-07T161847.png
security:
- kind: authentication
  name: AG1 Authentication
  slug: athletic-greens-authentication
  summary_line: oauth2/openIdConnect/none · 4 schemes
- kind: domain-security
  name: AG1 Domain Security
  slug: athletic-greens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build an AG1 cart and hand off for buyer approval
  slug: athletic-greens-build-cart-and-hand-off
  url: https://artifacts.apis.io/athletic-greens/skills/athletic-greens-build-cart-and-hand-off.md
- name: Find and price AG1 products
  slug: athletic-greens-find-and-price-products
  url: https://artifacts.apis.io/athletic-greens/skills/athletic-greens-find-and-price-products.md
- name: Check an AG1 order and request a return
  slug: athletic-greens-order-status-and-returns
  url: https://artifacts.apis.io/athletic-greens/skills/athletic-greens-order-status-and-returns.md
slug: athletic-greens
tags:
- Company
- Consumer
- Health
- Nutrition
- Supplements
- Direct to Consumer
- E-Commerce
- Subscription
- Wellness
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- GraphQL
website: https://drinkag1.com/
---
