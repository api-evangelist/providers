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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Lunchbox Agentic Access
  operation_count: 102
  slug: lunchbox-agentic-access
  summary_line: 102 operations · 52 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Guest account registration, authentication, and profile management.
  name: Lunchbox Customer API
  phrasing_intents:
  - id: loginCustomer
    intent: Log in a customer
    question: How do I log a customer in with their username and password?
  - id: registerCustomer
    intent: Register a new customer
    question: How do I sign up a new customer with an email and password?
  - id: logoutCustomer
    intent: Log out the current customer
    question: How do I log a customer out of their account?
  - id: loginGuest
    intent: Log in as a guest
    question: Can a guest order without logging in?
  - id: loginByForeignAuth
    intent: Log in with a foreign auth provider
    question: Can a customer sign in with their social or third-party account?
  - id: customerPassword
    intent: Request or reset a customer password
    question: How do I request a password reset for a customer?
  - id: sendVerifyPhone
    intent: Send a phone verification code
    question: How do I send a verification code to a customer's phone?
  - id: verifyPhone
    intent: Verify a customer's phone number
    question: How do I confirm a customer's phone number with the code they received?
  phrasing_ops: 39
  slug: lunchbox-customer-api
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Reference data such as contact, countries, and states.
  name: Lunchbox Misc API
  phrasing_intents:
  - id: getContact
    intent: Get my contact info
    question: What contact details are on file for my Lunchbox account?
  - id: submitContact
    intent: Send a contact message
    question: How do I send a message to Lunchbox support?
  - id: listCountries
    intent: List countries
    question: Which countries does Lunchbox support?
  - id: listStates
    intent: List states
    question: Which US states are in the Lunchbox state list?
  phrasing_ops: 4
  slug: lunchbox-misc-api
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Order creation, item management, discounts, payments, and group orders.
  name: Lunchbox Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a new lunch order
    question: How do I place a new lunch order for a customer?
  - id: getOrder
    intent: Get an order
    question: What items are in a particular lunch order?
  - id: updateOrder
    intent: Update an order
    question: Can I change an order after it's placed?
  - id: deleteOrder
    intent: Delete an order
    question: How do I cancel an order?
  - id: addOrderItem
    intent: Add items to an order
    question: How do I add a sandwich to an order?
  - id: deleteOrderItem
    intent: Remove an item from an order
    question: How do I take an item off an order?
  - id: applyDiscount
    intent: Apply a discount to an order
    question: How do I apply a discount to a lunch order?
  - id: removeDiscount
    intent: Remove a discount from an order
    question: How do I take a discount off an order?
  phrasing_ops: 30
  slug: lunchbox-orders-api
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Configure store service types.
  name: Lunchbox Service Types API
  phrasing_intents:
  - id: updateServiceTypeConfig
    intent: Update a store's service type configuration
    question: How do I change the base prep time for a service type at a store?
  phrasing_ops: 1
  slug: lunchbox-service-types-api
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Store configuration, hours, menus, and discounts.
  name: Lunchbox Stores API
  phrasing_intents:
  - id: getChainConfiguration
    intent: Get the chain-wide store configuration
    question: What are the chain-wide settings for all stores?
  - id: getStore
    intent: Get one store's information
    question: How do I look up a single store's details?
  - id: getStoreHours
    intent: Get a store's hours
    question: What are the hours for a specific store?
  - id: getStorePaymentMethods
    intent: List a store's payment methods
    question: Which payment methods does a store accept?
  - id: getStoreDeliveryInfo
    intent: Get a store's delivery info
    question: What delivery options does a store offer?
  - id: getStoreMenus
    intent: List a store's menus
    question: Which menus does a store have?
  - id: getMenuCategories
    intent: List categories in a store menu
    question: What categories make up a store's menu?
  - id: getCategoryItems
    intent: List items in a menu category
    question: Which items are in a category of a store's menu?
  phrasing_ops: 20
  slug: lunchbox-stores-api
- baseURL: https://{chain_name}.lunchbox.io/api/v2
  baseurl_source: declared
  description: Create, search, retrieve, update, validate, confirm, refund, and adjust loyalty user wallets.
  name: Lunchbox User Wallet API
  phrasing_intents:
  - id: createUserWallet
    intent: Create a loyalty wallet for a customer
    question: How do I create a loyalty wallet for a new customer?
  - id: searchUserWallets
    intent: Find loyalty wallets by email
    question: Which loyalty wallets belong to a given email address?
  - id: getUserWallet
    intent: Get a loyalty wallet
    question: What is the current balance of a loyalty wallet?
  - id: updateUserWallet
    intent: Update a loyalty wallet's contact details
    question: Can I change a loyalty wallet holder's phone number?
  - id: confirmUserWallet
    intent: Confirm a loyalty wallet transaction
    question: How do I confirm a loyalty transaction once it's been validated?
  - id: validateUserWallet
    intent: Validate a loyalty wallet transaction
    question: How do I check a loyalty transaction before confirming it?
  - id: refundUserWallet
    intent: Refund a loyalty wallet transaction
    question: How do I refund a loyalty transaction?
  - id: adjustUserWallet
    intent: Adjust a loyalty wallet balance
    question: Can I add or remove loyalty points from a wallet?
  phrasing_ops: 8
  slug: lunchbox-user-wallet-api
artifact_total: 127
collections:
- collection_type: open
  name: Lunchbox Core API
  slug: open-lunchbox-core
- collection_type: open
  name: Lunchbox Core Customer API
  slug: open-lunchbox-customer-api
- collection_type: open
  name: Lunchbox Loyalty API
  slug: open-lunchbox-loyalty
- collection_type: open
  name: Lunchbox Management API
  slug: open-lunchbox-management
- collection_type: open
  name: Lunchbox Core Customer Misc API
  slug: open-lunchbox-misc-api
- collection_type: open
  name: Lunchbox Core Customer Orders API
  slug: open-lunchbox-orders-api
- collection_type: open
  name: Lunchbox POS API
  slug: open-lunchbox-pos
- collection_type: open
  name: Lunchbox Core Customer Service Types API
  slug: open-lunchbox-service-types-api
- collection_type: open
  name: Lunchbox Core Customer Stores API
  slug: open-lunchbox-stores-api
- collection_type: open
  name: Lunchbox Core Customer User Wallet API
  slug: open-lunchbox-user-wallet-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lunchbox/overview
- group: company
  title: ''
  type: Blog
  url: https://lunchbox.io/press
- group: other
  href: https://artifacts.apis.io/lunchbox/capabilities/lunchbox-capability-edges.yml
  title: Lunchbox Business Capability Map
  type: CapabilityMap
  url: capabilities/lunchbox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lunchbox/agentic-access/lunchbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lunchbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lunchbox/security/lunchbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunchbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lunchbox/authentication/lunchbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lunchbox-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lunchbox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lunchbox.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lunchbox.io/
- group: operate
  title: ''
  type: Support
  url: https://support.lunchbox.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lunchboxinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lunchboxtechnologies
- group: commercial
  title: ''
  type: Pricing
  url: https://lunchbox.io/service-fees
- group: operate
  title: ''
  type: StatusPage
  url: https://lunchbox.instatus.com
- group: commercial
  href: https://artifacts.apis.io/lunchbox/plans/lunchbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lunchbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lunchbox/rate-limits/lunchbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lunchbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lunchbox/finops/lunchbox-finops.yml
  title: ''
  type: FinOps
  url: finops/lunchbox-finops.yml
- group: design
  href: https://artifacts.apis.io/lunchbox/vocabulary/lunchbox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lunchbox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lunchbox/rules/lunchbox-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lunchbox-spectral-rules.yml
created: '2026-06-02'
description: Lunchbox is a digital ordering and guest engagement platform for enterprise restaurant chains and ghost kitchens, offering online ordering, catering, loyalty, marketing CRM, order aggregation, and call center tooling across thousands of locations. For technology partners, Lunchbox provides an Open API that connects a restaurant's tech stack to its ecosystem, exposing location and menu data, guest account management, and order injection into the POS. The Open API supports last-mile delivery webhooks, menu consumption for digital boards and kiosks, and third-party marketplace integrations, and is documented on a dedicated developer portal at docs.lunchbox.io.
examples:
- key_count: 2
  name: Core Add Items Request Example
  slug: core-add-items-request-example
- key_count: 11
  name: Core Address Example
  slug: core-address-example
- key_count: 2
  name: Core Auth Session Example
  slug: core-auth-session-example
- key_count: 6
  name: Core Charges Example
  slug: core-charges-example
- key_count: 12
  name: Core Customer Example
  slug: core-customer-example
- key_count: 2
  name: Core Login Request Example
  slug: core-login-request-example
- key_count: 3
  name: Core Menu Example
  slug: core-menu-example
- key_count: 7
  name: Core Menu Item Example
  slug: core-menu-item-example
- key_count: 4
  name: Core New Order Request Example
  slug: core-new-order-request-example
- key_count: 7
  name: Core Order Child Item Example
  slug: core-order-child-item-example
- key_count: 10
  name: Core Order Example
  slug: core-order-example
- key_count: 8
  name: Core Order Item Example
  slug: core-order-item-example
- key_count: 8
  name: Core Registration Request Example
  slug: core-registration-request-example
- key_count: 11
  name: Core Store Example
  slug: core-store-example
- key_count: 5
  name: Loyalty User Wallet Create Example
  slug: loyalty-user-wallet-create-example
- key_count: 15
  name: Loyalty User Wallet Example
  slug: loyalty-user-wallet-example
- key_count: 4
  name: Loyalty User Wallet Update Example
  slug: loyalty-user-wallet-update-example
- key_count: 1
  name: Loyalty Wallet Reward Example
  slug: loyalty-wallet-reward-example
- key_count: 8
  name: Management Managed Order Summary Example
  slug: management-managed-order-summary-example
- key_count: 4
  name: Management Managed Store Example
  slug: management-managed-store-example
- key_count: 12
  name: Management Managed Store Summary Example
  slug: management-managed-store-summary-example
- key_count: 4
  name: Management Order Page Example
  slug: management-order-page-example
- key_count: 10
  name: Management Service Type Config Example
  slug: management-service-type-config-example
- key_count: 4
  name: Management Store Page Example
  slug: management-store-page-example
- key_count: 3
  name: Pos Order Update Event Example
  slug: pos-order-update-event-example
- key_count: 11
  name: Pos Pos Contact Example
  slug: pos-pos-contact-example
- key_count: 3
  name: Pos Pos Hours Example
  slug: pos-pos-hours-example
- key_count: 1
  name: Pos Pos Location Example
  slug: pos-pos-location-example
- key_count: 3
  name: Pos Pos Order Ack Example
  slug: pos-pos-order-ack-example
- key_count: 9
  name: Pos Pos Order Example
  slug: pos-pos-order-example
- key_count: 10
  name: Pos Pos Order Location Example
  slug: pos-pos-order-location-example
- key_count: 5
  name: Pos Pos Store Example
  slug: pos-pos-store-example
- key_count: 2
  name: Pos Store Update Event Example
  slug: pos-store-update-event-example
finops:
- has_sources: true
  method: generated
  name: Lunchbox Finops
  primary_unit: ''
  service_category: Restaurant Commerce
  slug: lunchbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lunchbox.png
json_schemas:
- name: AddItemsRequest
  property_count: 2
  slug: core-add-items-request
- name: Address
  property_count: 11
  slug: core-address
- name: AuthSession
  property_count: 2
  slug: core-auth-session
- name: Charges
  property_count: 6
  slug: core-charges
- name: Customer
  property_count: 12
  slug: core-customer
- name: LoginRequest
  property_count: 2
  slug: core-login-request
- name: MenuItem
  property_count: 7
  slug: core-menu-item
- name: Menu
  property_count: 3
  slug: core-menu
- name: NewOrderRequest
  property_count: 4
  slug: core-new-order-request
- name: OrderChildItem
  property_count: 7
  slug: core-order-child-item
- name: OrderItem
  property_count: 8
  slug: core-order-item
- name: Order
  property_count: 10
  slug: core-order
- name: RegistrationRequest
  property_count: 8
  slug: core-registration-request
- name: Store
  property_count: 11
  slug: core-store
- name: UserWalletCreate
  property_count: 5
  slug: loyalty-user-wallet-create
- name: UserWallet
  property_count: 15
  slug: loyalty-user-wallet
- name: UserWalletUpdate
  property_count: 4
  slug: loyalty-user-wallet-update
- name: WalletReward
  property_count: 1
  slug: loyalty-wallet-reward
- name: ManagedOrderSummary
  property_count: 8
  slug: management-managed-order-summary
- name: ManagedStore
  property_count: 4
  slug: management-managed-store
- name: ManagedStoreSummary
  property_count: 12
  slug: management-managed-store-summary
- name: OrderPage
  property_count: 4
  slug: management-order-page
- name: ServiceTypeConfig
  property_count: 10
  slug: management-service-type-config
- name: StorePage
  property_count: 4
  slug: management-store-page
- name: OrderUpdateEvent
  property_count: 3
  slug: pos-order-update-event
- name: PosContact
  property_count: 11
  slug: pos-pos-contact
- name: PosHours
  property_count: 3
  slug: pos-pos-hours
- name: PosLocation
  property_count: 1
  slug: pos-pos-location
- name: PosOrderAck
  property_count: 3
  slug: pos-pos-order-ack
- name: PosOrderLocation
  property_count: 10
  slug: pos-pos-order-location
- name: PosOrder
  property_count: 9
  slug: pos-pos-order
- name: PosStore
  property_count: 5
  slug: pos-pos-store
- name: StoreUpdateEvent
  property_count: 2
  slug: pos-store-update-event
json_structures:
- name: Core Add Items Request Structure
  property_count: 2
  slug: core-add-items-request-structure
- name: Core Address Structure
  property_count: 11
  slug: core-address-structure
- name: Core Auth Session Structure
  property_count: 2
  slug: core-auth-session-structure
- name: Core Charges Structure
  property_count: 6
  slug: core-charges-structure
- name: Core Customer Structure
  property_count: 12
  slug: core-customer-structure
- name: Core Login Request Structure
  property_count: 2
  slug: core-login-request-structure
- name: Core Menu Item Structure
  property_count: 7
  slug: core-menu-item-structure
- name: Core Menu Structure
  property_count: 3
  slug: core-menu-structure
- name: Core New Order Request Structure
  property_count: 4
  slug: core-new-order-request-structure
- name: Core Order Child Item Structure
  property_count: 7
  slug: core-order-child-item-structure
- name: Core Order Item Structure
  property_count: 8
  slug: core-order-item-structure
- name: Core Order Structure
  property_count: 10
  slug: core-order-structure
- name: Core Registration Request Structure
  property_count: 8
  slug: core-registration-request-structure
- name: Core Store Structure
  property_count: 11
  slug: core-store-structure
- name: Loyalty User Wallet Create Structure
  property_count: 5
  slug: loyalty-user-wallet-create-structure
- name: Loyalty User Wallet Structure
  property_count: 15
  slug: loyalty-user-wallet-structure
- name: Loyalty User Wallet Update Structure
  property_count: 4
  slug: loyalty-user-wallet-update-structure
- name: Loyalty Wallet Reward Structure
  property_count: 1
  slug: loyalty-wallet-reward-structure
- name: Management Managed Order Summary Structure
  property_count: 8
  slug: management-managed-order-summary-structure
- name: Management Managed Store Structure
  property_count: 4
  slug: management-managed-store-structure
- name: Management Managed Store Summary Structure
  property_count: 12
  slug: management-managed-store-summary-structure
- name: Management Order Page Structure
  property_count: 4
  slug: management-order-page-structure
- name: Management Service Type Config Structure
  property_count: 10
  slug: management-service-type-config-structure
- name: Management Store Page Structure
  property_count: 4
  slug: management-store-page-structure
- name: Pos Order Update Event Structure
  property_count: 3
  slug: pos-order-update-event-structure
- name: Pos Pos Contact Structure
  property_count: 11
  slug: pos-pos-contact-structure
- name: Pos Pos Hours Structure
  property_count: 3
  slug: pos-pos-hours-structure
- name: Pos Pos Location Structure
  property_count: 1
  slug: pos-pos-location-structure
- name: Pos Pos Order Ack Structure
  property_count: 3
  slug: pos-pos-order-ack-structure
- name: Pos Pos Order Location Structure
  property_count: 10
  slug: pos-pos-order-location-structure
- name: Pos Pos Order Structure
  property_count: 9
  slug: pos-pos-order-structure
- name: Pos Pos Store Structure
  property_count: 5
  slug: pos-pos-store-structure
- name: Pos Store Update Event Structure
  property_count: 2
  slug: pos-store-update-event-structure
jsonld:
- class_count: 17
  name: Lunchbox Core Context
  property_count: 64
  slug: lunchbox-core-context
- class_count: 5
  name: Lunchbox Loyalty Context
  property_count: 14
  slug: lunchbox-loyalty-context
- class_count: 6
  name: Lunchbox Management Context
  property_count: 38
  slug: lunchbox-management-context
- class_count: 11
  name: Lunchbox Pos Context
  property_count: 45
  slug: lunchbox-pos-context
layout: provider
modified: '2026-10-06'
name: Lunchbox
nav: Providers
network: true
overview: 'Lunchbox publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Customer API, Misc API, Orders API, and 3 more. Tagged areas include Restaurant, Online Ordering, Guest Engagement, Catering, and Menus.


  The Lunchbox catalog on APIs.io includes 4 JSON-LD contexts and 2 Spectral governance rulesets.


  Lunchbox''s developer surface includes engineering blog, authentication, documentation, API reference, support, pricing, and 13 more developer resources.'
plans:
- name: Lunchbox Plans Pricing
  plan_count: 2
  slug: lunchbox-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Lunchbox Rate Limits
  slug: lunchbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lunchbox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lunchbox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Lunchbox API Rules
  rule_count: 37
  severity_counts:
    error: 8
    hint: 0
    info: 8
    warn: 21
  slug: lunchbox-spectral-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 27.3
    contract_quality: 58.9
    developer_ergonomics: 47.7
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lunchbox/lunchbox-2026-06-20T184805.png
security:
- kind: authentication
  name: Lunchbox Authentication
  slug: lunchbox-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Lunchbox Domain Security
  slug: lunchbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lunchbox
tags:
- Restaurant
- Online Ordering
- Guest Engagement
- Catering
- Menus
- Order
- Loyalty
- Enterprise
website: https://lunchbox.io/
---
