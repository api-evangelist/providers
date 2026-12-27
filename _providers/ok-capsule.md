---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 52.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A production remote MCP server that exposes the OK Capsule platform — catalog, product intelligence, pack builder, recommendation validation, consumers, orders and fulfillments — as OAuth 2.1 scoped t
  name: OK Capsule MCP Server
  slug: ok-capsule-mcp-server
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage assemblies (formerly packs)
  name: OK Capsule Assemblies API
  phrasing_intents:
  - id: createAssembly
    intent: Create a supplement assembly
    question: How do I create a new supplement assembly?
  - id: listAssemblies
    intent: List supplement assemblies
    question: Which supplement assemblies are available?
  - id: getAssemblyTotalCount
    intent: Count supplement assemblies
    question: How many supplement assemblies exist?
  - id: listInternalAssemblies
    intent: List internal assemblies
    question: Which internal assemblies are available?
  - id: getAssembly
    intent: Get a supplement assembly
    question: What are the components of a specific assembly?
  - id: updateAssembly
    intent: Update a supplement assembly
    question: How do I change the components of an existing assembly?
  - id: deleteAssembly
    intent: Delete a capsule assembly
    question: How do I delete a capsule assembly?
  phrasing_ops: 7
  slug: ok-capsule-assemblies-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: OK Capsule API uses **Oauth2.0 with OpenID Connect**. It issues **access**, **id**, and **refresh** tokens. **Access** tokens is used to authenticate API requests and are short lived (1 day). *Id toke
  name: OK Capsule Authentication API
  phrasing_intents:
  - id: postV2AuthenticationToken
    intent: Log in and get access and refresh tokens
    question: How do I get an access token and refresh token with my username and password?
  - id: postV2AuthenticationRefreshToken
    intent: Refresh my access and id tokens
    question: How do I get fresh access and id tokens from a refresh token?
  - id: postV2AuthenticationForgotPassword
    intent: Request a password reset
    question: How do I start a password reset for a user?
  - id: postV2AuthenticationResetPassword
    intent: Reset a user's password
    question: How do I set a new password after receiving a confirmation code?
  - id: getV2AuthenticationUser
    intent: Get the logged-in user's details
    question: Who is the user behind the token I'm using?
  phrasing_ops: 5
  slug: ok-capsule-authentication-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage batches
  name: OK Capsule Batches API
  phrasing_intents:
  - id: createBatch
    intent: Create a supplement batch
    question: How do I create a new batch of supplements?
  - id: listBatches
    intent: List supplement batches
    question: Which supplement batches have been created?
  - id: getBatchTotalCount
    intent: Count supplement batches
    question: How many supplement batches exist?
  - id: getBatch
    intent: Retrieve a supplement batch
    question: What status and order lines does a batch have?
  - id: updateBatch
    intent: Update a supplement batch
    question: How do I change the status of an existing batch?
  - id: deleteBatch
    intent: Delete a supplement batch
    question: How do I delete a batch?
  phrasing_ops: 6
  slug: ok-capsule-batches-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage billing
  name: OK Capsule Billings API
  phrasing_intents:
  - id: createBilling
    intent: Create a billing record
    question: How do I create a bill for a customer?
  - id: listBillings
    intent: List billing records
    question: How do I see all the bills issued to a customer?
  - id: getBillingTotalCount
    intent: Count billing records
    question: How many bills have been issued?
  - id: getBilling
    intent: Retrieve a billing
    question: How do I look up one bill by ID?
  - id: updateBilling
    intent: Update a billing
    question: Can I change the status of an existing bill?
  - id: deleteBilling
    intent: Delete a billing
    question: How do I delete a bill?
  phrasing_ops: 6
  slug: ok-capsule-billings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Categories API from OK Capsule — 4 operation(s) for categories.
  name: OK Capsule Categories API
  phrasing_intents:
  - id: createCategory
    intent: Create a pack builder category
    question: How do I add a new category to a pack builder?
  - id: listCategories
    intent: List pack builder categories
    question: What categories are available for building supplement packs?
  - id: updateCategory
    intent: Update a pack builder category
    question: Can I change the name or position of an existing category?
  - id: deleteCategory
    intent: Delete a pack builder category
    question: How do I remove a category from a pack builder?
  - id: addProductsToCategory
    intent: Add a product to a category
    question: How do I put a client product into a category?
  - id: removeProductFromCategory
    intent: Remove a product from a category
    question: How do I take a product out of a category?
  phrasing_ops: 6
  slug: ok-capsule-categories-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client addresses
  name: OK Capsule Client Addresses API
  phrasing_intents:
  - id: createClientAddress
    intent: Add an address for a client
    question: How do I add a new shipping address for a client?
  - id: listClientAddresses
    intent: List a client's addresses
    question: What addresses are on file for a client?
  - id: getAddressTotalCount
    intent: Count a client's addresses
    question: How many addresses does a client have on file?
  - id: getClientAddress
    intent: Retrieve one client address
    question: How do I look up a single address by its ID?
  - id: updateClientAddress
    intent: Update a client address
    question: Can I change the city on an existing address?
  - id: deleteClientAddress
    intent: Delete a client address
    question: How do I remove an address from a client?
  phrasing_ops: 6
  slug: ok-capsule-client-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Client Printer Settings API from OK Capsule — 4 operation(s) for client printer settings.
  name: OK Capsule Client Printer Settings API
  phrasing_intents:
  - id: listClientPrinterSettings
    intent: List client printer settings
    question: Which printers are configured for each client?
  - id: createClientPrinterSettings
    intent: Create a client printer setting
    question: How do I configure a printer for a client's label type?
  - id: countClientPrinterSettings
    intent: Count client printer settings
    question: How many client printer settings exist?
  - id: getClientPrinterSettingsByClientAndLabelType
    intent: Get a client's label printer settings
    question: What printer settings does a client use for a given label type?
  - id: getClientPrinterSettings
    intent: Retrieve a client printer setting
    question: What printer and copies does a specific client printer setting use?
  - id: updateClientPrinterSettings
    intent: Update a client printer setting
    question: How do I change the printer a client's labels print to?
  - id: deleteClientPrinterSettings
    intent: Delete a client printer setting
    question: How do I remove a client printer setting?
  phrasing_ops: 7
  slug: ok-capsule-client-printer-settings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage clients
  name: OK Capsule Clients API
  phrasing_intents:
  - id: createClient
    intent: Create a client
    question: How do I add a new client to OK Capsule?
  - id: listClients
    intent: List all clients
    question: Which clients have I created in OK Capsule?
  - id: getClient
    intent: Get a client
    question: What are the details of one client?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's tax ID or billing contact?
  - id: deleteClient
    intent: Delete a client
    question: How do I delete a client I no longer serve?
  phrasing_ops: 5
  slug: ok-capsule-clients-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage consumer addresses
  name: OK Capsule Consumer Addresses API
  phrasing_intents:
  - id: createConsumerAddress
    intent: Add an address for a consumer
    question: How do I add a new shipping address for a customer?
  - id: listConsumerAddresses
    intent: List a consumer's addresses
    question: What shipping and billing addresses does a consumer have?
  - id: getConsumerAddressTotalCount
    intent: Count a consumer's addresses
    question: How many addresses does a consumer have?
  - id: getConsumerAddress
    intent: Retrieve one consumer address
    question: How do I look up a single address on a consumer's account?
  - id: updateConsumerAddress
    intent: Update a consumer address
    question: How do I change an existing address on a consumer's account?
  - id: deleteConsumerAddress
    intent: Delete a consumer address
    question: How do I remove an address from a consumer's account?
  phrasing_ops: 6
  slug: ok-capsule-consumer-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage consumers
  name: OK Capsule Consumers API
  phrasing_intents:
  - id: createConsumer
    intent: Create a consumer
    question: How do I add a new customer to OK Capsule?
  - id: listConsumers
    intent: List consumers
    question: How do I get every consumer in my account?
  - id: getConsumerTotalCount
    intent: Count consumers
    question: How many consumers do I have?
  - id: getConsumer
    intent: Retrieve a consumer
    question: How do I look up one consumer by ID?
  - id: updateConsumer
    intent: Update a consumer
    question: How do I change a consumer's phone number?
  - id: deleteConsumer
    intent: Delete a consumer
    question: How do I remove a consumer from my account?
  phrasing_ops: 6
  slug: ok-capsule-consumers-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage contact addresses
  name: OK Capsule Contact Addresses API
  phrasing_intents:
  - id: createContactAddress
    intent: Add an address to a contact
    question: How do I add a shipping address for a customer?
  - id: listContactAddresses
    intent: List a contact's addresses
    question: What addresses are on file for a customer?
  - id: getContactAddressTotalCount
    intent: Count a contact's addresses
    question: How many addresses does a customer have on file?
  - id: getContactAddress
    intent: Retrieve a contact address
    question: Can I fetch one address on a contact by its ID?
  - id: updateContactAddress
    intent: Update a contact address
    question: How do I change an existing address on a customer?
  - id: deleteContactAddress
    intent: Delete a contact address
    question: How do I remove an address from a customer?
  phrasing_ops: 6
  slug: ok-capsule-contact-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage contacts
  name: OK Capsule Contacts API
  phrasing_intents:
  - id: createContact
    intent: Create a contact
    question: How do I add a new customer contact to the CRM?
  - id: listContacts
    intent: List contacts
    question: How do I list all contacts in the CRM?
  - id: getContactTotalCount
    intent: Count contacts
    question: How many contacts are in the CRM?
  - id: getContact
    intent: Retrieve a contact
    question: How do I look up one contact by ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's email or name?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from the CRM?
  phrasing_ops: 6
  slug: ok-capsule-contacts-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Destination Products API from OK Capsule — 1 operation(s) for destination products.
  name: OK Capsule Destination Products API
  phrasing_intents:
  - id: createDestinationProducts
    intent: Sync products to a pack builder
    question: How do I send products to a pack builder for syncing?
  phrasing_ops: 1
  slug: ok-capsule-destination-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage fulfillments
  name: OK Capsule Fulfillments API
  phrasing_intents:
  - id: createFulfillment
    intent: Create a fulfillment for an order
    question: How do I ship an order to a consumer as a fulfillment?
  - id: listFulfillments
    intent: List all fulfillments
    question: Which orders have been fulfilled so far?
  - id: getFulfillmentTotalCount
    intent: Count all fulfillments
    question: How many fulfillments have been created in total?
  - id: getOrderFulfillments
    intent: List fulfillments for an order
    question: Which fulfillments have been issued for one order?
  - id: getFulfillment
    intent: Retrieve a fulfillment
    question: What is the status and tracking of one fulfillment?
  - id: updateFulfillment
    intent: Update a fulfillment
    question: How do I change the delivery date of an existing fulfillment?
  - id: deleteFulfillment
    intent: Delete a fulfillment
    question: Can I cancel a fulfillment that hasn't shipped yet?
  - id: getFulfillmentLabelUrl
    intent: Get a fulfillment's shipping label URL
    question: Where do I get the shipping label for a fulfillment?
  phrasing_ops: 8
  slug: ok-capsule-fulfillments-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Integrations Orders API from OK Capsule — 2 operation(s) for integrations orders.
  name: OK Capsule Integrations Orders API
  phrasing_intents:
  - id: createIntegrationOrder
    intent: Create an order through the integration
    question: How do I place a new supplement order through the integration?
  - id: updateIntegrationOrder
    intent: Update an order through the integration
    question: How do I change the lines on an order I already placed?
  phrasing_ops: 2
  slug: ok-capsule-integrations-orders-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage OK Capsule products
  name: OK Capsule OKC Products API
  phrasing_intents:
  - id: createOkcProduct
    intent: Create an OK Capsule product
    question: How do I add a new supplement to the OK Capsule catalog?
  - id: listOkcProducts
    intent: List OK Capsule products
    question: Which supplements are available to sell in OK Capsule?
  - id: getOkcProductTotalCount
    intent: Count OK Capsule products
    question: How many products are in the OK Capsule catalog?
  - id: getOkcProduct
    intent: Get an OK Capsule product
    question: What are the details of one product in the catalog?
  - id: updateOkcProduct
    intent: Update an OK Capsule product
    question: How do I change the price or description of an existing product?
  - id: deleteOkcProduct
    intent: Delete an OK Capsule product
    question: How do I remove a supplement from the catalog?
  phrasing_ops: 6
  slug: ok-capsule-okc-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Onboarding API from OK Capsule — 1 operation(s) for onboarding.
  name: OK Capsule Onboarding API
  phrasing_intents:
  - id: onboardingAddAddress
    intent: Add a billing address to a client
    question: How do I add a billing address to a client's profile?
  phrasing_ops: 1
  slug: ok-capsule-onboarding-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Onboarding (Public) API from OK Capsule — 3 operation(s) for onboarding (public).
  name: OK Capsule Onboarding (Public) API
  phrasing_intents:
  - id: onboardingSignUp
    intent: Sign up a new client
    question: How do I sign up a new business client?
  - id: onboardingConfirm
    intent: Confirm a new account
    question: How do I confirm a new account after signing up?
  - id: onboardingResendCode
    intent: Resend a verification code
    question: How do I get a new verification code if I lost the first one?
  phrasing_ops: 3
  slug: ok-capsule-onboarding-public-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage order lines
  name: OK Capsule Order Lines API
  phrasing_intents:
  - id: getOrderLine
    intent: Get one order line
    question: How do I look up a single order line by id?
  phrasing_ops: 1
  slug: ok-capsule-order-lines-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Order transaction logs API from OK Capsule — 2 operation(s) for order transaction logs.
  name: OK Capsule Order transaction logs API
  phrasing_intents:
  - id: listOrderTransactionLogs
    intent: List order transaction logs
    question: What transaction events have happened on my orders?
  - id: oneOrderTransactionLogs
    intent: Get one order transaction log
    question: What happened in a specific order transaction?
  phrasing_ops: 2
  slug: ok-capsule-order-transaction-logs-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage orders
  name: OK Capsule Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a supplement order
    question: How do I place a new supplement order for a customer?
  - id: listOrders
    intent: List all supplement orders
    question: Which supplement orders have been placed?
  - id: getOrderTotalCount
    intent: Count all supplement orders
    question: How many supplement orders exist?
  - id: getOrderByClientCustomId
    intent: Find an order by client custom ID
    question: Can I find an order using the client's own custom order ID?
  - id: getOrder
    intent: Retrieve a supplement order
    question: What is the status of a specific supplement order?
  - id: updateOrder
    intent: Update a supplement order
    question: Can I change the shipping address on an existing order?
  - id: deleteOrder
    intent: Delete a supplement order
    question: Can I delete a supplement order that hasn't shipped?
  - id: listOrdersCarts
    intent: List supplement order carts
    question: Which supplement order carts are still in progress?
  phrasing_ops: 8
  slug: ok-capsule-orders-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder API from OK Capsule — 6 operation(s) for pack builder.
  name: OK Capsule Pack Builder API
  phrasing_intents:
  - id: createPackBuilder
    intent: Create a pack builder
    question: How do I create a new pack builder for my store?
  - id: listPackBuilders
    intent: List pack builders
    question: Which pack builders exist in my account?
  - id: getPackBuilder
    intent: Get a pack builder
    question: What type and checkout URL does a specific pack builder have?
  - id: updatePackBuilder
    intent: Update a pack builder
    question: How do I change the checkout URL on an existing pack builder?
  - id: deletePackBuilder
    intent: Delete a pack builder
    question: How do I delete a pack builder I no longer use?
  - id: getPackBuilderAllProducts
    intent: List all products in a pack builder
    question: Which products are included in a pack builder?
  - id: getPackBuilderNoMappedProducts
    intent: List unmapped products in a pack builder
    question: Which products in a pack builder are still unmapped?
  - id: connectPackBuilder
    intent: Connect a pack builder to a client
    question: How do I connect a pack builder to a client?
  phrasing_ops: 9
  slug: ok-capsule-pack-builder-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Cart API from OK Capsule — 2 operation(s) for pack builder cart.
  name: OK Capsule Pack Builder Cart API
  phrasing_intents:
  - id: createPackBuilderWidgetCart
    intent: Create a pack builder cart
    question: How do I start a custom supplement pack in a widget?
  - id: getPackBuilderWidgetCart
    intent: Get a pack builder cart
    question: What products are in a customer's pack builder cart?
  phrasing_ops: 2
  slug: ok-capsule-pack-builder-cart-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Categories API from OK Capsule — 2 operation(s) for pack builder categories.
  name: OK Capsule Pack Builder Categories API
  phrasing_intents:
  - id: createPackBuilderCategory
    intent: Add a category to a pack builder
    question: How do I add a new category to a pack builder?
  - id: listPackBuildersCategories
    intent: List a pack builder's categories
    question: What categories are set up on a pack builder?
  - id: updatePackBuilderCategory
    intent: Rename or reorder a pack builder category
    question: Can I rename a category on a pack builder?
  - id: deletePackBuilderCategory
    intent: Delete a category from a pack builder
    question: How do I remove a category from a pack builder?
  phrasing_ops: 4
  slug: ok-capsule-pack-builder-categories-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Categories Products API from OK Capsule — 4 operation(s) for pack builder categories products.
  name: OK Capsule Pack Builder Categories Products API
  phrasing_intents:
  - id: createMultiplePackBuilderCategoryProduct
    intent: Add several products to a pack builder category
    question: How do I add a batch of client products to a pack builder category?
  - id: createPackBuildersCategoriesProducts
    intent: Add one product to a pack builder category
    question: How do I add a single client product to a pack builder category?
  - id: listPackBuildersCategoriesProducts
    intent: List a pack builder's categories and products
    question: What categories and products are attached to a pack builder?
  - id: updatePackBuilderCategoryProduct
    intent: Move a product within a pack builder category
    question: How do I change the display order of a product in a pack builder category?
  - id: deletePackBuilderCategory
    intent: Remove a product from a pack builder category
    question: How do I remove a product from a pack builder category?
  phrasing_ops: 5
  slug: ok-capsule-pack-builder-categories-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Client Products API from OK Capsule — 3 operation(s) for pack builder client products.
  name: OK Capsule Pack Builder Client Products API
  phrasing_intents:
  - id: createMultiplePackBuilderProduct
    intent: Add several client products to a pack builder
    question: How do I add a batch of client products to a pack builder?
  - id: createPackBuilderProduct
    intent: Add one client product to a pack builder
    question: How do I add a single client product to a pack builder?
  - id: listPackBuildersProducts
    intent: List a pack builder's client products
    question: Which client products are in a pack builder?
  - id: deletePackBuilderProduct
    intent: Remove a client product from a pack builder
    question: How do I remove a client product from a pack builder?
  phrasing_ops: 4
  slug: ok-capsule-pack-builder-client-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Integration Settings (Private) API from OK Capsule — 3 operation(s) for pack builder integration settings (private).
  name: OK Capsule Pack Builder Integration Settings (Private) API
  phrasing_intents:
  - id: createPackBuilderIntegrationSettings
    intent: Create pack builder integration settings
    question: How do I connect a pack builder to an integration?
  - id: listPackBuilderIntegrationSettings
    intent: List pack builder integration settings
    question: Which pack builders have integration settings configured?
  - id: getIntegrationSettingsTotalCount
    intent: Count pack builder integration settings
    question: How many pack builder integration settings exist?
  - id: getPackBuilderIntegrationSettings
    intent: Get pack builder integration settings
    question: What integration settings are configured for a pack builder?
  - id: updatePackBuilderIntegrationSettings
    intent: Update pack builder integration settings
    question: How do I change the integration settings of a pack builder?
  - id: deletePackBuilderIntegrationSettings
    intent: Delete pack builder integration settings
    question: How do I remove a pack builder integration?
  phrasing_ops: 6
  slug: ok-capsule-pack-builder-integration-settings-private-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder mapped products API from OK Capsule — 2 operation(s) for pack builder mapped products.
  name: OK Capsule Pack Builder mapped products API
  phrasing_intents:
  - id: getPackBuilderMappedProducts
    intent: List a pack builder's mapped products
    question: Which supplements are mapped to a pack builder?
  - id: setPackBuilderMappedProduct
    intent: Map an external product to a pack builder
    question: How do I map a supplement SKU from my external system to a pack builder?
  - id: deletePackBuilderMappedProduct
    intent: Unmap a product from a pack builder
    question: How do I remove a mapped product from a pack builder?
  phrasing_ops: 3
  slug: ok-capsule-pack-builder-mapped-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Settings API from OK Capsule — 1 operation(s) for pack builder settings.
  name: OK Capsule Pack Builder Settings API
  phrasing_intents:
  - id: createPackBuilderSettings
    intent: Create a pack builder's settings
    question: How do I set up the initial category, visual and protocol settings for a pack builder?
  - id: listPackBuildersSettings
    intent: Get a pack builder's settings
    question: What category, visual and protocol settings does a pack builder have?
  - id: updatePackBuilderSettings
    intent: Update a pack builder's settings
    question: How do I change the category, visual or protocol settings of a pack builder?
  - id: deletePackBuilderSettings
    intent: Delete a pack builder's settings
    question: How do I remove the settings from a pack builder?
  phrasing_ops: 4
  slug: ok-capsule-pack-builder-settings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Shipping Profiles API from OK Capsule — 1 operation(s) for pack builder shipping profiles.
  name: OK Capsule Pack Builder Shipping Profiles API
  phrasing_intents:
  - id: setPackBuilderShippingProfile
    intent: Add a shipping profile to a pack builder
    question: How do I set shipping rates for a pack builder in Shopify?
  phrasing_ops: 1
  slug: ok-capsule-pack-builder-shipping-profiles-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Types (Private) API from OK Capsule — 2 operation(s) for pack builder types (private).
  name: OK Capsule Pack Builder Types (Private) API
  phrasing_intents:
  - id: createPackBuilderType
    intent: Create a pack builder type
    question: How do I add a new pack builder type for supplement packs?
  - id: listPackBuilderTypes
    intent: List pack builder types
    question: Which pack builder types are available for building supplements?
  - id: getPackBuilderType
    intent: Get a pack builder type
    question: What does a specific pack builder type contain?
  - id: updatePackBuilderType
    intent: Rename a pack builder type
    question: Can I rename an existing pack builder type?
  - id: deletePackBuilderType
    intent: Delete a pack builder type
    question: How do I remove a pack builder type I no longer use?
  phrasing_ops: 5
  slug: ok-capsule-pack-builder-types-private-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Widget API from OK Capsule — 5 operation(s) for pack builder widget.
  name: OK Capsule Pack Builder Widget API
  phrasing_intents:
  - id: getPackBuilderWidget
    intent: Get a pack builder widget
    question: How do I get the widget for a pack builder?
  - id: getPackBuilderWidgetProducts
    intent: List products in a pack builder widget
    question: Which products are in a pack builder widget?
  - id: getPackBuilderWidgetCategoriesProducts
    intent: List categories and products in a builder
    question: What categories and products does a pack builder widget have?
  - id: getPackBuilderWidgetCategories
    intent: List categories in a pack builder widget
    question: Which categories are in a pack builder widget?
  - id: getPackBuilderWidgetProductsCategories
    intent: List products in one category of a builder
    question: What products are in a single category of a pack builder widget?
  phrasing_ops: 5
  slug: ok-capsule-pack-builder-widget-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Packaging Asset Groups API from OK Capsule — 3 operation(s) for packaging asset groups.
  name: OK Capsule Packaging Asset Groups API
  phrasing_intents:
  - id: createPackagingAssetGroup
    intent: Create a packaging asset group
    question: How do I create a packaging asset group for a new product line?
  - id: listPackagingAssetGroup
    intent: List packaging asset groups
    question: Which packaging asset groups exist for my product lines?
  - id: getPackagingAssetGroupTotalCount
    intent: Count packaging asset groups
    question: How many packaging asset groups are there?
  - id: getPackagingAssetGroup
    intent: Get a packaging asset group
    question: What products and labels are in a particular packaging asset group?
  - id: updatePackagingAssetGroup
    intent: Update a packaging asset group
    question: Can I change the SKU or maximum pouch count of an existing packaging asset group?
  - id: deletePackagingAssetGroup
    intent: Delete a packaging asset group
    question: How do I delete a packaging asset group?
  phrasing_ops: 6
  slug: ok-capsule-packaging-asset-groups-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage pamphlets
  name: OK Capsule Pamphlets API
  phrasing_intents:
  - id: getPubSpec
    intent: Get a pamphlet spec URL
    question: How do I get a pamphlet spec URL for an order line?
  - id: getPamphlet
    intent: Get a pamphlet URL
    question: How do I get the pamphlet URL for an order line?
  phrasing_ops: 2
  slug: ok-capsule-pamphlets-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage product lines (formerly brands).
  name: OK Capsule Product Lines API
  phrasing_intents:
  - id: createProductLine
    intent: Create a product line
    question: How do I add a new supplement product line?
  - id: listProductLines
    intent: List product lines
    question: Which supplement product lines are available?
  - id: getProductLineTotalCount
    intent: Count product lines
    question: How many product lines exist?
  - id: getProductLine
    intent: Get a product line
    question: What pouch material and shipping settings does a product line use?
  - id: updateProductLine
    intent: Update a product line
    question: How do I change the shipping email on an existing product line?
  - id: deleteProductLine
    intent: Delete a product line
    question: How do I delete a product line?
  - id: getPackagingAssetGroupProductLine
    intent: Get a product line's packaging group
    question: Which packaging asset group is attached to a product line?
  phrasing_ops: 7
  slug: ok-capsule-product-lines-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client product sets (a set is a client product composed of other client products)
  name: OK Capsule Product Sets API
  phrasing_intents:
  - id: createClientProductSet
    intent: Create a product set
    question: How do I bundle several supplements into one product set?
  - id: searchClientProductSets
    intent: Search product sets
    question: Which product sets contain a particular supplement?
  - id: getClientProductSet
    intent: Get a product set
    question: What supplements are in a given product set?
  - id: updateClientProductSet
    intent: Update a client product set
    question: How do I change the items in a client's product set?
  - id: deleteClientProductSet
    intent: Delete all items in a product set
    question: How do I clear every supplement out of a product set?
  - id: getClientProductSetItem
    intent: Get one item in a product set
    question: How do I look up a single supplement in a product set?
  - id: deleteClientProductSetItem
    intent: Delete one item from a product set
    question: How do I remove a single supplement from a product set?
  phrasing_ops: 7
  slug: ok-capsule-product-sets-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client products
  name: OK Capsule Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new supplement product?
  - id: listProducts
    intent: List products
    question: What products do we carry?
  - id: getProductTotalCount
    intent: Count products
    question: How many products are in the catalog?
  - id: getProduct
    intent: Retrieve a product
    question: What are the details of one product?
  - id: updateProduct
    intent: Update a product
    question: Can I change a product's price or description?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from the catalog?
  phrasing_ops: 6
  slug: ok-capsule-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: List of statuses for resources
  name: OK Capsule Statuses API
  phrasing_intents:
  - id: listStatuses
    intent: List all statuses
    question: What status values can I use for orders?
  phrasing_ops: 1
  slug: ok-capsule-statuses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Sync Processes API from OK Capsule — 2 operation(s) for sync processes.
  name: OK Capsule Sync Processes API
  phrasing_intents:
  - id: listSyncProcesses
    intent: List sync processes
    question: Which sync processes have run for a client?
  - id: getSyncProcess
    intent: Get a sync process
    question: What state is a particular sync process in?
  phrasing_ops: 2
  slug: ok-capsule-sync-processes-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Telemetry API from OK Capsule — 2 operation(s) for telemetry.
  name: OK Capsule Telemetry API
  phrasing_intents:
  - id: createTelemetry
    intent: Record a telemetry event
    question: How do I record a custom telemetry event?
  - id: listCollectTelemetry
    intent: List telemetry events
    question: What telemetry events have been collected?
  - id: collectTelemetry
    intent: Collect telemetry data from a session
    question: How do I send telemetry data from a user's session?
  phrasing_ops: 3
  slug: ok-capsule-telemetry-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The UPC Codes API from OK Capsule — 3 operation(s) for upc codes.
  name: OK Capsule UPC Codes API
  phrasing_intents:
  - id: listUpcCodes
    intent: List UPC codes
    question: Which products have a given UPC code?
  - id: createUpcCode
    intent: Create a UPC code
    question: How do I add a new UPC code for a product?
  - id: getUpcCode
    intent: Get a UPC code
    question: What brand and country are recorded on a UPC code?
  - id: updateUpcCode
    intent: Update a UPC code
    question: Can I change the brand on an existing UPC code?
  - id: deleteUpcCode
    intent: Delete a UPC code
    question: How do I remove a UPC code from a product?
  - id: attachOkcProductToUpcCode
    intent: Link a product to a UPC code
    question: How do I attach an OKC product to a UPC code?
  - id: detachOkcProductFromUpcCode
    intent: Unlink a product from a UPC code
    question: How do I unlink an OKC product from a UPC code?
  phrasing_ops: 7
  slug: ok-capsule-upc-codes-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client users
  name: OK Capsule Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the system?
  - id: listUsers
    intent: List users
    question: How do I get a list of all users?
  - id: getUserTotalCount
    intent: Count users
    question: How many users are in the system?
  - id: getUser
    intent: Get a user
    question: How do I look up one user by ID?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's email or roles?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the system?
  phrasing_ops: 6
  slug: ok-capsule-users-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/ok-capsule/capabilities/ok-capsule-capability-edges.yml
  title: OK Capsule Business Capability Map
  type: CapabilityMap
  url: capabilities/ok-capsule-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/overlays/ok-capsule-core-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ok-capsule-core-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://okcapsule.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.okcapsule.app/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.okcapsule.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api2-docs.okcapsule.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.okcapsule.app/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/ok-capsule-918b959a076c/en
- group: company
  title: ''
  type: Blog
  url: https://okcapsule.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/okcapsule
- group: commercial
  title: ''
  type: Pricing
  url: https://okcapsule.com/pricing/plans
- group: start
  title: ''
  type: SignUp
  url: https://portal.okcapsule.app/
- group: start
  title: ''
  type: Login
  url: https://portal.okcapsule.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okcapsule.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okcapsule.com/privacy-policy
- group: agent
  title: OK Capsule MCP Server
  type: MCPServer
  url: https://storefront.okcapsule.app/mcp
- group: build
  href: https://artifacts.apis.io/ok-capsule/packages/ok-capsule-packages.yml
  title: ''
  type: Packages
  url: packages/ok-capsule-packages.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/well-known/ok-capsule-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ok-capsule-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/llms/ok-capsule-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ok-capsule-llms.txt
- group: design
  href: https://artifacts.apis.io/ok-capsule/conformance/ok-capsule-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ok-capsule-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/conformance/ok-capsule-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ok-capsule-conformance.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/errors/ok-capsule-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ok-capsule-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/lifecycle/ok-capsule-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ok-capsule-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ok-capsule/lifecycle/ok-capsule-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ok-capsule-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/scopes/ok-capsule-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ok-capsule-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/authentication/ok-capsule-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ok-capsule-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/security/ok-capsule-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ok-capsule-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/conventions/ok-capsule-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ok-capsule-conventions.yml
- group: start
  href: https://artifacts.apis.io/ok-capsule/sandbox/ok-capsule-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ok-capsule-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/data-model/ok-capsule-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ok-capsule-data-model.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/components/ok-capsule-components.yml
  title: ''
  type: Components
  url: components/ok-capsule-components.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/plans/ok-capsule-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ok-capsule-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ok-capsule/rate-limits/ok-capsule-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ok-capsule-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/terms/ok-capsule-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ok-capsule-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/privacy/ok-capsule-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ok-capsule-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/eligibility/ok-capsule-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ok-capsule-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ok-capsule/ai-preferences/ok-capsule-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ok-capsule-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/data-license/ok-capsule-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ok-capsule-data-license.yml
created: '2026-08-26'
description: 'OK Capsule is an on-demand, private-label supplement manufacturing and fulfillment platform. Health brands, telehealth providers, clinics and retailers use it to launch personalized daily vitamin packs without minimum order quantities, inventory or upfront deposits. The platform exposes its whole supply chain programmatically: a REST Core API V2 (199 operations across clients, consumers, orders, order lines, fulfillments, assemblies, batches, billings, product lines, pack builders and UPC codes) and a production remote MCP server that publishes the same catalog, pack-building, order and fulfillment surface as OAuth 2.1 scoped tools for Claude, ChatGPT, Gemini and other MCP hosts. Supplements are manufactured in cGMP-certified, FDA-registered facilities and lot-tested by ISO 17025 accredited third-party labs.'
finops:
- has_sources: true
  method: derived
  name: OK Capsule Finops
  primary_unit: 30 day pack
  service_category: ''
  slug: ok-capsule-finops
  template: false
image: https://okcapsule.com/og-preview.png
layout: provider
mcp_servers:
- description: A production remote MCP server that exposes the OK Capsule supplement platform — brands and catalog, product intelligence, the pack builder, recommendation validation, consumers, orders and fulfillmen
  name: OK Capsule MCP Server
  slug: ok-capsule-mcp-server
modified: '2026-08-26'
name: OK Capsule
nav: Providers
network: true
overview: 'OK Capsule publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Assemblies API, Authentication API, Batches API, and 40 more. Tagged areas include Supplements, Nutrition, Health, Manufacturing, and Fulfillment.


  The OK Capsule catalog on APIs.io includes 1 Spectral governance ruleset.


  OK Capsule''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: OK Capsule Plans Pricing
  plan_count: 3
  slug: ok-capsule-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: OK Capsule Rate Limits
  slug: ok-capsule-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: OK Capsule API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 13
  slug: ok-capsule-rules
scopes:
- name: OK Capsule Scopes
  scope_count: 16
  slug: ok-capsule-scopes
  summary_line: 16 scopes · authorization_code/refresh_token
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.59
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 56.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ok-capsule/ok-capsule-2026-09-02T150831.png
security:
- kind: authentication
  name: OK Capsule Authentication
  slug: ok-capsule-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OK Capsule Domain Security
  slug: ok-capsule-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: ok-capsule-create-personalized-supplement-order
  slug: ok-capsule-create-personalized-supplement-order
  url: https://artifacts.apis.io/ok-capsule/skills/ok-capsule-create-personalized-supplement-order.md
- name: ok-capsule-operate-catalog-via-mcp
  slug: ok-capsule-operate-catalog-via-mcp
  url: https://artifacts.apis.io/ok-capsule/skills/ok-capsule-operate-catalog-via-mcp.md
- name: ok-capsule-track-order-to-delivery
  slug: ok-capsule-track-order-to-delivery
  url: https://artifacts.apis.io/ok-capsule/skills/ok-capsule-track-order-to-delivery.md
slug: ok-capsule
tags:
- Supplements
- Nutrition
- Health
- Manufacturing
- Fulfillment
- E-Commerce
- Personalization
- Order
- Shipping
- Agents
- MCP
- Telehealth
website: https://okcapsule.com/
---
