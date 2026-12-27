---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: NCR Voyix Agentic Access
  operation_count: 43
  slug: ncr-agentic-access
  summary_line: 43 operations · 22 acting
api_count: 8
apis:
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Item, item-price, and item-attribute management plus item-details search.
  name: NCR Catalog API
  phrasing_intents:
  - id: listCatalogItems
    intent: List catalog items
    question: What items are in my catalog?
  - id: createCatalogItems
    intent: Create or update catalog items
    question: How do I add a batch of products into the product catalog?
  - id: getCatalogItem
    intent: Get a catalog item
    question: What are the details of one catalog item?
  - id: putCatalogItem
    intent: Create or update a catalog item
    question: How do I add a new item to the catalog?
  - id: createCatalogItemPrices
    intent: Create or update catalog item prices
    question: Can I bulk-load prices for many catalog items?
  - id: updateItemPriceByItemCode
    intent: Set a site price for a catalog item
    question: How do I set a price for a catalog item at a specific location?
  - id: getMultipleItemPrices
    intent: Get prices for several items at a site
    question: What are the prices of a list of items at one location?
  - id: getMultipleItemAttributes
    intent: Get attributes for several items at a site
    question: What attributes do a list of items have at one location?
  phrasing_ops: 11
  slug: ncr-catalog-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Catalog category-node hierarchy and group management.
  name: NCR Category API
  phrasing_intents:
  - id: listCategoryNodes
    intent: List category nodes
    question: How do I list the categories and subcategories in the product catalog?
  - id: putCategoryNode
    intent: Create or update a category node
    question: How do I add a new category or subcategory to the catalog?
  - id: getCategoryNode
    intent: Get a category node
    question: How do I look up one category node by its ID?
  - id: getCategoryNodeAncestors
    intent: Get a category node's ancestors
    question: How do I find the parent categories of a category node?
  - id: listGroups
    intent: List catalog groups
    question: How do I list the merchandising groups in the catalog?
  - id: putGroup
    intent: Create or update a merchandising group
    question: How do I create a new group to bundle items together?
  - id: getGroup
    intent: Get a merchandising group
    question: How do I look up one merchandising group by its ID?
  phrasing_ops: 7
  slug: ncr-category-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Order creation, lookup, update, and search.
  name: NCR Order API
  phrasing_intents:
  - id: createOrder
    intent: Create an order at a site
    question: How do I create an order at a specific location?
  - id: getOrderById
    intent: Get an order by ID
    question: Can I fetch one order by its ID?
  - id: updateOrderById
    intent: Update an existing order
    question: Can I change the customer or lines on an order I already placed?
  - id: findOrders
    intent: Find orders by customer email
    question: How do I find orders placed by a customer email?
  phrasing_ops: 4
  slug: ncr-order-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Platform user creation and user profile management.
  name: NCR Provisioning API
  phrasing_intents:
  - id: createUser
    intent: Create a new platform user
    question: How do I add a new employee as a platform user?
  - id: updateCurrentUser
    intent: Update the current user's profile
    question: How do I change the email on the user I'm signed in as?
  - id: getCurrentUserProfile
    intent: Get the current user's profile
    question: What profile details are stored for the user I'm signed in as?
  phrasing_ops: 3
  slug: ncr-provisioning-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Authentication, authorization, and user password management.
  name: NCR Security API
  phrasing_intents:
  - id: authenticateUser
    intent: Log in to the platform
    question: How do I get a session token for a platform user?
  - id: exchangeToken
    intent: Exchange a session token for an org token
    question: How do I turn a session token into an authorization token scoped to my organization?
  - id: setUserPassword
    intent: Set or reset a user's password
    question: How do I reset a platform user's password?
  - id: getSelfEffectiveRoles
    intent: List my effective roles
    question: Which roles do I hold in the platform?
  phrasing_ops: 4
  slug: ncr-security-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Selling Service shopping carts and cart line items.
  name: NCR Selling API
  phrasing_intents:
  - id: createCart
    intent: Create a shopping cart
    question: How do I start a new shopping cart for a customer?
  - id: getCartById
    intent: Get a shopping cart
    question: What is in a customer's cart?
  - id: updateCart
    intent: Update a cart's status
    question: Can I change a cart's status, like from open to closed?
  - id: deleteCart
    intent: Delete a shopping cart
    question: Can I clear a customer's cart before checkout?
  - id: getCartItems
    intent: List the items in a cart
    question: Which products are in a customer's cart?
  - id: addItemToCart
    intent: Add a product to a cart
    question: How do I add an item to a shopping cart?
  - id: updateItemInCart
    intent: Update an item in a cart
    question: Can I change the quantity of an item already in a cart?
  - id: removeItemFromCart
    intent: Remove an item from a cart
    question: How do I remove a line item from a cart?
  phrasing_ops: 8
  slug: ncr-selling-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Site (location) provisioning, lookup, and geospatial search.
  name: NCR Site API
  phrasing_intents:
  - id: createSite
    intent: Create a new site
    question: How do I add a new store location to the platform?
  - id: getSiteById
    intent: Get a site by its ID
    question: How do I look up a site when I only have its site ID?
  - id: updateSite
    intent: Update a site
    question: How do I change the name or address of an existing site?
  - id: findSitesByCriteria
    intent: Search sites by criteria
    question: How do I find sites matching certain criteria?
  - id: findNearbySites
    intent: Find sites near a coordinate
    question: Which sites are within a radius of a given latitude and longitude?
  - id: getSiteByReferenceId
    intent: Get a site by reference ID
    question: How do I find a site when I only know its external reference ID?
  phrasing_ops: 6
  slug: ncr-site-api
- description: Aloha Cloud-specific endpoints including the In-Store API server (gRPC, default port 50051, 127.0.0.1) for local POS connectivity and the Business Services Layer (BSL) Order Service for routing online
  name: Aloha Cloud APIs
  slug: aloha-cloud-api
artifact_total: 145
collections:
- collection_type: postman
  name: BSP HMAC Examples
  slug: postman-ncr-bsp-hmac-examples
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog API
  slug: open-ncr-catalog-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Category API
  slug: open-ncr-category-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Order API
  slug: open-ncr-order-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Provisioning API
  slug: open-ncr-provisioning-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Security API
  slug: open-ncr-security-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Selling API
  slug: open-ncr-selling-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs Catalog Site API
  slug: open-ncr-site-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs
  slug: open-ncr-voyix-commerce-platform
common:
- group: design
  href: https://artifacts.apis.io/ncr/rules/ncr-voyix-commerce-platform-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ncr-voyix-commerce-platform-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ncr/rules/ncr-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ncr-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ncr/rules/ncr-rules.yml
  title: ''
  type: Spectral
  url: rules/ncr-rules.yml
- group: design
  href: https://artifacts.apis.io/ncr/rules/ncr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ncr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ncr/json-ld/ncr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ncr-context.jsonld
- group: agent
  href: https://artifacts.apis.io/ncr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ncr/data-model/ncr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ncr-data-model.yml
- group: design
  href: https://artifacts.apis.io/ncr/errors/ncr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncr/conformance/ncr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncr-conformance.yml
- group: other
  href: https://artifacts.apis.io/ncr/overlays/ncr-catalog-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ncr-catalog-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ncr/llms/ncr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ncr-llms.txt
- group: other
  href: https://artifacts.apis.io/ncr/hosts/ncr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ncr-hosts.yml
- group: build
  href: https://artifacts.apis.io/ncr/integrations/ncr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ncr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ncr/vendors/ncr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ncr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ncrvoyix.com/legal/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.ncrvoyix.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ncrvoyix.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ncrvoyix.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ncrvoyix.com/newsroom
- group: other
  href: https://artifacts.apis.io/ncr/capabilities/ncr-capability-edges.yml
  title: NCR Voyix Business Capability Map
  type: X-CapabilityMap
  url: capabilities/ncr-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ncrvoyix.com/resources/blog
- group: agent
  href: https://artifacts.apis.io/ncr/agentic-access/ncr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ncr/security/ncr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ncr/authentication/ncr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ncr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NCRVoyix-Corporation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ncr-corporation
- group: company
  title: ''
  type: Website
  url: https://www.ncrvoyix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ncrvoyix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.docs.ncr.com/
- group: auth
  title: AccessKey (HMAC SHA-512) Authentication
  type: Authentication
  url: https://github.com/NCRVoyix-Corporation/ncr-bsp-hmac
- group: design
  href: https://artifacts.apis.io/ncr/rules/ncr-voyix-commerce-platform-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/ncr-voyix-commerce-platform-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/ncr/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: design
  href: https://artifacts.apis.io/ncr/json-structure/
  title: ''
  type: JSONStructure
  url: json-structure/
- group: design
  href: https://artifacts.apis.io/ncr/json-ld/ncr-voyix-commerce-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ncr-voyix-commerce-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/ncr/vocabulary/ncr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ncr-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/ncr/plans/ncr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ncr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ncr/rate-limits/ncr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ncr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ncr/finops/ncr-finops.yml
  title: ''
  type: FinOps
  url: finops/ncr-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncrvoyix.com/platform/restaurant-applications/ordering-fulfillment/point-of-sale
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ncrvoyix.com/restaurant/aloha-pos
created: '2026-03-24'
description: 'NCR Corporation separated in October 2023 into two independent public companies: NCR Voyix, a global provider of digital commerce solutions for retailers and restaurants, and NCR Atleos, a leader in expanding self-directed banking through ATM networks. NCR Voyix operates the Voyix Commerce Platform, an API-based cloud architecture (the Business Services Platform) that powers unified-commerce POS, ecommerce, and payments for retail and restaurants. Developers access it at developer.ncrvoyix.com using AccessKey (HMAC SHA-512) authentication against api.ncr.com.'
examples:
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform Address Example
  slug: ncr-voyix-commerce-platform-address-example
- key_count: 4
  name: NCR Voyix Voyix Commerce Platform Cart Example
  slug: ncr-voyix-commerce-platform-cart-example
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform Cart Line Example
  slug: ncr-voyix-commerce-platform-cart-line-example
- key_count: 3
  name: NCR Voyix Voyix Commerce Platform Cart Line Input Example
  slug: ncr-voyix-commerce-platform-cart-line-input-example
- key_count: 6
  name: NCR Voyix Voyix Commerce Platform Category Node Example
  slug: ncr-voyix-commerce-platform-category-node-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Coordinates Example
  slug: ncr-voyix-commerce-platform-coordinates-example
- key_count: 3
  name: NCR Voyix Voyix Commerce Platform Customer Example
  slug: ncr-voyix-commerce-platform-customer-example
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform Group Example
  slug: ncr-voyix-commerce-platform-group-example
- key_count: 1
  name: NCR Voyix Voyix Commerce Platform Item Code List Example
  slug: ncr-voyix-commerce-platform-item-code-list-example
- key_count: 7
  name: NCR Voyix Voyix Commerce Platform Item Example
  slug: ncr-voyix-commerce-platform-item-example
- key_count: 7
  name: NCR Voyix Voyix Commerce Platform Item Input Example
  slug: ncr-voyix-commerce-platform-item-input-example
- key_count: 1
  name: NCR Voyix Voyix Commerce Platform Item Page Example
  slug: ncr-voyix-commerce-platform-item-page-example
- key_count: 6
  name: NCR Voyix Voyix Commerce Platform Item Price Example
  slug: ncr-voyix-commerce-platform-item-price-example
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform Item Price Input Example
  slug: ncr-voyix-commerce-platform-item-price-input-example
- key_count: 1
  name: NCR Voyix Voyix Commerce Platform Localized Text Example
  slug: ncr-voyix-commerce-platform-localized-text-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Login Request Example
  slug: ncr-voyix-commerce-platform-login-request-example
- key_count: 6
  name: NCR Voyix Voyix Commerce Platform Order Example
  slug: ncr-voyix-commerce-platform-order-example
- key_count: 4
  name: NCR Voyix Voyix Commerce Platform Order Input Example
  slug: ncr-voyix-commerce-platform-order-input-example
- key_count: 3
  name: NCR Voyix Voyix Commerce Platform Order Line Example
  slug: ncr-voyix-commerce-platform-order-line-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Order Search Example
  slug: ncr-voyix-commerce-platform-order-search-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Product Id Example
  slug: ncr-voyix-commerce-platform-product-id-example
- key_count: 3
  name: NCR Voyix Voyix Commerce Platform Quantity Example
  slug: ncr-voyix-commerce-platform-quantity-example
- key_count: 9
  name: NCR Voyix Voyix Commerce Platform Site Example
  slug: ncr-voyix-commerce-platform-site-example
- key_count: 8
  name: NCR Voyix Voyix Commerce Platform Site Input Example
  slug: ncr-voyix-commerce-platform-site-input-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Site Search Example
  slug: ncr-voyix-commerce-platform-site-search-example
- key_count: 2
  name: NCR Voyix Voyix Commerce Platform Token Response Example
  slug: ncr-voyix-commerce-platform-token-response-example
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform User Example
  slug: ncr-voyix-commerce-platform-user-example
- key_count: 4
  name: NCR Voyix Voyix Commerce Platform User Input Example
  slug: ncr-voyix-commerce-platform-user-input-example
- key_count: 5
  name: NCR Voyix Voyix Commerce Platform User Profile Example
  slug: ncr-voyix-commerce-platform-user-profile-example
finops:
- has_sources: true
  method: generated
  name: NCR Voyix Finops
  primary_unit: ''
  service_category: Commerce + Point of Sale + Payments
  slug: ncr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ncr.png
json_schemas:
- name: CartLineInput
  property_count: 3
  slug: ncr-cart-line-input
- name: CartLine
  property_count: 5
  slug: ncr-cart-line
- name: Cart
  property_count: 4
  slug: ncr-cart
- name: CategoryNode
  property_count: 6
  slug: ncr-category-node
- name: Group
  property_count: 5
  slug: ncr-group
- name: ItemCodeList
  property_count: 1
  slug: ncr-item-code-list
- name: ItemInput
  property_count: 7
  slug: ncr-item-input
- name: ItemPage
  property_count: 1
  slug: ncr-item-page
- name: ItemPriceInput
  property_count: 5
  slug: ncr-item-price-input
- name: ItemPrice
  property_count: 6
  slug: ncr-item-price
- name: Item
  property_count: 7
  slug: ncr-item
- name: LoginRequest
  property_count: 2
  slug: ncr-login-request
- name: OrderInput
  property_count: 4
  slug: ncr-order-input
- name: Order
  property_count: 6
  slug: ncr-order
- name: OrderSearch
  property_count: 2
  slug: ncr-order-search
- name: SiteInput
  property_count: 8
  slug: ncr-site-input
- name: Site
  property_count: 9
  slug: ncr-site
- name: SiteSearch
  property_count: 2
  slug: ncr-site-search
- name: TokenResponse
  property_count: 2
  slug: ncr-token-response
- name: UserInput
  property_count: 4
  slug: ncr-user-input
- name: UserProfile
  property_count: 5
  slug: ncr-user-profile
- name: User
  property_count: 5
  slug: ncr-user
- name: Address
  property_count: 5
  slug: ncr-voyix-commerce-platform-address
- name: CartLineInput
  property_count: 3
  slug: ncr-voyix-commerce-platform-cart-line-input
- name: CartLine
  property_count: 5
  slug: ncr-voyix-commerce-platform-cart-line
- name: Cart
  property_count: 4
  slug: ncr-voyix-commerce-platform-cart
- name: CategoryNode
  property_count: 6
  slug: ncr-voyix-commerce-platform-category-node
- name: Coordinates
  property_count: 2
  slug: ncr-voyix-commerce-platform-coordinates
- name: Customer
  property_count: 3
  slug: ncr-voyix-commerce-platform-customer
- name: Group
  property_count: 5
  slug: ncr-voyix-commerce-platform-group
- name: ItemCodeList
  property_count: 1
  slug: ncr-voyix-commerce-platform-item-code-list
- name: ItemInput
  property_count: 7
  slug: ncr-voyix-commerce-platform-item-input
- name: ItemPage
  property_count: 1
  slug: ncr-voyix-commerce-platform-item-page
- name: ItemPriceInput
  property_count: 5
  slug: ncr-voyix-commerce-platform-item-price-input
- name: ItemPrice
  property_count: 6
  slug: ncr-voyix-commerce-platform-item-price
- name: Item
  property_count: 7
  slug: ncr-voyix-commerce-platform-item
- name: LocalizedText
  property_count: 1
  slug: ncr-voyix-commerce-platform-localized-text
- name: LoginRequest
  property_count: 2
  slug: ncr-voyix-commerce-platform-login-request
- name: OrderInput
  property_count: 4
  slug: ncr-voyix-commerce-platform-order-input
- name: OrderLine
  property_count: 3
  slug: ncr-voyix-commerce-platform-order-line
- name: Order
  property_count: 6
  slug: ncr-voyix-commerce-platform-order
- name: OrderSearch
  property_count: 2
  slug: ncr-voyix-commerce-platform-order-search
- name: ProductId
  property_count: 2
  slug: ncr-voyix-commerce-platform-product-id
- name: Quantity
  property_count: 3
  slug: ncr-voyix-commerce-platform-quantity
- name: SiteInput
  property_count: 8
  slug: ncr-voyix-commerce-platform-site-input
- name: Site
  property_count: 9
  slug: ncr-voyix-commerce-platform-site
- name: SiteSearch
  property_count: 2
  slug: ncr-voyix-commerce-platform-site-search
- name: Status
  property_count: 0
  slug: ncr-voyix-commerce-platform-status
- name: TokenResponse
  property_count: 2
  slug: ncr-voyix-commerce-platform-token-response
- name: UserInput
  property_count: 4
  slug: ncr-voyix-commerce-platform-user-input
- name: UserProfile
  property_count: 5
  slug: ncr-voyix-commerce-platform-user-profile
- name: User
  property_count: 5
  slug: ncr-voyix-commerce-platform-user
json_structures:
- name: NCR Voyix Voyix Commerce Platform Address Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-address-structure
- name: NCR Voyix Voyix Commerce Platform Cart Line Input Structure
  property_count: 3
  slug: ncr-voyix-commerce-platform-cart-line-input-structure
- name: NCR Voyix Voyix Commerce Platform Cart Line Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-cart-line-structure
- name: NCR Voyix Voyix Commerce Platform Cart Structure
  property_count: 4
  slug: ncr-voyix-commerce-platform-cart-structure
- name: NCR Voyix Voyix Commerce Platform Category Node Structure
  property_count: 6
  slug: ncr-voyix-commerce-platform-category-node-structure
- name: NCR Voyix Voyix Commerce Platform Coordinates Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-coordinates-structure
- name: NCR Voyix Voyix Commerce Platform Customer Structure
  property_count: 3
  slug: ncr-voyix-commerce-platform-customer-structure
- name: NCR Voyix Voyix Commerce Platform Group Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-group-structure
- name: NCR Voyix Voyix Commerce Platform Item Code List Structure
  property_count: 1
  slug: ncr-voyix-commerce-platform-item-code-list-structure
- name: NCR Voyix Voyix Commerce Platform Item Input Structure
  property_count: 7
  slug: ncr-voyix-commerce-platform-item-input-structure
- name: NCR Voyix Voyix Commerce Platform Item Page Structure
  property_count: 1
  slug: ncr-voyix-commerce-platform-item-page-structure
- name: NCR Voyix Voyix Commerce Platform Item Price Input Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-item-price-input-structure
- name: NCR Voyix Voyix Commerce Platform Item Price Structure
  property_count: 6
  slug: ncr-voyix-commerce-platform-item-price-structure
- name: NCR Voyix Voyix Commerce Platform Item Structure
  property_count: 7
  slug: ncr-voyix-commerce-platform-item-structure
- name: NCR Voyix Voyix Commerce Platform Localized Text Structure
  property_count: 1
  slug: ncr-voyix-commerce-platform-localized-text-structure
- name: NCR Voyix Voyix Commerce Platform Login Request Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-login-request-structure
- name: NCR Voyix Voyix Commerce Platform Order Input Structure
  property_count: 4
  slug: ncr-voyix-commerce-platform-order-input-structure
- name: NCR Voyix Voyix Commerce Platform Order Line Structure
  property_count: 3
  slug: ncr-voyix-commerce-platform-order-line-structure
- name: NCR Voyix Voyix Commerce Platform Order Search Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-order-search-structure
- name: NCR Voyix Voyix Commerce Platform Order Structure
  property_count: 6
  slug: ncr-voyix-commerce-platform-order-structure
- name: NCR Voyix Voyix Commerce Platform Product Id Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-product-id-structure
- name: NCR Voyix Voyix Commerce Platform Quantity Structure
  property_count: 3
  slug: ncr-voyix-commerce-platform-quantity-structure
- name: NCR Voyix Voyix Commerce Platform Site Input Structure
  property_count: 8
  slug: ncr-voyix-commerce-platform-site-input-structure
- name: NCR Voyix Voyix Commerce Platform Site Search Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-site-search-structure
- name: NCR Voyix Voyix Commerce Platform Site Structure
  property_count: 9
  slug: ncr-voyix-commerce-platform-site-structure
- name: NCR Voyix Voyix Commerce Platform Status Structure
  property_count: 0
  slug: ncr-voyix-commerce-platform-status-structure
- name: NCR Voyix Voyix Commerce Platform Token Response Structure
  property_count: 2
  slug: ncr-voyix-commerce-platform-token-response-structure
- name: NCR Voyix Voyix Commerce Platform User Input Structure
  property_count: 4
  slug: ncr-voyix-commerce-platform-user-input-structure
- name: NCR Voyix Voyix Commerce Platform User Profile Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-user-profile-structure
- name: NCR Voyix Voyix Commerce Platform User Structure
  property_count: 5
  slug: ncr-voyix-commerce-platform-user-structure
jsonld:
- class_count: 25
  name: Ncr Context
  property_count: 61
  slug: ncr-context
- class_count: 29
  name: Ncr Voyix Commerce Platform Context
  property_count: 65
  slug: ncr-voyix-commerce-platform-context
layout: provider
modified: '2026-10-06'
name: NCR Voyix
nav: Providers
network: true
overview: 'NCR Voyix is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including NCR Catalog API, NCR Category API, NCR Order API, and 5 more. Tagged areas include Restaurant, Retail, Banking, Point-of-Sale, and Commerce.


  The NCR Voyix catalog on APIs.io includes 2 JSON-LD contexts and 4 Spectral governance rulesets.


  NCR Voyix''s developer surface includes support, engineering blog, authentication, documentation, and 36 more developer resources.'
plans:
- name: NCR Voyix Plans Pricing
  plan_count: 2
  slug: ncr-plans-pricing
press:
- date: ''
  title: NCR Voyix maintains global leadership in self‑checkout shipments, per Datos Insights | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/ncr-voyix-maintains-global-leadership-in-self-checkout-shipments-according-to-datos-insights
- date: ''
  title: NCR Voyix Recognized as a Leader in IDC MarketScape Report | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/ncr-voyix-recognized-as-a-leader-in-idc-marketscape-report-for-retail-fuel-and-convenience
- date: ''
  title: Parker’s Kitchen enhances customer experience with NCR Voyix self‑checkout | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/parkers-kitchen-continues-to-elevate-the-customer-experience-with-ncr-voyix-self-checkout-technology
- date: ''
  title: Yogurtland selects NCR Voyix to power next‑generation technology ecosystem | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/yogurtland-selects-ncr-voyix-to-power-its-next-generation-technology-ecosystem
- date: ''
  title: NCR Voyix strengthens payments capabilities through Worldpay processing agreement | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/ncr-voyix-strengthens-payments-offering-through-processing-agreement-with-worldpay
- date: ''
  title: NCR Voyix to Present at the ICR Conference | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/ncr-voyix-to-present-at-the-icr-conference
- date: ''
  title: Stater Bros. Markets Signs New Agreement with NCR Voyix to Modernize POS and Payments on the Voyix Commerce Platform | NCR Voyix
  url: https://collections.ncrvoyix.com/newsroom/stater-bros-markets-signs-new-agreement-with-ncr-voyix-to-modernize-pos-and-payments-on-the-voyix-commerce-platform
- date: ''
  title: NCR Voyix Unveils AI-Accelerated Suite of Applications on ...
  url: https://investor.ncrvoyix.com/news-releases/news-release-details/ncr-voyix-unveils-ai-accelerated-suite-applications-voyix/
random_paper: 3
rate_limits:
- limit_count: 2
  name: NCR Voyix Rate Limits
  slug: ncr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NCR Voyix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ncr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: NCR Voyix API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 6
  slug: ncr-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: NCR Voyix API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: ncr-spectral-rules
- authorship: unmarked
  effective_rule_count: 37
  extends: []
  name: NCR Voyix — voyix commerce platform rules
  rule_count: 37
  severity_counts:
    error: 11
    hint: 0
    info: 8
    warn: 18
  slug: ncr-voyix-commerce-platform-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.52
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 18.9
    developer_ergonomics: 33.1
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/ncr/ncr-2026-06-20T190112.png
security:
- kind: authentication
  name: NCR Voyix Authentication
  slug: ncr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NCR Voyix Domain Security
  slug: ncr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: ncr-create-and-retrieve-site
  slug: ncr-create-and-retrieve-site
  url: https://artifacts.apis.io/ncr/skills/ncr-create-and-retrieve-site.md
- name: ncr-create-full-catalog-item
  slug: ncr-create-full-catalog-item
  url: https://artifacts.apis.io/ncr/skills/ncr-create-full-catalog-item.md
- name: ncr-order-create-and-retrieve
  slug: ncr-order-create-and-retrieve
  url: https://artifacts.apis.io/ncr/skills/ncr-order-create-and-retrieve.md
- name: ncr-provisioning-create-update-user
  slug: ncr-provisioning-create-update-user
  url: https://artifacts.apis.io/ncr/skills/ncr-provisioning-create-update-user.md
- name: ncr-selling-create-cart-and-add-items
  slug: ncr-selling-create-cart-and-add-items
  url: https://artifacts.apis.io/ncr/skills/ncr-selling-create-cart-and-add-items.md
slug: ncr
tags:
- Restaurant
- Retail
- Banking
- Point-of-Sale
- Commerce
- Fortune 500
- Hospitality
- NCR
website: https://www.ncrvoyix.com/
---
