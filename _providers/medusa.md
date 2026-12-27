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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Medusa's GraphQL surface over the store data core. The schema in this repo was derived from the OAS output schemas published in the medusajs/medusa repository; Medusa does not publish a hosted, intros
  name: Medusa GraphQL API
  slug: medusa-graphql-api
- description: Medusa hosts a Streamable HTTP Model Context Protocol server at https://docs.medusajs.com/mcp. It exposes the Medusa documentation to coding agents plus curated implementation-guide tools for data mig
  name: Medusa MCP Remote Server
  slug: medusa-mcp-server
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: API keys can be used for authentication or resource-scoping. A secret API key can be used to authenticate admin users. A publishable API key can be used to scope client requests to one or more sales c
  name: Medusa Api Keys API
  phrasing_intents:
  - id: GetApiKeys
    intent: List API keys
    question: Which API keys have been revoked or deleted?
  - id: PostApiKeys
    intent: Create an API key
    question: How do I create a secret API key for admin authentication?
  - id: GetApiKeysId
    intent: Get an API key
    question: What title and type does a specific API key have?
  - id: PostApiKeysId
    intent: Update an API key's title
    question: Can I rename an existing API key?
  - id: DeleteApiKeysId
    intent: Delete an admin API key
    question: Can I delete a secret admin API key I issued by mistake?
  - id: PostApiKeysIdRevoke
    intent: Revoke an API key
    question: How do I revoke a secret API key so it can't authenticate anymore?
  - id: PostApiKeysIdSalesChannels
    intent: Scope a publishable key to sales channels
    question: How do I restrict a publishable API key to specific sales channels?
  phrasing_ops: 7
  slug: medusa-api-keys-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Auth API routes allow you to manage an admin user's authentication.
  name: Medusa Auth API
  phrasing_intents:
  - id: DeleteMfaFactorsId
    intent: Disable a user's MFA factor
    question: How do I turn off a multi-factor authentication factor for a user?
  - id: PostSession
    intent: Set an admin session cookie
    question: How do I set the admin session cookie after authenticating with a provider?
  - id: DeleteSession
    intent: Delete the admin session cookie
    question: How do I clear the admin session cookie?
  - id: PostAdminAuthTokenRefresh
    intent: Refresh an admin authentication token
    question: How do I refresh an admin user's token after third-party login?
  - id: GetUserProviders
    intent: List admin authentication providers
    question: Which authentication providers are available to admin users?
  - id: PostActor_typeAuth_provider
    intent: Authenticate an admin with a provider
    question: How do I authenticate an admin user with Google or another provider?
  - id: PostActor_typeAuth_providerCallback
    intent: Complete admin login from a provider callback
    question: How do I finish an admin login after a third-party provider redirects back?
  - id: PostActor_typeAuth_provider_register
    intent: Get a registration token for an admin
    question: How do I get a registration JWT token for an admin user?
  phrasing_ops: 19
  slug: medusa-auth-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: The [auth_provider] API from Medusa — 1 operation(s) for [auth_provider].
  name: Medusa [auth Provider] API
  phrasing_intents:
  - id: PostAuth_providerUser
    intent: Create an admin user for an auth provider
    question: How do I create an admin user in Medusa for an OIDC provider?
  phrasing_ops: 1
  slug: medusa-auth-provider-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A campaign is a group of promotions that have the same conditions, such as start and end dates. These API routes allow admin users to manage campaigns, their conditions, and promotions that belong to '
  name: Medusa Campaigns API
  phrasing_intents:
  - id: GetCampaigns
    intent: List campaigns
    question: Which campaigns are running in my store?
  - id: PostCampaigns
    intent: Create a campaign
    question: How do I create a new campaign with a budget and dates?
  - id: GetCampaignsId
    intent: Get a campaign
    question: What are the start and end dates of a campaign?
  - id: PostCampaignsId
    intent: Update a campaign
    question: How do I change the end date of an existing campaign?
  - id: DeleteCampaignsId
    intent: Delete a campaign
    question: How do I delete a campaign?
  - id: PostCampaignsIdPromotions
    intent: Add or remove promotions from a campaign
    question: How do I add promotions to a campaign?
  phrasing_ops: 6
  slug: medusa-campaigns-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A cart is a virtual shopping bag that customers can use to add items they want to purchase. A cart is then used to checkout and place an order. These API routes allow customers to create and manage th
  name: Medusa Carts API
  phrasing_intents:
  - id: PostCarts
    intent: Create a cart
    question: How do I start a new shopping cart for a guest?
  - id: GetCartsId
    intent: Get a cart
    question: What items and totals are in a cart?
  - id: PostCartsId
    intent: Update a cart
    question: How do I change a cart's shipping address?
  - id: PostCartsIdComplete
    intent: Complete a cart and place an order
    question: How do I turn a cart into an order?
  - id: PostCartsIdCustomer
    intent: Log in a guest cart to a customer
    question: How do I attach a guest cart to a logged-in customer?
  - id: PostCartsIdGiftCards
    intent: Add a gift card to a cart
    question: How do I apply a gift card code to a cart?
  - id: DeleteCartsIdGiftCards
    intent: Remove a gift card from a cart
    question: How do I remove a gift card from a cart?
  - id: PostCartsIdLineItems
    intent: Add a product to a cart
    question: How do I add a product variant to a cart?
  phrasing_ops: 15
  slug: medusa-carts-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An admin creates a claim for an order when a customer reports that an item is defective or incorrect. Using these API routes, admin users manage order claims, their items, and more.
  name: Medusa Claims API
  phrasing_intents:
  - id: GetClaims
    intent: List claims on an order
    question: Which claims have been filed on a customer's order?
  - id: PostClaims
    intent: Create a claim on an order
    question: How do I open a claim for a defective item on an order?
  - id: GetClaimsId
    intent: Get a claim
    question: What are the details of a specific claim?
  - id: PostClaimsIdCancel
    intent: Cancel a claim and its return
    question: How do I cancel a claim and its associated return?
  - id: PostClaimsIdClaimItems
    intent: Add items to a claim
    question: How do I add defective order items to a claim?
  - id: PostClaimsIdClaimItemsAction_id
    intent: Update an item on a claim
    question: How do I change the quantity of an item on a claim?
  - id: DeleteClaimsIdClaimItemsAction_id
    intent: Remove an item from a claim
    question: How do I remove a defective item from a claim?
  - id: PostClaimsIdInboundItems
    intent: Add return items to a claim
    question: How do I add returned items to a claim?
  phrasing_ops: 21
  slug: medusa-claims-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A product collection organizes products into a collection for marketing purposes. For example, a summer collection. These API routes allow admin users to manage collections and the products in them.
  name: Medusa Collections API
  phrasing_intents:
  - id: GetCollections
    intent: List product collections (admin)
    question: Which product collections exist in the admin store?
  - id: PostCollections
    intent: Create a product collection
    question: How do I create a new product collection?
  - id: GetCollectionsId
    intent: Get a product collection (admin)
    question: How do I look up one product collection by ID?
  - id: PostCollectionsId
    intent: Update a product collection
    question: Can I rename an existing product collection?
  - id: DeleteCollectionsId
    intent: Delete a product collection
    question: How do I delete a product collection?
  - id: PostCollectionsIdProducts
    intent: Add or remove products from a collection
    question: How do I add products to a collection?
  - id: getStoreCollections
    intent: List product collections (store)
    question: What product collections are available to customers on the storefront?
  - id: getStoreCollectionsById
    intent: Get a product collection (store)
    question: How do I fetch one collection for the storefront?
  phrasing_ops: 8
  slug: medusa-collections-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A store can use unlimited currencies, and each region must be associated with at least one currency. Currencies are defined by the Currency Module. Currency API Routes allow admins to list and update '
  name: Medusa Currencies API
  phrasing_intents:
  - id: GetCurrencies
    intent: List currencies in the admin
    question: Which currencies are configured in the admin?
  - id: GetCurrenciesCode
    intent: Get a currency by code
    question: What are the details of one currency?
  - id: getStoreCurrencies
    intent: List store currencies
    question: What currencies does the storefront support?
  - id: getStoreCurrenciesByCode
    intent: Get a store currency by code
    question: How do I get one storefront currency by its code?
  phrasing_ops: 4
  slug: medusa-currencies-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Customers can be organized into groups. These groups are useful for segregation and marketing purposes. For example, you can provide different prices for specific customers by creating a price list co
  name: Medusa Customer Groups API
  phrasing_intents:
  - id: GetCustomerGroups
    intent: List customer groups
    question: Which customer groups exist in my store?
  - id: PostCustomerGroups
    intent: Create a customer group
    question: How do I create a group for a VIP customer segment?
  - id: GetCustomerGroupsId
    intent: Get a customer group
    question: What are the details of one customer group?
  - id: PostCustomerGroupsId
    intent: Update a customer group
    question: Can I rename an existing customer group?
  - id: DeleteCustomerGroupsId
    intent: Delete a customer group
    question: How do I remove a customer group?
  - id: PostCustomerGroupsIdCustomers
    intent: Add or remove customers from a group
    question: How do I add a customer to a customer group?
  phrasing_ops: 6
  slug: medusa-customer-groups-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Customers can either be created when they register through the Store APIs, or created by the admin using the Admin APIs. These API routes allow admin users to manage customers in their store.
  name: Medusa Customers API
  phrasing_intents:
  - id: GetCustomers
    intent: List customers
    question: How do I get a list of all customers in the admin store?
  - id: PostCustomers
    intent: Create a customer
    question: How do I create a new customer record with an email, name and phone number?
  - id: GetCustomersId
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: PostCustomersId
    intent: Update a customer
    question: How do I change an existing customer's email or phone number?
  - id: DeleteCustomersId
    intent: Delete a customer
    question: How do I delete a customer?
  - id: GetCustomersIdAddresses
    intent: List a customer's addresses
    question: How do I list all addresses on a customer?
  - id: PostCustomersIdAddresses
    intent: Add an address to a customer
    question: How do I add a new billing or shipping address to a customer?
  - id: GetCustomersIdAddressesAddress_id
    intent: Get a customer's address
    question: How do I look up one address on a customer?
  phrasing_ops: 19
  slug: medusa-customers-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A draft order is an order created by the admin user. This is useful for orders created offline or from clients other than a storefront, such as a third-party integration. These API routes allow admin '
  name: Medusa Draft Orders API
  phrasing_intents:
  - id: GetDraftOrders
    intent: List draft orders
    question: Which draft orders have I created for a particular customer?
  - id: PostDraftOrders
    intent: Create a draft order
    question: How do I create a draft order for a customer who placed an order offline?
  - id: GetDraftOrdersId
    intent: Get a draft order
    question: What items and totals are on a draft order?
  - id: PostDraftOrdersId
    intent: Update a draft order
    question: Can I change the billing or shipping address on a draft order?
  - id: DeleteDraftOrdersId
    intent: Delete a draft order
    question: How do I delete a draft order I no longer need?
  - id: PostDraftOrdersIdConvertToOrder
    intent: Convert a draft order to an order
    question: How do I turn a draft order into a real order?
  - id: PostDraftOrdersIdEdit
    intent: Start an edit on a draft order
    question: How do I begin changing the items or shipping on a draft order?
  - id: DeleteDraftOrdersIdEdit
    intent: Cancel an unconfirmed draft order edit
    question: How do I cancel a draft order edit that hasn't been confirmed yet?
  phrasing_ops: 21
  slug: medusa-draft-orders-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An exchange is the replacement of an item that the customer ordered with another. These API routes allow admin users to create and manage exchanges.
  name: Medusa Exchanges API
  phrasing_intents:
  - id: GetExchanges
    intent: List exchanges
    question: Which exchanges have been created for a given order?
  - id: PostExchanges
    intent: Create an exchange for an order
    question: How do I start an exchange for a customer's order?
  - id: GetExchangesId
    intent: Get an exchange
    question: What items and shipping are included in a specific exchange?
  - id: PostExchangesIdCancel
    intent: Cancel an exchange and its return
    question: How do I cancel an exchange request before it's confirmed?
  - id: PostExchangesIdInboundItems
    intent: Add return items to an exchange
    question: How do I add the items a customer is returning to an exchange?
  - id: PostExchangesIdInboundItemsAction_id
    intent: Update a return item in an exchange
    question: Can I change the quantity of a return item in an exchange?
  - id: DeleteExchangesIdInboundItemsAction_id
    intent: Remove a return item from an exchange
    question: How do I remove a returned item from an exchange?
  - id: PostExchangesIdInboundShippingMethod
    intent: Add a return shipping method to an exchange
    question: How do I add a shipping method for the items being returned in an exchange?
  phrasing_ops: 18
  slug: medusa-exchanges-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Feature flags are used to enable or disable certain features in your Medusa application. These API routes allow admin users to view feature flags.
  name: Medusa Feature Flags API
  phrasing_intents:
  - id: GetFeatureFlags
    intent: List feature flags
    question: Which feature flags are enabled in my Medusa store?
  phrasing_ops: 1
  slug: medusa-feature-flags-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A fulfillment provider is a third-party integration or custom logic used to fulfill an order's items. Fulfillment providers are installed as module providers.
  name: Medusa Fulfillment Providers API
  phrasing_intents:
  - id: GetFulfillmentProviders
    intent: List fulfillment providers
    question: Which fulfillment providers are installed and enabled?
  - id: GetFulfillmentProvidersIdOptions
    intent: List a fulfillment provider's options
    question: What options does a particular fulfillment provider expose?
  phrasing_ops: 2
  slug: medusa-fulfillment-providers-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A fulfillment set is a general form or way of fulfillment, such as "shipping" or "pick up". All fulfillment-related configurations in a store are related to a fulfillment set. These API routes allow a
  name: Medusa Fulfillment Sets API
  phrasing_intents:
  - id: DeleteFulfillmentSetsId
    intent: Delete a fulfillment set
    question: How do I remove a fulfillment set like shipping or pickup?
  - id: PostFulfillmentSetsIdServiceZones
    intent: Add a service zone to a fulfillment set
    question: How do I add a new service zone to a fulfillment set?
  - id: GetFulfillmentSetsIdServiceZonesZone_id
    intent: Get a service zone on a fulfillment set
    question: What geo zones does a service zone on a fulfillment set cover?
  - id: PostFulfillmentSetsIdServiceZonesZone_id
    intent: Update a service zone on a fulfillment set
    question: How do I change the name or geo zones of a service zone on a fulfillment set?
  - id: DeleteFulfillmentSetsIdServiceZonesZone_id
    intent: Remove a service zone from a fulfillment set
    question: How do I remove a service zone from a fulfillment set?
  phrasing_ops: 5
  slug: medusa-fulfillment-sets-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A fulfillment is created for items in an order, return, exchanges, or claims to deliver items to/from the customer. These API routes allow admin users to manage fulfillments.
  name: Medusa Fulfillments API
  phrasing_intents:
  - id: PostFulfillments
    intent: Create a fulfillment for an order
    question: How do I create a fulfillment for an order?
  - id: PostFulfillmentsIdCancel
    intent: Cancel a fulfillment
    question: Can I cancel a fulfillment that has already been shipped?
  - id: PostFulfillmentsIdShipment
    intent: Create a shipment for a fulfillment
    question: How do I create a shipment for a fulfillment?
  phrasing_ops: 3
  slug: medusa-fulfillments-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A gift card is a prepaid card that can be used to pay for items during checkout. Gift cards can be purchased by customers, or created by admin users. When a gift card is redeemed, its amount is added '
  name: Medusa Gift Cards API
  phrasing_intents:
  - id: GetGiftCards
    intent: List gift cards
    question: Which gift cards exist in the admin store?
  - id: PostGiftCards
    intent: Create a gift card
    question: How do I issue a new gift card with a code and value?
  - id: GetGiftCardsId
    intent: Get a gift card
    question: What are the details of a specific gift card?
  - id: PostGiftCardsId
    intent: Update a gift card
    question: Can I change the value or expiry of an existing gift card?
  - id: GetGiftCardsIdOrders
    intent: List orders a gift card was used in
    question: In which orders was a given gift card redeemed?
  - id: GetGiftCardsIdorcode
    intent: Look up a gift card by ID or code
    question: How do I redeem a gift card when I only have its code?
  phrasing_ops: 6
  slug: medusa-gift-cards-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: The Index Module is a tool to perform high-performance queries across modules, for example, to filter linked modules. The Index Module is currently experimental and is hidden behind a feature flag. Le
  name: Medusa Index API
  phrasing_intents:
  - id: GetIndexDetails
    intent: Get the index module's status and metadata
    question: When was the index last synced and what key was it synced to?
  - id: PostIndexSync
    intent: Reindex the index module
    question: How do I force a full reindex of the index?
  phrasing_ops: 2
  slug: medusa-index-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An inventory item is a stock-kept product whose inventory is managed. These API routes allow admin users to manage inventory items.
  name: Medusa Inventory Items API
  phrasing_intents:
  - id: GetInventoryItems
    intent: List inventory items
    question: Which products are tracked in inventory?
  - id: PostInventoryItems
    intent: Create an inventory item
    question: How do I add a new product to inventory?
  - id: PostInventoryItemsExport
    intent: Export inventory items to CSV
    question: How do I export all inventory items as a CSV?
  - id: PostInventoryItemsLocationLevelsBatch
    intent: Create, update or delete inventory levels in bulk
    question: How do I bulk update inventory levels across all locations?
  - id: GetInventoryItemsId
    intent: Get an inventory item
    question: What are the details of one inventory item?
  - id: PostInventoryItemsId
    intent: Update an inventory item
    question: How do I change the weight or dimensions of an inventory item?
  - id: DeleteInventoryItemsId
    intent: Delete an inventory item
    question: How do I remove an inventory item?
  - id: GetInventoryItemsIdLocationLevels
    intent: List an inventory item's location levels
    question: How much stock of an item is held at each location?
  phrasing_ops: 12
  slug: medusa-inventory-items-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An admin can invite new users to manage their team. This allows new users to authenticate as admins and perform admin functionalities. These API routes allow admin users to manage invites.
  name: Medusa Invites API
  phrasing_intents:
  - id: GetInvites
    intent: List admin invites
    question: Which admin invites have been sent out?
  - id: PostInvites
    intent: Invite a new admin
    question: How do I invite a new admin to my store?
  - id: PostInvitesAccept
    intent: Accept an admin invite
    question: How does a new admin accept an invite?
  - id: GetInvitesId
    intent: Get an admin invite
    question: What are the details of one admin invite?
  - id: DeleteInvitesId
    intent: Delete an admin invite
    question: How do I withdraw an admin invite?
  - id: PostInvitesIdResend
    intent: Resend an admin invite
    question: Can I resend an admin invite?
  phrasing_ops: 6
  slug: medusa-invites-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An admin can modify the layout of their admin dashboard. This allows admins to customize their dashboard to their preferences and needs. These API routes allow admin users to manage layouts.
  name: Medusa Layouts API
  phrasing_intents:
  - id: GetLayoutsConfigurations
    intent: List admin dashboard layout configurations
    question: Which custom dashboard layouts have admin users saved?
  - id: GetLayoutsZoneConfiguration
    intent: List a zone's layout configurations
    question: What layout configurations exist for a particular dashboard zone?
  - id: PostLayoutsZoneConfiguration
    intent: Save a layout configuration for a zone
    question: How do I customize the dashboard layout for a zone?
  - id: DeleteLayoutsZoneConfiguration
    intent: Clear a zone's layout configurations
    question: How do I reset a zone's dashboard layout to system defaults?
  phrasing_ops: 4
  slug: medusa-layouts-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A locale is a language that content is translated into for customers to view in a storefront. Medusa installs locales by default. These API routes allow admin users to retrieve and view locales.
  name: Medusa Locales API
  phrasing_intents:
  - id: GetLocales
    intent: List supported locales
    question: Which locales are supported in my store?
  - id: GetLocalesCode
    intent: Get a locale by code
    question: What are the details of a specific locale?
  - id: getStoreLocales
    intent: List locales for the storefront
    question: Which locales can customers choose from in the storefront?
  phrasing_ops: 3
  slug: medusa-locales-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'Multi-factor authentication (MFA) adds an extra layer of security to admin accounts by requiring additional verification factors during login, such as a TOTP code or a recovery code. These API routes '
  name: Medusa Multi-Factor Authentication API
  phrasing_intents:
  - id: PostMfaChallengesIdVerify
    intent: Verify an MFA challenge and get a JWT
    question: How do I finish admin login with a TOTP code?
  - id: GetMfaFactors
    intent: List my MFA factors
    question: Which multi-factor factors are registered on my admin account?
  - id: PostMfaFactors
    intent: Start enrolling a new MFA factor
    question: How do I add a new authenticator app factor to my admin account?
  - id: PostMfaFactorsIdVerify
    intent: Verify and enable an MFA factor
    question: How do I confirm a pending MFA factor so I can use it?
  - id: PostMfaRecoveryCodes
    intent: Generate recovery codes for MFA
    question: How do I get backup codes if I lose my authenticator?
  phrasing_ops: 5
  slug: medusa-multi-factor-authentication-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Multi-factor authentication (MFA) factors are additional ways to verify a customer's identity during login, in addition to their password. Examples of MFA factors include authenticator apps, SMS messa
  name: Medusa Multi-Factor Authentication (MFA) Factors API
  phrasing_intents:
  - id: PostMfaChallengesIdVerify
    intent: Verify an MFA challenge and get a JWT
    question: How do I finish login with a TOTP code or recovery code?
  - id: GetMfaFactors
    intent: List my MFA factors
    question: Which multi-factor authentication factors are registered on my account?
  - id: PostMfaFactors
    intent: Start enrolling a new MFA factor
    question: How do I set up an authenticator app for two-factor login?
  - id: DeleteMfaFactorsId
    intent: Disable an MFA factor
    question: How do I turn off an authenticator app factor I no longer use?
  - id: PostMfaFactorsIdVerify
    intent: Verify and enable a pending MFA factor
    question: How do I finish setting up an authenticator app factor?
  - id: PostMfaRecoveryCodes
    intent: Generate new MFA recovery codes
    question: How do I get a new set of single-use recovery codes?
  phrasing_ops: 6
  slug: medusa-multi-factor-authentication-mfa-factors-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A notification informs an admin user of store changes or status changes of background tasks. These API routes allow admin users to view and manage notifications.
  name: Medusa Notifications API
  phrasing_intents:
  - id: GetNotifications
    intent: List admin notifications
    question: Which notifications have been sent to store admins?
  - id: GetNotificationsId
    intent: Get an admin notification
    question: What does a specific admin notification say?
  phrasing_ops: 2
  slug: medusa-notifications-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An order change is a proposed change to an order, such as adding or removing items, changing shipping methods, and more. They can be associated with order edits, claims, or exchanges. These API routes
  name: Medusa Order Changes API
  phrasing_intents:
  - id: PostOrderChangesId
    intent: Update an order change
    question: Can I change whether an exchange carries over the original order's promotions?
  phrasing_ops: 1
  slug: medusa-order-changes-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An order edit is a change to an order's details, such as items, shipping methods, and more. Changes made by an order edit are only applied on the order once they're confirmed. The order's previous ver
  name: Medusa Order Edits API
  phrasing_intents:
  - id: PostOrderEdits
    intent: Create an order edit
    question: How do I start editing an order without changing it yet?
  - id: DeleteOrderEditsId
    intent: Cancel an order edit
    question: How do I cancel an order edit request before it's confirmed?
  - id: PostOrderEditsIdConfirm
    intent: Confirm an order edit
    question: How do I apply the changes in an order edit to the order?
  - id: PostOrderEditsIdItems
    intent: Add new items to an order edit
    question: How do I add a new product to an order edit?
  - id: PostOrderEditsIdItemsItemItem_id
    intent: Change an item's quantity in an edit
    question: How do I change the quantity of an item in an order edit?
  - id: PostOrderEditsIdItemsAction_id
    intent: Update an added item in an edit
    question: How do I change the quantity of an item I added to an order edit?
  - id: DeleteOrderEditsIdItemsAction_id
    intent: Remove an added item from an edit
    question: How do I remove an item I added to an order edit?
  - id: PostOrderEditsIdRequest
    intent: Request an order edit
    question: How do I send an order edit request to the customer?
  phrasing_ops: 11
  slug: medusa-order-edits-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: An order is a purchase made by a customer through a storefront. Orders can also originally be created as draft orders. These API routes allow admin users to view and manage orders.
  name: Medusa Orders API
  phrasing_intents:
  - id: GetOrders
    intent: List orders
    question: Which orders have been placed in a given region?
  - id: PostOrdersExport
    intent: Export orders to CSV
    question: How do I export all orders to a CSV file?
  - id: GetOrdersId
    intent: Get an order
    question: What are the details of one order?
  - id: PostOrdersId
    intent: Update an order
    question: Can I change the shipping address on an order?
  - id: PostOrdersIdArchive
    intent: Archive an order
    question: How do I archive an order?
  - id: PostOrdersIdCancel
    intent: Cancel an order
    question: Can I cancel an order that has already been paid?
  - id: GetOrdersIdChanges
    intent: List changes made to an order
    question: What changes have been made to an order over time?
  - id: PostOrdersIdComplete
    intent: Mark an order as completed
    question: How do I mark an order as completed?
  phrasing_ops: 26
  slug: medusa-orders-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A payment collection is one or more payments of an order. They're also used for outstanding payments due to order exchanges or claims. Every purchase or request for payment starts with a payment colle
  name: Medusa Payment Collections API
  phrasing_intents:
  - id: PostPaymentCollections
    intent: Create a payment collection for an order
    question: How do I create a payment collection for an order?
  - id: DeletePaymentCollectionsId
    intent: Delete a payment collection
    question: How do I delete a payment collection?
  - id: PostPaymentCollectionsIdMarkAsPaid
    intent: Mark a payment collection as paid
    question: How do I mark a payment collection as paid?
  - id: PostPaymentCollectionsIdPaymentSessions
    intent: Initialize a payment session in a payment collection
    question: How do I initialize a payment session inside a payment collection?
  - id: postStorePaymentCollections
    intent: Create a payment collection for a cart
    question: How do I create a payment collection for a cart during checkout?
  - id: postStorePaymentCollectionsByIdPaymentSessions
    intent: Initialize a payment session on a payment collection
    question: How do I start a payment session in checkout for a payment collection?
  phrasing_ops: 6
  slug: medusa-payment-collections-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Each region has a set of payment providers enabled. During checkout, you retrieve the available payment providers in the customer's region to show them to the customer. Customers then choose their pre
  name: Medusa Payment Providers API
  phrasing_intents:
  - id: GetPaymentProviders
    intent: List payment providers for a region
    question: Which payment methods are enabled in a region?
  phrasing_ops: 1
  slug: medusa-payment-providers-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A payment is created when a payment amount is authorized. The payment can then be captured or refunded. A payment is created from the payment session that was authorized, and it belongs to the payment
  name: Medusa Payments API
  phrasing_intents:
  - id: GetPayments
    intent: List payments
    question: Which payments have been captured on a payment session?
  - id: GetPaymentsPaymentProviders
    intent: List payment providers
    question: Which payment providers are enabled in the store?
  - id: GetPaymentsId
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: PostPaymentsIdCapture
    intent: Capture a payment
    question: How do I capture the authorized amount on a payment?
  - id: PostPaymentsIdRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  phrasing_ops: 5
  slug: medusa-payments-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A plugin is a package of reusable Medusa customizations that you can install in any Medusa application. Plugins can be used to add new functionality, such as wishlists, or integrate third-party servic
  name: Medusa Plugins API
  phrasing_intents:
  - id: GetPlugins
    intent: List installed plugins
    question: Which plugins are installed in my Medusa app?
  phrasing_ops: 1
  slug: medusa-plugins-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A price list is a group of prices applied if the specified conditions and rules are satisfied. Price lists are useful for sales or special prices for special conditions, such as applying prices for a '
  name: Medusa Price Lists API
  phrasing_intents:
  - id: GetPriceLists
    intent: List price lists
    question: Which price lists are set up for special customer pricing?
  - id: PostPriceLists
    intent: Create a price list
    question: How do I create a price list for a seasonal sale?
  - id: GetPriceListsId
    intent: Get a price list
    question: What rules and prices are in a particular price list?
  - id: PostPriceListsId
    intent: Update a price list
    question: How do I change the end date of an existing price list?
  - id: DeletePriceListsId
    intent: Delete a price list
    question: How do I delete a price list I no longer use?
  - id: GetPriceListsIdPrices
    intent: List prices in a price list
    question: Which prices are included in a given price list?
  - id: PostPriceListsIdPricesBatch
    intent: Create, update or delete prices in a price list
    question: How do I add new prices to an existing price list?
  - id: PostPriceListsIdProducts
    intent: Remove products from a price list
    question: How do I take products out of a price list?
  phrasing_ops: 8
  slug: medusa-price-lists-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A price preference is used to specify whether tax-inclusiveness is enabled for a context, such as a region or currency code. These API routes allow admin users to manage whether a region or currency i
  name: Medusa Price Preferences API
  phrasing_intents:
  - id: GetPricePreferences
    intent: List price preferences
    question: Which regions or currencies have tax-inclusive prices set?
  - id: PostPricePreferences
    intent: Create a price preference
    question: How do I make prices tax inclusive for a region or currency?
  - id: GetPricePreferencesId
    intent: Get a price preference
    question: Is a particular price preference tax inclusive?
  - id: PostPricePreferencesId
    intent: Update a price preference
    question: Can I change the tax inclusivity of an existing price preference?
  - id: DeletePricePreferencesId
    intent: Delete a price preference
    question: How do I remove a price preference?
  phrasing_ops: 5
  slug: medusa-price-preferences-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Products can be categorized into categories. Categories are nested and their heirarchy can be managed, giving admin users flexibility in how they categorize their products. These API routes allow admi
  name: Medusa Product Categories API
  phrasing_intents:
  - id: GetProductCategories
    intent: List product categories
    question: How do I get the product categories in the store?
  - id: PostProductCategories
    intent: Create a product category
    question: How do I create a new product category for my store?
  - id: GetProductCategoriesId
    intent: Get a product category (admin)
    question: How do I look up one product category by ID in the admin store?
  - id: PostProductCategoriesId
    intent: Update a product category
    question: How do I rename an existing product category?
  - id: DeleteProductCategoriesId
    intent: Delete a product category
    question: How do I delete a product category?
  - id: PostProductCategoriesIdProducts
    intent: Add or remove products from a category
    question: How do I add products to a product category?
  - id: getStoreProductCategories
    intent: List product categories (storefront)
    question: How do I list product categories for my storefront?
  - id: getStoreProductCategoriesById
    intent: Get a product category (storefront)
    question: How do I fetch one product category by ID for the storefront?
  phrasing_ops: 8
  slug: medusa-product-categories-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A product option is a way to define different options for a product, such as "Size" or "Color". Product options can be created globally and used by multiple products, or they can be exclusive to a spe
  name: Medusa Product Options API
  phrasing_intents:
  - id: GetProductOptions
    intent: List product options
    question: Which product options exist in my store?
  - id: PostProductOptions
    intent: Create a product option
    question: How do I add a new option like color or size to my products?
  - id: GetProductOptionsId
    intent: Get a product option
    question: What values and ranks does a particular product option have?
  - id: PostProductOptionsId
    intent: Update a product option
    question: How do I rename an existing product option?
  - id: DeleteProductOptionsId
    intent: Delete a product option
    question: How do I remove a product option I no longer sell?
  - id: GetProductOptionsIdValues
    intent: List values of a product option
    question: What values are available in a product option?
  - id: GetProductOptionsIdValuesValue_id
    intent: Get a product option value
    question: What is the value of one option value?
  - id: PostProductOptionsIdValuesValue_id
    intent: Update a product option value
    question: How do I rename one value inside a product option?
  phrasing_ops: 11
  slug: medusa-product-options-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A tag is another way of organizing a product. Each tag has a name and a value. Products are organized into the same tag if they have the same value. These API routes allow admin users to manage produc
  name: Medusa Product Tags API
  phrasing_intents:
  - id: GetProductTags
    intent: List admin product tags
    question: Which product tags are set up in the admin?
  - id: PostProductTags
    intent: Create a product tag
    question: How do I add a new tag like seasonal or sale to products?
  - id: GetProductTagsId
    intent: Get an admin product tag
    question: What value and metadata does a particular product tag have?
  - id: PostProductTagsId
    intent: Update a product tag
    question: How do I rename an existing product tag?
  - id: DeleteProductTagsId
    intent: Delete a product tag
    question: How do I remove a product tag I no longer use?
  - id: getStoreProductTags
    intent: List store product tags
    question: What product tags does my storefront show?
  - id: getStoreProductTagsById
    intent: Get a store product tag
    question: What does a specific storefront tag contain?
  phrasing_ops: 7
  slug: medusa-product-tags-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Products can be organized into types. Each type has a name and a value. Products are organized into the same type if they have the same value. These API routes allow admin users to manage product type
  name: Medusa Product Types API
  phrasing_intents:
  - id: GetProductTypes
    intent: List product types (admin)
    question: What product types are defined in the admin API?
  - id: PostProductTypes
    intent: Create a product type
    question: How do I add a new product type like size or color?
  - id: GetProductTypesId
    intent: Get a product type (admin)
    question: What value and metadata does a product type have?
  - id: PostProductTypesId
    intent: Update a product type
    question: How do I rename an existing product type?
  - id: DeleteProductTypesId
    intent: Delete a product type
    question: How do I remove a product type?
  - id: getStoreProductTypes
    intent: List product types (store)
    question: Which product types are available to customers in the storefront?
  - id: getStoreProductTypesById
    intent: Get a product type (store)
    question: What does a specific product type look like in the storefront?
  phrasing_ops: 7
  slug: medusa-product-types-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A product variant is a saleable form of the product. Each variant has different option values. For example, a "Shirt" product may have a "Blue" variant and a "Green" variant. Customers choose from the
  name: Medusa Product Variants API
  phrasing_intents:
  - id: GetProductVariants
    intent: List product variants (admin)
    question: Which product variants are in stock and not backordered?
  - id: getStoreProductVariants
    intent: List product variants (store)
    question: What product variants are available to customers on the storefront?
  phrasing_ops: 2
  slug: medusa-product-variants-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A product is a set of variants that the customer chooses from when making a purchase. A product can be organized into categories or collections. A product can have many options, and variants for each '
  name: Medusa Products API
  phrasing_intents:
  - id: GetProducts
    intent: List products
    question: How do I list all products in my store?
  - id: PostProducts
    intent: Create a product
    question: How do I add a new product to my store?
  - id: PostProductsBatch
    intent: Create, update or delete products in bulk
    question: Can I create many products in one request?
  - id: PostProductsExport
    intent: Export products to CSV
    question: How do I export all products to a CSV file?
  - id: PostProductsImport
    intent: Start a product import from a file
    question: How do I import products from a CSV file?
  - id: PostProductsImportTransaction_idConfirm
    intent: Confirm a product import
    question: How do I confirm that an imported product file should be imported?
  - id: PostProductsImports
    intent: Start a product import from a file
    question: How do I start importing products from a CSV I uploaded?
  - id: PostProductsImportsTransaction_idConfirm
    intent: Confirm a pending product import
    question: How do I let a created product import go ahead and load its products?
  phrasing_ops: 27
  slug: medusa-products-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A promotion discounts an amount or percentage off a cart''s items, shipping methods, or the entire order. Promotions have different types, such as a `standard` promotion that just discounts an amount, '
  name: Medusa Promotions API
  phrasing_intents:
  - id: GetPromotions
    intent: List promotions
    question: Which promotions are set up in my store?
  - id: PostPromotions
    intent: Create a promotion
    question: How do I create a new promotion for a campaign?
  - id: GetPromotionsRuleAttributeOptionsRule_type
    intent: List rule attributes for a promotion type
    question: What attributes can I use to set up a promotion's rules?
  - id: GetPromotionsRuleValueOptionsRule_typeRule_attribute_id
    intent: List rule values for an attribute
    question: What values can a promotion rule attribute take?
  - id: GetPromotionsId
    intent: Get a promotion
    question: What are the details of one promotion?
  - id: PostPromotionsId
    intent: Update a promotion
    question: How do I change a promotion's code or type?
  - id: DeletePromotionsId
    intent: Delete a promotion
    question: How do I remove a promotion?
  - id: PostPromotionsIdBuyRulesBatch
    intent: Create, update or delete a promotion's buy rules
    question: How do I add or change the buy rules of a buyget promotion?
  phrasing_ops: 11
  slug: medusa-promotions-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: The Property Labels API from Medusa — 3 operation(s) for property labels.
  name: Medusa Property Labels API
  phrasing_intents:
  - id: GetPropertyLabels
    intent: List property labels
    question: Which labels are attached to a given product property?
  - id: PostPropertyLabels
    intent: Create a property label
    question: How do I add a label to a product property?
  - id: PostPropertyLabelsBatch
    intent: Create or update many property labels
    question: Can I create several property labels in one request?
  - id: GetPropertyLabelsId
    intent: Get a property label
    question: What label is attached to a specific property?
  - id: PostPropertyLabelsId
    intent: Update a property label
    question: How do I rename an existing property label?
  - id: DeletePropertyLabelsId
    intent: Delete a property label
    question: How do I remove a label from a property?
  phrasing_ops: 6
  slug: medusa-property-labels-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A refund reason is a possible reason used when issuing a refund to the customer, such as when returning an item and refunding the customer. These API routes allow admin users to manage refund reasons.
  name: Medusa Refund Reasons API
  phrasing_intents:
  - id: GetRefundReasons
    intent: List refund reasons
    question: What refund reasons are available for customers returning items?
  - id: PostRefundReasons
    intent: Create a refund reason
    question: How do I add a new reason like 'wrong item shipped' for refunds?
  - id: GetRefundReasonsId
    intent: Get a refund reason
    question: What label and code does a specific refund reason have?
  - id: PostRefundReasonsId
    intent: Update a refund reason
    question: How do I change the label of an existing refund reason?
  - id: DeleteRefundReasonsId
    intent: Delete a refund reason
    question: How do I remove a refund reason I no longer use?
  phrasing_ops: 5
  slug: medusa-refund-reasons-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Regions are different countries or geographical regions that the commerce store serves customers in. These API routes allow admin users to manage regions, their providers, and more.
  name: Medusa Regions API
  phrasing_intents:
  - id: GetRegions
    intent: List store regions
    question: Which countries and currencies are in each of my store regions?
  - id: PostRegions
    intent: Create a store region
    question: How do I add a new region to my store?
  - id: GetRegionsId
    intent: Get a store region
    question: What countries and tax settings does a particular region have?
  - id: PostRegionsId
    intent: Update a store region
    question: How do I change the countries in an existing region?
  - id: DeleteRegionsId
    intent: Delete a store region
    question: How do I remove a region from my store?
  - id: getStoreRegions
    intent: List regions for the storefront
    question: Which regions are available to my storefront customers?
  - id: getStoreRegionsById
    intent: Get a storefront region
    question: What countries and tax settings does a storefront region have?
  phrasing_ops: 7
  slug: medusa-regions-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A reservation is unavailable quantity of an inventory item in a location. A reservation is created automatically for variants in an order whose `manage_inventory` is enabled. Admin users can also crea
  name: Medusa Reservations API
  phrasing_intents:
  - id: GetReservations
    intent: List inventory reservations
    question: Which inventory items are reserved at a given location?
  - id: PostReservations
    intent: Reserve inventory manually
    question: How do I reserve extra stock for an order before it ships?
  - id: GetReservationsId
    intent: Get one inventory reservation
    question: What quantity and location does a specific reservation cover?
  - id: PostReservationsId
    intent: Update an inventory reservation
    question: Can I change the quantity of an existing reservation?
  - id: DeleteReservationsId
    intent: Delete an inventory reservation
    question: How do I release reserved stock back into inventory?
  phrasing_ops: 5
  slug: medusa-reservations-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A return reason is a possible reason that an item is returned from the customer, such as when returning an item. These API routes allow admin users to manage return reasons.
  name: Medusa Return Reasons API
  phrasing_intents:
  - id: GetReturnReasons
    intent: List return reasons
    question: What return reasons are configured for returns?
  - id: PostReturnReasons
    intent: Create a return reason
    question: How do I add a new reason a customer can give for returning an item?
  - id: GetReturnReasonsId
    intent: Get a return reason
    question: What value and label does a specific return reason have?
  - id: PostReturnReasonsId
    intent: Update a return reason
    question: How do I change the label or value of an existing return reason?
  - id: DeleteReturnReasonsId
    intent: Delete a return reason
    question: How do I remove a return reason we no longer use?
  - id: getStoreReturnReasons
    intent: List return reasons for the store
    question: Which return reasons does the storefront show to customers?
  - id: getStoreReturnReasonsById
    intent: Get a store return reason
    question: What does the storefront return reason with a given ID say?
  phrasing_ops: 7
  slug: medusa-return-reasons-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Admin users create a return when a customer returns an item to them. Returns can also be created by customers through the storefront, and admins will be able to manage them and make refunds, if necess
  name: Medusa Returns API
  phrasing_intents:
  - id: GetReturns
    intent: List returns
    question: Which returns have been requested or received?
  - id: PostReturns
    intent: Create a return for an order
    question: How do I start a return for an order?
  - id: GetReturnsId
    intent: Get a return
    question: What is the status of a specific return?
  - id: PostReturnsId
    intent: Update a return's details
    question: Can I change the location a return is returned to?
  - id: PostReturnsIdCancel
    intent: Cancel a return
    question: How do I cancel a return that hasn't been confirmed yet?
  - id: PostReturnsIdDismissItems
    intent: Add damaged items to a return
    question: How do I record that some returned items arrived damaged?
  - id: PostReturnsIdDismissItemsAction_id
    intent: Update a damaged item on a return
    question: Can I change the quantity of a damaged item already added to a return?
  - id: DeleteReturnsIdDismissItemsAction_id
    intent: Remove a damaged item from a return
    question: How do I remove a damaged item from a return?
  phrasing_ops: 23
  slug: medusa-returns-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A sales channel indicates a channel where products can be sold in. For example, a webshop or a mobile app. These API routes allow admins to manage sales channels and the products available in them.
  name: Medusa Sales Channels API
  phrasing_intents:
  - id: GetSalesChannels
    intent: List sales channels
    question: Which sales channels are set up for selling products?
  - id: PostSalesChannels
    intent: Create a sales channel
    question: How do I create a new sales channel for my webshop?
  - id: GetSalesChannelsId
    intent: Get a sales channel
    question: What are the details of one sales channel?
  - id: PostSalesChannelsId
    intent: Update a sales channel
    question: How do I rename an existing sales channel?
  - id: DeleteSalesChannelsId
    intent: Delete a sales channel
    question: How do I delete a sales channel?
  - id: PostSalesChannelsIdProducts
    intent: Add or remove products in a sales channel
    question: How do I make a product available in a sales channel?
  phrasing_ops: 6
  slug: medusa-sales-channels-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: The Search API from Medusa — 1 operation(s) for search.
  name: Medusa Search API
  phrasing_intents:
  - id: GetSearch
    intent: Search the admin catalog
    question: Can I search the admin catalog for a product by name?
  phrasing_ops: 1
  slug: medusa-search-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: Shipping option types define a group of shipping options with shared shipping characterstics. For example, you may have "Standard" and "Express" shipping option types. These API routes allow admins to
  name: Medusa Shipping Option Types API
  phrasing_intents:
  - id: GetShippingOptionTypes
    intent: List shipping option types
    question: What shipping option types are set up for my store?
  - id: PostShippingOptionTypes
    intent: Create a shipping option type
    question: How do I create a new shipping option type like Express or Standard?
  - id: GetShippingOptionTypesId
    intent: Get a shipping option type
    question: What are the details of one shipping option type?
  - id: PostShippingOptionTypesId
    intent: Update a shipping option type
    question: Can I rename an existing shipping option type?
  - id: DeleteShippingOptionTypesId
    intent: Delete a shipping option type
    question: How do I remove a shipping option type I no longer offer?
  phrasing_ops: 5
  slug: medusa-shipping-option-types-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A shipping option is a way of shipping an item to or from the customer. Shipping options are associated with the fulfillment provider used to handle their fulfillment. Shipping options can be restrict
  name: Medusa Shipping Options API
  phrasing_intents:
  - id: GetShippingOptions
    intent: List shipping options
    question: Which shipping options are available for my store?
  - id: PostShippingOptions
    intent: Create a shipping option
    question: How do I create a new shipping option for my store?
  - id: GetShippingOptionsId
    intent: Get a shipping option
    question: What are the details of one shipping option?
  - id: PostShippingOptionsId
    intent: Update a shipping option
    question: How do I change the price type of an existing shipping option?
  - id: DeleteShippingOptionsId
    intent: Delete a shipping option
    question: How do I remove a shipping option?
  - id: PostShippingOptionsIdRulesBatch
    intent: Create, update or delete shipping option rules
    question: How do I add a rule to a shipping option?
  - id: getStoreShippingOptions
    intent: List shipping options for a cart
    question: What shipping options does a shopper see for their cart?
  - id: PostShippingOptionsIdCalculate
    intent: Calculate a calculated shipping option's price
    question: How much will a calculated shipping option cost for a cart?
  phrasing_ops: 8
  slug: medusa-shipping-options-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A shipping profile defines a type of items that are shipping in a similar manner. For example, digital products may have a `digital` shipping profile. These API routes allow admin users to manage ship
  name: Medusa Shipping Profiles API
  phrasing_intents:
  - id: GetShippingProfiles
    intent: List shipping profiles
    question: What shipping profiles are defined for my store?
  - id: PostShippingProfiles
    intent: Create a shipping profile
    question: How do I define a new shipping profile for digital products?
  - id: GetShippingProfilesId
    intent: Get a shipping profile
    question: How do I look up one shipping profile by ID?
  - id: PostShippingProfilesId
    intent: Update a shipping profile
    question: Can I rename an existing shipping profile?
  - id: DeleteShippingProfilesId
    intent: Delete a shipping profile
    question: How do I delete a shipping profile I no longer ship?
  phrasing_ops: 5
  slug: medusa-shipping-profiles-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A stock location is where stock-kept items (products) are kept. Stock locations are linked to fulfillment providers used to fulfill items from this location. A stock location is also link to a fulfill
  name: Medusa Stock Locations API
  phrasing_intents:
  - id: GetStockLocations
    intent: List stock locations
    question: Which stock locations hold my inventory?
  - id: PostStockLocations
    intent: Create a stock location
    question: How do I add a new warehouse as a stock location?
  - id: GetStockLocationsId
    intent: Get a stock location
    question: What address and metadata does a stock location have?
  - id: PostStockLocationsId
    intent: Update a stock location
    question: How do I change the address of an existing stock location?
  - id: DeleteStockLocationsId
    intent: Delete a stock location
    question: How do I remove a stock location?
  - id: PostStockLocationsIdFulfillmentProviders
    intent: Add or remove fulfillment providers on a stock location
    question: How do I make a stock location fulfill orders through a particular fulfillment provider?
  - id: PostStockLocationsIdFulfillmentSets
    intent: Add a fulfillment set to a stock location
    question: How do I create a fulfillment set for a stock location?
  - id: PostStockLocationsIdSalesChannels
    intent: Add or remove sales channels on a stock location
    question: How do I make a stock location available on certain sales channels?
  phrasing_ops: 8
  slug: medusa-stock-locations-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A store credit account is a ledger of store credit transactions for a customer. They hold the customer's store credit balance, including their credit and debit amounts. Store credit accounts allow you
  name: Medusa Store Credit Accounts API
  phrasing_intents:
  - id: GetStoreCreditAccounts
    intent: List store credit accounts
    question: Which customers have store credit accounts?
  - id: PostStoreCreditAccounts
    intent: Create a store credit account
    question: How do I create a store credit account for a customer?
  - id: GetStoreCreditAccountsId
    intent: Get a store credit account
    question: What is the balance of a specific store credit account?
  - id: PostStoreCreditAccountsIdCredit
    intent: Add credit to a store credit account
    question: How do I top up a customer's store credit account?
  - id: GetStoreCreditAccountsIdTransactions
    intent: List transactions on a store credit account
    question: What transactions have happened on a store credit account?
  - id: getStoreStoreCreditAccounts
    intent: List my store credit accounts
    question: What store credit accounts do I have?
  - id: PostStoreCreditAccountsClaim
    intent: Claim a store credit account
    question: How do I claim a store credit account from a gift card?
  - id: getStoreStoreCreditAccountsById
    intent: Get the logged-in customer's store credit account
    question: How do I see the store credit account tied to the logged-in customer?
  phrasing_ops: 8
  slug: medusa-store-credit-accounts-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A store holds the main configuration and information of your commerce store, such as supported currencies or default sales channel. By default, the Medusa application has one default store. There are '
  name: Medusa Stores API
  phrasing_intents:
  - id: GetStores
    intent: List stores
    question: Which stores are configured in my Medusa instance?
  - id: GetStoresId
    intent: Get a store
    question: What are the settings of a particular store?
  - id: PostStoresId
    intent: Update a store
    question: How do I change the default sales channel of my store?
  phrasing_ops: 3
  slug: medusa-stores-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A tax provider is a third-party integration or custom logic used to calculate taxes for a cart or an order. These API routes allow admin users to manage tax providers installed in their Medusa applica
  name: Medusa Tax Providers API
  phrasing_intents:
  - id: GetTaxProviders
    intent: List tax providers
    question: Which tax providers are installed in my Medusa store?
  phrasing_ops: 1
  slug: medusa-tax-providers-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A tax rate is a percentage amount used to calculate the tax amount of each taxable item's price, such as line items or shipping methods. Each tax region has a default tax rate. You can create tax rate
  name: Medusa Tax Rates API
  phrasing_intents:
  - id: GetTaxRates
    intent: List tax rates
    question: What tax rates are set up in my store?
  - id: PostTaxRates
    intent: Create a tax rate
    question: How do I add a new tax rate for a region?
  - id: GetTaxRatesId
    intent: Get a tax rate
    question: What rate and rules does a specific tax rate have?
  - id: PostTaxRatesId
    intent: Update a tax rate
    question: How do I change the rate on an existing tax rate?
  - id: DeleteTaxRatesId
    intent: Delete a tax rate
    question: How do I remove a tax rate I no longer charge?
  - id: PostTaxRatesIdRules
    intent: Add a rule to a tax rate
    question: How do I make a tax rate apply to a specific product?
  - id: DeleteTaxRatesIdRulesRule_id
    intent: Remove a rule from a tax rate
    question: How do I stop a tax rate from applying to one product?
  phrasing_ops: 7
  slug: medusa-tax-rates-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A tax region is a region's tax settings. It has tax rates and rules. So, after you create a region, you must create a tax region for it. A tax region can extend settings from a parent tax region. Thes
  name: Medusa Tax Regions API
  phrasing_intents:
  - id: GetTaxRegions
    intent: List tax regions
    question: Which tax regions are set up in my store?
  - id: PostTaxRegions
    intent: Create a tax region
    question: How do I set up a tax region for a province?
  - id: GetTaxRegionsId
    intent: Get a tax region
    question: What tax rate and rules apply in a tax region?
  - id: PostTaxRegionsId
    intent: Update a tax region
    question: Can I change the tax provider used for a tax region?
  - id: DeleteTaxRegionsId
    intent: Delete a tax region
    question: How do I remove a tax region?
  phrasing_ops: 5
  slug: medusa-tax-regions-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'A translation is a localized version of content in a specific locale. For example, a product description in French. These API routes allow admin users to manage translations for different locales and '
  name: Medusa Translations API
  phrasing_intents:
  - id: GetTranslations
    intent: List translations
    question: Which translations exist for a product in a given locale?
  - id: PostTranslationsBatch
    intent: Create, update or delete translations in bulk
    question: How do I translate many products into a new language at once?
  - id: GetTranslationsEntities
    intent: List translatable entities
    question: Which entities can be translated, like products or categories?
  - id: GetTranslationsSettings
    intent: List translation settings
    question: Which fields of products and collections are translatable?
  - id: PostTranslationsSettingsBatch
    intent: Create, update or delete translation settings
    question: How do I activate translation for several entities in one request?
  - id: GetTranslationsStatistics
    intent: Get translation progress statistics
    question: What is the translation progress for each locale?
  phrasing_ops: 6
  slug: medusa-translations-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: 'Use these API routes to upload files to your Medusa application using the installed file module provider. You can upload public files, such as product images, or private files, such as CSV files used '
  name: Medusa Uploads API
  phrasing_intents:
  - id: PostUploads
    intent: Upload a file to the file module
    question: How do I add images or CSV files to my Medusa store?
  - id: PostUploadsPresignedUrls
    intent: Get a presigned URL for a file upload
    question: Can I upload a file directly to S3 with a presigned URL?
  - id: GetUploadsId
    intent: Get an uploaded file
    question: How do I look up an uploaded file by its ID?
  - id: DeleteUploadsId
    intent: Delete an uploaded file
    question: How do I delete a file from my store?
  phrasing_ops: 4
  slug: medusa-uploads-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A user is an admin user that can authenticate and perform functionalities as an admin user. An admin user can invite other users to join their team. Once they accept the invite, they'll become admin u
  name: Medusa Users API
  phrasing_intents:
  - id: GetUsers
    intent: List admin users
    question: Who are the admin users on my Medusa store?
  - id: GetUsersMe
    intent: Get the logged-in admin user
    question: What are my own admin user details?
  - id: GetUsersId
    intent: Get an admin user
    question: How do I look up one admin user by ID?
  - id: PostUsersId
    intent: Update an admin user
    question: How do I change an admin user's name or avatar?
  - id: DeleteUsersId
    intent: Delete an admin user
    question: How do I remove an admin user from the store?
  phrasing_ops: 5
  slug: medusa-users-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: A view configuration is a saved data-table view for an entity, such as products or orders. It lets admin users customize how a table shows its data, then save that customization as a reusable view. Th
  name: Medusa Views API
  phrasing_intents:
  - id: GetViewsEntities
    intent: List saved views
    question: Which saved views exist for my tables?
  - id: GetViewsEntityColumns
    intent: List columns in a view
    question: What columns are in the saved view for a table?
  - id: GetViewsEntityConfigurations
    intent: List view configurations for an entity
    question: What view configurations exist for a table?
  - id: PostViewsEntityConfigurations
    intent: Create a view configuration
    question: How do I save a custom view for a table?
  - id: GetViewsEntityConfigurationsActive
    intent: Get the active view configuration
    question: Which view is currently active for a table?
  - id: PostViewsEntityConfigurationsActive
    intent: Make a view configuration active
    question: How do I switch to a different saved view?
  - id: GetViewsEntityConfigurationsId
    intent: Get a view configuration
    question: What columns does a specific view configuration include?
  - id: PostViewsEntityConfigurationsId
    intent: Update a view configuration
    question: How do I rename a saved view?
  phrasing_ops: 9
  slug: medusa-views-api
- baseURL: https://{medusa-backend-domain}
  baseurl_source: declared
  description: These API routes allow you to track workflow executions in your Medusa application. Depending on the workflow engine you use, executions may only be retained for a short while, or only until the Medus
  name: Medusa Workflows Executions API
  phrasing_intents:
  - id: GetWorkflowsExecutions
    intent: List workflow executions
    question: Which workflows have run in my Medusa store?
  - id: GetWorkflowsExecutionsId
    intent: Get a workflow execution
    question: What happened in one specific workflow execution?
  - id: PostWorkflowsExecutionsWorkflow_idRun
    intent: Run a workflow
    question: How do I kick off a workflow from the admin API?
  - id: PostWorkflowsExecutionsWorkflow_idStepsFailure
    intent: Fail a step in a workflow execution
    question: A long-running workflow step failed; how do I mark it as such?
  - id: PostWorkflowsExecutionsWorkflow_idStepsSuccess
    intent: Succeed a step in a workflow execution
    question: A long-running workflow step succeeded; how do I record that?
  - id: GetWorkflowsExecutionsWorkflow_idSubscribe
    intent: Subscribe to a workflow's execution events
    question: Can I get real-time updates about a workflow's steps and status?
  - id: GetWorkflowsExecutionsWorkflow_idTransaction_id
    intent: Get a workflow execution
    question: What steps and errors did a specific workflow execution go through?
  - id: GetWorkflowsExecutionsWorkflow_idTransaction_idSubscribe
    intent: Subscribe to a workflow execution's events
    question: Can I get real-time events for one workflow transaction?
  phrasing_ops: 8
  slug: medusa-workflows-executions-api
- description: Official TypeScript / JavaScript SDK wrapping the Store and Admin REST APIs - typed clients, auth helpers, and ergonomic resource methods. Distributed via npm as @medusajs/js-sdk with shared @medusajs
  name: Medusa JS SDK (@medusajs/js-sdk)
  slug: js-sdk
- description: Server-side framework primitives for extending Medusa - custom API Routes, Modules with their own data models (DML), Module Links, Workflows for transactional business logic, Subscribers and Scheduled
  name: Medusa Framework (Modules, Workflows, Routes)
  slug: framework
- description: First-party domain modules that compose into a Medusa application - Cart, Payment, Customer, Pricing, Promotion, Product, Order, Inventory, Fulfillment, Stock Location, Region, Sales Channel, Tax, Cur
  name: Medusa Commerce Modules
  slug: commerce-modules
- description: Command-line tooling for scaffolding new Medusa projects, generating modules and migrations, running the server in dev, and managing common project tasks.
  name: Medusa CLI (create-medusa-app)
  slug: cli
- description: Reference Next.js storefront talking to the Medusa Store API - cart, checkout, account, product browse, payments, and search. Used as the canonical starting point for headless storefronts.
  name: Medusa Next.js Storefront Starter
  slug: nextjs-starter
- description: Remote Model Context Protocol server exposing the Medusa documentation to LLM-powered coding assistants - lets agents look up commerce modules, framework concepts, and APIs while writing Medusa code.
  name: Medusa Docs MCP Server
  slug: mcp-server
- description: Monorepo with the Medusa server, Admin, Commerce Modules, Framework, and packages. MIT-licensed reference for self-hosting and for building modules and plugins.
  name: Medusa Core Repository
  slug: core-repo
artifact_total: 102
asyncapis:
- description: ''
  name: Medusa Events
  slug: medusa-events
common:
- group: other
  href: https://artifacts.apis.io/medusa/capabilities/medusa-capability-edges.yml
  title: Medusa Business Capability Map
  type: CapabilityMap
  url: capabilities/medusa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/medusa/overlays/medusa-store-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medusa-store-overlay.yaml
- group: other
  href: https://artifacts.apis.io/medusa/overlays/medusa-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medusa-admin-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://medusajs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.medusajs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.medusajs.com/learn
- group: docs
  title: ''
  type: APIReference
  url: https://docs.medusajs.com/api/store
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.medusajs.com/learn/installation
- group: operate
  title: ''
  type: Support
  url: https://medusajs.com/contact/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/medusajs
- group: company
  title: ''
  type: Blog
  url: https://medusajs.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medusajs
- group: commercial
  title: ''
  type: Pricing
  url: https://medusajs.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.medusajs.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medusajs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medusajs.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medusajs.com
- group: auth
  title: ''
  type: Security
  url: https://github.com/medusajs/medusa/security/policy
- group: agent
  href: https://artifacts.apis.io/medusa/llms/medusa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medusa-llms.txt
- group: build
  href: https://artifacts.apis.io/medusa/packages/medusa-packages.yml
  title: ''
  type: Packages
  url: packages/medusa-packages.yml
- group: build
  href: https://artifacts.apis.io/medusa/packages/medusa-packages.yml
  title: ''
  type: SDKs
  url: packages/medusa-packages.yml
- group: agent
  href: https://artifacts.apis.io/medusa/well-known/medusa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medusa-well-known.yml
- group: agent
  href: https://artifacts.apis.io/medusa/mcp/medusa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medusa-mcp.yml
- group: build
  href: https://artifacts.apis.io/medusa/mcp/medusa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/medusa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medusa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medusa/conformance/medusa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medusa-conformance.yml
- group: design
  href: https://artifacts.apis.io/medusa/errors/medusa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medusa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medusa/lifecycle/medusa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medusa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/medusa/lifecycle/medusa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/medusa-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/medusa/authentication/medusa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medusa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/medusa/scopes/medusa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medusa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/medusa/security/medusa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medusa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medusa/security/medusa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medusa-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/medusa/sandbox/medusa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/medusa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/medusa/conventions/medusa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medusa-conventions.yml
- group: design
  href: https://artifacts.apis.io/medusa/conventions/medusa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/medusa-conventions.yml
- group: operate
  href: https://artifacts.apis.io/medusa/changelog/medusa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/medusa-changelog.yml
- group: build
  href: https://artifacts.apis.io/medusa/cli/medusa-cli.yml
  title: ''
  type: CLI
  url: cli/medusa-cli.yml
- group: design
  href: https://artifacts.apis.io/medusa/components/medusa-components.yml
  title: ''
  type: Components
  url: components/medusa-components.yml
- group: design
  href: https://artifacts.apis.io/medusa/data-model/medusa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medusa-data-model.yml
- group: design
  href: https://artifacts.apis.io/medusa/asyncapi/medusa-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/medusa-events.yml
- group: commercial
  href: https://artifacts.apis.io/medusa/plans/medusa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medusa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/medusa/rate-limits/medusa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medusa-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/medusa/graphql/medusa-graphql.md
  title: ''
  type: GraphQL
  url: graphql/medusa-graphql.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.medusajs.com/api/admin
- group: commercial
  href: https://artifacts.apis.io/medusa/terms/medusa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medusa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medusa/privacy/medusa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medusa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medusa/eligibility/medusa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medusa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medusa/ai-preferences/medusa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medusa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medusa/data-license/medusa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medusa-data-license.yml
created: '2026-07-22'
description: 'Medusa is an open-source, MIT-licensed digital commerce platform built around a modular architecture: a suite of Commerce Modules (cart, products, orders, pricing, promotions, tax, inventory, fulfillment, payment), a Framework for building custom API routes, data models, workflows and integrations, and a customizable Medusa Admin dashboard. Medusa ships two first-party REST APIs — a Store API for storefronts and an Admin API for merchant operations — both documented with published OpenAPI 3.0 specifications generated from the codebase. Medusa is self-hosted by default; MedusaJS, Inc. also operates Medusa Cloud, a managed PaaS, and a remote MCP server plus published Claude Code agent skills for agentic development.'
finops:
- has_sources: true
  method: derived
  name: Medusa Finops
  primary_unit: subscription
  service_category: ''
  slug: medusa-finops
  template: false
graphqls:
- description: Medusa is an open-source headless commerce platform with a modular architecture that enables developers to build custom commerce applications. The GraphQL API exposes the full store surface for buildi
  name: Medusa GraphQL API
  slug: medusa-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medusa.png
layout: provider
mcp_servers:
- description: 'Medusa operates one official MCP server. It is REMOTE ONLY — a Streamable HTTP endpoint at https://docs.medusajs.com/mcp. There is no npm/stdio package: @medusajs/mcp does not exist on npm (404, check'
  name: Medusa MCP Server
  slug: medusa
modified: '2026-08-26'
name: Medusa
nav: Providers
network: true
overview: 'Medusa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Api Keys API, Auth API, [auth Provider] API, and 69 more. Tagged areas include E-Commerce, Headless Commerce, Open Source, Commerce, and Storefront.


  The Medusa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Medusa''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Medusa Plans Pricing
  plan_count: 4
  slug: medusa-plans-pricing
- name: Medusa Price Estimates
  plan_count: 0
  slug: medusa-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Medusa Rate Limits
  slug: medusa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Medusa API Rules
  rule_count: 61
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 18
  slug: medusa-rules
scopes:
- name: Medusa Scopes
  scope_count: 3
  slug: medusa-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.6
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 63.1
    developer_ergonomics: 86.0
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 67.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 69.8
      total: 63
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/medusa/medusa-2026-08-07T172412.png
security:
- kind: authentication
  name: Medusa Authentication
  slug: medusa-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Medusa Domain Security
  slug: medusa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Medusa Vulnerability Disclosure
  slug: medusa-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 18
skills:
- name: storefront-best-practices
  slug: medusa-ecommerce-storefront-storefront-best-practices
  url: https://artifacts.apis.io/medusa/skills/medusa-ecommerce-storefront-storefront-best-practices.md
- name: learning-medusa
  slug: medusa-learn-medusa-learning-medusa
  url: https://artifacts.apis.io/medusa/skills/medusa-learn-medusa-learning-medusa.md
- name: mcloud-auth
  slug: medusa-medusa-cloud-mcloud-auth
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-auth.md
- name: mcloud-deployments
  slug: medusa-medusa-cloud-mcloud-deployments
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-deployments.md
- name: mcloud-environments
  slug: medusa-medusa-cloud-mcloud-environments
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-environments.md
- name: mcloud-local
  slug: medusa-medusa-cloud-mcloud-local
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-local.md
- name: mcloud-logs
  slug: medusa-medusa-cloud-mcloud-logs
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-logs.md
- name: mcloud-organizations
  slug: medusa-medusa-cloud-mcloud-organizations
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-organizations.md
- name: mcloud-projects
  slug: medusa-medusa-cloud-mcloud-projects
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-projects.md
- name: mcloud-variables
  slug: medusa-medusa-cloud-mcloud-variables
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-mcloud-variables.md
- name: using-medusa-cloud
  slug: medusa-medusa-cloud-using-medusa-cloud
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-cloud-using-medusa-cloud.md
- name: building-admin-dashboard-customizations
  slug: medusa-medusa-dev-building-admin-dashboard-customizations
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-building-admin-dashboard-customizations.md
- name: building-storefronts
  slug: medusa-medusa-dev-building-storefronts
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-building-storefronts.md
- name: building-with-medusa
  slug: medusa-medusa-dev-building-with-medusa
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-building-with-medusa.md
- name: creating-agents-in-medusa
  slug: medusa-medusa-dev-creating-internal-agents
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-creating-internal-agents.md
- name: db-generate
  slug: medusa-medusa-dev-db-generate
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-db-generate.md
- name: db-migrate
  slug: medusa-medusa-dev-db-migrate
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-db-migrate.md
- name: new-user
  slug: medusa-medusa-dev-new-user
  url: https://artifacts.apis.io/medusa/skills/medusa-medusa-dev-new-user.md
slug: medusa
tags:
- E-Commerce
- Headless Commerce
- Open Source
- Commerce
- Storefront
- Order Management
- Node.js
- GraphQL
- Agentic Commerce
- MCP
website: https://medusajs.com/
---
