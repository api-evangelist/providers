---
access_model:
  confidence: high
  label: Partner
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.bevz.com/pricing
  - https://docs.bevz.com/#tag/faq
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: The Integrator Users API allows you to manage user accounts and access permissions for your integrator account.
  name: Bevz Integrator Users API
  phrasing_intents:
  - id: getUser
    intent: List users on an integrator account
    question: Which users have access to my integrator account?
  - id: postUser
    intent: Create a user under my integrator account
    question: How do I add a developer to my integrator account?
  - id: putUser
    intent: Activate or deactivate an integrator user
    question: Can I deactivate a team member's access to my integrator account?
  - id: changePassword
    intent: Change an integrator user's password
    question: Can a user change their own password on the integrator account?
  phrasing_ops: 4
  slug: bevz-integrator-users-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: The Integrators API from Bevz — 2 operation(s) for integrators.
  name: Bevz Integrators API
  phrasing_intents:
  - id: patchOrder
    intent: Set the webhook for order notifications
    question: How do I get new orders and status changes pushed to my server?
  - id: patchMenuUpload
    intent: Set the webhook for menu upload status
    question: How do I get notified when a menu upload finishes or fails?
  phrasing_ops: 2
  slug: bevz-integrators-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: '## Lotto Scratcher Games Retrieve lottery scratch-off game data from supported state lotteries. This endpoint provides game catalogs that can be used to display lotto ticket information in POS systems'
  name: Bevz Lotto Scratcher Games API
  phrasing_intents:
  - id: getLottoScratcherGames
    intent: List or look up scratch-off games
    question: What scratch-off games are available from a state lottery?
  phrasing_ops: 1
  slug: bevz-lotto-scratcher-games-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: The Order API from Bevz — 3 operation(s) for order.
  name: Bevz Order API
  phrasing_intents:
  - id: testStoreOrders
    intent: Simulate an order for testing
    question: How do I test my order processing logic with a fake order?
  - id: getStoreOrders
    intent: List a store's orders
    question: How do I see all the orders a store has taken?
  - id: getOrderId
    intent: Get one order by ID
    question: How do I look up a single order placed at a store?
  - id: patchOrderStatus
    intent: Update an order's status
    question: How do I mark an order as accepted or completed?
  - id: postOrderAdjustment
    intent: Adjust items in an order
    question: How do I remove an item from an order that's out of stock?
  phrasing_ops: 5
  slug: bevz-order-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: This document outlines the integration flow for onboarding new DoorDash and Grubhub stores through the [Delivery Services Onboarding API](#tag/Pick-a-Delivery-Service-for-Onboarding-API/operation/onbo
  name: Bevz Pick a Delivery Service for Onboarding API
  phrasing_intents:
  - id: onboard
    intent: Onboard a store to a delivery service
    question: How do I connect my store to DoorDash or Grubhub?
  phrasing_ops: 1
  slug: bevz-pick-a-delivery-service-for-onboarding-api-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: Store Products refer to inventory items that are available in a specific store. These products can be managed, updated, and retrieved through the Store Products API.
  name: Bevz Store Products API
  phrasing_intents:
  - id: getProducts
    intent: List a store's products
    question: What products are in stock at one of my stores?
  - id: patchProduct
    intent: Update a store product's price or stock
    question: How do I lower the in-store price of a product in a store?
  - id: deleteProduct
    intent: Remove a product from a store
    question: How do I take a product off the menu at a store?
  phrasing_ops: 3
  slug: bevz-store-products-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: The Stores API from Bevz — 9 operation(s) for stores.
  name: Bevz Stores API
  phrasing_intents:
  - id: getStores
    intent: List all stores provisioned under my integrator account
    question: Which stores have been provisioned under my integrator account?
  - id: createStore
    intent: Register a new store under my integrator account
    question: How do I register a new store under my integrator account?
  - id: getIntegratorStore
    intent: Get a store's details
    question: What are the contact details and operational status of a specific store?
  - id: patchStore
    intent: Update a store's details
    question: How do I change a store's phone number or tax rate?
  - id: postStore
    intent: Provision an existing store to my integrator account
    question: How do I connect an existing store to my integrator account?
  - id: removeStore
    intent: Deprovision a store from my integrator account
    question: How do I disconnect a store from my integrator account?
  - id: postMenu
    intent: Upload a menu to a store
    question: How do I upload a menu to a store?
  - id: getMenu
    intent: Check a menu upload's status
    question: Has my menu upload finished processing?
  phrasing_ops: 11
  slug: bevz-stores-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: 'The Uber Eats API allows you to onboard your store to Uber Eats and manage related operations. Uber Eats onboarding is a three-step process: 1. **Generate OAuth URL:** Obtain an authorization link for'
  name: Bevz Uber Eats Onboarding API Workflow API
  phrasing_intents:
  - id: generateOAuth
    intent: Get an OAuth URL for Uber Eats onboarding
    question: How do I get a store owner to authorize Uber Eats access to my integration?
  - id: exchangeCode
    intent: Exchange an Uber Eats authorization code for a token
    question: How do I turn the authorization code from Uber Eats into an access token?
  - id: provisionStore
    intent: Link a store to Uber Eats
    question: How do I link my store to its Uber Eats account once I have the access token?
  phrasing_ops: 3
  slug: bevz-uber-eats-onboarding-api-workflow-api
- baseURL: https://api.bevz.com/integrator-service
  baseurl_source: declared
  description: The Webhooks API from Bevz — 0 operation(s) for webhooks.
  name: Bevz Webhooks API
  slug: bevz-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Bevz Webhooks
  slug: bevz-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/bevz/rate-limits/bevz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bevz-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/bevz/capabilities/bevz-capability-edges.yml
  title: Bevz Business Capability Map
  type: CapabilityMap
  url: capabilities/bevz-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bevz/overlays/bevz-integrator-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bevz-integrator-service-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bevz/security/bevz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bevz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bevz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bevz.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bevz.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bevz.com/#tag/Getting-Started
- group: operate
  href: https://artifacts.apis.io/bevz/changelog/bevz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bevz-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bevz/mcp/bevz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bevz-mcp.yml
- group: build
  href: https://artifacts.apis.io/bevz/mcp/bevz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bevz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bevz/llms/bevz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bevz-llms.txt
- group: agent
  href: https://artifacts.apis.io/bevz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bevz/plans/bevz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bevz-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bevz.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://join.bevz.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bevz.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bevz.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://22677957.hs-sites.com/en/bevz-help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bevz.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bevz.com/privacy-policy
created: '2026-07-17'
description: 'Bevz is a delivery-management platform built for liquor stores and convenience retailers that consolidates multiple third-party delivery apps (DoorDash, Uber Eats, GrubHub) into a single dashboard. Its products cover menu management across platforms (Connect), AI-powered marketing and local promotion on Yelp, Google, and Facebook (Reach), cross-platform performance analytics (Reporting+), and a white-label direct-delivery storefront for restricted items (Shop.Bevz). Bevz bundles an iPad plus software, access to a 215,000+ product catalog, barcode scanning, onboarding, and training. Behind the merchant product Bevz operates a real partner API: the Bevz Integrator Service, a REST API documented with a published OpenAPI 3.0.3 contract covering 30 operations across store provisioning, menu upload and sync, product catalog maintenance, order lifecycle management, order adjustments and delivery-service onboarding for DoorDash, Grubhub and Uber Eats, plus three outbound webhooks.
  It is aimed at POS vendors and third-party integrators, is credentialed by Bevz rather than self-serve, and runs a separate sandbox environment with a formal certification path to production. Bevz is a Techstars-backed company.'
finops:
- has_sources: true
  method: derived
  name: Bevz Finops
  primary_unit: subscription
  service_category: ''
  slug: bevz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bevz.png
layout: provider
mcp_servers:
- description: Bevz serves a live, anonymous, remote MCP endpoint from its own domain at https://www.bevz.com/_api/mcp, advertised in its own llms.txt. It is a Wix Site MCP server — platform-provided tooling that ex
  name: Bevz MCP Server
  slug: bevz-mcp-yml
modified: '2026-08-13'
name: Bevz
nav: Providers
network: true
overview: 'Bevz publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Integrator Users API, Integrators API, Lotto Scratcher Games API, and 6 more. Tagged areas include Company, Delivery Management, Liquor Retail, Convenience Stores, and Point-of-Sale.


  The Bevz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bevz''s developer surface includes documentation, API reference, getting-started guide, changelog, pricing, signup flow, engineering blog, and 15 more developer resources.'
plans:
- name: Bevz Plans Pricing
  plan_count: 3
  slug: bevz-plans-pricing
- name: Bevz Price Estimates
  plan_count: 0
  slug: bevz-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Bevz Rate Limits
  slug: bevz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Bevz API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: bevz-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.43
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 44.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bevz/bevz-2026-07-25T202827.png
security:
- kind: authentication
  name: Bevz Authentication
  slug: bevz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bevz Domain Security
  slug: bevz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bevz-manage-menu-and-products
  slug: bevz-manage-menu-and-products
  url: https://artifacts.apis.io/bevz/skills/bevz-manage-menu-and-products.md
- name: bevz-onboard-store
  slug: bevz-onboard-store
  url: https://artifacts.apis.io/bevz/skills/bevz-onboard-store.md
- name: bevz-onboard-ubereats
  slug: bevz-onboard-ubereats
  url: https://artifacts.apis.io/bevz/skills/bevz-onboard-ubereats.md
- name: bevz-process-orders
  slug: bevz-process-orders
  url: https://artifacts.apis.io/bevz/skills/bevz-process-orders.md
slug: bevz
tags:
- Company
- Delivery Management
- Liquor Retail
- Convenience Stores
- Point-of-Sale
- Food Delivery
- Retail Technology
- Marketing
- Menu Management
- Order Management
- Webhook
- Integrator API
website: https://bevz.com/
---
