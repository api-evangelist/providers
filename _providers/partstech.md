---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: 'A valid JSON Web Token (JWT) is required to access API methods. A JWT access token must be included in the authorization header of each request in the following Bearer schema: ``` Authorization: Beare'
  name: PartsTech Auth API
  phrasing_intents:
  - id: getAcessToken
    intent: Get an access token
    question: How do I get an access token to call the PartsTech API?
  - id: refreshAccessToken
    intent: Refresh an access token
    question: Can I refresh an expired access token with its refresh token?
  phrasing_ops: 2
  slug: partstech-auth-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Easy Registration & Auto-Connect API
  name: PartsTech Auto Connect API
  phrasing_intents:
  - id: attemptAutoConnect
    intent: Create a shop auto-connect form
    question: How do I let a shop auto-sign up with PartsTech?
  - id: connectionCallback
    intent: Receive a shop's connection details
    question: Where does a shop's username and API key come after auto-connect?
  phrasing_ops: 2
  slug: partstech-auto-connect-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Brands
  name: PartsTech Brands API
  phrasing_intents:
  - id: getBrands
    intent: Search or list brands
    question: Which brands are available in the PartsTech catalog?
  - id: getBrand
    intent: Get a brand by ID
    question: How do I look up one brand's details from its brand ID?
  phrasing_ops: 2
  slug: partstech-brands-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Callback
  name: PartsTech Callback Cart API
  phrasing_intents:
  - id: postOurCallback
    intent: Send cart quote or order data to the partner
    question: How does PartsTech notify my app when a user clicks Submit Quote or Buy Now?
  - id: postTireQuoteCallback
    intent: Send tire orders with itemized quote
    question: Can I receive itemized tire quote data back when a user submits a tire order?
  phrasing_ops: 2
  slug: partstech-callback-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Custom Cart
  name: PartsTech Custom Cart API
  phrasing_intents:
  - id: customCartCreate
    intent: Create a custom punchout cart
    question: How do I start a new punchout session and add items to a custom cart?
  - id: submitItems
    intent: Order items from a custom cart
    question: How do I place orders for items in my custom cart?
  - id: checkItemsAvailability
    intent: Check pricing and availability of custom cart items
    question: Has the price changed or an item gone out of stock since I quoted it?
  phrasing_ops: 3
  slug: partstech-custom-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: EX Permissions
  name: PartsTech Ex Permissions API
  phrasing_intents:
  - id: getPartnerExProfile
    intent: Get my partner EX profile and permissions
    question: What type of EX profile do I have, and which permissions does it grant?
  - id: bathGetShopExPermissions
    intent: Get EX permissions for several shops at once
    question: Can I fetch the EX permissions for a batch of shops in one request?
  - id: GetShopExPermissions
    intent: Get a shop's EX permissions
    question: What EX permissions does one shop have?
  - id: updateShopExPermissions
    intent: Update a shop's EX permissions
    question: Can I change the EX permissions for a shop?
  phrasing_ops: 4
  slug: partstech-ex-permissions-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Jobs
  name: PartsTech Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List popular and custom jobs
    question: What jobs are popular in the PartsTech taxonomy?
  phrasing_ops: 1
  slug: partstech-jobs-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Local inventory
  name: PartsTech Local Inventory API
  phrasing_intents:
  - id: replaceLocalInventory
    intent: Replace local inventory
    question: How do I replace my local inventory with a new one?
  - id: updateLocalInventory
    intent: Update local inventory
    question: How do I push changes to my local inventory?
  - id: localInventoryMappingReportSummary
    intent: Summarize local inventory mapping
    question: How many local inventory items are mapped versus unmapped?
  - id: localInventoryMappingReportDetails
    intent: List local inventory mapping errors
    question: Which local inventory items have mapping errors?
  - id: localInventorySearch
    intent: Search local inventory parts
    question: How do I search local inventory by part number?
  phrasing_ops: 5
  slug: partstech-local-inventory-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Vehicles
  name: PartsTech Mitchell1 API
  phrasing_intents:
  - id: GetMitchell1VehicleId
    intent: Get a vehicle ID for Mitchell1 labor info
    question: How do I get the Mitchell1 vehicle ID for labor information?
  phrasing_ops: 1
  slug: partstech-mitchell1-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Labor
  name: PartsTech Mitchell1 Labor API
  phrasing_intents:
  - id: GetGroups
    intent: List Mitchell1 labor groups
    question: Which labor groups does Mitchell1 offer for a vehicle?
  - id: GetSubGroups
    intent: List labor subgroups in a group
    question: What subgroups are in a Mitchell1 labor group?
  - id: GetProceduresSummary
    intent: List labor procedures in a subgroup
    question: Which labor procedures are in a Mitchell1 labor subgroup?
  - id: SearchProceduresSummary
    intent: Search labor procedures by keyword
    question: Can I search Mitchell1 labor procedures by keyword?
  - id: GetProcedure
    intent: Get labor details for a procedure
    question: What labor hours and details does a Mitchell1 procedure have?
  phrasing_ops: 5
  slug: partstech-mitchell1-labor-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Fluids
  name: PartsTech Motor Fluids API
  phrasing_intents:
  - id: fluidsSummary
    intent: Get fluid capacities for a vehicle
    question: What fluid capacities does a given vehicle need?
  - id: fluidsDetails
    intent: Get fluid details for an application ID
    question: What fluid capacities apply to a specific application ID?
  phrasing_ops: 2
  slug: partstech-motor-fluids-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Labor
  name: PartsTech Motor Labor API
  phrasing_intents:
  - id: getLabor
    intent: Look up labor groups or labor operations
    question: How do I look up labor rates for a vehicle?
  - id: getLaborDetails
    intent: Get details for a labor operation
    question: What does a specific labor operation include?
  phrasing_ops: 2
  slug: partstech-motor-labor-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Maintenance Schedules
  name: PartsTech Motor Maintenance Schedules API
  phrasing_intents:
  - id: maintenanceSchedulesIndicators
    intent: List maintenance schedule indicators
    question: Which service indicators match a maintenance schedule for a given severity?
  - id: maintenanceSchedulesDetailsByIndicator
    intent: Get maintenance schedule details for an indicator
    question: What maintenance schedule details apply to a specific indicator name?
  - id: maintenanceSchedulesIntervals
    intent: List maintenance schedule intervals
    question: What service intervals are in a maintenance schedule for a severity?
  - id: maintenanceSchedulesDetailsByInterval
    intent: Get maintenance schedule details for an interval value
    question: What maintenance schedule details apply to a specific interval value?
  - id: maintenanceSchedulesDetails
    intent: Get maintenance schedule details for an application
    question: What maintenance schedule details apply to a given application ID?
  phrasing_ops: 5
  slug: partstech-motor-maintenance-schedules-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Specifications
  name: PartsTech Motor Specifications API
  phrasing_intents:
  - id: contentSilos
    intent: List content silos for a vehicle
    question: Which content silos exist for a given vehicle?
  - id: specificationsSummary
    intent: Get specifications for a content silo
    question: What specifications are available for a content silo?
  - id: specificationsDetails
    intent: Get a specification by application ID
    question: What does a specific application ID cover?
  phrasing_ops: 3
  slug: partstech-motor-specifications-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Orders
  name: PartsTech Orders API
  phrasing_intents:
  - id: getOrders
    intent: Search orders
    question: Which orders were shipped on a given date?
  - id: getOrder
    intent: Get an order
    question: How do I look up one order by its ID?
  phrasing_ops: 2
  slug: partstech-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Orders methods
  name: PartsTech Partner Orders API
  phrasing_intents:
  - id: getOrdersByPartner
    intent: Search partner orders
    question: Which orders did a shop or user place?
  - id: getOrderByPartner
    intent: Get a partner order
    question: What are the details of one partner order?
  phrasing_ops: 2
  slug: partstech-partner-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Parts
  name: PartsTech Parts API
  phrasing_intents:
  - id: getPart
    intent: Get a part by ID
    question: How do I look up a part's details by its ID?
  - id: getPartWithRequestBody
    intent: Get a part with search parameters
    question: How do I fetch a part's details when I have a search request body?
  - id: getPartInterchanges
    intent: List a part's interchange parts
    question: Which other parts interchange with a given part?
  - id: validateFitmentForPart
    intent: Check a part fits a vehicle
    question: How do I check whether a part fits a specific vehicle?
  phrasing_ops: 4
  slug: partstech-parts-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Product Characteristics Database
  name: PartsTech Pcdb API
  phrasing_intents:
  - id: getCategories
    intent: List part categories
    question: What part categories exist in the taxonomy?
  - id: GetPartTaxonomyByCategoryId
    intent: Get a category's subcategory and part type tree
    question: How do I see the subcategories and part types under one category?
  - id: getSubcategories
    intent: List part subcategories
    question: What subcategories sit under a category?
  - id: getPartTypes
    intent: List part types
    question: What part types are available for a category?
  - id: getPartType
    intent: Get a part type
    question: What are the details of one part type?
  - id: getPartTypeAttributes
    intent: Get a part type's attributes
    question: Which attributes does a part type require?
  phrasing_ops: 6
  slug: partstech-pcdb-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Cart with Punchout
  name: PartsTech Punchout Cart API
  phrasing_intents:
  - id: createCart
    intent: Create a punchout cart from orders
    question: How do I start a punchout session and add parts to a cart from my orders?
  - id: updateCart
    intent: Update quantities in a punchout cart
    question: How do I sync the cart quantity with my work order?
  - id: addPartToCart
    intent: Add a part to a punchout cart
    question: How do I add a part to a punchout cart?
  - id: removeItemsFromCart
    intent: Remove parts from a punchout cart
    question: How do I remove parts from a punchout cart?
  phrasing_ops: 4
  slug: partstech-punchout-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Punchout Orders
  name: PartsTech Punchout Orders API
  phrasing_intents:
  - id: getPunchoutOrders
    intent: Get orders placed in a punchout session
    question: Which orders were placed during a given punchout session?
  phrasing_ops: 1
  slug: partstech-punchout-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Quote Methods
  name: PartsTech Punchout Quote API
  phrasing_intents:
  - id: createQuote
    intent: Create a punchout quote
    question: How do I create a punchout session so procurement users can buy parts?
  - id: updateQuote
    intent: Change a punchout session's search or URLs
    question: Can I change the vehicle or search parameters on an existing punchout session?
  - id: getQuoteInformation
    intent: Get a punchout session's redirect URL
    question: Where do I send a user to open their punchout session?
  - id: createStockOrderQuote
    intent: Start a stock order punchout session
    question: How do I start a punchout session for a stock order of specific parts?
  phrasing_ops: 4
  slug: partstech-punchout-quote-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Quoting
  name: PartsTech Quoting API
  phrasing_intents:
  - id: requestQuote
    intent: Request a quote for a part
    question: How do I get a price quote for a part by its number?
  - id: lineCardSearch
    intent: Search parts by store line card
    question: Can I search a store's line card for a part by number?
  phrasing_ops: 2
  slug: partstech-quoting-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Search
  name: PartsTech Search API
  phrasing_intents:
  - id: searchParts
    intent: Search the parts catalog
    question: How do I search for a part by part number?
  phrasing_ops: 1
  slug: partstech-search-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Cart by Session
  name: PartsTech Session Cart API
  phrasing_intents:
  - id: submitCart
    intent: Order all parts in a punchout cart
    question: How do I place orders for every part in a punchout session?
  - id: getCart
    intent: Get the current cart for a punchout session
    question: What parts are in a punchout session's cart right now?
  - id: checkCartAvailability
    intent: Check real-time pricing and availability for a cart
    question: Did any cart items go out of stock or change price since quoting?
  phrasing_ops: 3
  slug: partstech-session-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Shop
  name: PartsTech Shop API
  phrasing_intents:
  - id: getProfileShop
    intent: Get my shop's profile
    question: What shop information is stored for my account?
  - id: updateProfileShop
    intent: Update my shop's profile
    question: How do I change my shop's name or phone number?
  - id: updateShippingAddress
    intent: Update my shop's shipping address
    question: How do I set the shipping address for my shop?
  - id: updateBillingAddress
    intent: Update my shop's billing address
    question: How do I change the billing address on my shop?
  phrasing_ops: 4
  slug: partstech-shop-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Shop methods
  name: PartsTech Shops API
  phrasing_intents:
  - id: searchShops
    intent: Search shops by name, username or email
    question: Which shops match a name, username or email?
  - id: getShopById
    intent: Get a shop
    question: How do I look up a shop by its ID?
  phrasing_ops: 2
  slug: partstech-shops-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Supplier Preferences
  name: PartsTech Supplier Preferences API
  phrasing_intents:
  - id: getSupplierPreferences
    intent: List preferred suppliers
    question: Which suppliers do I prefer for my shop?
  - id: addSupplierPreference
    intent: Add a supplier preference
    question: How do I add a supplier to my preferred list?
  - id: updateSupplierPreference
    intent: Update a supplier preference
    question: Can I change the priority of an existing supplier preference?
  - id: removeSupplierPreference
    intent: Remove a supplier preference
    question: How do I remove a supplier from my preferences?
  - id: getTireSupplierPreferences
    intent: View my tire supplier preferences
    question: Which tire suppliers do I currently show as my preferred suppliers?
  phrasing_ops: 5
  slug: partstech-supplier-preferences-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Supplier methods
  name: PartsTech Suppliers API
  phrasing_intents:
  - id: searchSuppliers
    intent: List suppliers available to me
    question: Which suppliers can I see in PartsTech?
  - id: getSupplier
    intent: Get a supplier
    question: What details are stored for one supplier?
  - id: searchStores
    intent: Find stores near a location
    question: Which stores are near a given zip code?
  - id: getStore
    intent: Get a store
    question: What details are stored for one store?
  phrasing_ops: 4
  slug: partstech-suppliers-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Tires
  name: PartsTech Tires API
  phrasing_intents:
  - id: tireSizes
    intent: List tire sizes
    question: What tire sizes are available for a given width, height and rim?
  - id: tiresSizesByVehicle
    intent: List tire sizes for a vehicle
    question: What tire sizes fit a particular vehicle?
  phrasing_ops: 2
  slug: partstech-tires-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: User Methods
  name: PartsTech User API
  phrasing_intents:
  - id: profile
    intent: Get my user profile
    question: What name and email are on my PartsTech account?
  - id: updateProfile
    intent: Update my user profile
    question: How do I change my first name?
  - id: resetPassword
    intent: Reset my password
    question: How do I reset my password?
  phrasing_ops: 3
  slug: partstech-user-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Users methods
  name: PartsTech Users API
  phrasing_intents:
  - id: searchUsers
    intent: Find users by email or last name
    question: How do I find a user by email address?
  - id: registerUser
    intent: Register a new user
    question: How do I register a new user?
  - id: getUserByUsername
    intent: Get a user by username
    question: How do I look up a user by username?
  phrasing_ops: 3
  slug: partstech-users-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Vehicle Configuration Database
  name: PartsTech Vcdb API
  phrasing_intents:
  - id: getVehicleByVin
    intent: Look up a vehicle by VIN
    question: What year, make and model does a given VIN belong to?
  - id: getVehicle
    intent: Get a vehicle by vehicle ID
    question: How do I fetch a vehicle record using its PartsTech vehicle ID?
  - id: listVehicles
    intent: List vehicles matching filters
    question: Which vehicles are available for a given year and make?
  - id: getYears
    intent: List years a vehicle model is available
    question: In which years was a particular model built?
  - id: getMakes
    intent: List vehicle makes
    question: What vehicle makes are available?
  - id: getModels
    intent: List models of a make
    question: Which models does a particular make offer?
  - id: getSubmodels
    intent: List submodels of a model
    question: What submodels exist for a given model?
  - id: getEngines
    intent: List engines for a vehicle
    question: What engines are available for a given model?
  phrasing_ops: 8
  slug: partstech-vcdb-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: VIN Methods
  name: PartsTech Vin API
  phrasing_intents:
  - id: decodeVin
    intent: Decode a VIN into a vehicle
    question: How do I get a vehicle's make, model and year from its VIN?
  - id: decodePlate
    intent: Decode a license plate into VINs
    question: Which vehicles match a license plate and state?
  phrasing_ops: 2
  slug: partstech-vin-api
artifact_total: 45
asyncapis:
- description: ''
  name: Partstech Webhooks
  slug: partstech-webhooks
common:
- group: other
  href: https://artifacts.apis.io/partstech/capabilities/partstech-capability-edges.yml
  title: PartsTech Business Capability Map
  type: CapabilityMap
  url: capabilities/partstech-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/partstech/overlays/partstech-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/partstech-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/partstech/mcp/partstech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/partstech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partstech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://partstech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.partstech.com/openapi.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.partstech.com/openapi.yaml
- group: operate
  title: ''
  type: Support
  url: https://partstech.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://partstech.my.site.com/help/s/
- group: start
  title: ''
  type: GettingStarted
  url: https://partstech.my.site.com/help/s/article/Getting-Started-With-Partstech
- group: company
  title: ''
  type: Blog
  url: https://partstech.com/resource/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/partstech
- group: commercial
  title: ''
  type: Pricing
  url: https://partstech.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.partstech.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.partstech.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partstech.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partstech.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/partstech/plans/partstech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partstech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/partstech/rate-limits/partstech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/partstech-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/partstech/packages/partstech-packages.yml
  title: ''
  type: Packages
  url: packages/partstech-packages.yml
- group: agent
  href: https://artifacts.apis.io/partstech/llms/partstech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partstech-llms.txt
- group: auth
  href: https://artifacts.apis.io/partstech/security/partstech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partstech-domain-security.yml
- group: start
  href: https://artifacts.apis.io/partstech/sandbox/partstech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/partstech-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/partstech/terms/partstech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/partstech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/partstech/privacy/partstech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partstech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/partstech/eligibility/partstech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/partstech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/partstech/ai-preferences/partstech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/partstech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/partstech/data-license/partstech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/partstech-data-license.yml
created: '2026-08-26'
description: PartsTech is a web-based automotive parts and tire procurement platform for repair shops, tire shops and dealers, connecting more than 30,000 shops to 300+ aftermarket parts and tire suppliers across 30,000+ distribution locations through a single search, quote and ordering workflow. Founded by Greg Kirber and Erik St. Pierre and acquired by OEConnection (OEC) in 2025, PartsTech pairs its shop-facing web application with a partner-facing REST API — the PartsTech External API — used by 35+ shop management systems (SMS), point-of-sale and estimating vendors to embed parts search, VIN and license plate decoding, ACES/PCdb/VCdb taxonomy lookups, live wholesale pricing and availability, punchout carts, quoting, tire search, MOTOR and Mitchell 1 labor/maintenance content, order history and local inventory into their own software.
finops:
- has_sources: true
  method: derived
  name: PartsTech Finops
  primary_unit: subscription
  service_category: ''
  slug: partstech-finops
  template: false
image: https://partstech.com/wp-content/uploads/2024/04/partstech-fb-logo.jpg
layout: provider
modified: '2026-08-26'
name: PartsTech
nav: Providers
network: true
overview: 'PartsTech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Auth API, Auto Connect API, Brands API, and 30 more. Tagged areas include Company, Automotive, Auto Parts, Parts Procurement, and Tires.


  The PartsTech catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PartsTech''s developer surface includes documentation, API reference, support, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: PartsTech Plans Pricing
  plan_count: 3
  slug: partstech-plans-pricing
- name: PartsTech Price Estimates
  plan_count: 0
  slug: partstech-price-estimates
random_paper: 14
rate_limits:
- limit_count: 4
  name: PartsTech Rate Limits
  slug: partstech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PartsTech API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: partstech-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.94
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 54.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/partstech/partstech-2026-09-02T150917.png
security:
- kind: authentication
  name: PartsTech Authentication
  slug: partstech-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PartsTech Domain Security
  slug: partstech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: partstech-labor-and-maintenance
  slug: partstech-labor-and-maintenance
  url: https://artifacts.apis.io/partstech/skills/partstech-labor-and-maintenance.md
- name: partstech-quote-and-order
  slug: partstech-quote-and-order
  url: https://artifacts.apis.io/partstech/skills/partstech-quote-and-order.md
- name: partstech-tire-quoting
  slug: partstech-tire-quoting
  url: https://artifacts.apis.io/partstech/skills/partstech-tire-quoting.md
- name: partstech-vehicle-to-parts
  slug: partstech-vehicle-to-parts
  url: https://artifacts.apis.io/partstech/skills/partstech-vehicle-to-parts.md
slug: partstech
tags:
- Company
- Automotive
- Auto Parts
- Parts Procurement
- Tires
- E-Commerce
- Ordering
- Catalog
- Vehicle Data
- VIN Decoding
- Shop Management
- Punchout
- Marketplace
- Supply Chain
website: https://partstech.com/
---
