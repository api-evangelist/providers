---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 0
  name: Newstore Agentic Access
  operation_count: 150
  slug: newstore-agentic-access
  summary_line: 150 operations · 79 acting
api_count: 1
apis:
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Customer Profile Addresses
  name: Newstore Address API
  phrasing_intents:
  - id: listAddresses
    intent: List a customer's addresses
    question: What addresses are saved on a customer's profile?
  - id: createOrShowAddress
    intent: Save or find an address for a customer
    question: How do I add a new address to a customer's profile?
  - id: destroyAddress
    intent: Delete an address from a customer profile
    question: How do I remove an address from a customer's profile?
  - id: showAddress
    intent: Get one address from a customer profile
    question: Can I fetch a single saved address by its ID?
  - id: updateAddress
    intent: Update an address on a customer profile
    question: How do I change an existing address on a customer's profile?
  phrasing_ops: 5
  slug: newstore-address-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Audit event operations.
  name: Newstore Audit Events API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit events
    question: Who changed what in our store recently?
  phrasing_ops: 1
  slug: newstore-audit-events-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Operations on carts
  name: Newstore Cart API
  phrasing_intents:
  - id: createCart
    intent: Create a new empty cart
    question: How do I start a new shopping cart for a customer?
  - id: showCart
    intent: Get a cart by its ID
    question: What's in a shopper's cart?
  - id: updateCart
    intent: Change a cart's customer
    question: How do I associate a cart with a logged-in customer?
  - id: createLineItem
    intent: Add an item to a cart
    question: How do I put a product into a shopper's cart?
  - id: destroyLineItem
    intent: Remove a line item from a cart
    question: How do I remove an item from a shopper's cart?
  - id: updateLineItem
    intent: Change a cart line item
    question: How do I change the quantity or price of an item in a cart?
  - id: createAddOnLineItem
    intent: Add an add-on to a cart line item
    question: How do I add an accessory or service to an item in a cart?
  phrasing_ops: 7
  slug: newstore-cart-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Fiscal cashboxes
  name: Newstore Cashboxes API
  phrasing_intents:
  - id: listCashboxes
    intent: List cashboxes at a store
    question: Which cashboxes are set up for a store?
  - id: createCashbox
    intent: Activate a cashbox at a store
    question: How do I activate a cashbox at a store with a fiscal provider?
  - id: showCashbox
    intent: Get a cashbox at a store
    question: What is the status of a specific cashbox at a store?
  - id: createCashboxRelease
    intent: Release a deactivated cashbox
    question: How do I release a deactivated fiscal printer so it can be reassigned?
  phrasing_ops: 4
  slug: newstore-cashboxes-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Customer API Configurations
  name: Newstore Customer Configuration API
  phrasing_intents:
  - id: showConfiguration
    intent: Get the tenant's customer configuration
    question: What customer configuration settings does my tenant have?
  - id: updateConfiguration
    intent: Update the tenant's customer configuration
    question: How do I enable first and last name fields for customers?
  phrasing_ops: 2
  slug: newstore-customer-configuration-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Customer Profiles
  name: Newstore Customer Profile API
  phrasing_intents:
  - id: GetlistProfiles
    intent: Search and list customer profiles
    question: How do I search customer profiles by email, name or phone number?
  - id: createOrShowProfile
    intent: Get or create a customer profile
    question: How do I create a customer profile if it doesn't exist yet?
  - id: GetshowProfile
    intent: Get a customer profile
    question: How do I look up one customer profile by its ID?
  - id: updateProfile
    intent: Update a customer profile
    question: How do I change a customer's phone number or name?
  - id: createProfileDeletionRequest
    intent: Request deletion of a customer profile
    question: How do I request that a customer's profile be deleted?
  - id: createRetrievalBulkEmailProfiles
    intent: Look up customer profiles by email
    question: How do I find customer profile IDs for a list of emails?
  phrasing_ops: 6
  slug: newstore-customer-profile-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: PII Data
  name: Newstore Data API
  phrasing_intents:
  - id: createData
    intent: Store a customer's PII data
    question: How do I store a customer's personal data in a residency-compliant way?
  - id: destroyData
    intent: Delete a stored data entry
    question: How do I delete a customer data entry?
  - id: showData
    intent: Get a stored data entry
    question: How do I read back a customer data entry I stored?
  phrasing_ops: 3
  slug: newstore-data-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Easypost Adapter Configuration
  name: Newstore EasypostAdapterConfig API
  phrasing_intents:
  - id: destroyEasypostAdapterConfig
    intent: Remove the EasyPost shipping config
    question: How do I disconnect EasyPost from my fulfillment adapter?
  - id: showEasypostAdapterConfig
    intent: Get the EasyPost shipping config
    question: What EasyPost API key and carrier accounts are configured for my fulfillment adapter?
  - id: replaceEasypostAdapterConfig
    intent: Set the EasyPost shipping config
    question: How do I connect my store to EasyPost for shipping?
  phrasing_ops: 3
  slug: newstore-easypostadapterconfig-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Fulfillment Requests
  name: Newstore Fulfillment Requests API
  phrasing_intents:
  - id: updateFulfillmentRequestItemStates
    intent: Ship or reject items in a fulfillment request
    question: How do I mark items in a fulfillment request as shipped?
  - id: listFulfillmentRequestsForOrder
    intent: List fulfillment requests for an order
    question: Which fulfillment requests were created for an order?
  phrasing_ops: 2
  slug: newstore-fulfillment-requests-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Identity Providers
  name: Newstore Identity Providers API
  phrasing_intents:
  - id: listProviders
    intent: List configured identity providers
    question: Which identity providers are configured for my tenant?
  - id: createProvider
    intent: Create an identity provider
    question: How do I add a new SSO identity provider to my tenant?
  - id: destroyProvider
    intent: Delete an identity provider
    question: How do I remove an identity provider from my tenant?
  - id: showProvider
    intent: Get an identity provider
    question: How do I view the configuration of one identity provider?
  - id: updateProvider
    intent: Update an identity provider
    question: How do I change the configuration of an existing identity provider?
  - id: listSupportedProviders
    intent: List supported identity providers
    question: Which identity providers and protocols does NewStore support?
  phrasing_ops: 6
  slug: newstore-identity-providers-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Import Schemas
  name: Newstore Import Schemas API
  phrasing_intents:
  - id: createImportSchema
    intent: Create a schema for product imports
    question: How do I validate product data during a catalog import?
  - id: destroyImportSchema
    intent: Delete an import schema
    question: How do I remove an import schema?
  - id: showImportSchema
    intent: Get an import schema
    question: What does a given import schema contain?
  - id: updateImportSchema
    intent: Update an import schema
    question: Can I change an existing import schema?
  phrasing_ops: 4
  slug: newstore-import-schemas-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Inventory Configuration
  name: Newstore Inventory Configuration API
  phrasing_intents:
  - id: showInventoryConfig
    intent: Get the inventory configuration
    question: What does the inventory configuration currently allow for my stores?
  - id: replaceInventoryConfig
    intent: Set the inventory configuration
    question: How do I require scanning confirmation for all stores?
  phrasing_ops: 2
  slug: newstore-inventory-configuration-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Order Injection
  name: Newstore Order Injection API
  phrasing_intents:
  - id: createInjectedOrder
    intent: Import an order from an external system
    question: How do I import an order placed in my own system into NewStore?
  phrasing_ops: 1
  slug: newstore-order-injection-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Order Injection Configuration
  name: Newstore Order Injection Config API
  phrasing_intents:
  - id: showOrderInjectionConfiguration
    intent: Get the order injection configuration
    question: What order injection settings are currently configured for my business?
  - id: updateOrderInjectionConfiguration
    intent: Update the order injection configuration
    question: How do I change the existing order injection settings?
  - id: createOrderInjectionConfiguration
    intent: Create or replace the order injection configuration
    question: How do I set up order injection for my business for the first time?
  phrasing_ops: 3
  slug: newstore-order-injection-config-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Fiscal orders
  name: Newstore Orders API
  phrasing_intents:
  - id: showOrder
    intent: Get fiscal transactions for an order
    question: Can I see the fiscal transaction for an item returned in an exchange?
  - id: showReturn
    intent: Get fiscal transactions for a return
    question: Can I get the fiscal transaction for a return that is not part of an exchange?
  phrasing_ops: 2
  slug: newstore-orders-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Package Types
  name: Newstore Package Types API
  phrasing_intents:
  - id: listPackageTypes
    intent: List package types for packing
    question: Which box sizes can associates choose from when packing?
  - id: createPackageType
    intent: Create a package type
    question: How do I add a new box size for associates to pack into?
  - id: destroyPackageType
    intent: Delete a package type
    question: How do I remove a box size from the packing options?
  - id: showPackageType
    intent: Get a package type
    question: What dimensions and weight does a particular package type have?
  - id: updatePackageType
    intent: Update a package type
    question: Can I change the dimensions of an existing package type?
  phrasing_ops: 5
  slug: newstore-package-types-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Pricebook Export
  name: Newstore Pricebook export API
  phrasing_intents:
  - id: showPricebookExport
    intent: Export a price book
    question: How do I download a catalog's price book as CSV or SQLite?
  phrasing_ops: 1
  slug: newstore-pricebook-export-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Product Export
  name: Newstore Product export API
  phrasing_intents:
  - id: listProducts
    intent: Export a catalog's products to a file
    question: How do I download all products in a catalog as a CSV?
  phrasing_ops: 1
  slug: newstore-product-export-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Clienteling Profiles
  name: Newstore Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List clienteling profiles
    question: Which clienteling profiles exist in NewStore?
  - id: showProfile
    intent: Get a clienteling profile
    question: What does a specific clienteling profile contain?
  phrasing_ops: 2
  slug: newstore-profiles-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Provider Rates
  name: Newstore Provider Rates API
  phrasing_intents:
  - id: showProviderRatePriorities
    intent: List provider rate priorities
    question: Which shipping provider rates are prioritized for fulfillment?
  - id: replaceProviderRatePriorities
    intent: Replace provider rate priorities
    question: How do I change the order of provider rate priorities?
  - id: listProviderRates
    intent: List provider rates
    question: What provider rates are configured for my fulfillment?
  - id: destroyProviderRate
    intent: Delete a provider rate
    question: How do I remove a provider rate I no longer ship with?
  - id: showProviderRate
    intent: Get a provider rate
    question: How do I look up one provider rate by ID?
  - id: replaceProviderRate
    intent: Update a provider rate
    question: How do I change the shipping type or carrier of a provider rate?
  phrasing_ops: 6
  slug: newstore-provider-rates-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Payment provider operations
  name: Newstore Providers API
  phrasing_intents:
  - id: destroyProviderLocationMapping
    intent: Remove a location's provider account mapping
    question: How do I disconnect a location from its payment provider account?
  - id: replaceProviderLocationMapping
    intent: Map a location to a payment provider account
    question: How do I connect a store location to a payment provider account?
  - id: listProviderLocationMappings
    intent: List a store's location mappings
    question: Which locations are mapped to payment provider accounts?
  phrasing_ops: 3
  slug: newstore-providers-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Reason Codes API.
  name: Newstore Reason Codes API
  phrasing_intents:
  - id: listReasonCodes
    intent: List promotion reason codes
    question: What reason codes are available for promotions?
  - id: createReasonCode
    intent: Create a promotion reason code
    question: How do I add a reason code for a promotion?
  - id: destroyReasonCode
    intent: Delete a promotion reason code
    question: How do I remove a reason code from promotions?
  - id: showReasonCode
    intent: Get a promotion reason code
    question: What name and translations does a reason code have?
  - id: updateReasonCode
    intent: Rename a promotion reason code
    question: Can I change the name of an existing reason code?
  phrasing_ops: 5
  slug: newstore-reason-codes-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Reservations
  name: Newstore Reservations API
  phrasing_intents:
  - id: showReservationConfig
    intent: Get the reservation configuration
    question: What is the default reservation duration for a retailer?
  - id: updateReservationConfig
    intent: Update the reservation configuration
    question: How do I change how long reservations last?
  - id: listReservations
    intent: List reservations
    question: Which items are reserved at a particular location?
  - id: createReservation
    intent: Reserve items for a customer
    question: How do I reserve items for a customer at a fulfillment location?
  - id: showReservation
    intent: Get a reservation
    question: What status is a specific reservation in?
  - id: updateReservation
    intent: Accept or reject a pending reservation
    question: How do I accept a pending reservation so stock is reserved?
  - id: updateReservationItems
    intent: Mark reservation items as sold or unreserved
    question: How do I mark the items in a reservation as sold?
  phrasing_ops: 7
  slug: newstore-reservations-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Roles
  name: Newstore Roles API
  phrasing_intents:
  - id: listPermissions
    intent: List all user permissions
    question: What permissions can I assign to users?
  - id: listRoles
    intent: List user roles
    question: What roles exist in my store's account?
  - id: createRole
    intent: Create a role
    question: How do I create a new role with a set of permissions?
  - id: destroyRole
    intent: Delete a role
    question: How do I delete a role?
  - id: showRole
    intent: Get a role
    question: What permissions does a given role grant?
  - id: replaceRole
    intent: Update a role
    question: How do I change a role's name and permissions?
  - id: listUsersByRole
    intent: List users assigned a role
    question: Which users have a particular role?
  phrasing_ops: 7
  slug: newstore-roles-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Routing
  name: Newstore Routing API
  phrasing_intents:
  - id: listOrderRoutingInsights
    intent: Get routing and shipment insights for an order
    question: Which fulfillment location was assigned to my order?
  phrasing_ops: 1
  slug: newstore-routing-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Routing Configuration
  name: Newstore Routing Config API
  phrasing_intents:
  - id: showExternalFulfillmentSettings
    intent: Check whether FFRs can be updated externally
    question: Can I update fulfillment request status when the order ships outside NewStore?
  - id: createExternalFulfillmentSettings
    intent: Allow external fulfillment status updates
    question: How do I let external systems update fulfillment request status?
  - id: showCancellationPolicySettings
    intent: Check the automatic order cancellation policy
    question: Are orders canceled automatically when there is a conflict?
  - id: createCancellationPolicySettings
    intent: Set the automatic order cancellation policy
    question: How do I turn on automatic order cancellation?
  - id: showAutomaticReroutingSetting
    intent: Check automatic rerouting of on hold orders
    question: Are on hold orders rerouted automatically when stock comes in?
  - id: createAutomaticReroutingSetting
    intent: Set automatic rerouting of on hold orders
    question: How do I enable automatic rerouting of on hold orders?
  - id: showCapacityBasedRoutingSettings
    intent: Check capacity-based routing
    question: Are orders routed based on fulfillment capacity?
  - id: createCapacityBasedRoutingSettings
    intent: Set capacity-based routing
    question: How do I turn on capacity-based routing?
  phrasing_ops: 16
  slug: newstore-routing-config-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Routing Ruleset
  name: Newstore Routing Ruleset API
  phrasing_intents:
  - id: showRoutingRuleset
    intent: Get the current routing ruleset
    question: What are my current routing rules?
  - id: updateRoutingRuleset
    intent: Change the routing ruleset
    question: Can I change the rules that route orders to warehouses?
  - id: replaceRoutingRuleset
    intent: Replace the routing ruleset
    question: How do I seed or completely replace my routing rules?
  - id: showRoutingRulesetSection
    intent: Get one section of the routing ruleset
    question: Can I fetch just one section of the routing ruleset?
  phrasing_ops: 4
  slug: newstore-routing-ruleset-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Operations related to sales order management.
  name: Newstore Sales Orders API
  phrasing_intents:
  - id: showOrderHistoryForCustomer
    intent: List a customer's order history
    question: What has a customer bought over time?
  - id: showSalesOrderByIdAndIdType
    intent: Get an order by ID
    question: How do I look up an order by its external ID?
  - id: createGracePeriod
    intent: Extend an order's grace period
    question: Can I give a customer more time to pay an order?
  - id: showCancellationStatus
    intent: Check whether an order was cancelled
    question: Has a customer's order been cancelled?
  - id: createCancellation
    intent: Cancel an order
    question: How do I cancel a customer's order?
  - id: createLineItemCancellation
    intent: Cancel a single line item
    question: Can I cancel just one item in an order?
  - id: createPriceInformationForItems
    intent: Get prices for items in an order
    question: What is the gross price of each item in an order?
  - id: updateSalesOrderSerialNumbers
    intent: Add serial numbers to order items
    question: How do I record serial numbers on items in an order?
  phrasing_ops: 8
  slug: newstore-sales-orders-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Shipment Configurations
  name: Newstore Shipment Configurations API
  phrasing_intents:
  - id: showConfigurationByName
    intent: Get a shipment configuration
    question: What carrier and service levels does a shipment configuration use?
  - id: createConfigurationByName
    intent: Create a shipment configuration
    question: How do I add a new shipping configuration for a carrier?
  - id: showConfigurationsChecks
    intent: Check shipment configuration settings
    question: Which carriers and service levels are configured for shipping?
  phrasing_ops: 3
  slug: newstore-shipment-configurations-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Shipping Labels
  name: Newstore Shipping Labels API
  phrasing_intents:
  - id: showShippingLabel
    intent: Get a shipping label
    question: How do I fetch a shipping label by its public key?
  phrasing_ops: 1
  slug: newstore-shipping-labels-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Shipping Option Audits
  name: Newstore Shipping Option Audits API
  phrasing_intents:
  - id: listShippingOptionAudits
    intent: List shipping option audits
    question: Which shipping options were changed in a given period?
  - id: showShippingOptionAudit
    intent: Show a shipping option audit
    question: What does a single shipping option audit record contain?
  phrasing_ops: 2
  slug: newstore-shipping-option-audits-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Stock Operations
  name: Newstore Stock API
  phrasing_intents:
  - id: listAtpInsights
    intent: Get allocations and reservations by ATP key
    question: How much of a product is allocated or reserved at a fulfillment node?
  phrasing_ops: 1
  slug: newstore-stock-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Tax configuration - Store
  name: Newstore Store Tax Configuration API
  phrasing_intents:
  - id: listStoreConfigs
    intent: List tax calculation configurations for stores
    question: Which stores have tax calculation configurations set up?
  - id: createStoreConfig
    intent: Create a tax calculation configuration for a store
    question: How do I set up tax calculation for a new store?
  - id: destroyStoreConfig
    intent: Delete a store's tax calculation configuration
    question: How do I remove the tax config from a store?
  - id: showStoreConfig
    intent: Get a store's tax calculation configuration
    question: What tax calculation strategy is a store using?
  - id: updateStoreConfig
    intent: Update a store's tax calculation configuration
    question: Can I change just the tax calculation strategy on a store?
  phrasing_ops: 5
  slug: newstore-store-tax-configuration-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Fiscal stores
  name: Newstore Stores API
  phrasing_intents:
  - id: listStores
    intent: List stores
    question: Which stores exist in my account?
  - id: showStore
    intent: Get a store
    question: What are the details of one store?
  - id: updateStore
    intent: Update a store's configuration
    question: How do I change a store's country code?
  phrasing_ops: 3
  slug: newstore-stores-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Tax transactions
  name: Newstore Tax Transactions API
  phrasing_intents:
  - id: createTaxTransactionPreview
    intent: Preview tax totals for an order
    question: How much tax would an order owe before I commit it?
  - id: showOrderTaxTransaction
    intent: Get an order's tax transaction
    question: What tax transaction was recorded for an order?
  - id: updateOrderTaxTransaction
    intent: Update an order's tax transaction
    question: Can I correct the tax totals on an order after the fact?
  - id: showReturnTaxTransaction
    intent: Get a return's tax transaction
    question: What tax transaction was recorded for a return?
  phrasing_ops: 4
  slug: newstore-tax-transactions-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Tenant configuration
  name: Newstore Tenant Config API
  phrasing_intents:
  - id: showTenantConfig
    intent: Get the tenant's fiscal configuration
    question: What fiscal settings are configured for my tenant?
  - id: showTenantOfflineModeConfig
    intent: List countries supporting offline mode
    question: Which countries support offline mode for my tenant?
  - id: updateTenantOfflineModeConfig
    intent: Update the countries with offline mode
    question: How do I add or remove countries from offline mode?
  phrasing_ops: 3
  slug: newstore-tenant-config-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Tax configuration - Tenant
  name: Newstore Tenant Tax Configuration API
  phrasing_intents:
  - id: GetshowTenantConfig
    intent: Get the tax calculation configuration
    question: What tax calculation strategy is my store using?
  - id: updateTenantConfig
    intent: Partially update the tax configuration
    question: Can I change just the tax calculation strategy without resending everything?
  - id: createTenantConfig
    intent: Create a tax calculation configuration
    question: How do I set up tax calculation for my store?
  phrasing_ops: 3
  slug: newstore-tenant-tax-configuration-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Tokens
  name: Newstore Token Operations API
  phrasing_intents:
  - id: createTokensOperations
    intent: Tokenize or detokenize PII data
    question: How do I turn a customer's sensitive data into a short token?
  phrasing_ops: 1
  slug: newstore-token-operations-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Third Party Promotions Engine
  name: Newstore Tppe API
  phrasing_intents:
  - id: GetshowConfiguration
    intent: Get a promotions configuration section
    question: What does a given promotions configuration section contain?
  - id: PatchupdateConfiguration
    intent: Update a promotions configuration section
    question: How do I change the session update URL on a promotions configuration section?
  phrasing_ops: 2
  slug: newstore-tppe-api
- baseURL: https://dodici-demo.p.newstore.net
  baseurl_source: declared
  description: Users
  name: Newstore Users API
  phrasing_intents:
  - id: listUsers
    intent: List retailer user accounts
    question: Which staff and associate accounts exist in my retailer account?
  - id: createUser
    intent: Create a user account
    question: How do I add a new staff member to my retailer account?
  - id: destroyUser
    intent: Delete a user account
    question: How do I remove a staff member's account?
  - id: showUser
    intent: Get a user account
    question: What roles and contact details does a specific user have?
  - id: replaceUser
    intent: Update a user account
    question: How do I deactivate a user or change their phone number?
  phrasing_ops: 5
  slug: newstore-users-api
artifact_total: 93
asyncapis:
- description: ''
  name: Newstore Webhooks
  slug: newstore-webhooks
collections:
- collection_type: open
  name: NewStore address API
  slug: open-newstore-address-api
- collection_type: open
  name: NewStore address audit-events API
  slug: open-newstore-audit-events-api
- collection_type: open
  name: NewStore address cart API
  slug: open-newstore-cart-api
- collection_type: open
  name: NewStore address cashboxes API
  slug: open-newstore-cashboxes-api
- collection_type: open
  name: NewStore address customer-configuration API
  slug: open-newstore-customer-configuration-api
- collection_type: open
  name: NewStore address customer-profile API
  slug: open-newstore-customer-profile-api
- collection_type: open
  name: NewStore address customerProfile API
  slug: open-newstore-customerprofile-api
- collection_type: open
  name: NewStore address data API
  slug: open-newstore-data-api
- collection_type: open
  name: NewStore address EasypostAdapterConfig API
  slug: open-newstore-easypostadapterconfig-api
- collection_type: open
  name: NewStore address external-public API
  slug: open-newstore-external-public-api
- collection_type: open
  name: NewStore address fulfillment-requests API
  slug: open-newstore-fulfillment-requests-api
- collection_type: open
  name: NewStore address identity-providers API
  slug: open-newstore-identity-providers-api
- collection_type: open
  name: NewStore address Import Schemas API
  slug: open-newstore-import-schemas-api
- collection_type: open
  name: NewStore address Inventory Configuration API
  slug: open-newstore-inventory-configuration-api
- collection_type: open
  name: NewStore address order-injection API
  slug: open-newstore-order-injection-api
- collection_type: open
  name: NewStore address order-injection-config API
  slug: open-newstore-order-injection-config-api
- collection_type: open
  name: NewStore address orders API
  slug: open-newstore-orders-api
- collection_type: open
  name: NewStore address package-types API
  slug: open-newstore-package-types-api
- collection_type: open
  name: NewStore address Pricebook export API
  slug: open-newstore-pricebook-export-api
- collection_type: open
  name: NewStore address Product export API
  slug: open-newstore-product-export-api
- collection_type: open
  name: NewStore address profiles API
  slug: open-newstore-profiles-api
- collection_type: open
  name: NewStore address provider-rates API
  slug: open-newstore-provider-rates-api
- collection_type: open
  name: NewStore address providers API
  slug: open-newstore-providers-api
- collection_type: open
  name: NewStore address Reason Codes API
  slug: open-newstore-reason-codes-api
- collection_type: open
  name: NewStore address reservations API
  slug: open-newstore-reservations-api
- collection_type: open
  name: NewStore address roles API
  slug: open-newstore-roles-api
- collection_type: open
  name: NewStore address routing API
  slug: open-newstore-routing-api
- collection_type: open
  name: NewStore address routing-config API
  slug: open-newstore-routing-config-api
- collection_type: open
  name: NewStore address routing-ruleset API
  slug: open-newstore-routing-ruleset-api
- collection_type: open
  name: NewStore address sales-orders API
  slug: open-newstore-sales-orders-api
- collection_type: open
  name: NewStore address shipment-configurations API
  slug: open-newstore-shipment-configurations-api
- collection_type: open
  name: NewStore address shipping-labels API
  slug: open-newstore-shipping-labels-api
- collection_type: open
  name: NewStore address shipping-option-audits API
  slug: open-newstore-shipping-option-audits-api
- collection_type: open
  name: NewStore address stock API
  slug: open-newstore-stock-api
- collection_type: open
  name: NewStore address store-tax-configuration API
  slug: open-newstore-store-tax-configuration-api
- collection_type: open
  name: NewStore address stores API
  slug: open-newstore-stores-api
- collection_type: open
  name: NewStore address tax-transactions API
  slug: open-newstore-tax-transactions-api
- collection_type: open
  name: NewStore address tenant-config API
  slug: open-newstore-tenant-config-api
- collection_type: open
  name: NewStore address tenant-tax-configuration API
  slug: open-newstore-tenant-tax-configuration-api
- collection_type: open
  name: NewStore address token-operations API
  slug: open-newstore-token-operations-api
- collection_type: open
  name: NewStore address tppe API
  slug: open-newstore-tppe-api
- collection_type: open
  name: NewStore address users API
  slug: open-newstore-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://newstore.com/blog/
- group: commercial
  href: https://artifacts.apis.io/newstore/plans/newstore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newstore-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://newstore.com
- group: other
  href: https://artifacts.apis.io/newstore/capabilities/newstore-capability-edges.yml
  title: Newstore Business Capability Map
  type: CapabilityMap
  url: capabilities/newstore-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/newstore/security/newstore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newstore-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/newstore/agentic-access/newstore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newstore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/newstore/scopes/newstore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/newstore-scopes.yml
- group: auth
  href: https://artifacts.apis.io/newstore/authentication/newstore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newstore-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.newstore.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.newstore.net/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.newstore.com
- group: design
  title: ''
  type: Webhooks
  url: https://docs.newstore.net/api/webhooks/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NewStore
- group: operate
  title: ''
  type: StatusPage
  url: https://status.newstore.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.newstore.net/release-notes/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.newstore.net/release-notes/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.newstore.com/company/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.newstore.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newstore.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newstore.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: mailto:support@newstore.com
- group: agent
  href: https://artifacts.apis.io/newstore/well-known/newstore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newstore-well-known.yml
- group: agent
  href: https://artifacts.apis.io/newstore/mcp/newstore-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/newstore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/newstore/llms/newstore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newstore-llms.txt
- group: other
  href: https://artifacts.apis.io/newstore/overlays/newstore-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newstore-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/newstore/conformance/newstore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newstore-conformance.yml
- group: design
  href: https://artifacts.apis.io/newstore/errors/newstore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newstore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newstore/lifecycle/newstore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newstore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/newstore/conventions/newstore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newstore-conventions.yml
- group: design
  href: https://artifacts.apis.io/newstore/conventions/newstore-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/newstore-conventions.yml
- group: design
  href: https://artifacts.apis.io/newstore/data-model/newstore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newstore-data-model.yml
- group: start
  href: https://artifacts.apis.io/newstore/sandbox/newstore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/newstore-sandbox.yml
- group: build
  href: https://artifacts.apis.io/newstore/packages/newstore-packages.yml
  title: ''
  type: Packages
  url: packages/newstore-packages.yml
- group: agent
  href: https://artifacts.apis.io/newstore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: NewStore is a mobile-first omnichannel order management system (OMS) and point-of-service platform for retail brands. Its cloud platform unifies order management, mobile POS and checkout, clienteling, inventory and availability, fulfillment and order routing, returns, tax, fiscalization, and store operations into a single system, exposed through the NewStore Omnichannel REST API. The public API covers carts and checkout, customer profiles, orders and sales orders, in-store pickup and shipments, stock and reservations, fulfillment routing, catalog/pricebook/product export, identity and access management (users, roles, providers), and tenant/store configuration. Integrations are delivered through a documented webhook/adapter surface (payment, tax, shipping, fulfillment, gift card, availability, and an event stream). Authentication is OAuth 2.0 client-credentials against a per-tenant Keycloak identity server. NewStore was founded by Stephan Schambach.
finops:
- has_sources: true
  method: derived
  name: Newstore Finops
  primary_unit: ''
  service_category: ''
  slug: newstore-finops
  template: true
image: https://developer.newstore.com/static/images/logo.png
layout: provider
modified: '2026-10-06'
name: Newstore
nav: Providers
network: true
overview: 'Newstore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Address API, Audit Events API, Cart API, and 37 more. Tagged areas include Company, Retail, Omnichannel, Order Management, and Point-of-Sale.


  The Newstore catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Newstore''s developer surface includes engineering blog, authentication, documentation, API reference, changelog, pricing, support, and 27 more developer resources.'
plans:
- name: Newstore Plans Pricing
  plan_count: 0
  slug: newstore-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Newstore API Rules
  rule_count: 69
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 13
  slug: newstore-rules
scopes:
- name: Newstore Scopes
  scope_count: 29
  slug: newstore-scopes
  summary_line: 29 scopes · clientCredentials
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/newstore/newstore-2026-08-07T185135.png
security:
- kind: authentication
  name: Newstore Authentication
  slug: newstore-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Newstore Domain Security
  slug: newstore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build a cart and identify the customer
  slug: newstore-cart-to-checkout
  url: https://artifacts.apis.io/newstore/skills/newstore-cart-to-checkout.md
- name: Look up an order and process a cancellation
  slug: newstore-order-lookup-and-cancel
  url: https://artifacts.apis.io/newstore/skills/newstore-order-lookup-and-cancel.md
- name: Reserve inventory idempotently
  slug: newstore-reserve-inventory
  url: https://artifacts.apis.io/newstore/skills/newstore-reserve-inventory.md
slug: newstore
tags:
- Company
- Retail
- Omnichannel
- Order Management
- Point-of-Sale
- E-Commerce
- Fulfillment
- Inventory
- Store Operations
- REST
website: https://newstore.com
---
