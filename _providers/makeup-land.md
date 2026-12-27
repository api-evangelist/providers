---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://makeup.land/api/mcp — Streamable HTTP, stateless, protocol revision 2025-06-18. initialize and tools/list answer anonymously; 8 read-only tools (list_pr
  name: makeup.land MCP Server
  slug: makeup-land-mcp-server
- description: Public, token-free catalog feeds under https://makeup.land/api/merchant — a Google Merchant Center RSS 2.0 product feed (/feed), a Google Product Reviews 2.4 feed (/reviews) and an OpenAI Agentic Comm
  name: makeup.land Merchant & Agentic Commerce Feeds
  slug: makeup-land-merchant-feeds
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Brand directory
  name: makeup.land Brands API
  phrasing_intents:
  - id: listBrands
    intent: List brands with product counts
    question: Which makeup brands are available on the site?
  phrasing_ops: 1
  slug: makeup-land-brands-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Phone-keyed cart read/write (ILS + ℳ-credits)
  name: makeup.land Cart API
  phrasing_intents:
  - id: getCart
    intent: Get a customer's cart
    question: What is in the customer's cart right now?
  - id: clearCart
    intent: Clear a customer's cart
    question: How do I empty a customer's cart after checkout?
  - id: addCartItem
    intent: Add or increment an item in a cart
    question: How do I add a product to a customer's cart?
  - id: patchCartItem
    intent: Update a cart item
    question: How do I change the quantity of an item in a cart?
  - id: deleteCartItem
    intent: Remove an item from a cart
    question: How do I remove one item from a customer's cart?
  phrasing_ops: 5
  slug: makeup-land-cart-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Customer CRUD + tags + opportunities + best deals
  name: makeup.land Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Look up a customer by phone or email
    question: How do I find a customer's profile from their phone number?
  - id: upsertCustomer
    intent: Create or update a customer
    question: How do I create a new customer with a phone number?
  - id: patchCustomerTags
    intent: Add, remove or replace a customer's tags
    question: How do I remove a tag from a customer?
  - id: listCustomerOpportunities
    intent: List a customer's M-Club opportunities
    question: What M-Club opportunities are open to a customer?
  - id: getCustomerBestDeals
    intent: Get personalised best-deal candidates
    question: What deals are best for a customer given their wallet balance?
  phrasing_ops: 5
  slug: makeup-land-customers-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Recipient cards, validation, redemption
  name: makeup.land Gift Cards API
  phrasing_intents:
  - id: listGiftCards
    intent: List gift cards I've received
    question: Which gift cards have been sent to me?
  - id: validateGiftCard
    intent: Check a gift card code's balance
    question: How much is left on a gift card code?
  - id: redeemGiftCard
    intent: Apply a gift card to an order
    question: How do I use a gift card on an order?
  phrasing_ops: 3
  slug: makeup-land-gift-cards-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Customer order history
  name: makeup.land Orders API
  phrasing_intents:
  - id: listOrders
    intent: List a customer's orders
    question: What has a customer ordered recently?
  phrasing_ops: 1
  slug: makeup-land-orders-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Outstanding payment requests
  name: makeup.land Payment Links API
  phrasing_intents:
  - id: listPaymentLinks
    intent: List a customer's pending payment links
    question: Which payment links are still open for a customer?
  phrasing_ops: 1
  slug: makeup-land-payment-links-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Catalog browsing + semantic search
  name: makeup.land Products API
  phrasing_intents:
  - id: listProducts
    intent: Browse and search the makeup catalog
    question: How do I find lipsticks that match my skin tone?
  phrasing_ops: 1
  slug: makeup-land-products-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: Catalog enrichment proposal intake
  name: makeup.land Proposals API
  phrasing_intents:
  - id: submitProposals
    intent: Submit catalog enrichment proposals
    question: How do I send a batch of catalog enrichment proposals?
  phrasing_ops: 1
  slug: makeup-land-proposals-api
- baseURL: https://makeup.land/api/v1
  baseurl_source: declared
  description: External registration intake + audit
  name: makeup.land Register API
  phrasing_intents:
  - id: registerCustomer
    intent: Register a trusted customer
    question: How do I register a new customer who reached us through WhatsApp?
  - id: listRegistrations
    intent: Audit customer registrations
    question: Which customers registered under a given tag?
  - id: getRegistration
    intent: Get a registration with its audit trail
    question: What was the full WhatsApp and webhook audit for one registration?
  phrasing_ops: 3
  slug: makeup-land-register-api
artifact_total: 24
asyncapis:
- description: ''
  name: Makeup Land Webhooks
  slug: makeup-land-webhooks
common:
- group: other
  href: https://artifacts.apis.io/makeup-land/capabilities/makeup-land-capability-edges.yml
  title: makeup.land Business Capability Map
  type: CapabilityMap
  url: capabilities/makeup-land-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://makeup.land/
- group: docs
  title: ''
  type: Documentation
  url: https://makeup.land/llms-full.txt
- group: docs
  title: ''
  type: APIReference
  url: https://makeup.land/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://makeup.land/llms-api.txt
- group: auth
  href: https://artifacts.apis.io/makeup-land/authentication/makeup-land-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makeup-land-authentication.yml
- group: auth
  title: auth.md (provider agent-auth manifest)
  type: Authentication
  url: https://makeup.land/auth.md
- group: commercial
  title: ''
  type: Pricing
  url: https://makeup.land/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makeup.land/%D7%AA%D7%A0%D7%90%D7%99-%D7%A9%D7%99%D7%9E%D7%95%D7%A9
- group: operate
  title: ''
  type: FAQ
  url: https://makeup.land/%D7%A9%D7%90%D7%9C%D7%95%D7%AA-%D7%A0%D7%A4%D7%95%D7%A6%D7%95%D7%AA
- group: company
  title: ''
  type: About
  url: https://makeup.land/%D7%90%D7%95%D7%93%D7%95%D7%AA
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeup-land
- group: agent
  href: https://artifacts.apis.io/makeup-land/llms/makeup-land-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makeup-land-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://makeup.land/llms.txt
- group: agent
  href: https://artifacts.apis.io/makeup-land/well-known/makeup-land-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makeup-land-well-known.yml
- group: other
  href: https://artifacts.apis.io/makeup-land/a2a/makeup-land-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/makeup-land-a2a.yml
- group: agent
  href: https://artifacts.apis.io/makeup-land/mcp/makeup-land-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makeup-land-mcp.yml
- group: build
  href: https://artifacts.apis.io/makeup-land/mcp/makeup-land-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/makeup-land-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/makeup-land/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/makeup-land/overlays/makeup-land-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/makeup-land-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/makeup-land/conventions/makeup-land-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makeup-land-conventions.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/conventions/makeup-land-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makeup-land-conventions.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/errors/makeup-land-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makeup-land-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/lifecycle/makeup-land-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makeup-land-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://makeup.land/llms-full.txt
- group: operate
  href: https://artifacts.apis.io/makeup-land/rate-limits/makeup-land-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/makeup-land-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/makeup-land/plans/makeup-land-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makeup-land-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/makeup-land/packages/makeup-land-packages.yml
  title: ''
  type: Packages
  url: packages/makeup-land-packages.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/data-model/makeup-land-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makeup-land-data-model.yml
- group: auth
  href: https://artifacts.apis.io/makeup-land/scopes/makeup-land-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makeup-land-scopes.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/conformance/makeup-land-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makeup-land-conformance.yml
- group: design
  href: https://artifacts.apis.io/makeup-land/asyncapi/makeup-land-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/makeup-land-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/makeup-land/security/makeup-land-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeup-land-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/makeup-land/terms/makeup-land-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/makeup-land-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/makeup-land/deprecation/makeup-land-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/makeup-land-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/makeup-land/eligibility/makeup-land-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/makeup-land-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/makeup-land/data-license/makeup-land-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/makeup-land-data-license.yml
created: '2026-09-19'
description: 'makeup.land, operated by א. ט. הפקות בע״מ / A.T. Hafakot Ltd. (company no. 513942789, Zikhron Yaakov and Haifa, Israel), is a Hebrew-first professional cosmetics retailer carrying ~1,550 products from 34+ brands, with ℳ-credit loyalty wallet, M Club tiers, gift cards and a virtual try-on. It publishes a 21-operation OpenAPI 3.1 contract at makeup.land/openapi.json — product search with CIE ΔE 2000 shade matching and cross-lingual semantic search, customers and wallet, carts, orders, gift cards, payment links, partner registration and catalog proposals — every write idempotent via Idempotency-Key, bearer tokens issued by email with four scopes. Alongside it: a live remote MCP server at makeup.land/api/mcp (8 read-only tools, anonymous tools/list, Official MCP Registry land.makeup/v1), RFC 8414 and RFC 9728 OAuth metadata with a WorkOS-style auth.md, an A2A-shaped agent card, an ai-manifest and UCP merchant profile, llms.txt with markdown twins, and Google Merchant and OpenAI
  ACP product feeds.'
finops:
- has_sources: true
  method: derived
  name: makeup.land Finops
  primary_unit: ''
  service_category: ''
  slug: makeup-land-finops
  template: true
image: https://makeup.land/apple-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at makeup.land requiring an API key; 8 tools listed.
  name: makeup.land MCP server
  slug: makeup-land-mcp-server
modified: '2026-09-19'
name: makeup.land
nav: Providers
network: true
overview: 'makeup.land publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Brands API, Cart API, Customers API, and 8 more. Tagged areas include Cosmetics, Beauty, Retail, E-Commerce, and Shopping.


  The makeup.land catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  makeup.land''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, FAQ, and 31 more developer resources.'
plans:
- name: makeup.land Plans Pricing
  plan_count: 1
  slug: makeup-land-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: makeup.land Rate Limits
  slug: makeup-land-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: makeup.land API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: makeup-land-rules
scopes:
- name: makeup.land Scopes
  scope_count: 5
  slug: makeup-land-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 51.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.47
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 59.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/makeup-land/makeup-land-2026-10-11T110650.png
security:
- kind: authentication
  name: makeup.land Authentication
  slug: makeup-land-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: makeup.land Domain Security
  slug: makeup-land-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: makeup-land-cart-management
  slug: makeup-land-cart-management
  url: https://artifacts.apis.io/makeup-land/skills/makeup-land-cart-management.md
- name: makeup-land-gift-card-validate-redeem
  slug: makeup-land-gift-card-validate-redeem
  url: https://artifacts.apis.io/makeup-land/skills/makeup-land-gift-card-validate-redeem.md
- name: makeup-land-partner-registration
  slug: makeup-land-partner-registration
  url: https://artifacts.apis.io/makeup-land/skills/makeup-land-partner-registration.md
- name: makeup-land-shade-match-catalog
  slug: makeup-land-shade-match-catalog
  url: https://artifacts.apis.io/makeup-land/skills/makeup-land-shade-match-catalog.md
slug: makeup-land
tags:
- Cosmetics
- Beauty
- Retail
- E-Commerce
- Shopping
- Loyalty
- Gift Cards
- Product Search
- Agentic Commerce
- MCP
- Agent-Native
- Israel
- A2A
website: https://makeup.land/
---
