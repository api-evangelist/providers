---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Wix Agentic Access
  operation_count: 19
  slug: wix-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- description: The Wix REST API provides full programmatic access to all Wix platform capabilities via standard HTTP REST endpoints. The API covers eCommerce (stores, orders, catalog, payments, gift cards), bookings
  name: Wix REST API
  slug: rest-api
- description: 'The Wix JavaScript SDK provides modular npm packages for accessing Wix business solutions and site data from JavaScript code. It supports Wix Sites, Wix Apps, and Wix Headless projects. Modules cover '
  name: Wix JavaScript SDK
  slug: javascript-sdk
- description: Wix Headless enables developers to use Wix business solutions as a backend while building custom frontends with any framework. It provides managed commerce, CRM, and content APIs accessible from any t
  name: Wix Headless
  slug: headless
- description: The Wix webhook surface delivers signed JWT events to subscriber URLs registered in the Wix Dev Center. Events cover Stores (products, inventory, collections, variants), eCommerce (cart, checkout, aba
  name: Wix Webhooks
  slug: webhooks
- baseURL: https://www.wixapis.com
  baseurl_source: spec
  description: The Cart API from Wix — 3 operation(s) for cart.
  name: Wix Cart API
  phrasing_intents:
  - id: createCart
    intent: Create an empty cart
    question: How do I start a new shopping cart for a visitor?
  - id: getCart
    intent: Get a cart's contents
    question: What items are in a given cart?
  - id: deleteCart
    intent: Delete a cart
    question: How do I clear a visitor's abandoned cart?
  - id: updateCart
    intent: Update a cart's items
    question: How do I add or remove items from a cart?
  phrasing_ops: 4
  slug: wix-cart-api
- baseURL: https://www.wixapis.com
  baseurl_source: spec
  description: The Checkout API from Wix — 2 operation(s) for checkout.
  name: Wix Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Create a checkout
    question: How do I create a checkout for a customer's cart?
  - id: getCheckout
    intent: Get a checkout
    question: What are the details of a checkout I created?
  - id: updateCheckout
    intent: Update a checkout
    question: Can I change a checkout after it's created?
  phrasing_ops: 3
  slug: wix-checkout-api
- baseURL: https://www.wixapis.com
  baseurl_source: spec
  description: The Orders API from Wix — 3 operation(s) for orders.
  name: Wix Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: getOrder
    intent: Get an order
    question: How do I look up one order by its ID?
  - id: updateOrder
    intent: Update an order
    question: How do I change the status of an existing order?
  - id: searchOrders
    intent: Search orders
    question: How do I find orders matching a filter?
  phrasing_ops: 4
  slug: wix-orders-api
- baseURL: https://www.wixapis.com
  baseurl_source: spec
  description: The Products API from Wix — 4 operation(s) for products.
  name: Wix Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my online store?
  - id: queryProducts
    intent: List products
    question: Which products are in my store?
  - id: searchProducts
    intent: Search products
    question: How do I search products in a store?
  - id: getProduct
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change the price or description of an existing product?
  phrasing_ops: 5
  slug: wix-products-api
- baseURL: https://www.wixapis.com
  baseurl_source: spec
  description: The OAuth API from Wix — 3 operation(s) for oauth.
  name: Wix O Auth API
  phrasing_intents:
  - id: requestAccessToken
    intent: Request an OAuth access token
    question: How does an app get an access token to call Wix APIs?
  - id: refreshAccessToken
    intent: Refresh an OAuth access token
    question: How do I get a fresh access token once the old one expires?
  - id: getTokenInfo
    intent: Get information about the current access token
    question: What scopes and expiry does my current access token have?
  phrasing_ops: 3
  slug: wix-oauth-api
artifact_total: 53
asyncapis:
- description: AsyncAPI specification for the documented Wix webhook surface. Wix delivers webhook events as signed JSON Web Tokens (JWTs) POSTed to subscriber URLs registered in the Wix Dev Center. The JWT body dec
  name: Wix Webhooks
  slug: wix-asyncapi
collections:
- collection_type: open
  name: Wix REST Cart API
  slug: open-wix-cart-api
- collection_type: open
  name: Wix REST Cart Checkout API
  slug: open-wix-checkout-api
- collection_type: open
  name: Wix REST Cart OAuth API
  slug: open-wix-oauth-api
- collection_type: open
  name: Wix REST Cart Orders API
  slug: open-wix-orders-api
- collection_type: open
  name: Wix REST Cart Products API
  slug: open-wix-products-api
- collection_type: open
  name: Wix REST API
  slug: open-wix
common:
- group: other
  href: https://artifacts.apis.io/wix/capabilities/wix-capability-edges.yml
  title: Wix Business Capability Map
  type: CapabilityMap
  url: capabilities/wix-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wix/plans/wix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wix/rate-limits/wix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wix/finops/wix-finops.yml
  title: ''
  type: FinOps
  url: finops/wix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.wix.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.wix.com/blog/blog-feed.xml
- group: other
  href: https://artifacts.apis.io/wix/vendor-facets/wix-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/wix-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/wix/agentic-access/wix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wix/security/wix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wix/security/wix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wix/authentication/wix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wix/scopes/wix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wix-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wix-com
- group: company
  title: ''
  type: Website
  url: https://www.wix.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.wix.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wix.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.wix.com/docs/rest/articles/getting-started/introduction
- group: start
  title: ''
  type: Signup
  url: https://users.wix.com/signin
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wix
- group: build
  title: Wix MCP Server
  type: Tools
  url: https://github.com/wix/wix-mcp
- group: company
  title: ''
  type: Blog
  url: https://dev.wix.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.wix.com
- group: operate
  title: ''
  type: Forums
  url: https://www.wix.com/forum/corvid-tips-questions-and-answers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wix
- group: build
  title: ''
  type: Integrations
  url: https://www.wix.com/marketplace
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/wix/wix-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wix/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wix/booking-agent
created: '2025-02-08'
description: Wix is a cloud-based web development platform that allows users to create professional websites and online businesses. The Wix developer platform provides a comprehensive REST API, JavaScript SDK, and CLI for building custom apps, headless storefronts, and site extensions across eCommerce, CRM, bookings, blog, events, and more. Developers can customize Wix sites, build marketplace apps, and integrate Wix capabilities into any frontend.
features:
- description: Full store management including products, orders, payments, gift cards, and shipping via REST and SDK.
  name: eCommerce APIs
- description: Manage site contacts, members, forms, automations, and loyalty programs.
  name: CRM APIs
- description: Service booking, staff scheduling, resources, and pricing plan management.
  name: Bookings APIs
- description: Use Wix as a backend commerce engine with a custom frontend on any framework.
  name: Headless Commerce
- description: Build and publish apps to the Wix App Market using OAuth 2.0 and webhooks.
  name: App Marketplace
- description: Model Context Protocol server that bridges AI clients to Wix APIs and documentation.
  name: Wix MCP Server
- description: Modular npm packages for accessing Wix capabilities from JavaScript applications.
  name: JavaScript SDK
- description: Full-stack JavaScript development platform for adding custom functionality to Wix sites.
  name: Velo by Wix
finops:
- has_sources: false
  method: generated
  name: Wix Finops
  primary_unit: request
  service_category: API
  slug: wix-finops
  template: true
graphqls:
- description: The Wix GraphQL API exposes the full Wix platform as a single unified GraphQL schema, providing an alternative to the REST API for querying and mutating Wix site data. It is well-suited for applicatio
  name: Wix GraphQL API
  slug: wix-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wix.png
integrations:
- description: Authorization framework for Wix App authentication and user consent.
  name: OAuth 2.0
- description: Official SDK support for React-based headless applications.
  name: React
- description: Starter templates for headless Wix commerce with Next.js.
  name: Next.js
- description: Event-driven notifications for order, contact, and site events.
  name: Webhooks
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.wix.com over HTTP.
  name: Wix MCP Server
  slug: wix
modified: '2026-10-06'
name: Wix
nav: Providers
network: true
overview: 'Wix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Webhooks, Cart API, Checkout API, and 6 more. Tagged areas include CMS, E-Commerce, Headless, and Website Builder.


  The Wix catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wix''s developer surface includes engineering blog, authentication, documentation, getting-started guide, signup flow, GitHub presence, tooling, and 21 more developer resources.'
plans:
- name: Wix Plans Pricing
  plan_count: 3
  slug: wix-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Wix Rate Limits
  slug: wix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Wix — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: wix-asyncapi-spectral-rules
scopes:
- name: Wix Scopes
  scope_count: 0
  slug: wix-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 36.5
    discoverability: 58.3
    operational_transparency: 21.4
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wix/wix-2026-06-20T201529.png
security:
- kind: authentication
  name: Wix Authentication
  slug: wix-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Wix Domain Security
  slug: wix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wix Vulnerability Disclosure
  slug: wix-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 8
skills:
- name: wix-app
  slug: wix-app-2
- name: wix-app
  slug: wix-app
- name: wix-design-system
  slug: wix-design-system-2
- name: wix-design-system
  slug: wix-design-system
- name: wix-headless
  slug: wix-headless-2
- name: wix-headless
  slug: wix-headless
- name: wix-manage
  slug: wix-manage-2
- name: wix-manage
  slug: wix-manage
slug: wix
tags:
- CMS
- E-Commerce
- Headless
- Website Builder
use_cases:
- description: Build a headless storefront with custom UI while using Wix for catalog, orders, and payments.
  name: Custom eCommerce Storefront
- description: Develop and publish apps to the Wix App Market that install on Wix sites.
  name: App Development
- description: Sync contacts, members, and orders with external CRM systems via REST API.
  name: CRM Integration
- description: Build custom booking experiences for service businesses using Wix Bookings API.
  name: Booking System
- description: Use the Wix MCP Server to manage Wix sites through AI assistants and agents.
  name: AI-Powered Site Management
website: https://www.wix.com
---
