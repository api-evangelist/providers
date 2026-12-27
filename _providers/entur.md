---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 405
  human_in_the_loop: 6
  name: Entur Agentic Access
  operation_count: 922
  slug: entur-agentic-access
  summary_line: 922 operations · 405 acting · 6 human-in-the-loop
api_count: 37
apis:
- description: Core journey planning service built on OpenTripPlanner, providing departure boards for individual stops and point-to-point journey planning for all public transport in Norway, including real-time info
  name: Journey Planner (GraphQL)
  slug: journey-planner-v3
- description: GraphQL service providing real-time positions and status for public transport vehicles across Norway, including location, delays, occupancy and journey data, with subscriptions for streaming. Open API
  name: Vehicle Positions (GraphQL)
  slug: vehicles-v2
- description: 'Aggregation service for shared mobility data in Norway: real-time information about shared bikes, e-scooters and other mobility services from multiple operators. Open GraphQL API; requests must includ'
  name: Mobility (GraphQL)
  slug: mobility-v2
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The admin/bucket-invalidation API from Entur — 2 operation(s) for admin/bucket-invalidation.
  name: Entur Admin/bucket Invalidation API
  phrasing_intents:
  - id: admin/bucket-invalidation_invalidateAll
    intent: Invalidate the GCS bucket for all entities
    question: How do I force a Cloud Storage bucket invalidation for every entity type at once?
  - id: admin/bucket-invalidation_invalidateEntityType
    intent: Invalidate the GCS bucket for one entity type
    question: Can I invalidate the bucket just for fare prices or sale packages?
  phrasing_ops: 2
  slug: entur-admin-bucket-invalidation-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The admin/cache API from Entur — 8 operation(s) for admin/cache.
  name: Entur Admin/cache API
  phrasing_intents:
  - id: admin/cache_deleteEntityByObject
    intent: Delete cached elements by entity type
    question: How do I clear the cache for one type of fare entity?
  - id: admin/cache_deleteAllEntitiesFromCache
    intent: Clear the entire cache
    question: How do I wipe every cached fare element at once?
  - id: admin/cache_invalidateCache
    intent: Invalidate cached elements by entity type
    question: How do I invalidate the cache for a single fare entity type?
  - id: admin/cache_getCount
    intent: Count cached elements in Redis
    question: How many cached fare elements are in Redis?
  - id: admin/cache_getCount_1
    intent: Count elements of a cache key
    question: How many elements does a given cache key hold?
  - id: admin/cache_getKeyInfo
    intent: Get key info for all cached entities
    question: What key info is stored for every cached fare entity type?
  - id: admin/cache_getKeyInfo_1
    intent: Get cache info for a key
    question: What do I know about the cached entries for an entity?
  - id: admin/cache_getCacheStatuses
    intent: Get cache statuses for all entities
    question: Are all cached fare entity types up to date?
  phrasing_ops: 8
  slug: entur-admin-cache-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The amount-of-price-unit-products API from Entur — 3 operation(s) for amount-of-price-unit-products.
  name: Entur Amount Of Price Unit Products API
  phrasing_intents:
  - id: amount-of-price-unit-products_getAll
    intent: List amount-of-price-unit products
    question: Which amount-of-price-unit products are defined for a fare frame?
  - id: amount-of-price-unit-products_create
    intent: Create an amount-of-price-unit product
    question: How do I add a new amount-of-price-unit product to a fare frame?
  - id: amount-of-price-unit-products_getById
    intent: Get the latest version of an amount-of-price-unit product
    question: What is the latest version of an amount-of-price-unit product?
  - id: amount-of-price-unit-products_getByIdAndVersion
    intent: Get an amount-of-price-unit product by id and version
    question: Can I read an older version of an amount-of-price-unit product by its id and version?
  - id: amount-of-price-unit-products_update
    intent: Update an amount-of-price-unit product
    question: How do I change the amount or charging moment of an existing amount-of-price-unit product?
  phrasing_ops: 5
  slug: entur-amount-of-price-unit-products-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: OpenAPI specification endpoints.
  name: Entur API Documentation API
  phrasing_intents:
  - id: getOpenApiAsJson
    intent: Get the payment API OpenAPI spec
    question: Where is the OpenAPI specification for the payment API?
  - id: getInternalOpenApiAsJson
    intent: Get the internal payment API specification
    question: Where can I get the OpenAPI spec for the internal payment API?
  phrasing_ops: 2
  slug: entur-api-documentation-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for verify credentials, generate and update password.
  name: Entur Authentication admin API
  phrasing_intents:
  - id: generatePassword
    intent: Generate a password for a customer profile
    question: How do I generate a new password for a customer profile by email and organisation?
  - id: setPassword
    intent: Set a customer's password
    question: How do I set a customer's password directly?
  - id: changePassword
    intent: Change a customer's password
    question: How do I change a customer's password after verifying the old one?
  - id: verifyCredentials
    intent: Verify a customer's login credentials
    question: How do I check whether a customer's email and password are valid?
  - id: generatePasswordOrchestrator
    intent: Generate a password and email it to a customer
    question: How do I generate a new password and send it to a customer by email or SMS?
  phrasing_ops: 5
  slug: entur-authentication-admin-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Authentication endpoints for issuing OAuth tokens.
  name: Entur Authentication API
  phrasing_intents:
  - id: oauthTokenPost
    intent: Get an access token for the sales API
    question: How do I get an access token for the Entur sales API?
  phrasing_ops: 1
  slug: entur-authentication-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A authtoken public key is used for validating a JSON Web Token (JWT), as defined in <a href="https://tools.ietf.org/html/rfc7519" target="_blank">RFC 7519</a>, included in the request from a BoB Clien
  name: Entur Authtoken Public Key API
  phrasing_intents:
  - id: getAuthtokenPublicKeys
    intent: Get a participant's authtoken public keys
    question: Which authtoken public keys are registered for a participant?
  - id: addAuthtokenPublicKey
    intent: Add an authtoken public key to a participant
    question: How do I register a new public key for authtoken authentication?
  - id: getAuthtokenPublicKey
    intent: Get one authtoken public key by key id
    question: What are the coordinates of a specific authtoken public key?
  - id: updateAuthtokenPublicKey
    intent: Update an authtoken public key
    question: Can I rotate an authtoken public key by replacing its coordinates?
  - id: deleteAuthtokenPublicKey
    intent: Delete an authtoken public key
    question: How do I remove an authtoken public key?
  phrasing_ops: 5
  slug: entur-authtokenpublickey-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  conformant_ops: 1
  description: The Autocomplete API from Entur — 1 operation(s) for autocomplete.
  name: Entur Autocomplete API
  phrasing_intents:
  - id: autocomplete
    intent: Autocomplete a place search
    question: How do I find bus stops near a location by typing part of the name?
  phrasing_ops: 1
  slug: entur-autocomplete-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The availability-conditions API from Entur — 2 operation(s) for availability-conditions.
  name: Entur Availability Conditions API
  phrasing_intents:
  - id: availability-conditions_getAll
    intent: List fare availability conditions
    question: Which days is a fare available in a fare frame?
  - id: availability-conditions_create
    intent: Create a fare availability condition
    question: How do I make a fare available on certain days?
  - id: availability-conditions_getById
    intent: Get a fare availability condition
    question: What dates is a particular fare available?
  - id: availability-conditions_update
    intent: Update a fare availability condition
    question: Can I change the dates a fare is available?
  - id: availability-conditions_deleteById
    intent: Delete a fare availability condition
    question: How do I remove an availability condition?
  phrasing_ops: 5
  slug: entur-availability-conditions-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Booking API from Entur — 8 operation(s) for booking.
  name: Entur Booking API
  phrasing_intents:
  - id: retryFailedPayment
    intent: Retry a failed payment on a booking
    question: How do I retry a payment that failed on a one-stop booking?
  - id: sendNotification
    intent: Send a notification to a booking user
    question: How do I notify the end user of a booking change?
  - id: oneStopEvent
    intent: Change a one-stop booking leg event
    question: How do I update the event on a one-stop booking leg?
  - id: createOneStopBooking
    intent: Create a one-stop booking
    question: How do I book a one-stop ride for a customer?
  - id: updateBookingWithLegsIdEventsPost
    intent: Update a one-stop booking leg event
    question: How do I change the event on a one-stop booking leg?
  - id: getBookings
    intent: List a customer's bookings
    question: What bookings does a customer have?
  - id: getActiveBookings
    intent: List a customer's active bookings
    question: Which of a customer's bookings are still active?
  - id: getBooking
    intent: Get a booking
    question: What are the details of a specific booking?
  phrasing_ops: 8
  slug: entur-booking-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The capacities-controller API from Entur — 4 operation(s) for capacities-controller.
  name: Entur Capacities Controller API
  phrasing_intents:
  - id: getSeatsReservations
    intent: List seat reservations on a journey
    question: Which seats are already reserved on a departure?
  - id: getSeatsOccupancies
    intent: Get seat occupancy per station
    question: Which seats are occupied at each stop on a journey?
  - id: getAvailableSeatsWithCompartmentsOnSeatingOffer
    intent: List available seats on a departure
    question: Which seats are still available for reservation on a departure?
  - id: getSeatsAvailabilities
    intent: Get seat availability for a journey
    question: Which seats are available for the whole journey?
  phrasing_ops: 4
  slug: entur-capacities-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The capacity-controller-v-1 API from Entur — 1 operation(s) for capacity-controller-v-1.
  name: Entur Capacity Controller V 1 API
  phrasing_intents:
  - id: getTotalCapacity
    intent: Get total capacity of a service journey
    question: What is the total capacity of a dated service journey?
  phrasing_ops: 1
  slug: entur-capacity-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The capped-discount-rights API from Entur — 3 operation(s) for capped-discount-rights.
  name: Entur Capped Discount Rights API
  phrasing_intents:
  - id: capped-discount-rights_getAll
    intent: List capped discount rights
    question: Which capped discount rights are valid for a given date?
  - id: capped-discount-rights_create
    intent: Create a capped discount right
    question: How do I create a capped discount right for a fare frame?
  - id: capped-discount-rights_getById
    intent: Get a capped discount right
    question: What are the details of one capped discount right?
  - id: capped-discount-rights_getByIdAndVersion
    intent: Get a capped discount right at a version
    question: What did a capped discount right look like at an earlier version?
  - id: capped-discount-rights_update
    intent: Update a capped discount right
    question: How do I change the prices on an existing capped discount right?
  phrasing_ops: 5
  slug: entur-capped-discount-rights-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Retrieve possible change options for an order.
  name: Entur Change Options API
  phrasing_intents:
  - id: getChangeOptions
    intent: List change options for an order
    question: What changes can I make to a passenger's order?
  phrasing_ops: 1
  slug: entur-change-options-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-moment-controller-v-1 API from Entur — 1 operation(s) for charging-moment-controller-v-1.
  name: Entur Charging Moment Controller V 1 API
  phrasing_intents:
  - id: charging-moment-controller-v-1_getByIdV2
    intent: Get a charging moment
    question: How do I look up a charging moment by id?
  phrasing_ops: 1
  slug: entur-charging-moment-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-moments API from Entur — 2 operation(s) for charging-moments.
  name: Entur Charging Moments API
  phrasing_intents:
  - id: charging-moments_create
    intent: Create a charging moment controller
    question: How do I register a new charging moment controller for a fare frame?
  - id: charging-moments_getByIdAndVersion
    intent: Get a charging moment controller
    question: What does a charging moment controller contain for a given version?
  phrasing_ops: 2
  slug: entur-charging-moments-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-policies API from Entur — 1 operation(s) for charging-policies.
  name: Entur Charging Policies API
  phrasing_intents:
  - id: charging-policies_getAll
    intent: List charging policies
    question: What fare charging policies exist for a fare frame?
  phrasing_ops: 1
  slug: entur-charging-policies-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Updated lists of valid codes to use for different properties
  name: Entur Codes API
  phrasing_intents:
  - id: getTicketTypes
    intent: List personnel ticket types
    question: Which ticket types are available for personnel tickets?
  - id: getProducts
    intent: List personnel ticket products
    question: What personnel ticket products can I offer employees?
  - id: getPayType
    intent: List pay types for employees
    question: What pay types can an employee have?
  - id: getFamilyRelation
    intent: List family relations for personnel tickets
    question: Which family relations can be linked to an employee for personnel tickets?
  - id: getEmploymentType
    intent: List employment types
    question: What employment types are supported for personnel tickets?
  - id: getEmploymentEndCauses
    intent: List causes for ending employment
    question: What reasons can end an employee's employment for personnel tickets?
  phrasing_ops: 6
  slug: entur-codes-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Collection endpoints for retrieving resources and query results.
  name: Entur Collections API
  phrasing_intents:
  - id: assetCollectionHandler
    intent: List assets for a package leg
    question: What assets are included in a package for one of its legs?
  - id: ancillariesCollectionHandler
    intent: List ancillary products for a package leg
    question: Which ancillary products can be added to a package leg?
  - id: changeOptionHandler
    intent: List change options for a package
    question: What change options exist for a ticket package?
  - id: refundOptionHandler
    intent: List refund options for a package
    question: Which refund options are available for a ticket package?
  - id: traveldocumentsCollectionHandler
    intent: List travel documents for a package
    question: Where do I find the travel documents for a purchased package?
  - id: getDataSources
    intent: List external data sources
    question: Which external data sources are configured for my client?
  - id: packageCollectionHandler
    intent: List a user's purchased packages
    question: Which tickets has a user purchased?
  - id: getPackage
    intent: Get a purchased package
    question: How do I look up one ticket package by its ID?
  phrasing_ops: 13
  slug: entur-collections-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Administer companies and workplaces within the personnel ticket system
  name: Entur Companies API
  phrasing_intents:
  - id: findCompanies
    intent: Find companies with personnel tickets
    question: Which companies offer personnel tickets to employees?
  phrasing_ops: 1
  slug: entur-companies-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The companion-for-seat-controller API from Entur — 2 operation(s) for companion-for-seat-controller.
  name: Entur Companion For Seat Controller API
  phrasing_intents:
  - id: updateCompanionMapping
    intent: Update a companion mapping
    question: How do I change the companion mapping for a seat product?
  - id: deleteCompanionMapping
    intent: Delete a companion mapping
    question: How do I remove a companion mapping for a seat product?
  - id: getCompanionForProducts
    intent: List companion mappings for products
    question: Which companion mappings exist for my seat products?
  - id: createCompanionMapping
    intent: Create a companion mapping
    question: How do I add a companion mapping for a seat product?
  phrasing_ops: 4
  slug: entur-companion-for-seat-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The companion-profiles API from Entur — 3 operation(s) for companion-profiles.
  name: Entur Companion Profiles API
  phrasing_intents:
  - id: companion-profiles_findByOrganisationIdOrFareFrameId
    intent: List companion profiles for an organisation
    question: Which companion profiles exist for a given organisation?
  - id: companion-profiles_getByIdAndVersion
    intent: Get a companion profile by id and version
    question: How do I read a specific version of a companion profile?
  - id: companion-profiles_getByIdV2
    intent: Get a companion profile by id
    question: What is the current companion profile for a given id?
  phrasing_ops: 3
  slug: entur-companion-profiles-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Reduce the price of one or more orders to compensate customers without performing a full refund. Used when a price adjustment is sufficient instead of cancelling or refunding order lines.
  name: Entur Compensation API
  phrasing_intents:
  - id: compensateOrders
    intent: Batch-compensate several orders
    question: Can I reduce the price of many orders in one request?
  - id: compensateOrder
    intent: Compensate one order by reducing its price
    question: How do I give a customer a price reduction on one order?
  phrasing_ops: 2
  slug: entur-compensation-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Configurations directly configurable by partners. E.g. Webhooks.
  name: Entur Configurations API
  phrasing_intents:
  - id: getWebhooks
    intent: List registered webhook configurations
    question: Which webhook URLs have I registered for payment events?
  - id: registerWebhook
    intent: Register a webhook for payment events
    question: How do I get payment events sent to my own URL?
  - id: getWebhook
    intent: Get one webhook configuration
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's secret
    question: What do I do if a webhook secret was leaked?
  phrasing_ops: 6
  slug: entur-configurations-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting consents by admins
  name: Entur Consents admin API
  phrasing_intents:
  - id: getConsentAsAdmin
    intent: Get a consent by id
    question: How do I look up a single consent record by its id?
  - id: updateConsent
    intent: Update a draft consent
    question: Can I change the valid-to date of a consent that is still in draft?
  - id: deleteConsent
    intent: Delete a consent
    question: How do I delete a consent record?
  - id: patchConsent
    intent: Change the expiry of an active consent
    question: Can I deactivate an active consent by setting its valid-to date?
  - id: findVersionOfConsentBase
    intent: Get a version of a consent base
    question: How do I read a specific version of a consent base?
  - id: updateVersionOfConsentBase
    intent: Edit a draft version of a consent base
    question: Can I edit the terms of a draft consent base version?
  - id: deleteVersionOfConsentBase
    intent: Delete a version of a consent base
    question: How do I delete an old version of a consent base?
  - id: patchVersionOfConsentBase
    intent: Patch an active consent base version
    question: Can I add a new language to an active consent base version?
  phrasing_ops: 16
  slug: entur-consents-admin-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting given consents by clients
  name: Entur Consents client API
  phrasing_intents:
  - id: getGivenConsent
    intent: Get one given consent
    question: How do I look up a single consent a customer gave?
  - id: updateGivenConsent
    intent: Update a given consent
    question: How do I change the choice on a consent a customer already gave?
  - id: deleteGivenConsent
    intent: Delete a given consent
    question: How do I remove a consent a customer gave?
  - id: bulkUpdateGivenConsents
    intent: Bulk update given consents for a customer
    question: Can I add or replace several consents for one customer at once?
  - id: findGivenConsents
    intent: Find consents given by a customer
    question: Which consents has a customer given for a journey on a line?
  - id: addGivenConsent
    intent: Record a consent a customer gave
    question: How do I record that a customer consented to something?
  - id: bulkFindGivenConsentsForCustomers
    intent: Find consents for several customers
    question: Can I look up consents for a batch of customer numbers?
  - id: findAllGivenConsentsByCustomerRef
    intent: List consents for a customer reference
    question: What consents has a customer given, found by their reference?
  phrasing_ops: 11
  slug: entur-consents-client-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: API for displaying all consent info (Data warehouse API)
  name: Entur Consents DWH API
  phrasing_intents:
  - id: findAllGivenConsents
    intent: List consents given to the organisation
    question: Which consents has my organisation been given?
  phrasing_ops: 1
  slug: entur-consents-dwh-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for handling loyalty program contracts.
  name: Entur Contracts client API
  phrasing_intents:
  - id: claimPersonnelTicket
    intent: Claim a personnel ticket
    question: How do I claim an employee personnel ticket for a customer?
  - id: validateContractUse
    intent: Check if contracts can be consumed
    question: Can a customer use a set of contracts right now?
  - id: getAllContractsByParameters
    intent: List personnel contracts
    question: Which personnel contracts exist for an organisation?
  - id: getContractsByExternalRef
    intent: Find contracts by personnel ticket code
    question: What contracts are tied to a personnel ticket code?
  - id: getAllValidContractsByCustomerNumber
    intent: List a customer's valid contracts
    question: Which personnel contracts are valid for a customer on a given date?
  phrasing_ops: 5
  slug: entur-contracts-client-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create and update credits. Create and execute credit transactions.
  name: Entur Credits API
  phrasing_intents:
  - id: searchCredits
    intent: Search credits
    question: Which credits were issued for a given order?
  - id: createCredit
    intent: Create a credit for an order
    question: How do I issue a refund credit for a customer's order?
  - id: findCredit
    intent: Get a credit and its transactions
    question: What transactions make up a specific credit?
  - id: mergePatchCredit
    intent: Update a credit
    question: Can I change the amount of a credit after it's created?
  - id: executeCredit
    intent: Execute a credit
    question: How do I actually credit the payment transactions on a credit?
  phrasing_ops: 5
  slug: entur-credits-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching and modifying customers account ids.
  name: Entur Customer accounts client API
  phrasing_intents:
  - id: getCustomerAccountsCustomerNumber
    intent: List a customer's accounts
    question: Which accounts belong to a customer profile?
  - id: createCustomerAccountCustomerNumber
    intent: Create a customer account
    question: How do I add a new account to a customer profile?
  - id: deleteCustomerAccount
    intent: Delete a customer account
    question: Can I remove an account from a customer profile?
  - id: updateCustomerAccount
    intent: Update a customer account
    question: Can I rename an existing customer account?
  - id: getProfileByCustomerAccountId
    intent: Find the customer profile for an account
    question: Which customer profile owns a given account?
  phrasing_ops: 5
  slug: entur-customer-accounts-client-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Find information about memberships and status a customer might have in programs.
  name: Entur Customers API
  phrasing_intents:
  - id: queryCustomerMemberships
    intent: List a customer's program memberships
    question: Which programs is a given customer a member of?
  - id: queryCurrentLevelSummaries
    intent: Get a customer's current level status in programs
    question: What level and points does a customer have in each program right now?
  phrasing_ops: 2
  slug: entur-customers-api
- baseURL: https://api.entur.io/timetable/v1/timetable-management
  baseurl_source: contract
  description: Standard timetable dataset operations
  name: Entur Datasets API
  phrasing_intents:
  - id: upload
    intent: Upload a NeTEx dataset
    question: How do I send a NeTEx timetable file into Entur for import and validation?
  - id: download
    intent: Download a filtered NeTEx dataset
    question: Can I download a NeTEx dataset that includes dead runs and blocked trips?
  phrasing_ops: 2
  slug: entur-datasets-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The dated-service-journey-controller-beta API from Entur — 5 operation(s) for dated-service-journey-controller-beta.
  name: Entur Dated Service Journey Controller Beta API
  phrasing_intents:
  - id: getAvailableSeatsInATrain_1
    intent: List available seats on a journey
    question: Which seats are still available on a train journey between two stops?
  - id: getRailcars_1
    intent: List the railcars on a journey
    question: What railcars make up a train journey?
  - id: getAvailableSeatsInARailcar_1
    intent: List available seats in one railcar
    question: Which seats are free in a specific carriage of a journey?
  - id: getAvailableSeatsInRailcarBySeatTypeId_1
    intent: List seats of a seat type on a journey
    question: How many seats of a given type are available on a journey?
  - id: getRailcarGroupInfo_1
    intent: Get railcar configuration for a journey
    question: What is the carriage configuration of a journey?
  phrasing_ops: 5
  slug: entur-dated-service-journey-controller-beta-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The dated-service-journey-controller-v-1 API from Entur — 6 operation(s) for dated-service-journey-controller-v-1.
  name: Entur Dated Service Journey Controller V 1 API
  phrasing_intents:
  - id: setDatedServiceJourneyStatus
    intent: Close a dated service journey
    question: How do I close a dated service journey so no more seats can be booked?
  - id: getAvailableSeatsInATrain
    intent: Find available seats on a dated journey
    question: Which seats are still available on a dated train journey?
  - id: getRailcars
    intent: List the railcars on a dated journey
    question: What railcars make up a dated journey?
  - id: getAvailableSeatsInARailcar
    intent: Find available seats in one railcar
    question: Which seats are free in a specific railcar of a journey?
  - id: getAvailableSeatsInRailcarBySeatTypeId
    intent: Check available seats in a railcar
    question: How many seats of a given type are still available on a dated rail journey?
  - id: getRailcarGroupInfo
    intent: Get the railcar group configuration
    question: What railcar group configuration does a journey use?
  phrasing_ops: 6
  slug: entur-dated-service-journey-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The day-types API from Entur — 3 operation(s) for day-types.
  name: Entur Day Types API
  phrasing_intents:
  - id: day-types_getAll
    intent: List day types
    question: What day types are defined for a fare frame?
  - id: day-types_create
    intent: Create a day type
    question: How do I define a new day type for a fare frame?
  - id: day-types_getByIdAndValidOnDate
    intent: Get a day type valid on a date
    question: What does a day type look like on a given date?
  - id: day-types_getById
    intent: Get a day type version
    question: How do I read a specific version of a day type?
  - id: day-types_update
    intent: Update a day type version
    question: How do I change the properties of an existing day type version?
  - id: day-types_deleteById
    intent: Delete a day type version
    question: How do I remove a day type version?
  phrasing_ops: 6
  slug: entur-day-types-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Endpoints deprecated in v2
  name: Entur Deprecated API
  phrasing_intents:
  - id: updateTemporaryProfileByCustomerNumberDeprecated
    intent: Update a temporary customer profile
    question: How do I change the contact details on a temporary customer profile?
  - id: createTemporaryProfileDeprecated
    intent: Create a temporary customer profile
    question: How do I create a temporary customer profile for a buyer without a full profile?
  - id: convertToPermanentByCustomerNumberDeprecated
    intent: Convert a temporary profile to permanent
    question: How do I make a temporary customer profile permanent?
  phrasing_ops: 3
  slug: entur-deprecated-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Discovery endpoints for landing page, conformance, and API metadata.
  name: Entur Discovery API
  phrasing_intents:
  - id: landingPage
    intent: Read the API landing page
    question: What does the API's landing page say about how to use it?
  - id: apiGet
    intent: Get the OpenAPI specification
    question: Where can I download the OpenAPI document for this API?
  - id: getConformanceDeclaration
    intent: Read the API conformance declaration
    question: Which conformance classes does the API declare it meets?
  - id: getCollections
    intent: List the discovery collections
    question: Which collections are available for discovery?
  - id: describeCollection
    intent: Get a collection's description
    question: What does a particular discovery collection contain?
  - id: getProcesses
    intent: List the OGC processes
    question: What OGC processes does the API offer?
  - id: getProcessDescription
    intent: Get an OGC process description
    question: What inputs and outputs does a given OGC process have?
  phrasing_ops: 7
  slug: entur-discovery-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Distance API from Entur — 5 operation(s) for distance.
  name: Entur Distance API
  phrasing_intents:
  - id: calculateStopPlaceDistanceFromToPlainText
    intent: Get the shortest distance between two stops
    question: What is the shortest distance between two stop places?
  - id: calculateStopPlaceDistanceFromToRealOnly
    intent: Get the travel-path-only distance between two stops
    question: What is the travel-path-only distance between two stops?
  - id: reachableStops
    intent: List stops reachable from one stop
    question: Which stops can I reach from a given stop?
  - id: calculateStopPlaceDistanceFromTo
    intent: Get the pricing-path distance between two stops
    question: What is the pricing-path distance between two stops?
  - id: directlyConnectedStops
    intent: List stops directly connected to one stop
    question: Which stops are directly connected to a stop in one jump?
  phrasing_ops: 5
  slug: entur-distance-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The distance-matrix-elements API from Entur — 4 operation(s) for distance-matrix-elements.
  name: Entur Distance Matrix Elements API
  phrasing_intents:
  - id: distance-matrix-elements_findByGroupIdOrVersionOrFareFrameId
    intent: List distance matrix elements
    question: Which distance matrix elements cover a particular fare frame?
  - id: distance-matrix-elements_create
    intent: Create a distance matrix element
    question: How do I add a distance matrix element between two stops?
  - id: distance-matrix-elements_updateMany
    intent: Update many distance matrix elements at once
    question: Can I update a batch of distance matrix elements in one request?
  - id: distance-matrix-elements_getByIdAndVersion
    intent: Get a distance matrix element by id and version
    question: What distance and fare settings does a specific distance matrix element have?
  - id: distance-matrix-elements_getByIdV2
    intent: Get a distance matrix element by id (v1)
    question: Can I look up a distance matrix element by id with a language code?
  phrasing_ops: 5
  slug: entur-distance-matrix-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The distribution-channel-usages API from Entur — 1 operation(s) for distribution-channel-usages.
  name: Entur Distribution Channel Usages API
  phrasing_intents:
  - id: distribution-channel-usages_getById
    intent: Find where a distribution channel is referenced
    question: Which references point to a given distribution channel?
  phrasing_ops: 1
  slug: entur-distribution-channel-usages-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A single domain name can be associated with each participant. The domain name is submitted to the metadata register in the participant registration process. It is used for dynamic key fetching via DNS
  name: Entur Domain Name API
  phrasing_intents:
  - id: getDomainName
    intent: Get a participant's domain name
    question: Which domain name is registered to a participant?
  - id: updateDomainName
    intent: Update a participant's domain name
    question: How do I change the domain name a participant is registered with?
  - id: deleteDomainName
    intent: Remove a participant's domain name
    question: How do I remove a participant's domain name?
  phrasing_ops: 3
  slug: entur-domainname-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for fetching employees in the personnel ticket system. An employee is the main entity of the pbsys system. They are hired by a Company and work at a WorkPlace. Employees are created from ImportedE
  name: Entur Employee API
  phrasing_intents:
  - id: findEmployees
    intent: Find personnel ticket employees
    question: Which employees have personnel tickets at a company?
  - id: findEmployee
    intent: Look up a personnel ticket employee
    question: Can I look up one employee's personnel ticket details by ID?
  phrasing_ops: 2
  slug: entur-employee-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Import employees from an external system to be added to the personnel ticket system
  name: Entur Employee import API
  phrasing_intents:
  - id: importNewEmployee
    intent: Import a new employee
    question: How do I add a new employee to the personnel ticket scheme?
  - id: setYearlyFee
    intent: Record a personnel ticket yearly fee payment
    question: How do I mark that an employee paid their yearly personnel ticket fee?
  - id: setDisabilityProof
    intent: Register a disability proof for an employee
    question: How do I register that an employee has a disability proof on file?
  - id: importMultipleEmployeesCsv
    intent: Import employees from a CSV file
    question: How do I bulk import employees from a CSV file?
  - id: getImportedEmployee
    intent: Get an imported employee
    question: What are the details of an employee I already imported?
  - id: patchImportedEmployee
    intent: Update an imported employee
    question: How do I change an employee's hire end date after importing them?
  phrasing_ops: 6
  slug: entur-employee-import-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlement-given API from Entur — 2 operation(s) for entitlement-given.
  name: Entur Entitlement Given API
  phrasing_intents:
  - id: entitlement-given_getAll
    intent: List entitlements given
    question: Which entitlements have been given out in a fare frame?
  - id: entitlement-given_create
    intent: Create an entitlement given
    question: How do I record that a passenger was given a ticket entitlement?
  - id: entitlement-given_getById
    intent: Get an entitlement given
    question: What are the prices and status of a given entitlement?
  - id: entitlement-given_update
    intent: Update an entitlement given
    question: How do I change the prices on an entitlement that was already given?
  - id: entitlement-given_deleteById
    intent: Delete an entitlement given
    question: How do I remove an entitlement given record?
  phrasing_ops: 5
  slug: entur-entitlement-given-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlement-products API from Entur — 1 operation(s) for entitlement-products.
  name: Entur Entitlement Products API
  phrasing_intents:
  - id: entitlement-products_getAll
    intent: List entitlement products
    question: Which entitlement products are available for a fare frame?
  phrasing_ops: 1
  slug: entur-entitlement-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Manage EntitlementRequired instances. Defines what existing entitlement (e.g., a valid ticket) is required to purchase a product.
  name: Entur Entitlement Required API
  phrasing_intents:
  - id: listEntitlementRequireds
    intent: List entitlement required limitations
    question: Which fare limitations require an entitlement?
  - id: createEntitlementRequired
    intent: Create an entitlement required limitation
    question: How do I require an entitlement for a fare product?
  - id: getEntitlementRequired
    intent: Get an entitlement required instance
    question: What entitlement type and fare product does a given entitlement required instance have?
  - id: updateEntitlementRequired
    intent: Update an entitlement required instance
    question: Can I change the entitlement type on an existing entitlement required instance?
  phrasing_ops: 4
  slug: entur-entitlement-required-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for handling personnel ticket entitlements.
  name: Entur Entitlements API
  phrasing_intents:
  - id: getEntitlementsByCustomerNumber
    intent: Get a customer's personnel ticket entitlements
    question: Which personnel tickets and contracts does a customer have?
  phrasing_ops: 1
  slug: entur-entitlements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlements-required API from Entur — 2 operation(s) for entitlements-required.
  name: Entur Entitlements Required API
  phrasing_intents:
  - id: entitlements-required_getAll
    intent: List entitlements required for a fare frame
    question: Which entitlements are required for a given fare frame?
  - id: entitlements-required_create
    intent: Create an entitlement required
    question: How do I add a new entitlement required to a fare frame?
  - id: entitlements-required_getById
    intent: Get an entitlement required
    question: What are the details of one entitlement required?
  - id: entitlements-required_update
    intent: Update an entitlement required
    question: How do I change the prices on an existing entitlement required?
  - id: entitlements-required_deleteById
    intent: Delete an entitlement required
    question: How do I remove an entitlement required?
  phrasing_ops: 5
  slug: entur-entitlements-required-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Tag for example operations
  name: Entur Example API
  phrasing_intents:
  - id: getExample
    intent: Get the example endpoint
    question: What does the example endpoint return?
  - id: getExampleApi
    intent: Retrieve the Entur example API resource
    question: Is there a simple GET endpoint in the Entur example API I can call to test things?
  phrasing_ops: 2
  slug: entur-example-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The exchanging API from Entur — 4 operation(s) for exchanging.
  name: Entur Exchanging API
  phrasing_intents:
  - id: exchanging_getAll
    intent: List ticket exchange rules
    question: What exchange rules apply to a fare frame?
  - id: exchanging_create
    intent: Create a ticket exchange rule
    question: How do I allow passengers to exchange a ticket for a different fare class?
  - id: exchanging_getById
    intent: Get a ticket exchange rule
    question: What does a specific exchange rule allow?
  - id: exchanging_getByIdAndVersion
    intent: Get a ticket exchange rule by id and version
    question: Can I read an exchange rule as it existed in a past version?
  - id: exchanging_update
    intent: Update a ticket exchange rule
    question: How do I change the number of exchanges allowed on a ticket?
  - id: exchanging_getByIdV2
    intent: Get a ticket exchange rule (v1)
    question: Can I fetch a ticket exchange rule through the v1 path?
  phrasing_ops: 6
  slug: entur-exchanging-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The exchanging-possibilities API from Entur — 5 operation(s) for exchanging-possibilities.
  name: Entur Exchanging Possibilities API
  phrasing_intents:
  - id: exchanging-possibilities_getExchangingPossibilities
    intent: Get exchanging possibilities for fare elements
    question: What exchanging rules apply to a fare structure element?
  - id: exchanging-possibilities_getFSEExchangingPossibilities
    intent: Get exchanging rules for a fare element
    question: How do I read the exchanging rules that apply to a ticket fare element?
  - id: exchanging-possibilities_getFPExchangingPossibilities
    intent: Get exchanging rules for a preassigned product
    question: What exchanging rules apply to a preassigned product?
  - id: exchanging-possibilities_getSPExchangingPossibilities
    intent: Get exchanging rules for a sales package
    question: What exchanging rules apply to a sales package?
  - id: exchanging-possibilities_getVEExchangingPossibilities
    intent: Get exchanging rules for a validable element
    question: What exchanging rules apply to a validable element?
  phrasing_ops: 5
  slug: entur-exchanging-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The export API from Entur — 1 operation(s) for export.
  name: Entur Export API
  phrasing_intents:
  - id: export_exportSalesPackage
    intent: Export a sales package tree as XML
    question: How do I download a sales package tree as XML?
  phrasing_ops: 1
  slug: entur-export-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Administration of family members. Each family member must be connected to an employee
  name: Entur Family members API
  phrasing_intents:
  - id: getAllFamilyMembers
    intent: List family members on a personnel ticket
    question: Which family members are on a company's personnel ticket?
  phrasing_ops: 1
  slug: entur-family-members-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-day-types API from Entur — 3 operation(s) for fare-day-types.
  name: Entur Fare Day Types API
  phrasing_intents:
  - id: fare-day-types_getAll
    intent: List fare day types
    question: What fare day types are defined for a given fare frame?
  - id: fare-day-types_create
    intent: Create a fare day type
    question: How do I define a new type of day for fare pricing?
  - id: fare-day-types_getByIdAndValidOnDate
    intent: Get a fare day type valid on a date
    question: What fare day type was in effect on a particular date?
  - id: fare-day-types_getById
    intent: Get a fare day type version
    question: How do I read a specific version of a fare day type?
  - id: fare-day-types_update
    intent: Update a fare day type version
    question: How do I change the properties of an existing fare day type?
  - id: fare-day-types_deleteById
    intent: Delete a fare day type version
    question: How do I remove an old fare day type version?
  phrasing_ops: 6
  slug: entur-fare-day-types-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-frames API from Entur — 4 operation(s) for fare-frames.
  name: Entur Fare Frames API
  phrasing_intents:
  - id: fare-frames_getAll
    intent: List fare frames for an organisation
    question: Which fare frames are published by a transport organisation?
  - id: fare-frames_getById
    intent: Get a fare frame by id
    question: How do I read one fare frame's details?
  - id: fare-frames_getByIdAndVersion
    intent: Get a fare frame version
    question: How do I read a specific version of a fare frame?
  - id: fare-frames_getByIdV2
    intent: Get a fare frame with date filters
    question: Can I fetch a fare frame that was valid between two dates?
  phrasing_ops: 4
  slug: entur-fare-frames-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-products API from Entur — 1 operation(s) for fare-products.
  name: Entur Fare Products API
  phrasing_intents:
  - id: fare-products_findByOrganisationIdOrFareFrameId
    intent: List fare products
    question: Which fare products does a transport organisation publish?
  phrasing_ops: 1
  slug: entur-fare-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-quota-factors API from Entur — 2 operation(s) for fare-quota-factors.
  name: Entur Fare Quota Factors API
  phrasing_intents:
  - id: fare-quota-factors_getAll
    intent: List fare quota factors
    question: What fare quota factors exist for a fare frame?
  - id: fare-quota-factors_create
    intent: Create a fare quota factor
    question: How do I add a fare quota factor to a fare structure element?
  - id: fare-quota-factors_getById
    intent: Get a fare quota factor
    question: What value and validity conditions does a fare quota factor have?
  - id: fare-quota-factors_update
    intent: Update a fare quota factor
    question: How do I change the value of an existing fare quota factor?
  - id: fare-quota-factors_deleteById
    intent: Delete a fare quota factor
    question: How do I delete a fare quota factor?
  phrasing_ops: 5
  slug: entur-fare-quota-factors-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-sections API from Entur — 2 operation(s) for fare-sections.
  name: Entur Fare Sections API
  phrasing_intents:
  - id: fare-sections_getAll
    intent: List fare sections
    question: Which fare sections are defined for a journey pattern?
  - id: fare-sections_create
    intent: Create a fare section
    question: How do I define a new fare section between two fare points?
  - id: fare-sections_getById
    intent: Get a fare section by id and version
    question: What are the details of one fare section at a given version?
  - id: fare-sections_update
    intent: Update a fare section
    question: Can I change the status of an existing fare section?
  - id: fare-sections_deleteById
    intent: Delete a fare section
    question: How do I remove a fare section?
  phrasing_ops: 5
  slug: entur-fare-sections-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-structure-element-usages API from Entur — 1 operation(s) for fare-structure-element-usages.
  name: Entur Fare Structure Element Usages API
  phrasing_intents:
  - id: fare-structure-element-usages_getMinimalVersionInfoById
    intent: Get a fare structure element usage
    question: How do I look up a fare structure element usage by its id?
  phrasing_ops: 1
  slug: entur-fare-structure-element-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-structure-elements API from Entur — 8 operation(s) for fare-structure-elements.
  name: Entur Fare Structure Elements API
  phrasing_intents:
  - id: fare-structure-elements_getAll
    intent: List fare structure elements
    question: What fare products are defined for a public transport organisation?
  - id: fare-structure-elements_create
    intent: Create a fare structure element
    question: How do I add a new fare structure element to a fare frame?
  - id: fare-structure-elements_getCount
    intent: Count fare structure elements
    question: How many fare structure elements does an organisation have?
  - id: fare-structure-elements_findPageByOrganisationIdOrFareFrameId
    intent: List fare structure elements page by page
    question: How do I page through all fare structure elements owned by an organisation?
  - id: fare-structure-elements_getById
    intent: Get a fare structure element
    question: How do I look up one fare structure element by id?
  - id: fare-structure-elements_getByIdAndVersion
    intent: Get one fare structure element by version
    question: How do I read a specific fare structure element at a particular version?
  - id: fare-structure-elements_update
    intent: Update a fare structure element version
    question: How do I change an existing fare structure element version?
  - id: fare-structure-elements_getPointToPointFares
    intent: List distance matrix elements of a fare structure element
    question: How do I get the point-to-point fares for a fare structure element?
  phrasing_ops: 10
  slug: entur-fare-structure-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: A fare table holds the price(s) that a product references. A flat price is a table with a single selector-less entry; per-zone or per-distance pricing use the same shape with selector fields filled in
  name: Entur Fare table API
  phrasing_intents:
  - id: createFareTable
    intent: Create a new fare table
    question: How do I create a new fare table for my products?
  - id: getFareTable
    intent: Get the active fare table version
    question: Which fare table version is active today?
  - id: createFareTableVersion
    intent: Create a new version of a fare table
    question: How do I change a fare table's prices?
  - id: getFareTableVersion
    intent: Get a specific fare table version
    question: Can I fetch a fare table version by its NeTEx version id?
  - id: updateFareTableVersion
    intent: Update an existing fare table version
    question: How do I edit a fare table version that is already published?
  phrasing_ops: 5
  slug: entur-fare-table-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-table-usages API from Entur — 1 operation(s) for fare-table-usages.
  name: Entur Fare Table Usages API
  phrasing_intents:
  - id: fare-table-usages_getById
    intent: Find where a fare table is referenced
    question: Which fare table references point to a given fare table id?
  phrasing_ops: 1
  slug: entur-fare-table-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-tables API from Entur — 8 operation(s) for fare-tables.
  name: Entur Fare Tables API
  phrasing_intents:
  - id: fare-tables_findByOrganisationIdOrFareFrameId
    intent: List fare tables for an organisation
    question: Which fare tables does a public transport organisation publish?
  - id: fare-tables_create
    intent: Create a fare table
    question: How do I add a new fare table for a tariff?
  - id: fare-tables_getFareTableCount
    intent: Count fare tables
    question: How many fare tables does an organisation have?
  - id: fare-tables_findPageByOrganisationIdOrFareFrameId
    intent: List fare tables page by page
    question: Can I page through fare tables for an organisation?
  - id: fare-tables_getByFareProductId
    intent: Get the fare table for a product
    question: What fare table applies to a particular ticket product?
  - id: fare-tables_updateFarePriceForFareTable
    intent: Change a fare price in a fare table
    question: How do I raise the price of a single fare cell?
  - id: fare-tables_getById
    intent: Get a fare table by id
    question: How do I fetch a fare table by its id?
  - id: fare-tables_getByIdAndVersion
    intent: Get a fare table version
    question: How do I read an older version of a fare table?
  phrasing_ops: 10
  slug: entur-fare-tables-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Fare Zone API from Entur — 3 operation(s) for fare zone.
  name: Entur Fare Zone API
  phrasing_intents:
  - id: findFromToVia
    intent: Calculate fare zone distance between zones
    question: How many fare zone borders do I cross between two zones?
  - id: findFromToWithStopPlaces
    intent: Find fare zones between stop places
    question: Which fare zones do two bus stops belong to?
  - id: polylineDistance
    intent: Find fare zones a polyline passes through
    question: Which fare zones does a given polyline pass through?
  phrasing_ops: 3
  slug: entur-fare-zone-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access fare zone definitions and boundaries used for ticket pricing calculations. Query by authority or specific zones.
  name: Entur Fare Zones API
  phrasing_intents:
  - id: getFareZones
    intent: List fare zones
    question: Which fare zones define ticket pricing for public transport in Norway?
  - id: getFareZoneById
    intent: Get a fare zone
    question: What are the boundaries of a fare zone?
  - id: getFareZoneVersions
    intent: List a fare zone's versions
    question: How has a fare zone changed over time?
  - id: getFareZoneVersion
    intent: Get a fare zone version
    question: What did a fare zone look like in a past version?
  - id: getTariffZones
    intent: List tariff zones (deprecated)
    question: Is the deprecated tariff-zones endpoint still available?
  - id: getTariffZoneById
    intent: Get a tariff zone (deprecated)
    question: What does the deprecated tariff zone endpoint return for one zone?
  - id: getTariffZoneVersions
    intent: List a tariff zone's versions (deprecated)
    question: Can I still see the history of a tariff zone?
  - id: getTariffZoneVersion
    intent: Get a tariff zone version (deprecated)
    question: Can I read a past version of a tariff zone through the deprecated endpoint?
  phrasing_ops: 8
  slug: entur-fare-zones-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to fees on order.
  name: Entur Fees API
  phrasing_intents:
  - id: addFeeToOrder
    intent: Add a fee to an order
    question: How do I add a manual fee to an order?
  - id: deleteFeeFromOrder
    intent: Remove a fee from an order
    question: How do I remove a fee from an order?
  phrasing_ops: 2
  slug: entur-fees-api
- baseURL: https://api.entur.io/timetable/v1/timetable-management
  baseurl_source: contract
  description: Flexible transport dataset operations
  name: Entur Flexible Transport API
  phrasing_intents:
  - id: uploadFlexDataset
    intent: Upload a flexible transport NeTEx dataset
    question: How do I upload a flexible transport dataset for a codespace?
  phrasing_ops: 1
  slug: entur-flexible-transport-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The frequencies-of-use API from Entur — 3 operation(s) for frequencies-of-use.
  name: Entur Frequencies Of Use API
  phrasing_intents:
  - id: frequencies-of-use_getAll
    intent: List frequency-of-use products
    question: Which frequency-of-use products exist for a fare frame?
  - id: frequencies-of-use_create
    intent: Create a frequency-of-use product
    question: How do I create a new frequency-of-use product?
  - id: frequencies-of-use_getByIdAndVersion
    intent: Get a frequency-of-use by id and version
    question: What are the details of a frequency-of-use at a specific version?
  - id: frequencies-of-use_update
    intent: Update a frequency-of-use
    question: How do I change the prices on an existing frequency-of-use?
  - id: frequencies-of-use_getByIdV2
    intent: Get a frequency-of-use by id
    question: What is the current version of a frequency-of-use?
  phrasing_ops: 5
  slug: entur-frequencies-of-use-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fulfilment-methods API from Entur — 2 operation(s) for fulfilment-methods.
  name: Entur Fulfilment Methods API
  phrasing_intents:
  - id: fulfilment-methods_getAll
    intent: List fare fulfilment methods
    question: Which ways can a ticket be collected for a fare frame?
  - id: fulfilment-methods_create
    intent: Create a route fulfilment method
    question: How do I register a way travellers can pay for a route, like a ticket type?
  - id: fulfilment-methods_getById
    intent: Get a fare fulfilment method version
    question: How do I read one version of a ticket collection method?
  - id: fulfilment-methods_update
    intent: Update a fare fulfilment method version
    question: How do I change the prices or status of a ticket collection method?
  - id: fulfilment-methods_deleteById
    intent: Delete a fare fulfilment method version
    question: How do I remove a ticket collection method?
  phrasing_ops: 5
  slug: entur-fulfilment-methods-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The general-groups-of-entities API from Entur — 3 operation(s) for general-groups-of-entities.
  name: Entur General Groups Of Entities API
  phrasing_intents:
  - id: general-groups-of-entities_getAll
    intent: List general groups of entities
    question: Which general groups of entities exist in a fare frame?
  - id: general-groups-of-entities_create
    intent: Create a general group of entities
    question: How do I group fare elements together for a fare frame?
  - id: general-groups-of-entities_getByIdAndValidOnDate
    intent: Get a general group valid on a date
    question: What is the current version of a general group?
  - id: general-groups-of-entities_getById
    intent: Get a general group version
    question: Can I fetch a specific version of a general group?
  - id: general-groups-of-entities_update
    intent: Update a general group version
    question: How do I change the members of an existing general group?
  - id: general-groups-of-entities_deleteById
    intent: Delete a general group version
    question: Can I delete an old version of a general group?
  phrasing_ops: 6
  slug: entur-general-groups-of-entities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The generic-parameter-assignments API from Entur — 5 operation(s) for generic-parameter-assignments.
  name: Entur Generic Parameter Assignments API
  phrasing_intents:
  - id: generic-parameter-assignments_getAll
    intent: List generic parameter assignments
    question: Which generic parameter assignments apply to a fare frame?
  - id: generic-parameter-assignments_create
    intent: Create a generic parameter assignment
    question: How do I add a generic parameter assignment to a fare frame?
  - id: generic-parameter-assignments_createMany
    intent: Create many generic parameter assignments at once
    question: Can I bulk-create generic parameter assignments for a fare frame?
  - id: generic-parameter-assignments_getById
    intent: Get a generic parameter assignment
    question: What validity and limitations does a generic parameter assignment have?
  - id: generic-parameter-assignments_getByIdAndVersion
    intent: Get a generic parameter assignment at a version
    question: How do I read an older version of a generic parameter assignment?
  - id: generic-parameter-assignments_update
    intent: Update a generic parameter assignment
    question: How do I change the validity parameters of an existing generic parameter assignment?
  - id: generic-parameter-assignments_getByIdV2
    intent: Get a generic parameter assignment (v1)
    question: Can I fetch a generic parameter assignment through the v1 endpoint?
  phrasing_ops: 7
  slug: entur-generic-parameter-assignments-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Query topographic places (municipalities, counties, countries) and tariff zones for geographic and administrative boundaries.
  name: Entur Geographic Areas API
  phrasing_intents:
  - id: getTopographicPlaces
    intent: List topographic places
    question: Which municipalities and counties are in the Norwegian stop place register?
  - id: getTopographicPlaceById
    intent: Get a topographic place
    question: What type and boundaries does a topographic place have?
  - id: getTopographicPlaceVersions
    intent: List a topographic place's versions
    question: How has a topographic place changed over time?
  - id: getTopographicPlaceVersion
    intent: Get a historical version of a topographic place
    question: What did a topographic place look like in a past version?
  phrasing_ops: 4
  slug: entur-geographic-areas-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-intervals API from Entur — 6 operation(s) for geographical-intervals.
  name: Entur Geographical Intervals API
  phrasing_intents:
  - id: geographical-intervals_create
    intent: Create a geographical fare interval
    question: How do I define a fare zone interval for a fare table?
  - id: geographical-intervals_updateMany
    intent: Update many geographical intervals at once
    question: Can I update several geographical intervals in one request?
  - id: geographical-intervals_createMany
    intent: Create several geographical intervals at once
    question: Can I create a batch of fare zone intervals in one call?
  - id: geographical-intervals_updateFarePrice
    intent: Change a fare price on a geographical interval
    question: How do I change the price of a fare zone interval?
  - id: geographical-intervals_getById
    intent: Get a geographical interval by id
    question: What fare zone interval exists with a given id?
  - id: geographical-intervals_getByIdAndVersion
    intent: Get a geographical interval by id and version
    question: Can I read a specific version of a geographical interval?
  - id: geographical-intervals_getByIdV2
    intent: Get a geographical interval with date and status filters
    question: Can I look up a geographical interval limited to a status like draft or published?
  phrasing_ops: 7
  slug: entur-geographical-intervals-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-structure-factors API from Entur — 2 operation(s) for geographical-structure-factors.
  name: Entur Geographical Structure Factors API
  phrasing_intents:
  - id: geographical-structure-factors_getAll
    intent: List geographical structure factors
    question: Which geographical structure factors exist for a fare frame?
  - id: geographical-structure-factors_create
    intent: Create a geographical structure factor
    question: How do I define a new geographical structure factor for a fare frame?
  - id: geographical-structure-factors_getById
    intent: Get a geographical structure factor
    question: What intervals and distance matrix does a structure factor have?
  - id: geographical-structure-factors_update
    intent: Update a geographical structure factor
    question: Can I change the intervals on an existing structure factor?
  - id: geographical-structure-factors_deleteById
    intent: Delete a geographical structure factor
    question: How do I remove a geographical structure factor?
  phrasing_ops: 5
  slug: entur-geographical-structure-factors-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-structure-factors-usages API from Entur — 1 operation(s) for geographical-structure-factors-usages.
  name: Entur Geographical Structure Factors Usages API
  phrasing_intents:
  - id: geographical-structure-factors-usages_getById
    intent: Look up a geographical structure factor
    question: What does a given geographical structure factor reference?
  phrasing_ops: 1
  slug: entur-geographical-structure-factors-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The group-of-distance-matrix-elements API from Entur — 2 operation(s) for group-of-distance-matrix-elements.
  name: Entur Group Of Distance Matrix Elements API
  phrasing_intents:
  - id: group-of-distance-matrix-elements_getAll
    intent: List groups of distance matrix elements
    question: Which groups of distance matrix elements exist for a fare frame?
  - id: group-of-distance-matrix-elements_create
    intent: Create a group of distance matrix elements
    question: How do I group several distance matrix elements together?
  - id: group-of-distance-matrix-elements_getByIdAndVersion
    intent: Get a distance matrix element group by id and version
    question: What members are in a distance matrix element group at a given version?
  phrasing_ops: 3
  slug: entur-group-of-distance-matrix-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The group-tickets API from Entur — 4 operation(s) for group-tickets.
  name: Entur Group Tickets API
  phrasing_intents:
  - id: group-tickets_getAll
    intent: List group tickets
    question: Which group tickets can I access?
  - id: group-tickets_create
    intent: Create a group ticket
    question: How do I create a group ticket for a fare frame?
  - id: group-tickets_getById
    intent: Get a group ticket
    question: What are the details of one group ticket?
  - id: group-tickets_getByIdAndVersion
    intent: Get a group ticket version
    question: What did a group ticket version look like at a past date?
  - id: group-tickets_update
    intent: Update a group ticket version
    question: How do I change the prices on an existing group ticket version?
  - id: group-tickets_getByIdV2
    intent: Get a group ticket version by date
    question: What group ticket version was valid on a given date?
  phrasing_ops: 6
  slug: entur-group-tickets-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access logical groupings of stop places and fare zones for organizational and operational purposes.
  name: Entur Groupings API
  phrasing_intents:
  - id: getGroupOfStopPlaces
    intent: List stop place groups
    question: How do I get the logical groups of stop places?
  - id: getGroupOfStopPlacesById
    intent: Get a stop place group
    question: What stop places belong to a stop place group?
  - id: getGroupsOfTariffZones
    intent: List tariff zone groups
    question: How do I get the fare zone groups?
  - id: getGroupOfTariffZonesById
    intent: Get a tariff zone group
    question: What fare zones are in a tariff zone group?
  phrasing_ops: 4
  slug: entur-groupings-api
- baseURL: https://api.entur.io/clearing
  baseurl_source: contract
  description: Create and manage settlements to be cleared by CLEOS
  name: Entur Incoming Settlements API
  phrasing_intents:
  - id: importGenericSettlement
    intent: Submit a generic settlement for clearing
    question: How do I submit a settlement of generic transactions for clearing?
  - id: getSettlementImport
    intent: Check a submitted settlement's status
    question: Has my submitted settlement been cleared yet?
  phrasing_ops: 2
  slug: entur-incoming-settlements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The interchangings API from Entur — 3 operation(s) for interchangings.
  name: Entur Interchangings API
  phrasing_intents:
  - id: interchangings_getAll
    intent: List interchanges for a fare frame
    question: What interchanges are set up for a fare frame?
  - id: interchangings_create
    intent: Create an interchange
    question: How do I set up a transfer interchange between two modes?
  - id: interchangings_getByIdAndVersion
    intent: Get an interchange by id and version
    question: What does a specific version of an interchange contain?
  - id: interchangings_update
    intent: Update an interchange
    question: How do I change an existing interchange?
  - id: interchangings_getByIdV2
    intent: Get an interchange by id
    question: What interchanges exist for a group ticket?
  phrasing_ops: 5
  slug: entur-interchangings-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A participant API implementation is made accessible to other participants through interface endpoints. A general description of each type of endpoint can be found in the <a href="https://samtrafiken.a
  name: Entur Interface Endpoint API
  phrasing_intents:
  - id: getInterfaceEndpoints
    intent: List a participant's interface endpoints
    question: Which interface endpoints are registered for a participant?
  - id: addInterfaceEndpoint
    intent: Register an interface endpoint for a participant
    question: How do I register a new endpoint for a participant?
  - id: getInterfaceEndpoint
    intent: Get one interface endpoint
    question: What type and URI does a specific endpoint have?
  - id: updateInterfaceEndpoint
    intent: Update an interface endpoint
    question: How do I change the URI of an existing endpoint?
  - id: deleteInterfaceEndpoint
    intent: Delete an interface endpoint
    question: How do I remove an endpoint a participant no longer uses?
  phrasing_ops: 5
  slug: entur-interfaceendpoint-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The Inventory Admin API from Entur — 9 operation(s) for inventory admin.
  name: Entur Inventory Admin API
  phrasing_intents:
  - id: getQuotaOnDeparture
    intent: Get quotas for a departure
    question: How many seats are left on a departure?
  - id: updateQuotasOnDeparture
    intent: Overwrite quotas for a departure
    question: How do I replace all quotas on a departure?
  - id: postQuotasOnDeparture
    intent: Create quotas for a service journey
    question: How do I create quotas for a service journey in Entur's inventory?
  - id: getQuotaById
    intent: Get a quota by ID
    question: What are the details of one quota?
  - id: putQuotaOnDeparture
    intent: Update a service journey quota
    question: Can I change the capacity quota on a service journey?
  - id: deleteQuotaById
    intent: Delete a quota
    question: How do I remove a quota?
  - id: getQuotaTemplates
    intent: List quota templates for a line
    question: What quota templates exist for a line?
  - id: createQuotaTemplate
    intent: Create a quota template for a line
    question: How do I create a new default seat template for a line?
  phrasing_ops: 21
  slug: entur-inventory-admin-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The Inventory Client API from Entur — 7 operation(s) for inventory client.
  name: Entur Inventory Client API
  phrasing_intents:
  - id: updateReservationLines
    intent: Replace all lines on a reservation
    question: How do I replace every line on a reservation at once?
  - id: addReservationLine
    intent: Add a line to an existing reservation
    question: How do I add a product line to a reservation that already exists?
  - id: updateReservationLine
    intent: Update one reservation line
    question: How do I change the amount or status of a single line on a reservation?
  - id: multiStockQuery
    intent: Check stock across several journeys
    question: How do I check available stock between stop places on separate dated service journeys?
  - id: getReservationsByDeparture
    intent: List reservations for a journey
    question: Which reservations exist for a particular dated service journey?
  - id: createReservation
    intent: Reserve stock for a journey
    question: How do I reserve seats on a dated service journey for a customer?
  - id: createMultiReservation
    intent: Reserve stock for several journey legs
    question: How do I reserve stock across multiple legs of a journey at once?
  - id: stockForJourney
    intent: Check stock on a journey
    question: How many seats are still available on a dated service journey between two stops?
  phrasing_ops: 9
  slug: entur-inventory-client-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: An issuer signature constraint lets a participant grant other participants (sales channels) permission to sign tickets issued by the participant. The purpose of issuer signature constraint is to contr
  name: Entur Issuer Signature Constraint API
  phrasing_intents:
  - id: getIssuerSignatureConstraints
    intent: List issuer signature constraints for a participant
    question: Which issuers are allowed to sign for a participant?
  - id: addIssuerSignatureConstraint
    intent: Allow an issuer to sign participant metadata
    question: How do I let a new issuer sign a participant's metadata?
  - id: getIssuerSignatureConstraint
    intent: Get one issuer signature constraint
    question: Is a specific issuer allowed to sign a participant's metadata?
  - id: updateIssuerSignatureConstraint
    intent: Change an issuer signature constraint
    question: Can I change the signature lifetime for an issuer on a participant?
  - id: deleteIssuerSignatureConstraint
    intent: Remove an issuer signature constraint
    question: How do I stop an issuer from signing a participant's metadata?
  phrasing_ops: 5
  slug: entur-issuersignatureconstraint-api
- baseURL: https://api.entur.io/product/v1
  baseurl_source: contract
  description: The Items API from Entur — 2 operation(s) for items.
  name: Entur Items API
  phrasing_intents:
  - id: getItems
    intent: List items by status
    question: Which items are still in draft or have a specific status?
  - id: createItem
    intent: Create an item
    question: How do I add a new item to the catalog?
  - id: getItem
    intent: Get an item
    question: What are the details of a single item?
  - id: updateItem
    intent: Update an item
    question: How do I rename an existing item?
  phrasing_ops: 4
  slug: entur-items-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The journey-patterns API from Entur — 3 operation(s) for journey-patterns.
  name: Entur Journey Patterns API
  phrasing_intents:
  - id: journey-patterns_getAll
    intent: List journey patterns
    question: Which journey patterns are defined for a fare frame?
  - id: journey-patterns_create
    intent: Create a journey pattern
    question: How do I add a new journey pattern to a fare frame?
  - id: journey-patterns_getByIdAndValidOnDate
    intent: Get a journey pattern valid on a date
    question: What does a journey pattern look like on a given day?
  - id: journey-patterns_getById
    intent: Get a journey pattern version
    question: How do I read a specific version of a journey pattern?
  - id: journey-patterns_update
    intent: Update a journey pattern version
    question: How do I change a journey pattern's fare points?
  - id: journey-patterns_deleteById
    intent: Delete a journey pattern version
    question: How do I remove an old journey pattern version?
  phrasing_ops: 6
  slug: entur-journey-patterns-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The luggage-allowances API from Entur — 3 operation(s) for luggage-allowances.
  name: Entur Luggage Allowances API
  phrasing_intents:
  - id: luggage-allowances_getAll
    intent: List luggage allowances
    question: What luggage allowances are defined for a fare frame?
  - id: luggage-allowances_create
    intent: Create a luggage allowance
    question: How do I add a luggage allowance for a train class?
  - id: luggage-allowances_getVersionsOrActiveById
    intent: List luggage allowance versions
    question: Which versions exist for a luggage allowance?
  - id: luggage-allowances_getById
    intent: Get a luggage allowance version
    question: What does a specific luggage allowance version contain?
  - id: luggage-allowances_update
    intent: Update a luggage allowance version
    question: How do I change the price of an existing luggage allowance?
  - id: luggage-allowances_deleteById
    intent: Delete a luggage allowance version
    question: How do I remove an old luggage allowance version?
  phrasing_ops: 6
  slug: entur-luggage-allowances-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Information and management of members in a program.
  name: Entur Members API
  phrasing_intents:
  - id: getMembers
    intent: List members of a loyalty program
    question: Who are the members enrolled in a loyalty program?
  - id: getMember
    intent: Get one loyalty program member
    question: What are the details of a single member in a program?
  - id: deleteMember
    intent: Mark a loyalty member for deletion
    question: How do I remove a member from a loyalty program?
  - id: getTransactions
    intent: List a member's loyalty transactions
    question: What points and redemptions has a member earned?
  - id: getSuspensionPeriods
    intent: List a member's suspension periods
    question: When has a member been suspended from a loyalty program?
  - id: getMemberRewardLadder
    intent: Get a member's reward ladder
    question: What levels and rewards does a member qualify for?
  - id: getMemberPointsHistory
    intent: Get a member's points earned and consumed
    question: How have a member's points changed over time?
  - id: findPointPeriodsForMember
    intent: List a member's point periods
    question: Which point periods apply to a member?
  phrasing_ops: 9
  slug: entur-members-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The meta-data API from Entur — 2 operation(s) for meta-data.
  name: Entur Meta Data API
  phrasing_intents:
  - id: meta-data_create
    intent: Create product metadata
    question: How do I add a new product or fare metadata entry to the system?
  - id: meta-data_getById
    intent: Get product metadata by netex id and version
    question: How do I read a product metadata entry for a given netex id and version?
  phrasing_ops: 2
  slug: entur-meta-data-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: An MTB public key is used for validating the issuer signature attached to an MTB. MTB keys are immutable. More information about MTB key management and algorithms can be found in <a href="https://bitb
  name: Entur Mtb Public Key API
  phrasing_intents:
  - id: getMtbPublicKeys
    intent: Get all MTB signing keys for a participant
    question: Which MTB signing keys are currently registered for my participant?
  - id: addMtbPublicKey
    intent: Add an MTB signing key to a participant
    question: How do I register a new MTB signing key for my participant?
  - id: getMtbPublicKey
    intent: Get one MTB signing key by key id
    question: What are the details of a single MTB signing key?
  - id: updateMtbPublicKey
    intent: Replace an MTB signing key
    question: How do I rotate an MTB signing key by replacing it?
  - id: deleteMtbPublicKey
    intent: Delete an MTB signing key
    question: How do I remove an old MTB signing key?
  phrasing_ops: 5
  slug: entur-mtbpublickey-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Netex API from Entur — 5 operation(s) for netex.
  name: Entur Netex API
  phrasing_intents:
  - id: exportDistancesAsNetex
    intent: Export stop neighbour distances as NeTEx
    question: How do I get the NeTEx export of stop neighbour distances for an organisation?
  - id: exportGroupsOfTariffZonesAsNetexFromAuthRef
    intent: Export fare zone groups by authority reference
    question: How do I export the fare zone groups for an organisation when I only have its authority reference?
  - id: exportZonesAsNetex
    intent: Export fare zones as NeTEx
    question: How do I download all fare zones for an organisation as NeTEx?
  - id: exportZoneAsNetex
    intent: Export one fare zone as NeTEx
    question: How do I download the NeTEx export of a single fare zone?
  - id: exportZonesAsNetexFromAuthRef
    intent: Export fare zones as NeTEx for an authority
    question: How do I download the fare zones of an organisation as a NeTEx file?
  phrasing_ops: 5
  slug: entur-netex-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Operator API from Entur — 1 operation(s) for operator.
  name: Entur Operator API
  phrasing_intents:
  - id: getAvailability
    intent: List operator IDs I can sell for
    question: Which mobility operator IDs can my client sell tickets for?
  phrasing_ops: 1
  slug: entur-operator-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to order lines on order.
  name: Entur Order lines API
  phrasing_intents:
  - id: confirmOrderLines
    intent: Confirm pending order lines
    question: How do I confirm order lines that are still pending external confirmation?
  - id: updateOrderLines
    intent: Update several order lines at once
    question: Can I change many order lines on an order in one request?
  - id: addOrderLines
    intent: Add order lines to an order
    question: How do I add new order lines to an existing order?
  - id: deleteOrderLines
    intent: Remove several order lines from an order
    question: Can I remove multiple order lines from an order in one call?
  - id: cancelOrderLines
    intent: Cancel several order lines
    question: How do I cancel several confirmed order lines at once?
  - id: updateOrderLine
    intent: Update one order line (deprecated)
    question: Can I still update a single order line by its ID?
  - id: removeOrderLine
    intent: Remove an unconfirmed order line
    question: How do I remove an order line from an order that hasn't been confirmed yet?
  - id: cancelOrderLine
    intent: Cancel one confirmed order line
    question: How do I cancel a single confirmed order line?
  phrasing_ops: 8
  slug: entur-order-lines-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services for creating, updating, retrieving and deleting order notes.
  name: Entur Order Notes API
  phrasing_intents:
  - id: searchOrderNotes
    intent: Search order notes
    question: Can I find notes attached to a specific order?
  - id: createOrderNote
    intent: Add a note to an order
    question: How do I attach a note to an order?
  - id: getOrderNoteById
    intent: Get an order note
    question: What does a particular order note say?
  - id: updateOrderNoteById
    intent: Update an order note
    question: Can I change the text of an existing order note?
  - id: deleteOrderNoteById
    intent: Delete an order note
    question: How do I remove a note from an order?
  phrasing_ops: 5
  slug: entur-order-notes-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Top level services for order
  name: Entur Orders API
  phrasing_intents:
  - id: getOrders
    intent: List orders
    question: Which of my orders were created by a given POS?
  - id: createOrder
    intent: Create an empty order
    question: How do I start a new order for a customer at my point of sale?
  - id: getOrder
    intent: Get an order
    question: What journeys and totals are on a specific order?
  - id: updateOrder
    intent: Update an order
    question: How do I change the contact details on an existing order?
  - id: unlockOrder
    intent: Unlock a locked order
    question: How do I unlock an order that is stuck in a locked state?
  - id: failOrder
    intent: Fail an order with pending external confirmation
    question: How do I mark an order as failed when its external confirmation is still pending?
  - id: confirmOrder
    intent: Confirm an order with zero balance
    question: How do I confirm an order that has a balance of exactly zero?
  - id: resetOrder
    intent: Reset an order to its latest confirmed state
    question: How do I reset an order so it frees up seat reservations?
  phrasing_ops: 10
  slug: entur-orders-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Discover, inspect and download generated data products
  name: Entur Outgoing Data Products API
  phrasing_intents:
  - id: createDatasetDownloadJob
    intent: Download a clearing report as CSV, XLSX or Parquet
    question: How do I download a clearing report as CSV or XLSX?
  - id: getReportContents
    intent: Get a report's download URL
    question: Where do I get the signed URL to download the report?
  - id: getPartnerDatasetMetadata
    intent: Get a clearing dataset's metadata
    question: What does a particular clearing dataset contain?
  - id: getNextDataset
    intent: Find the next dataset in a data product
    question: What is the next dataset ID in my data product?
  phrasing_ops: 4
  slug: entur-outgoing-data-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The parameter-usages API from Entur — 1 operation(s) for parameter-usages.
  name: Entur Parameter Usages API
  phrasing_intents:
  - id: parameter-usages_getById
    intent: Get a parameter usage mapping
    question: What does a specific parameter usage mapping define?
  phrasing_ops: 1
  slug: entur-parameter-usages-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Find parking facilities associated with stop places, including capacity, pricing, and accessibility information.
  name: Entur Parking API
  phrasing_intents:
  - id: getParkings
    intent: List parking facilities at public transport stops
    question: Which park-and-ride facilities are available near public transport stops?
  - id: getParkingById
    intent: Get a parking facility
    question: What capacity and accessibility features does a specific parking facility have?
  - id: getParkingVersions
    intent: List historical versions of a parking facility
    question: How has the capacity of a parking facility changed over time?
  - id: getParkingVersion
    intent: Get a historical version of a parking facility
    question: What did a parking facility look like in a specific past version?
  phrasing_ops: 4
  slug: entur-parking-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Manage participant info for a participant
  name: Entur Participant Info API
  phrasing_intents:
  - id: getParticipantInfo
    intent: Get a participant's participant info
    question: What participant info is recorded for a participant ID?
  - id: addParticipantInfo
    intent: Add or replace a participant's participant info
    question: How do I add participant info for a participant?
  - id: deleteParticipantInfo
    intent: Delete a participant's participant info
    question: How do I delete a participant's participant info?
  phrasing_ops: 3
  slug: entur-participantinfo-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Get all metadata for a certain participant.
  name: Entur Participant Metadata API
  phrasing_intents:
  - id: getParticipantMetadata
    intent: Get a participant's metadata
    question: What metadata is stored for a participant?
  phrasing_ops: 1
  slug: entur-participantmetadata-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Get all metadata for all registered participants.
  name: Entur Participant Metadata File API
  phrasing_intents:
  - id: getParticipantMetadataFile
    intent: Get the latest participant metadata file
    question: Where is the latest signed participant metadata file?
  phrasing_ops: 1
  slug: entur-participantmetadatafile-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create, send, and query receipts
  name: Entur Partner Receipts API
  phrasing_intents:
  - id: sendReceipt
    intent: Send a receipt for an order
    question: How do I send a printed receipt for a paid order version?
  - id: getReceiptType
    intent: Check which receipt type a version produces
    question: What kind of receipt comes back for a paid order and version?
  - id: getPickupCodeMessage
    intent: Get the pickup code text for an order
    question: What does the customer see as their pickup code message?
  phrasing_ops: 3
  slug: entur-partner-receipts-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Register and manage payment agreements for recurring billing.
  name: Entur Payment Agreements API
  phrasing_intents:
  - id: getPaymentAgreement
    intent: Check a payment agreement's status
    question: Is a customer's payment agreement still pending confirmation?
  - id: updatePaymentAgreement
    intent: Change a payment agreement's details
    question: Can I change the product name on an existing payment agreement?
  - id: stopPaymentAgreement
    intent: Stop a payment agreement
    question: How do I cancel a customer's recurring payment agreement?
  - id: queryPaymentAgreements
    intent: List a customer's payment agreements
    question: Which payment agreements does a customer have across my organisations?
  - id: createPaymentAgreement
    intent: Register a payment agreement
    question: How do I set up a recurring payment agreement with a customer?
  phrasing_ops: 5
  slug: entur-payment-agreements-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create, update, deactivate and retrieve payments. Create, initiate, capture, cancel, and retrieve payment transactions
  name: Entur Payments API
  phrasing_intents:
  - id: searchPayments
    intent: Search payments
    question: How do I find a payment by card number or order?
  - id: createPayment
    intent: Create a payment for an order
    question: How do I create a payment for a ticket order?
  - id: findPayment
    intent: Get a payment and its transactions
    question: What transactions are on a payment?
  - id: mergePatchPayment
    intent: Update a payment's amount or activate it
    question: How do I change the amount on a payment?
  - id: deactivatePayment
    intent: Deactivate a payment
    question: How do I cancel a payment and credit its transactions?
  - id: addTransaction
    intent: Add a transaction to a payment
    question: How do I add a card transaction to an existing payment?
  - id: findTransaction
    intent: Get one transaction on a payment
    question: What happened to a specific transaction on a payment?
  - id: createAppClaim
    intent: Register a Vipps payment claim
    question: How do I present a payment to a customer in the Vipps app?
  phrasing_ops: 19
  slug: entur-payments-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services for generating and sending pdf tickets.
  name: Entur PDF Tickets API
  phrasing_intents:
  - id: searchPdfTicketsUsingGET
    intent: Search distributed ticket PDFs
    question: Which ticket PDFs have been distributed for an order?
  - id: createPDFDeprecated
    intent: Create or get PDF tickets (deprecated)
    question: Is the older create-or-get PDF endpoint still supported?
  - id: createPDF
    intent: Create or get PDF tickets
    question: How do I generate a PDF ticket with QR codes for an order?
  - id: sendPDF
    intent: Email PDF tickets to a customer
    question: How do I email a customer their ticket PDF?
  phrasing_ops: 4
  slug: entur-pdf-tickets-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The penalty Policy API from Entur — 2 operation(s) for penalty policy.
  name: Entur penalty Policy API
  phrasing_intents:
  - id: penaltyPolicy_getAll
    intent: List penalty policies
    question: What penalty policies are configured for a fare frame?
  - id: penaltyPolicy_create
    intent: Create a penalty policy
    question: How do I set up a penalty policy for fare tables?
  - id: penaltyPolicy_getById
    intent: Get a penalty policy version
    question: What does a specific penalty policy version contain?
  - id: penaltyPolicy_update
    intent: Update a penalty policy version
    question: How do I change the penalty action on an existing policy version?
  - id: penaltyPolicy_deleteById
    intent: Delete a penalty policy version
    question: How do I remove a penalty policy version?
  phrasing_ops: 5
  slug: entur-penalty-policy-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The penalty-policy-possibilities API from Entur — 5 operation(s) for penalty-policy-possibilities.
  name: Entur Penalty Policy Possibilities API
  phrasing_intents:
  - id: penalty-policy-possibilities_getPenaltyPolicyPossibilities
    intent: Get penalty policy rules for fare elements
    question: What penalty policy rules apply to a set of fare structure elements?
  - id: penalty-policy-possibilities_getFSEPenaltyPolicyPossibilities
    intent: Get penalty policy rules for a fare structure element
    question: What penalty policy rules apply to a specific fare structure element?
  - id: penalty-policy-possibilities_getFPPenaltyPolicyPossibilities
    intent: Get penalty policy rules for a preassigned product
    question: What penalty policy rules apply to a preassigned product?
  - id: penalty-policy-possibilities_getSPPenaltyPolicyPossibilities
    intent: Get penalty policy rules for a sales package
    question: What penalty policy rules apply to a sales package?
  - id: penalty-policy-possibilities_getVEPenaltyPolicyPossibilities
    intent: Get penalty policy rules for a validable element
    question: What penalty policy rules apply to a validable element?
  phrasing_ops: 5
  slug: entur-penalty-policy-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The period-tickets API from Entur — 1 operation(s) for period-tickets.
  name: Entur Period Tickets API
  phrasing_intents:
  - id: period-tickets_findPeriodTicketsByOrganisationIdOrFareFrameId
    intent: Find period tickets for an organisation
    question: Which period tickets are available for a transit authority?
  phrasing_ops: 1
  slug: entur-period-tickets-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  description: The Place API from Entur — 1 operation(s) for place.
  name: Entur Place API
  phrasing_intents:
  - id: place
    intent: Look up places by ID
    question: How do I look up a place by its ID?
  phrasing_ops: 1
  slug: entur-place-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The preassigned-products API from Entur — 7 operation(s) for preassigned-products.
  name: Entur Preassigned Products API
  phrasing_intents:
  - id: preassigned-products_getAll
    intent: List preassigned fare products
    question: Which preassigned fare products does an organisation have?
  - id: preassigned-products_create
    intent: Create a preassigned fare product
    question: How do I create a new preassigned fare product?
  - id: preassigned-products_getPreassignedFareProductCount
    intent: Count preassigned fare products
    question: How many preassigned fare products exist?
  - id: preassigned-products_findPageByOrganisationIdOrFareFrameId
    intent: List preassigned fare products page by page
    question: How do I page through preassigned fare products?
  - id: preassigned-products_getById
    intent: Get the latest version of a preassigned product
    question: What is the latest version of a preassigned fare product?
  - id: preassigned-products_getRefundingByIdAndVersion
    intent: Get refunding rules for a fare product
    question: What are the refunding rules for a preassigned fare product?
  - id: preassigned-products_getByIdAndVersion
    intent: Get a preassigned fare product version
    question: How do I fetch a copy of a product at a specific version?
  - id: preassigned-products_update
    intent: Update a preassigned fare product version
    question: How do I update an existing preassigned fare product?
  phrasing_ops: 9
  slug: entur-preassigned-products-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting preferences a customer can have
  name: Entur Preferences admin API
  phrasing_intents:
  - id: findPreferenceById
    intent: Get a preference by id
    question: How do I look up one preference by its id?
  - id: updatePreference
    intent: Update a preference
    question: How do I deactivate a preference?
  - id: listAllPreferences
    intent: List all preferences
    question: Which preference codes are supported?
  - id: addPreference
    intent: Add a preference
    question: How do I add a new preference code?
  phrasing_ops: 4
  slug: entur-preferences-admin-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The preview-controller API from Entur — 5 operation(s) for preview-controller.
  name: Entur Preview Controller API
  phrasing_intents:
  - id: getUpdatedMaterialPreview
    intent: Preview rebooking communications for updated material
    question: How do I see what a passenger would be told when a journey is rebooked because the material changed?
  - id: getReplacedDepartureOverridePreview
    intent: Preview rebooking communications for a replaced departure
    question: How do I preview the customer message when a passenger is moved to a different departure?
  - id: getRebookedTravelIntentionPreviewByReference
    intent: Preview a rebooked travel intention by reference
    question: Can I preview the rebooked travel intention workflow for a journey using its reference?
  - id: getRebookedTravelIntentionPreviewByDsj
    intent: Preview a rebooked travel intention for a journey
    question: Can I preview the rebooked travel intention for a dated service journey?
  - id: getMaterialOverridePreview
    intent: Preview rebooking communication text
    question: What text will customers see when a rebooking is triggered by a material override?
  phrasing_ops: 5
  slug: entur-preview-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The pricing-parameter-set API from Entur — 1 operation(s) for pricing-parameter-set.
  name: Entur Pricing Parameter Set API
  phrasing_intents:
  - id: pricing-parameter-set_getAll
    intent: Get a pricing parameter set
    question: What pricing parameters are used for a fare frame?
  phrasing_ops: 1
  slug: entur-pricing-parameter-set-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Get all personal information stored about a customer.
  name: Entur Privacy API
  phrasing_intents:
  - id: getPrivacy
    intent: Get a customer's stored personal data
    question: Which program memberships, points and suspension periods are stored about a customer?
  phrasing_ops: 1
  slug: entur-privacy-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Process endpoints for creating and mutating packages, offers, and refunds.
  name: Entur Processes API
  phrasing_intents:
  - id: searchOfferHandler
    intent: Search available travel offers
    question: Which travel offers are available for a journey I plan?
  - id: selectOffersHandler
    intent: Create or update a draft package from offers
    question: How do I turn selected offers into a draft package?
  - id: addTravellerHandler
    intent: Add a traveller to a package
    question: How do I add a passenger to a travel package?
  - id: updateTravellerHandler
    intent: Update a traveller in a package
    question: How do I change a traveller's details in a package?
  - id: removeTravellerHandler
    intent: Remove a traveller from a package
    question: How do I remove a passenger from a travel package?
  - id: assignAssetHandler
    intent: Assign an asset to a package leg
    question: How do I assign a ticket or travel document to a specific leg of a package?
  - id: assignAncillaryProcessHandler
    intent: Assign ancillary products to a package
    question: How do I add extras like a seat or luggage to a package?
  - id: purchaseOffersProcessHandler
    intent: Purchase selected offers directly
    question: How do I buy selected offers in one step?
  phrasing_ops: 16
  slug: entur-processes-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The product-attribute-controller API from Entur — 2 operation(s) for product-attribute-controller.
  name: Entur Product Attribute Controller API
  phrasing_intents:
  - id: updateProductAttributes
    intent: Update a product attribute
    question: Can I change the details of an existing product attribute?
  - id: deleteProductAttributes
    intent: Delete a product attribute
    question: How do I remove a product attribute?
  - id: getProductAttributes
    intent: List product attributes
    question: What product attributes are defined?
  - id: createProductAttributes
    intent: Create a product attribute
    question: How do I define a new product attribute?
  phrasing_ops: 4
  slug: entur-product-attribute-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The product-tree-explanations API from Entur — 2 operation(s) for product-tree-explanations.
  name: Entur Product Tree Explanations API
  phrasing_intents:
  - id: product-tree-explanations_get
    intent: List product tree explanations
    question: What product tree explanations are available for fare products?
  - id: product-tree-explanations_get_1
    intent: Get a product tree explanation
    question: How do I read the product tree explanation for a netex ID at a specific version?
  phrasing_ops: 2
  slug: entur-product-tree-explanations-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The product-usages API from Entur — 1 operation(s) for product-usages.
  name: Entur Product Usages API
  phrasing_intents:
  - id: product-usages_getById
    intent: Look up where a product is referenced
    question: Where is a given product used across the network?
  phrasing_ops: 1
  slug: entur-product-usages-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: API for managing profile connections. A profile connection is a connection between two customer profiles, |where one profile is the main profile and the other profile is the connected profile. The mai
  name: Entur Profile connections API
  phrasing_intents:
  - id: getProfileConnections
    intent: List profiles connected to a customer
    question: Which profiles are connected to a given customer number?
  phrasing_ops: 1
  slug: entur-profile-connections-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting customers and related information.
  name: Entur Profiles client API
  phrasing_intents:
  - id: findCustomerByCustomerNumber
    intent: Look up a customer profile
    question: How do I find a customer's profile by their customer number?
  - id: updateCustomerByCustomerNumber
    intent: Update a customer's profile
    question: How do I change a customer's email or phone number?
  - id: restoreDeactivatedCustomerByCustomerNumber
    intent: Restore a deactivated customer
    question: How do I bring back a customer I deactivated?
  - id: findAllPreferencesForCustomerByCustomerNumber
    intent: List a customer's preferences
    question: What preferences are set for a particular customer?
  - id: bulkUpdateCustomerPreferencesByCustomerNumber
    intent: Replace a customer's preferences
    question: How do I overwrite all of a customer's preferences at once?
  - id: createCustomerPreferenceByCustomerNumber
    intent: Add a customer preference
    question: How do I add a new preference for a customer?
  - id: findSpecificPreferenceForCustomerByCustomerNumber
    intent: Get one customer preference
    question: What value is set for a specific preference of a customer?
  - id: updateCustomerPreferenceByCustomerNumber
    intent: Change a customer preference
    question: How do I change the value of an existing customer preference?
  phrasing_ops: 28
  slug: entur-profiles-client-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Get information about a program.
  name: Entur Programs API
  phrasing_intents:
  - id: getRewardLadder
    intent: Get a member's reward ladder
    question: What levels and rewards does a member qualify for in a program?
  - id: getActiveProgram
    intent: Get a program's details
    question: What are the details of a loyalty program?
  phrasing_ops: 2
  slug: entur-programs-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: A purchase window defines when a product can be purchased relative to the time of travel — for example up to 90 days before and at least one hour before departure, or only until the day before travel.
  name: Entur Purchase window API
  phrasing_intents:
  - id: listPurchaseWindows
    intent: List purchase windows
    question: Which purchase windows are available for ticket products?
  - id: createPurchaseWindow
    intent: Create a purchase window
    question: How do I make tickets available for purchase during a certain period?
  - id: getPurchaseWindow
    intent: Get the active purchase window
    question: When is a given purchase window currently valid?
  - id: createPurchaseWindowVersion
    intent: Add a version to a purchase window
    question: How do I extend a purchase window into the future with a new version?
  - id: getPurchaseWindowVersions
    intent: List all versions of a purchase window
    question: What versions exist for a purchase window?
  - id: getPurchaseWindowVersion
    intent: Get one purchase window version
    question: How do I read a specific version of a purchase window?
  - id: updatePurchaseWindowVersion
    intent: Update a draft purchase window version
    question: Can I edit a purchase window version that hasn't been published yet?
  - id: deletePurchaseWindowVersion
    intent: Delete a draft purchase window version
    question: Can I delete a purchase window version that hasn't been published?
  phrasing_ops: 8
  slug: entur-purchase-window-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The purchase-windows API from Entur — 4 operation(s) for purchase-windows.
  name: Entur Purchase Windows API
  phrasing_intents:
  - id: purchase-windows_getAll
    intent: List ticket purchase windows
    question: Which ticket purchase windows exist for a fare frame?
  - id: purchase-windows_create
    intent: Create a ticket purchase window
    question: How do I allow passengers to buy tickets before a certain time?
  - id: purchase-windows_getById
    intent: Get a purchase window by id
    question: What are the settings of one purchase window?
  - id: purchase-windows_getByIdAndVersion
    intent: Get a purchase window
    question: When does a given ticket purchase window close?
  - id: purchase-windows_update
    intent: Update a purchase window version
    question: How do I change the latest purchase time on a purchase window?
  - id: purchase-windows_getByIdV2
    intent: Get a purchase window by id with version filters
    question: Can I retrieve a purchase window by id and filter its versions by status?
  phrasing_ops: 6
  slug: entur-purchase-windows-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The QR Code API from Entur — 1 operation(s) for qr code.
  name: Entur QR Code API
  phrasing_intents:
  - id: getQrCodeInfo
    intent: Get information behind a QR code
    question: What does a QR code on a shared mobility vehicle point to?
  phrasing_ops: 1
  slug: entur-qr-code-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access detailed information about quays (platforms, boarding positions) and their relationship to stop places. Query by ID or retrieve version history.
  name: Entur Quays API
  phrasing_intents:
  - id: getQuays
    intent: List bus and train platforms
    question: Which bus stands and train platforms are in a stop place?
  - id: getQuayById
    intent: Get a platform or bus stand
    question: What is the location and accessibility of a specific platform?
  - id: getStopPlaceByQuayId
    intent: Find the stop place a platform belongs to
    question: Which stop place contains a given platform?
  - id: getQuayVersions
    intent: List a platform's historical versions
    question: How has a platform changed over time?
  - id: getQuayVersion
    intent: Get one historical version of a platform
    question: What did a platform look like in a past version?
  phrasing_ops: 5
  slug: entur-quays-api
- baseURL: https://api.entur.io/timetable/v1/timetable-data
  baseurl_source: contract
  description: Give access to the original NeTEx datasets delivered by data providers
  name: Entur Raw Timetable Data API
  phrasing_intents:
  - id: getDatasetVersions
    intent: List timetable dataset versions for a codespace
    question: Which timetable dataset versions have been imported for a given codespace?
  - id: getDataset
    intent: Download a specific timetable dataset version
    question: How do I download a particular timetable dataset version by its import key?
  - id: getLatestDataset
    intent: Download the latest timetable dataset for a codespace
    question: What is the most recent timetable dataset for a codespace?
  phrasing_ops: 3
  slug: entur-raw-timetable-data-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The readiness-controller API from Entur — 1 operation(s) for readiness-controller.
  name: Entur Readiness Controller API
  phrasing_intents:
  - id: ready
    intent: Check the readiness controller health
    question: Is the readiness controller up and responding?
  phrasing_ops: 1
  slug: entur-readiness-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The rebooking-controller API from Entur — 5 operation(s) for rebooking-controller.
  name: Entur Rebooking Controller API
  phrasing_intents:
  - id: rebookToSeatType
    intent: Rebook reservations to a new seat type
    question: How do I move several passengers to a different seat type on a journey?
  - id: rebook
    intent: Rebook a single reservation
    question: Can I find new seats for one passenger's reservation on its current departure?
  - id: getRebookedReservations
    intent: List unhandled rebooked reservations
    question: Which reservations on a journey have been rebooked but not yet handled?
  - id: getDatedServiceJourneysWithRebookingsStats
    intent: Get rebooking stats for dated service journeys
    question: How many rebookings have happened on the dated service journeys of a line?
  - id: getServiceJourneyWithRebookingHistory
    intent: Get rebooking history for a service journey
    question: What is the rebooking history for a service journey?
  phrasing_ops: 5
  slug: entur-rebooking-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The rebooking-v-1-controller API from Entur — 2 operation(s) for rebooking-v-1-controller.
  name: Entur Rebooking V 1 Controller API
  phrasing_intents:
  - id: getRebookedReservationsV1
    intent: List rebooked reservations for a journey
    question: Which rebooked reservations are waiting on a dated service journey?
  - id: getDatedServiceJourneysWithRebookingsStatsV1
    intent: Get rebooking stats per journey
    question: How many rebookings are pending for each original departure?
  phrasing_ops: 2
  slug: entur-rebooking-v-1-controller-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Set up and manage stored payment methods.
  name: Entur Recurring Payments API
  phrasing_intents:
  - id: queryRecurringPayments
    intent: List a customer's recurring payments
    question: Which card payments are set up to repeat for a customer?
  - id: createRecurringPayment
    intent: Set up a card for recurring payments
    question: How do I add a card so it can be charged again later?
  - id: endRecurringPayment
    intent: End a recurring payment
    question: How do I stop a card from being charged again?
  - id: updateRecurringPayment
    intent: Rename or reassign a recurring payment
    question: Can I change the nickname on a recurring payment?
  - id: authorizeRecurringPayment
    intent: Authorize a card for recurring payments
    question: How do I verify a card's details before storing it for recurring payments?
  - id: createRecurringPaymentTerminal
    intent: Open a terminal to store a card for recurring payments
    question: How do I collect a card in the terminal so it can be charged again?
  phrasing_ops: 6
  slug: entur-recurring-payments-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Check refundable options and perform refunds on customer orders.
  name: Entur Refund API
  phrasing_intents:
  - id: getAllPossibleRefundOptionsForOrder
    intent: List refund options for an order
    question: Which refunds can I issue on a customer's order?
  - id: refundOrder
    intent: Refund an order
    question: How do I issue a refund on an order?
  - id: dryRun
    intent: Preview a refund before issuing it
    question: What will a refund cost me before I issue it?
  phrasing_ops: 3
  slug: entur-refund-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The refunding API from Entur — 4 operation(s) for refunding.
  name: Entur Refunding API
  phrasing_intents:
  - id: refunding_getAll
    intent: List refunding rules
    question: Which refunding rules are defined for a fare frame?
  - id: refunding_create
    intent: Create a refunding rule
    question: How do I define a rule that allows refunds on a fare frame?
  - id: refunding_getById
    intent: Get a refunding rule by id
    question: What does a particular refunding rule allow?
  - id: refunding_getByIdAndVersion
    intent: Get a refunding rule by id and version
    question: Can I read an older version of a refunding rule?
  - id: refunding_update
    intent: Update a refunding rule
    question: How do I change the refund basis of an existing rule?
  - id: refunding_getByIdV2
    intent: Get a refunding rule by id (v1)
    question: Can I fetch a refund rule by id using the v1 endpoint?
  phrasing_ops: 6
  slug: entur-refunding-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The refunding-possibilities API from Entur — 4 operation(s) for refunding-possibilities.
  name: Entur Refunding Possibilities API
  phrasing_intents:
  - id: refunding-possibilities_getRefundingPossibilities
    intent: Get refunding rules for fare elements
    question: Which fare products can be refunded and under what conditions?
  - id: refunding-possibilities_getFPRefundingPossibilities
    intent: Get refunding rules for a preassigned product
    question: What refunding rules apply to a specific preassigned fare product?
  - id: refunding-possibilities_getSPRefundingPossibilities
    intent: Get refunding rules for a sales package
    question: Can I get refunding possibilities for a sales package?
  - id: refunding-possibilities_getVERefundingPossibilities
    intent: Get refunding rules for a validable element
    question: What refunding rules apply to a validable ticket element?
  phrasing_ops: 4
  slug: entur-refunding-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The replacing API from Entur — 2 operation(s) for replacing.
  name: Entur Replacing API
  phrasing_intents:
  - id: replacing_getAll
    intent: List ticket replacement products
    question: Which ticket replacement products are defined for a fare frame?
  - id: replacing_create
    intent: Create a ticket replacement product
    question: How do I define a new ticket replacement product?
  - id: replacing_getByIds
    intent: Get a replacing version
    question: Can I fetch one version of a replacing, like a timetable replacement?
  - id: replacing_update
    intent: Update a ticket replacement product
    question: Can I change the price of an existing replacement product?
  - id: replacing_deleteById
    intent: Delete a replacing version
    question: How do I remove a timetable replacement version?
  phrasing_ops: 5
  slug: entur-replacing-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Api for getting tax and FIP reports
  name: Entur Reports API
  phrasing_intents:
  - id: getTaxSavingsReportAsCsvFile
    intent: Download a company's tax savings report
    question: How much tax savings did my company get from personnel tickets last month?
  - id: createTaxSavingsReport
    intent: Start generating a tax savings report
    question: How do I kick off a personnel ticket tax savings report for a month?
  - id: getTaxSavingsReportReconciliation
    intent: Reconcile a company's tax savings report
    question: What is the total tax savings value for a company's personnel tickets?
  - id: getStopPlaceRightsReportForYear
    intent: Report stop place ticket rights for a year
    question: Which stop places have personnel ticket rights for a given year?
  - id: getFipCouponReportAsCSV
    intent: Download FIP coupons and discount certificates
    question: How do I get a CSV of all FIP coupons and travel discount certificates?
  - id: getFipMonthlyReportAsCsvFile
    intent: Download a monthly FIP report
    question: How do I get a monthly FIP report between two dates?
  - id: getApprenticeRightsReportForYear
    intent: Report apprentice ticket rights for a year
    question: Which apprentices have personnel ticket rights for a year?
  - id: getActiveTicketRightHoldersAsCsv
    intent: List active personnel ticket right holders
    question: Who holds active personnel tickets at my company?
  phrasing_ops: 8
  slug: entur-reports-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The reservation-controller API from Entur — 21 operation(s) for reservation-controller.
  name: Entur Reservation Controller API
  phrasing_intents:
  - id: getReservation
    intent: Get a draft reservation
    question: Can I fetch a reservation draft by its reference?
  - id: fullUpdateReservation
    intent: Replace all reservation lines on a reservation
    question: How do I replace every seat line on an existing reservation?
  - id: updateReservation
    intent: Change a reservation's status
    question: How do I confirm or cancel a reservation?
  - id: getReservationsOnSeatingOffer
    intent: List reservations on a dated journey
    question: Which reservations exist on a given dated service journey?
  - id: createReservation
    intent: Create a reservation on a dated journey
    question: How do I book seats on a dated journey for a group?
  - id: replaceOrderLines
    intent: Replace lines on a reservation
    question: How do I swap out old reservation lines for new allocated ones?
  - id: addReservationLines
    intent: Add reservation lines to a reservation
    question: How do I add more reservation lines to an existing reservation?
  - id: removeReservationLines
    intent: Remove lines from a reservation
    question: How do I remove travellers from a reservation?
  phrasing_ops: 26
  slug: entur-reservation-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The reservation-controller-beta API from Entur — 7 operation(s) for reservation-controller-beta.
  name: Entur Reservation Controller Beta API
  phrasing_intents:
  - id: getReservation_1
    intent: Get a seat reservation
    question: What seats and status does one reservation have?
  - id: updateSeatsReservation_1
    intent: Update a seat reservation
    question: Can I change the details of an existing seat reservation?
  - id: getAllReservationsBetaWithCriteria
    intent: List seat reservations
    question: Which seat reservations exist for a journey?
  - id: seatsReservation
    intent: Reserve seats on a journey
    question: How do I reserve seats on a journey?
  - id: reserveSpecificSeats_1
    intent: Reserve specific seats
    question: Can I reserve particular seats by seat number?
  - id: reserveSeatsByType_1
    intent: Reserve seats by type
    question: Can I reserve seats of a certain type, like window or aisle?
  - id: reserveSeatsByProduct
    intent: Reserve seats by product
    question: Can I reserve seats based on the product type, like first class?
  - id: updateSeat
    intent: Update a seat in a reservation
    question: Can I mark a seat as empty or traversable again?
  phrasing_ops: 9
  slug: entur-reservation-controller-beta-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to reservations on order.
  name: Entur Reservations API
  phrasing_intents:
  - id: addReservationToOrder
    intent: Add seat reservations to an order
    question: How do I attach seat reservations to an order?
  - id: updateReservationOnOrder
    intent: Update a seat reservation on an order
    question: How do I change the seat reservation on an order?
  - id: removeReservationFromOrder
    intent: Remove a seat reservation from an order
    question: How do I remove a seat reservation from an order?
  phrasing_ops: 3
  slug: entur-reservations-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Add regular products to order through offer.
  name: Entur Reserve Offers API
  phrasing_intents:
  - id: reserveOffers
    intent: Reserve offers and add them to an order
    question: How do I reserve tickets and add them to an existing order?
  - id: updateOrderLinesInOrder
    intent: Change offers on an order
    question: How do I swap one offer on an order for another?
  - id: addSupplementProductsToOrder
    intent: Add supplement products to an order
    question: How do I add supplements like travel insurance to an order?
  phrasing_ops: 3
  slug: entur-reserve-offers-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Add external products to order.
  name: Entur Reserve Third Party Products API
  phrasing_intents:
  - id: createThirdPartyProducts
    intent: Add a third-party product to an order
    question: How do I add a third-party product to an existing order?
  phrasing_ops: 1
  slug: entur-reserve-third-party-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The reserving API from Entur — 4 operation(s) for reserving.
  name: Entur Reserving API
  phrasing_intents:
  - id: reserving_getAll
    intent: List reserving rules
    question: What reserving rules are defined for a fare frame?
  - id: reserving_create
    intent: Create a reserving rule
    question: How do I create a reserving rule for a fare frame?
  - id: reserving_getById
    intent: Get a reserving rule by ID
    question: What does a reserving rule look like?
  - id: reserving_getByIdAndVersion
    intent: Get a reserving rule at a version
    question: Can I read an older version of a reserving rule?
  - id: reserving_update
    intent: Update a reserving rule
    question: How do I change the price of an existing reserving rule?
  - id: reserving_getByIdV2
    intent: Get a reserving rule with date filters
    question: Can I see which reserving rules were in effect between two dates?
  phrasing_ops: 6
  slug: entur-reserving-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  description: The Reverse API from Entur — 1 operation(s) for reverse.
  name: Entur Reverse API
  phrasing_intents:
  - id: reverse
    intent: Find places near a coordinate
    question: What address or place is at a given latitude and longitude?
  phrasing_ops: 1
  slug: entur-reverse-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The reverting API from Entur — 2 operation(s) for reverting.
  name: Entur Reverting API
  phrasing_intents:
  - id: reverting_getAll
    intent: List reverting rules
    question: What reverting rules are defined for a fare frame?
  - id: reverting_create
    intent: Create a reverting rule
    question: How do I define a rule that allows a fare to revert after a control?
  - id: reverting_getById
    intent: Get a reverting rule by id and version
    question: What are the settings of a reverting rule at a specific version?
  - id: reverting_update
    intent: Update a reverting rule
    question: How do I change the status of an existing reverting rule?
  phrasing_ops: 4
  slug: entur-reverting-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The round-trips API from Entur — 4 operation(s) for round-trips.
  name: Entur Round Trips API
  phrasing_intents:
  - id: round-trips_getAll
    intent: List round trips
    question: Which round trips are available for a fare frame?
  - id: round-trips_create
    intent: Create a round trip
    question: How do I create a round trip with a double single fare?
  - id: round-trips_getById
    intent: Get a round trip by id
    question: What are the details of one round trip?
  - id: round-trips_getByIdAndVersion
    intent: Get a versioned roundtrip
    question: Can I fetch a specific version of a roundtrip by its id?
  - id: round-trips_update
    intent: Update a round trip version
    question: How do I change the prices on an existing round trip?
  - id: round-trips_getByIdV2
    intent: Get a round trip version by id
    question: Which version of a round trip is active right now?
  phrasing_ops: 6
  slug: entur-round-trips-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The roundings API from Entur — 3 operation(s) for roundings.
  name: Entur Roundings API
  phrasing_intents:
  - id: roundings_getAll
    intent: List fare rounding parameters
    question: What rounding rules apply to fares in a given fare frame?
  - id: roundings_create
    intent: Create a fare rounding rule
    question: How do I add a new rounding rule for ticket prices?
  - id: roundings_getByIdAndValidOnDate
    intent: Get a rounding valid on a date
    question: What rounding rule was in effect for a fare frame on a past date?
  - id: roundings_getById
    intent: Get a specific rounding version
    question: How do I fetch one particular version of a rounding rule?
  - id: roundings_update
    intent: Update a rounding rule
    question: How do I change an existing rounding rule?
  - id: roundings_deleteById
    intent: Delete a rounding rule version
    question: How do I remove an old rounding rule version?
  phrasing_ops: 6
  slug: entur-roundings-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The sale-discount-rights API from Entur — 6 operation(s) for sale-discount-rights.
  name: Entur Sale Discount Rights API
  phrasing_intents:
  - id: sale-discount-rights_getAll
    intent: List sale discount rights
    question: Which fare products carry a discount right?
  - id: sale-discount-rights_create
    intent: Create a sale discount right
    question: How do I add a new discounted fare product?
  - id: sale-discount-rights_getCount
    intent: Count sale discount rights
    question: How many sale discount rights exist?
  - id: sale-discount-rights_getByEntitlementGivenIdWithGpaDataSet
    intent: Get discount rights by entitlement
    question: Which discount rights apply to a given entitlement?
  - id: sale-discount-rights_getPageWithGpaDataSet
    intent: Page through sale discount rights
    question: Can I page through discount rights?
  - id: sale-discount-rights_getByIdLatestVersionWithGpaDataSet
    intent: Get the latest version of a discount right
    question: What is the most recent version of a sale discount right?
  - id: sale-discount-rights_getByIdWithGpaDataSet
    intent: Get a specific version of a discount right
    question: Can I fetch an older version of a sale discount right?
  - id: sale-discount-rights_update
    intent: Update a sale discount right
    question: How do I change an existing sale discount right?
  phrasing_ops: 9
  slug: entur-sale-discount-rights-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Fine-grained modification of sales packages. The client sends a full request body and has full control over the sales package content.
  name: Entur Sales package API
  phrasing_intents:
  - id: getSalesOfferPackageById
    intent: Get a sales package by ID
    question: How do I look up a sales package by its NeTEx ID?
  - id: updateSalesOfferPackage
    intent: Replace a sales package's content
    question: How do I replace a sales package with a new full version?
  - id: publishSalesOfferPackageVersion
    intent: Publish a sales package version
    question: How do I publish a draft sales package version?
  - id: listSalesOfferPackageFareProducts
    intent: List fare products on a sales package
    question: Which fare products are assigned to a sales package?
  phrasing_ops: 4
  slug: entur-sales-package-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Assign the supplement products to sales packages without knowledge of the full sales package structure.
  name: Entur Sales package assignment API
  phrasing_intents:
  - id: listSalesOfferPackageAssignments
    intent: List sales packages a supplement product is in
    question: Which sales packages include a given supplement product?
  - id: createSalesOfferPackageAssignments
    intent: Assign a supplement product to sales packages
    question: How do I add a supplement product to several sales packages at once?
  - id: deleteSalesOfferPackageAssignment
    intent: Remove a supplement product from a sales package
    question: How do I take a supplement product out of one sales package?
  phrasing_ops: 3
  slug: entur-sales-package-assignment-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The sales-packages API from Entur — 9 operation(s) for sales-packages.
  name: Entur Sales Packages API
  phrasing_intents:
  - id: sales-packages_getAll
    intent: List sales packages for an organisation
    question: Which sales packages are available for a given organisation?
  - id: sales-packages_create_1
    intent: Create a sales package (legacy)
    question: How do I create a new sales package with access and distribution assignments?
  - id: sales-packages_getById
    intent: Get a sales package by id
    question: What does a particular sales package contain?
  - id: sales-packages_getByIdAndVersion
    intent: Get a sales package at a version
    question: Can I read an older version of a sales package?
  - id: sales-packages_update_1
    intent: Update a sales package (legacy)
    question: How do I change the prices on an existing sales package?
  - id: sales-packages_getByIdV2
    intent: Get a sales package by id (v1)
    question: Can I fetch a sales package by id with a start and end date?
  - id: sales-packages_getAllWithGpaDataSetAndStatusFilter
    intent: List sales packages by status
    question: Which sales packages are still in draft or proposed?
  - id: sales-packages_create
    intent: Create a sales package (v2)
    question: How do I create a new sales package with validity parameter assignments?
  phrasing_ops: 14
  slug: entur-sales-packages-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Retrieve scheduled stop points used in route planning and timetables, and their mappings to physical stop places.
  name: Entur Scheduled Stop Points API
  phrasing_intents:
  - id: getScheduledStopPoints
    intent: List scheduled stop points
    question: Which scheduled stop points are used in route and timetable data?
  - id: getScheduledStopPointById
    intent: Get a scheduled stop point
    question: What are the details of one scheduled stop point?
  - id: getStopPlaceByScheduledStopPointId
    intent: Get the physical stop place for a scheduled stop point
    question: Where is the physical stop place for a scheduled stop point?
  phrasing_ops: 3
  slug: entur-scheduled-stop-points-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Endpoints that are available for generating offers by various means.
  name: Entur Search offers API
  phrasing_intents:
  - id: search-trip-pattern
    intent: Search offers for a trip pattern
    question: How do I get offers for a specific departure between two stop places?
  - id: search-geographical-locations
    intent: Search offers between stop places or zones
    question: What period tickets are valid between two stop places for a given date?
  - id: search-authority
    intent: Search offers for an authority
    question: How do I find flat-tariff offers for a specific authority?
  phrasing_ops: 3
  slug: entur-search-offers-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-capacity-controller API from Entur — 3 operation(s) for seat-capacity-controller.
  name: Entur Seat Capacity Controller API
  phrasing_intents:
  - id: getCapacityWithProductInfoPerDeparture
    intent: Get seat capacity per departure
    question: How many seats are available on each departure of a dated service journey?
  - id: getTotalCapacity
    intent: Get total seat capacity for a journey
    question: What is the total seat capacity of a dated service journey?
  - id: clearCacheForDatedServiceJourney
    intent: Clear the capacity cache for a journey
    question: How do I force a dated service journey's capacity to be recalculated?
  phrasing_ops: 3
  slug: entur-seat-capacity-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-capacity-controller-beta API from Entur — 2 operation(s) for seat-capacity-controller-beta.
  name: Entur Seat Capacity Controller Beta API
  phrasing_intents:
  - id: getCapacityWithProductInfoPerDeparture_1
    intent: Get seat capacity per departure
    question: What is the seat capacity for each departure of a dated service journey?
  - id: getTotalCapacity_1
    intent: Get total seat capacity for a journey
    question: How many seats are available on a dated service journey?
  phrasing_ops: 2
  slug: entur-seat-capacity-controller-beta-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The seat-display-controller API from Entur — 1 operation(s) for seat-display-controller.
  name: Entur Seat Display Controller API
  phrasing_intents:
  - id: getTripById
    intent: Get a trip's seat display data
    question: Which coaches, seats and reservations does a seat display need for a trip?
  phrasing_ops: 1
  slug: entur-seat-display-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-type-controller API from Entur — 2 operation(s) for seat-type-controller.
  name: Entur Seat Type Controller API
  phrasing_intents:
  - id: updateSeatType
    intent: Update a seat type
    question: How do I change the description of an existing seat type?
  - id: deleteSeatType
    intent: Delete a seat type
    question: How do I remove a seat type I no longer use?
  - id: getSeatTypes
    intent: List seat types
    question: What seat types are available for booking?
  - id: createSeatType
    intent: Create a seat type
    question: How do I add a new seat type for booking?
  phrasing_ops: 4
  slug: entur-seat-type-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The seating-offer-controller API from Entur — 9 operation(s) for seating-offer-controller.
  name: Entur Seating Offer Controller API
  phrasing_intents:
  - id: updateMaterial
    intent: Replace the material composition of a seating offer
    question: How do I change the carriages and materials on a seating offer?
  - id: refreshElementSeries
    intent: Refresh seating offers after rolling-stock changes
    question: How do I force seating offers to reload after rolling-stock changes?
  - id: getSeatingOfferInfoByDatedServiceJourney
    intent: Get metadata for a seating offer
    question: What elements and metadata does a seating offer have?
  - id: patchSeatingOffer
    intent: Activate or deactivate a seating offer
    question: How do I close a departure for sales by deactivating its seating offer?
  - id: getSeatingOffersInfoByServiceJourneyIdOrLineId
    intent: List seating offers for a journey or line
    question: Which seating offers exist for a given journey or line?
  - id: getAvailableSeatsOnSeatingOffer
    intent: Check available seats on a seating offer
    question: How many seats are still available on a seating offer?
  - id: getServiceJourneySchedulesByLineId
    intent: List departure dates for a line's journeys
    question: When do the journeys on a line depart?
  - id: getServiceJourneyIdsByLineId
    intent: List unique journey IDs for a line
    question: Which journey IDs exist for a given line?
  phrasing_ops: 10
  slug: entur-seating-offer-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The security-policy API from Entur — 4 operation(s) for security-policy.
  name: Entur Security Policy API
  phrasing_intents:
  - id: security-policy_getAll
    intent: List security policies
    question: Which security policies are defined for a fare frame?
  - id: security-policy_create
    intent: Create a security policy
    question: How do I define a minimum account security level for a fare frame?
  - id: security-policy_getDefaults
    intent: Get default security policies
    question: What are the default security policies for fare frames?
  - id: security-policy_getByIdAndValidOnDate
    intent: Get a security policy valid on a date
    question: Which security policy was valid for a fare frame on a given date?
  - id: security-policy_getById
    intent: Get a security policy version
    question: How do I read a specific version of a security policy?
  - id: security-policy_update
    intent: Update a security policy version
    question: How do I change the minimum security level on an existing fare frame policy?
  phrasing_ops: 6
  slug: entur-security-policy-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The service-facility-sets API from Entur — 3 operation(s) for service-facility-sets.
  name: Entur Service Facility Sets API
  phrasing_intents:
  - id: service-facility-sets_getAll
    intent: List service facility sets
    question: Which service facility sets exist for a fare frame?
  - id: service-facility-sets_create
    intent: Create a service facility set
    question: How do I add a facility set for on-board accommodation?
  - id: service-facility-sets_getByIdAndValidOnDate
    intent: Get a facility set valid on a date
    question: What facilities were valid on a facility set on a given date?
  - id: service-facility-sets_getById
    intent: Get a facility set version
    question: How do I read a specific version of a facility set?
  - id: service-facility-sets_update
    intent: Update a facility set version
    question: How do I change the status of an existing facility set version?
  - id: service-facility-sets_deleteById
    intent: Delete a facility set version
    question: How do I remove an old facility set version?
  phrasing_ops: 6
  slug: entur-service-facility-sets-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The SharedMobilityInternal API from Entur — 2 operation(s) for sharedmobilityinternal.
  name: Entur Shared Mobility Internal API
  phrasing_intents:
  - id: sendNotification
    intent: Send a message to the end user
    question: How do I notify a passenger about a booking change?
  - id: updateBookingWithLegsIdEventsPost
    intent: Change a one-stop booking leg event
    question: How do I update the event on a one-stop booking leg?
  phrasing_ops: 2
  slug: entur-sharedmobilityinternal-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Opprette og slette skyssrettigheter for elever.
  name: Entur Skoleskyss API
  phrasing_intents:
  - id: addSkoleskyss
    intent: Create or update a school travel pass
    question: How do I give a student a school travel pass for a school year?
  - id: removeSkoleskyss
    intent: Remove a student's school travel pass
    question: How do I take away a student's school travel pass?
  phrasing_ops: 2
  slug: entur-skoleskyss-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The sorting-controller API from Entur — 1 operation(s) for sorting-controller.
  name: Entur Sorting Controller API
  phrasing_intents:
  - id: getSortingPriorities
    intent: Get a tenant's rebooking sorting priorities
    question: In what order are reservations rebooked for a tenant?
  - id: putSortingPriorities
    intent: Reset a tenant's rebooking sorting priorities
    question: How do I change the order in which reservations are rebooked?
  phrasing_ops: 2
  slug: entur-sorting-controller-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Query and retrieve stop place information including stations, terminals, bus stops, and ferry ports. Includes filtering by transport mode, location, and other attributes.
  name: Entur Stop Places API
  phrasing_intents:
  - id: getStopPlaces
    intent: List stop places
    question: Which bus and train stops are in a given city?
  - id: getStopPlaceById
    intent: Get a stop place
    question: What are the name and location of a stop place?
  - id: getStopPlaceChildren
    intent: List child stop places of a hub
    question: What platforms and stops make up a multimodal hub?
  - id: getParkingByStopPlaceId
    intent: List parking at a stop place
    question: Where can I park near a bus stop?
  - id: getScheduledStopPointsForStopPlace
    intent: List scheduled stop points for a stop place
    question: Which timetable references point to a given stop place?
  - id: getStopPlaceVersions
    intent: List historical versions of a stop place
    question: How has a stop place changed over time?
  - id: getStopPlaceVersion
    intent: Get a historical version of a stop place
    question: What did a stop place look like in a specific past version?
  phrasing_ops: 7
  slug: entur-stop-places-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: 'A supplement product can be purchased in addition to a preassigned fare product. Examples of supplement product types include: - Seat reservation - Bicycle - Animal - Meal - Wi-fi - Luggage - Parking'
  name: Entur Supplement product API
  phrasing_intents:
  - id: createSupplementProduct
    intent: Create a supplement product
    question: How do I create a new supplement product for a season ticket?
  - id: getSupplementProduct
    intent: Get the active supplement product version
    question: Which version of a supplement product is active on a given date?
  - id: createSupplementProductVersion
    intent: Add a draft version to a supplement product
    question: How do I add a new draft version to an existing supplement product?
  - id: getSupplementProductVersions
    intent: List all versions of a supplement product
    question: What versions exist for a supplement product, including drafts?
  - id: getSupplementProductVersion
    intent: Get a specific supplement product version
    question: How do I fetch one version of a supplement product by its version number?
  - id: updateSupplementProductVersion
    intent: Update a supplement product version
    question: How do I change an existing version of a supplement product?
  phrasing_ops: 6
  slug: entur-supplement-product-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: This API is deprecated and will be removed in future releases. Please migrate to the new API version. New api will support all supplementProductTypeEnums according to the netex-standard
  name: Entur Supplement Products API
  phrasing_intents:
  - id: supplement-products_getAll_1
    intent: List supplement products (legacy)
    question: How do I list supplement products for an organisation with the older API?
  - id: supplement-products_create_1
    intent: Create a supplement product (legacy)
    question: How do I create a supplement product with the older API?
  - id: supplement-products_getById
    intent: Get a supplement product (legacy)
    question: How do I fetch one supplement product by id with the older API?
  - id: supplement-products_getRefundingByIdAndVersion
    intent: Get refunding rules for a supplement product
    question: What are the refunding rules for a supplement product?
  - id: supplement-products_getByIdAndVersion
    intent: Read an older supplement product version (deprecated)
    question: Can I still fetch a specific version of a supplement product through the deprecated endpoint?
  - id: supplement-products_update_1
    intent: Update a supplement product (legacy)
    question: How do I update a supplement product with the older API?
  - id: supplement-products_getByIdV2
    intent: Get a supplement product (v1)
    question: How do I get a supplement product by id with the v1 API?
  - id: supplement-products_getAll
    intent: List supplement products (v2)
    question: How do I list all supplement products with the v2 API?
  phrasing_ops: 13
  slug: entur-supplement-products-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Support API from Entur — 1 operation(s) for support.
  name: Entur Support API
  phrasing_intents:
  - id: createSupportCase
    intent: Open a support case for a booking
    question: How do I open a support case for a booking that went wrong?
  phrasing_ops: 1
  slug: entur-support-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The swagger-controller API from Entur — 1 operation(s) for swagger-controller.
  name: Entur Swagger Controller API
  phrasing_intents:
  - id: swagger
    intent: Get the API documentation
    question: Where is the OpenAPI spec for the seating services?
  phrasing_ops: 1
  slug: entur-swagger-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The tariffs API from Entur — 3 operation(s) for tariffs.
  name: Entur Tariffs API
  phrasing_intents:
  - id: tariffs_create
    intent: Create a tariff
    question: How do I create a new tariff for a fare frame?
  - id: tariffs_getByIdAndVersion
    intent: Get a tariff by id and version
    question: How do I fetch a specific version of a tariff?
  - id: tariffs_getByIdV2
    intent: Get a tariff by id (v1)
    question: How do I get the current version of a tariff by id?
  phrasing_ops: 3
  slug: entur-tariffs-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting temporary customer profiles.
  name: Entur Temporary profiles client API
  phrasing_intents:
  - id: updateTemporaryProfileByCustomerNumber
    intent: Update a temporary customer profile
    question: Can I change the contact details on a temporary customer profile?
  - id: createTemporaryProfile
    intent: Create a temporary customer profile
    question: How do I create a temporary profile for an anonymous user?
  - id: convertToPermanentByCustomerNumber
    intent: Convert a temporary profile to permanent
    question: Can I turn a temporary profile into a permanent one?
  phrasing_ops: 3
  slug: entur-temporary-profiles-client-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The text-in-language API from Entur — 1 operation(s) for text-in-language.
  name: Entur Text In Language API
  phrasing_intents:
  - id: text-in-language_update
    intent: Set a product's name and description in a language
    question: How do I translate a product's name and description into another language?
  phrasing_ops: 1
  slug: entur-text-in-language-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Get third party products for an order
  name: Entur Third Party Products by Order API
  phrasing_intents:
  - id: getThirdPartyProducts
    intent: List third-party products on an order
    question: Which third-party products were sold on an order?
  - id: getThirdPartyProductByOrderLine
    intent: Get one third-party product on an order line
    question: How do I read a single third-party product on an order line?
  phrasing_ops: 2
  slug: entur-third-party-products-by-order-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The third-party-reservation-controller API from Entur — 1 operation(s) for third-party-reservation-controller.
  name: Entur Third Party Reservation Controller API
  phrasing_intents:
  - id: createThirdPartyReservation
    intent: Create a third-party reservation
    question: How do I create a reservation that the owning system will contact about?
  phrasing_ops: 1
  slug: entur-third-party-reservation-controller-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services regarding ticket distribution group level.
  name: Entur Ticket Distribution Groups API
  phrasing_intents:
  - id: searchTicketDistributionGroupsUsingGET
    intent: Search ticket distribution groups
    question: Which ticket distribution groups were created for a given order?
  - id: distributeTicketDistributionGroups
    intent: Distribute ticket distribution groups to NOD
    question: How do I send distributed ticket distribution groups to NOD?
  - id: getTicketDistributionGroupUsingGET
    intent: Get a ticket distribution group
    question: What are the details of one ticket distribution group?
  - id: transferDistributionHolder
    intent: Transfer ticket distribution groups to another customer
    question: How do I hand over ticket distribution groups to a different customer?
  - id: updateValidities
    intent: Extend the validity of ticket distribution groups
    question: How do I extend the validity period of distributed ticket distribution groups?
  - id: distributeTravelCardTicketsByOrderId
    intent: Distribute travel card tickets for an order
    question: How do I distribute travel card tickets for an order so they can be picked up?
  phrasing_ops: 6
  slug: entur-ticket-distribution-groups-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services regarding ticket distribution level.
  name: Entur Ticket Distributions API
  phrasing_intents:
  - id: getTicketDistributionSummary
    intent: Summarize ticket distribution for an order
    question: What has been distributed for a ticket order so far?
  - id: distributeTicketDistributions
    intent: Distribute tickets to NOD for QR pick-up (deprecated)
    question: How do I distribute tickets to NOD for QR-code pick-up?
  - id: distributeTicketDistributionsToTravelCard
    intent: Distribute tickets to a travel card (deprecated)
    question: How do I distribute tickets to a passenger's travel card?
  - id: generateTicketDistributions
    intent: Generate ticket distribution groups
    question: How do I generate ticket distribution groups before distributing them?
  phrasing_ops: 4
  slug: entur-ticket-distributions-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: List generated ticket right holders
  name: Entur Ticket right holders API
  phrasing_intents:
  - id: findTicketRightsHolders
    intent: Find personnel ticket right holders
    question: Which employees at a company have personnel ticket rights?
  phrasing_ops: 1
  slug: entur-ticket-right-holders-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: List generated ticket rights
  name: Entur Ticket rights API
  phrasing_intents:
  - id: findTicketRights
    intent: Find personnel ticket rights
    question: Can I look up a company employee's personnel ticket rights?
  phrasing_ops: 1
  slug: entur-ticket-rights-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The timebands API from Entur — 2 operation(s) for timebands.
  name: Entur Timebands API
  phrasing_intents:
  - id: timebands_getAll
    intent: List time bands
    question: Which time bands are defined for a fare frame?
  - id: timebands_create
    intent: Create a time band
    question: How do I define a new time band for a fare frame?
  - id: timebands_getById
    intent: Get a time band by id and version
    question: What start and end times does a specific time band version have?
  - id: timebands_update
    intent: Update a time band
    question: How do I change the start time of an existing time band?
  phrasing_ops: 4
  slug: entur-timebands-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Status of a timetable data delivery
  name: Entur Timetable Delivery Status API
  phrasing_intents:
  - id: getDataDeliveryStatus
    intent: Check a timetable data delivery's status
    question: Has the GTFS feed I submitted been processed yet?
  phrasing_ops: 1
  slug: entur-timetable-delivery-status-api
- baseURL: https://api.entur.io/timetable-public/v1
  baseurl_source: contract
  description: Status of the latest import dates for timetable datasets by codespace
  name: Entur Timetable Import Info API
  phrasing_intents:
  - id: getAllImportDates
    intent: Get the latest NeTEx import date for all codespaces
    question: When was the latest NeTEx timetable data imported across every codespace?
  - id: getImportDateByCodespace
    intent: Get the latest NeTEx import date for one codespace
    question: When was the latest NeTEx timetable import for a specific codespace?
  phrasing_ops: 2
  slug: entur-timetable-import-info-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The transferabilities API from Entur — 2 operation(s) for transferabilities.
  name: Entur Transferabilities API
  phrasing_intents:
  - id: transferabilities_getAll
    intent: List transferability rules
    question: Which ticket transfer rules are defined for a fare frame?
  - id: transferabilities_create
    intent: Create a transferability rule
    question: How do I define a rule that allows a ticket to be transferred?
  - id: transferabilities_getById
    intent: Get a transferability rule
    question: What does a specific transferability rule say about transferring tickets?
  - id: transferabilities_update
    intent: Update a transferability rule
    question: Can I change the transfer fee on an existing transferability rule?
  phrasing_ops: 4
  slug: entur-transferabilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The transferability-possibilities API from Entur — 5 operation(s) for transferability-possibilities.
  name: Entur Transferability Possibilities API
  phrasing_intents:
  - id: transferability-possibilities_getTransferabilityPossibilities
    intent: Get transferability rules for elements
    question: Which transferability rules apply to a fare structure element?
  - id: transferability-possibilities_getFSETransferabilityPossibilities
    intent: Get transferability rules for a fare structure element
    question: What transferability rules apply to a fare structure element?
  - id: transferability-possibilities_getFPTransferabilityPossibilities
    intent: Get transferability rules for a preassigned product
    question: What transferability rules apply to a preassigned product?
  - id: transferability-possibilities_getSPTransferabilityPossibilities
    intent: Get transferability rules for a sales package
    question: What transferability rules apply to a sales package?
  - id: transferability-possibilities_getVETransferabilityPossibilities
    intent: Get transferability rules for a validable element
    question: What transferability rules apply to a validable element?
  phrasing_ops: 5
  slug: entur-transferability-possibilities-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: API for retrieving contact info for all travellers on a given journey. Given a serviceJourneyId or, preferably, an originalServiceJourneyId, returns contact info for the travellers on this journey
  name: Entur Traveller information API
  phrasing_intents:
  - id: getTravellerInfos
    intent: Get contact info for travellers on a journey
    question: Can I get the contact details of every passenger on a delayed train journey?
  phrasing_ops: 1
  slug: entur-traveller-information-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to travellers on order.
  name: Entur Travellers API
  phrasing_intents:
  - id: addTravellerToOrder
    intent: Add one traveller to an order (deprecated)
    question: How do I add a single traveller to an order with the older endpoint?
  - id: addTravellersToOrder
    intent: Add several travellers to an order
    question: How do I add a list of travellers to an order at once?
  - id: removeTravellersFromOrder
    intent: Remove several travellers from an order
    question: How do I remove a list of travellers from an order?
  - id: updateTravellerOnOrder
    intent: Update a traveller on an order
    question: How do I update a traveller's details on an order?
  - id: removeTravellerFromOrder
    intent: Remove one traveller from an order (deprecated)
    question: How do I remove a single traveller from an order with the older endpoint?
  phrasing_ops: 5
  slug: entur-travellers-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-concession API from Entur — 4 operation(s) for type-of-concession.
  name: Entur Type Of Concession API
  phrasing_intents:
  - id: type-of-concession_getAll
    intent: List concession types for an organisation or fare frame
    question: Which concession types exist for a given fare frame?
  - id: type-of-concession_getById
    intent: Get a concession type by id
    question: What is the name and description of a concession type?
  - id: type-of-concession_getByIdAndVersion
    intent: Get a concession type by id and version
    question: Can I read an older version of a concession type?
  - id: type-of-concession_update
    intent: Update a concession type
    question: How do I change the name of an existing concession type?
  - id: type-of-concession_getByIdV2
    intent: Get a concession type by id (v1)
    question: Can I filter a concession type by its status?
  phrasing_ops: 5
  slug: entur-type-of-concession-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-fare-products API from Entur — 4 operation(s) for type-of-fare-products.
  name: Entur Type Of Fare Products API
  phrasing_intents:
  - id: type-of-fare-products_getAll
    intent: List type of fare products
    question: Which type of fare products exist for an organisation?
  - id: type-of-fare-products_create
    intent: Create a type of fare product
    question: How do I add a new type of fare product to a fare frame?
  - id: type-of-fare-products_getById
    intent: Get a type of fare product by id
    question: What does a type of fare product contain?
  - id: type-of-fare-products_getByIdAndVersion
    intent: Get a type of fare product by id and version
    question: Can I read a specific version of a fare product?
  - id: type-of-fare-products_update
    intent: Update a type of fare product
    question: How do I change an existing fare product?
  - id: type-of-fare-products_getByIdV2
    intent: Get a fare product by id (v1)
    question: Can I get a fare product by id using the v1 path?
  phrasing_ops: 6
  slug: entur-type-of-fare-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-responsibility-role API from Entur — 2 operation(s) for type-of-responsibility-role.
  name: Entur Type Of Responsibility Role API
  phrasing_intents:
  - id: type-of-responsibility-role_getAll
    intent: List responsibility roles
    question: Which responsibility roles exist for fare frames?
  - id: type-of-responsibility-role_getByIdAndValidOnDate
    intent: Get a responsibility role valid on a date
    question: What does a responsibility role say about a fare frame on a given date?
  phrasing_ops: 2
  slug: entur-type-of-responsibility-role-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-usage-parameters API from Entur — 3 operation(s) for type-of-usage-parameters.
  name: Entur Type Of Usage Parameters API
  phrasing_intents:
  - id: type-of-usage-parameters_getAll
    intent: List type-of-usage parameters
    question: What type-of-usage parameters are defined for a fare frame?
  - id: type-of-usage-parameters_create
    intent: Create a type-of-usage parameter
    question: How do I define a new type-of-usage parameter for a fare frame?
  - id: type-of-usage-parameters_getByIdAndVersion
    intent: Get a type-of-usage parameter by id and version
    question: How do I read a specific version of a type-of-usage parameter?
  - id: type-of-usage-parameters_getByIdV2
    intent: Get the current version of a type-of-usage parameter
    question: What is the latest version of a type-of-usage parameter?
  phrasing_ops: 4
  slug: entur-type-of-usage-parameters-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Manage UsageValidityPeriod instances. Defines how long a product is valid after purchase or activation (e.g., single trip, 60 minutes, 30 days).
  name: Entur Usage Validity Period API
  phrasing_intents:
  - id: listUsageValidityPeriods
    intent: List usage validity periods
    question: Which validity periods can I set on a ticket product?
  - id: createUsageValidityPeriod
    intent: Create a usage validity period
    question: How do I define how long a ticket is valid once activated?
  - id: getUsageValidityPeriod
    intent: Get a usage validity period
    question: What validity period is set on a specific product?
  - id: updateUsageValidityPeriod
    intent: Update a usage validity period
    question: Can I change the validity period on a product that is already in use?
  phrasing_ops: 4
  slug: entur-usage-validity-period-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The usage-validity-periods API from Entur — 5 operation(s) for usage-validity-periods.
  name: Entur Usage Validity Periods API
  phrasing_intents:
  - id: usage-validity-periods_getAll
    intent: List usage validity periods
    question: Which usage validity periods exist for a fare frame?
  - id: usage-validity-periods_create
    intent: Create a usage validity period
    question: How do I define how long a ticket is valid once activated?
  - id: usage-validity-periods_updateMany
    intent: Update several usage validity periods at once
    question: Can I update many validity periods in one request?
  - id: usage-validity-periods_createMany
    intent: Create several usage validity periods
    question: How do I add many validity periods for fare usage at once?
  - id: usage-validity-periods_getById
    intent: Get a usage validity period by id
    question: What are the details of one validity period?
  - id: usage-validity-periods_getByIdAndVersion
    intent: Get a usage validity period by id and version
    question: Can I read a specific version of a validity period?
  - id: usage-validity-periods_update
    intent: Update a usage validity period
    question: How do I change the duration of an existing validity period?
  - id: usage-validity-periods_getByIdV2
    intent: Get a validity period with date filters
    question: Can I see a validity period's status and version dates?
  phrasing_ops: 8
  slug: entur-usage-validity-periods-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The user-profiles API from Entur — 4 operation(s) for user-profiles.
  name: Entur User Profiles API
  phrasing_intents:
  - id: user-profiles_getAll
    intent: List user profiles
    question: Which user profiles are defined for a fare frame?
  - id: user-profiles_create
    intent: Create a user profile for fares
    question: How do I create a fare user profile for a commuter?
  - id: user-profiles_getById
    intent: Get a user profile by id
    question: What are the details of a user profile by its id?
  - id: user-profiles_getByIdAndVersion
    intent: Get a user profile by id and version
    question: Can I read an older version of a user profile by its id and version?
  - id: user-profiles_update
    intent: Update a user profile
    question: How do I change the age limits on an existing user profile?
  - id: user-profiles_getByIdV2
    intent: Get a user profile by id (v1)
    question: Can I get a user profile by id using the v1 endpoint?
  phrasing_ops: 6
  slug: entur-user-profiles-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The uvp-for-number-of-zones API from Entur — 4 operation(s) for uvp-for-number-of-zones.
  name: Entur Uvp For Number Of Zones API
  phrasing_intents:
  - id: uvp-for-number-of-zones_getAll
    intent: List UVPs for number of zones
    question: Which zones does a fare authority charge for?
  - id: uvp-for-number-of-zones_create
    intent: Create a UVP for number of zones
    question: How do I define how many zones a fare authority charges for?
  - id: uvp-for-number-of-zones_updateMany
    intent: Update many UVPs for number of zones
    question: Can I update several zone pricing UVPs in one request?
  - id: uvp-for-number-of-zones_createMany
    intent: Create many UVPs for number of zones
    question: Can I create several zone pricing UVPs in one request?
  - id: uvp-for-number-of-zones_getByIdAndVersion
    intent: Get a UVP for number of zones by id and version
    question: How do I read a specific version of a zone pricing UVP?
  - id: uvp-for-number-of-zones_update
    intent: Update a UVP for number of zones
    question: How do I change the zone count on an existing number-of-zones UVP?
  - id: uvp-for-number-of-zones_getByIdV2
    intent: Get a UVP for number of zones by id
    question: What zones does a particular number-of-zones UVP cover?
  phrasing_ops: 7
  slug: entur-uvp-for-number-of-zones-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The valid-betweens API from Entur — 6 operation(s) for valid-betweens.
  name: Entur Valid Betweens API
  phrasing_intents:
  - id: valid-betweens_getByIdV2
    intent: Get a valid between by id (v1)
    question: How do I look up a valid between by id on the v1 API?
  - id: valid-betweens_getAll_1
    intent: List valid betweens (v2)
    question: How do I list all valid betweens on the v2 API?
  - id: valid-betweens_create_1
    intent: Create a valid between (v2)
    question: How do I create a valid between on the v2 API?
  - id: valid-betweens_getById_1
    intent: Get an active valid between
    question: What are the active valid between rules for a route?
  - id: valid-betweens_getById
    intent: Get a valid between by version
    question: Can I look up a valid between at a specific version?
  - id: valid-betweens_update_1
    intent: Update a valid between (v2)
    question: How do I update a valid between on the v2 API?
  - id: valid-betweens_deleteById_1
    intent: Delete a valid between (v2)
    question: How do I delete a valid between on the v2 API?
  - id: valid-betweens_getAll
    intent: List valid betweens for a fare frame (legacy)
    question: How do I list valid betweens for a fare frame on the legacy API?
  phrasing_ops: 12
  slug: entur-valid-betweens-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The validable-elements API from Entur — 6 operation(s) for validable-elements.
  name: Entur Validable Elements API
  phrasing_intents:
  - id: validable-elements_getByIdV2
    intent: Get the latest version of a validable element
    question: What is the latest version of a validable element by id?
  - id: validable-elements_getAll
    intent: List validable elements
    question: Which validable elements exist in a fare frame?
  - id: validable-elements_create
    intent: Create a validable element
    question: How do I create a new validable element with prices?
  - id: validable-elements_getCount
    intent: Count validable elements
    question: How many validable elements exist in a fare frame?
  - id: validable-elements_findPagesByOrganisationIdOrFareFrameId
    intent: Page through validable elements
    question: How do I page through validable elements for an organisation?
  - id: validable-elements_getById
    intent: Get a validable element by id
    question: How do I fetch a validable element by id using the v1 path?
  - id: validable-elements_getByIdAndVersion
    intent: Get a validable element by id and version
    question: How do I read a specific version of a validable element?
  - id: validable-elements_update
    intent: Update a validable element
    question: How do I update an existing validable element?
  phrasing_ops: 8
  slug: entur-validable-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The validable-elements-usages API from Entur — 1 operation(s) for validable-elements-usages.
  name: Entur Validable Elements Usages API
  phrasing_intents:
  - id: validable-elements-usages_getById
    intent: Find where a validable element is referenced
    question: Which references point to a given validable element id?
  phrasing_ops: 1
  slug: entur-validable-elements-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The vat-register API from Entur — 2 operation(s) for vat-register.
  name: Entur Vat Register API
  phrasing_intents:
  - id: vat-register_getAllVatRegisters
    intent: List all VAT registers
    question: Which VAT registers are configured for fare data?
  - id: vat-register_getVatRegisters
    intent: Get one VAT register
    question: What VAT register is configured for a particular group?
  phrasing_ops: 2
  slug: entur-vat-register-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Version management endpoints
  name: Entur Version API
  phrasing_intents:
  - id: getVersionById
    intent: Get a version by its Netex ID
    question: How do I look up a version when I only have its Netex ID?
  - id: updateVersion
    intent: Change a version's status or dates
    question: Can I change an existing version's status, for example from DRAFT to PROPOSED?
  - id: createVersion
    intent: Create a version in DRAFT status
    question: How do I create a new version for a product or pricing element?
  - id: getVersionHistoryById
    intent: List all versions of an element
    question: How do I see every version that has ever existed for a product or pricing element?
  phrasing_ops: 4
  slug: entur-version-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The versions API from Entur — 5 operation(s) for versions.
  name: Entur Versions API
  phrasing_intents:
  - id: versions_create
    intent: Create a new product version
    question: How do I create a new version of a fare product?
  - id: versions_getVersionsByObjectIds
    intent: Look up versions for several product IDs
    question: Can I fetch the latest version of several products in one request?
  - id: versions_getMinimalVersionInfoByClassOfName
    intent: Get metadata for an element type version
    question: What is the latest version of a fare element type?
  - id: versions_getMinimalProductVersionInfoByClassOfName
    intent: Get fare product version metadata
    question: Which fare products exist for a product type?
  - id: versions_getById
    intent: Get a product version by ID
    question: How do I read one product version by its ID?
  - id: versions_updateVersionStatus
    intent: Change a product version's status
    question: How do I promote a draft fare product version to proposed?
  phrasing_ops: 6
  slug: entur-versions-api
artifact_total: 395
asyncapis:
- description: ''
  name: Entur Webhooks
  slug: entur-webhooks
common:
- group: other
  href: https://artifacts.apis.io/entur/capabilities/entur-capability-edges.yml
  title: Entur Business Capability Map
  type: CapabilityMap
  url: capabilities/entur-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/entur/agentic-access/entur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entur-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/entur/rate-limits/entur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entur-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/entur/rules/entur-rules.yml
  title: ''
  type: Spectral
  url: rules/entur-rules.yml
- group: design
  href: https://artifacts.apis.io/entur/rules/entur-api-guidelines-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/entur-api-guidelines-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/entur/json-ld/entur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entur-context.jsonld
- group: design
  href: https://artifacts.apis.io/entur/vocabulary/entur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entur-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/entur/asyncapi/entur-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/entur-webhooks.yml
- group: design
  href: https://artifacts.apis.io/entur/data-model/entur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entur-data-model.yml
- group: design
  href: https://artifacts.apis.io/entur/conventions/entur-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/entur-conventions.yml
- group: design
  href: https://artifacts.apis.io/entur/conventions/entur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/entur-conventions.yml
- group: start
  href: https://artifacts.apis.io/entur/sandbox/entur-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/entur-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/entur-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/entur/lifecycle/entur-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/entur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entur/lifecycle/entur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/entur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entur/errors/entur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entur/conformance/entur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entur-conformance.yml
- group: other
  href: https://artifacts.apis.io/entur/overlays/entur-clearing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/entur-clearing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/entur/llms/entur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entur-llms.txt
- group: build
  href: https://artifacts.apis.io/entur/mcp/entur-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/entur-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/entur/mcp/entur-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entur-mcp.yml
- group: auth
  href: https://artifacts.apis.io/entur/well-known/entur-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entur-security.txt
- group: auth
  href: https://artifacts.apis.io/entur/well-known/entur-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entur-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/entur/well-known/entur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entur-well-known.yml
- group: other
  href: https://artifacts.apis.io/entur/hosts/entur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entur-hosts.yml
- group: other
  href: https://artifacts.apis.io/entur/vendors/entur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entur-vendors.yml
- group: build
  href: https://artifacts.apis.io/entur/packages/entur-packages.yml
  title: ''
  type: SDKs
  url: packages/entur-packages.yml
- group: build
  href: https://artifacts.apis.io/entur/packages/entur-packages.yml
  title: ''
  type: Packages
  url: packages/entur-packages.yml
- group: auth
  href: https://artifacts.apis.io/entur/scopes/entur-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/entur-scopes.yml
- group: auth
  href: https://artifacts.apis.io/entur/authentication/entur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entur-authentication.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entur.no/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/entur/api-guidelines/blob/f92bec1065e08092b8c5ee62677ff9345ed1a174/.spectral.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.entur.no/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.entur.no/guides
- group: docs
  title: ''
  type: APIReference
  url: https://developer.entur.no/apis/open
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.entur.no/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.entur.no/docs/authentication
- group: other
  title: ''
  type: OpenData
  url: https://developer.entur.no/open-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entur
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.entur.no/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://om.entur.no/personvern
- group: operate
  title: ''
  type: Support
  url: https://om.entur.no/kontakt-oss
- group: company
  title: ''
  type: Blog
  url: https://om.entur.no/aktuelle-saker
- group: company
  title: ''
  type: About
  url: https://om.entur.no/om-entur
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entur-as/
- group: commercial
  href: https://artifacts.apis.io/entur/terms/entur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entur/privacy/entur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entur/eligibility/entur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entur-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/entur/data-license/entur-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entur-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entur/ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entur/go-mcpkit
created: '2026-10-09'
description: Entur AS is a Norwegian state-owned technology company ("et statlig eid teknologiselskap") that works to make it easier to choose public transport across Norway. It runs the national journey planner at entur.no and its app, sells tickets, and operates the national data platform for public transport. Through Entur for Developers it publishes open services (journey planner, geocoder, real-time vehicle and mobility data) and open data for free, plus partner services that require authentication.
image: https://entur.no/static/favicon/apple-touch-icon.png
json_schemas:
- name: AddSupplementProductsRequest
  property_count: 2
  slug: entur-add-supplement-products-request
- name: AmountOfPriceUnitProduct
  property_count: 31
  slug: entur-amount-of-price-unit-product
- name: Asset
  property_count: 14
  slug: entur-asset
- name: AvailabilityCondition
  property_count: 17
  slug: entur-availability-condition
- name: AvailableElementWithCompartmentsResponse
  property_count: 3
  slug: entur-available-element-with-compartments-response
- name: Booking
  property_count: 12
  slug: entur-booking-response
- name: BoxedUnit
  property_count: 0
  slug: entur-boxed-unit
- name: CappedDiscountRight
  property_count: 31
  slug: entur-capped-discount-right
- name: ChangeOption
  property_count: 2
  slug: entur-change-option
- name: ChangeOrderLinesRequest
  property_count: 3
  slug: entur-change-order-lines-request
- name: ChargingMomentInsert
  property_count: 7
  slug: entur-charging-moment-insert
- name: ChargingMoment
  property_count: 12
  slug: entur-charging-moment
- name: ChargingPolicy
  property_count: 15
  slug: entur-charging-policy
- name: collectionInfo
  property_count: 13
  slug: entur-collection-info
- name: CompanionProfile
  property_count: 25
  slug: entur-companion-profile
- name: CompensationOperationRequest
  property_count: 3
  slug: entur-compensation-operation-request
- name: CompensationRequest
  property_count: 1
  slug: entur-compensation-request
- name: ConsentBaseRequest
  property_count: 7
  slug: entur-consent-base-request
- name: ConsentBaseResponse
  property_count: 10
  slug: entur-consent-base-response
- name: ConsentCrmResponse
  property_count: 15
  slug: entur-consent-crm-response
- name: ContractResponse
  property_count: 21
  slug: entur-contract-response
- name: CoordinateDistanceResponse
  property_count: 5
  slug: entur-coordinate-distance-response
- name: Count
  property_count: 1
  slug: entur-count
- name: Credit
  property_count: 10
  slug: entur-credit-response
- name: CurrentLevelSummaryQuery
  property_count: 5
  slug: entur-current-level-summary-query
- name: CurrentLevelSummary
  property_count: 7
  slug: entur-current-level-summary
- name: customerInput
  property_count: 14
  slug: entur-customer-input
- name: CustomerMembership
  property_count: 4
  slug: entur-customer-membership
- name: CustomerPostRequest
  property_count: 22
  slug: entur-customer-post-request
- name: CustomerPutRequest
  property_count: 20
  slug: entur-customer-put-request
- name: CustomerResponse
  property_count: 44
  slug: entur-customer-response
- name: DatedServiceJourneyResponse
  property_count: 1
  slug: entur-dated-service-journey-response
- name: DayType
  property_count: 15
  slug: entur-day-type
- name: DeleteSkoleskyssResponse
  property_count: 3
  slug: entur-delete-skoleskyss-response
- name: DistanceCalculationResponse
  property_count: 5
  slug: entur-distance-calculation-response
- name: DistanceMatrixElementInsert
  property_count: 21
  slug: entur-distance-matrix-element-insert
- name: DistanceMatrixElement
  property_count: 26
  slug: entur-distance-matrix-element
- name: DryRunRefundResponse
  property_count: 4
  slug: entur-dry-run-refund-response
- name: EcardOwnershipResponse
  property_count: 13
  slug: entur-ecard-ownership-response
- name: ElementUsages
  property_count: 1
  slug: entur-element-usages
- name: EmployeeResponse
  property_count: 43
  slug: entur-employee-response
- name: EmploymentEndCause
  property_count: 2
  slug: entur-employment-end-cause
- name: EmploymentType
  property_count: 2
  slug: entur-employment-type
- name: EntitlementGiven
  property_count: 15
  slug: entur-entitlement-given
- name: EntitlementProduct
  property_count: 18
  slug: entur-entitlement-product
- name: EntitlementRequiredListResponse
  property_count: 4
  slug: entur-entitlement-required-list-response
- name: EntitlementRequiredRequest
  property_count: 3
  slug: entur-entitlement-required-request
- name: EntitlementRequired
  property_count: 4
  slug: entur-entitlement-required
- name: EntitlementResponse
  property_count: 16
  slug: entur-entitlement-response
- name: Exchanging
  property_count: 31
  slug: entur-exchanging
- name: extendExpiryTimeInput
  property_count: 3
  slug: entur-extend-expiry-time-input
- name: FamilyRelation
  property_count: 2
  slug: entur-family-relation
- name: FareDayType
  property_count: 15
  slug: entur-fare-day-type
- name: FarePriceUpdate
  property_count: 2
  slug: entur-fare-price-update
- name: FareQuotaFactor
  property_count: 17
  slug: entur-fare-quota-factor
- name: FareSection
  property_count: 12
  slug: entur-fare-section
- name: FareTableInsert
  property_count: 12
  slug: entur-fare-table-insert
- name: FareTablePageWrapper
  property_count: 4
  slug: entur-fare-table-page-wrapper
- name: FareTableRequest
  property_count: 7
  slug: entur-fare-table-request
- name: FareTableResponse
  property_count: 10
  slug: entur-fare-table-response
- name: FareTable
  property_count: 17
  slug: entur-fare-table
- name: FareZoneDistanceRequest
  property_count: 6
  slug: entur-fare-zone-distance-request
- name: FareZoneDistanceResponse
  property_count: 6
  slug: entur-fare-zone-distance-response
- name: FareZone
  property_count: 42
  slug: entur-fare-zone
- name: FareZonesInFrame_RelStructure
  property_count: 2
  slug: entur-fare-zones-in-frame-rel-structure
- name: FeeRequest
  property_count: 7
  slug: entur-fee-request
- name: FrequencyOfUse
  property_count: 15
  slug: entur-frequency-of-use
- name: GenericParameterAssignment
  property_count: 33
  slug: entur-generic-parameter-assignment
- name: GeographicalStructureFactor
  property_count: 13
  slug: entur-geographical-structure-factor
- name: GivenConsentBulkUpdateRequest
  property_count: 12
  slug: entur-given-consent-bulk-update-request
- name: GivenConsentRequest
  property_count: 12
  slug: entur-given-consent-request
- name: GivenConsentResponse
  property_count: 18
  slug: entur-given-consent-response
- name: ImportedEmployeeMergePatchRequest
  property_count: 22
  slug: entur-imported-employee-merge-patch-request
- name: ImportedEmployeeRequest
  property_count: 33
  slug: entur-imported-employee-request
- name: ImportedEmployeeResponse
  property_count: 37
  slug: entur-imported-employee-response
- name: jwkPublic
  property_count: 7
  slug: entur-jwk-public
- name: MapStringObject
  property_count: 2
  slug: entur-map-string-object
- name: MapStringString
  property_count: 2
  slug: entur-map-string-string
- name: MininmalVersionInfo
  property_count: 9
  slug: entur-mininmal-version-info
- name: MultiStockResponse
  property_count: 4
  slug: entur-multi-stock-response
- name: NetexImport
  property_count: 2
  slug: entur-netex-import
- name: Notification
  property_count: 2
  slug: entur-notification
- name: OneStopBookingEvent
  property_count: 4
  slug: entur-one-stop-booking-event
- name: OneStopBooking
  property_count: 9
  slug: entur-one-stop-booking
- name: OrderCreateRequest
  property_count: 5
  slug: entur-order-create-request
- name: OrderLineIdsAndReservationIds
  property_count: 4
  slug: entur-order-line-ids-and-reservation-ids
- name: OrderLineRequest
  property_count: 18
  slug: entur-order-line-request
- name: OrderLine
  property_count: 25
  slug: entur-order-line
- name: OrderNoteRequest
  property_count: 6
  slug: entur-order-note-request
- name: OrderNoteResponse
  property_count: 9
  slug: entur-order-note-response
- name: OrderRequest
  property_count: 4
  slug: entur-order-request
- name: Order
  property_count: 22
  slug: entur-order
- name: PageCompanyResponse
  property_count: 3
  slug: entur-page-company-response
- name: PageFamilyMemberResponse
  property_count: 3
  slug: entur-page-family-member-response
- name: PageOfOrderNoteResponse
  property_count: 3
  slug: entur-page-of-order-note-response
- name: PageOfWebhookConfiguration
  property_count: 3
  slug: entur-page-of-webhook-configuration
- name: PageTicketTypeResponse
  property_count: 3
  slug: entur-page-ticket-type-response
- name: PartnerDatasetDownloadJobDto
  property_count: 10
  slug: entur-partner-dataset-download-job-dto
- name: PartnerDatasetRpt
  property_count: 19
  slug: entur-partner-dataset-rpt
- name: PartnerSettlementImportDto
  property_count: 11
  slug: entur-partner-settlement-import-dto
- name: PartnerSettlementImportResponseDto
  property_count: 10
  slug: entur-partner-settlement-import-response-dto
- name: PayType
  property_count: 2
  slug: entur-pay-type
- name: Payment
  property_count: 12
  slug: entur-payment-response
- name: PointPeriod
  property_count: 4
  slug: entur-point-period
- name: PostSkoleskyssRequest
  property_count: 7
  slug: entur-post-skoleskyss-request
- name: PostSkoleskyssResponse
  property_count: 3
  slug: entur-post-skoleskyss-response
- name: Product
  property_count: 4
  slug: entur-product
- name: Program
  property_count: 12
  slug: entur-program
- name: PurchaseWindowListResponse
  property_count: 4
  slug: entur-purchase-window-list-response
- name: PurchaseWindowRequest
  property_count: 12
  slug: entur-purchase-window-request
- name: PurchaseWindowResponse
  property_count: 15
  slug: entur-purchase-window-response
- name: QuotaConfigurationResponseV1
  property_count: 9
  slug: entur-quota-configuration-response-v1
- name: QuotaConfiguration
  property_count: 8
  slug: entur-quota-configuration
- name: QuotaRequestV1
  property_count: 8
  slug: entur-quota-request-v1
- name: QuotaResponseV1
  property_count: 9
  slug: entur-quota-response-v1
- name: RailcarResponseBeta
  property_count: 0
  slug: entur-railcar-response-beta
- name: RailcarResponseV1
  property_count: 0
  slug: entur-railcar-response-v1
- name: RebookedReservationResponse
  property_count: 17
  slug: entur-rebooked-reservation-response
- name: RebookedReservationResponseV1
  property_count: 18
  slug: entur-rebooked-reservation-response-v1
- name: ReceiptTypeResponse
  property_count: 1
  slug: entur-receipt-type-response
- name: RefundOptionResponse
  property_count: 3
  slug: entur-refund-option-response
- name: RefundRequest
  property_count: 3
  slug: entur-refund-request
- name: RefundResponse
  property_count: 5
  slug: entur-refund-response
- name: ReservationLineResponse
  property_count: 8
  slug: entur-reservation-line-response
- name: ReservationResponse
  property_count: 16
  slug: entur-reservation-response
- name: ReservationResponseV1
  property_count: 9
  slug: entur-reservation-response-v1
- name: ReserveOffersRequest
  property_count: 2
  slug: entur-reserve-offers-request
- name: ReserveSpecificSeatsRequest
  property_count: 1
  slug: entur-reserve-specific-seats-request
- name: ReserveThirdPartyProductsRequest
  property_count: 2
  slug: entur-reserve-third-party-products-request
- name: ReserveThirdPartyProductsResponse
  property_count: 2
  slug: entur-reserve-third-party-products-response
- name: Result
  property_count: 4
  slug: entur-result
- name: SaleDiscountRight
  property_count: 30
  slug: entur-sale-discount-right
- name: SalesOfferPackageAssignmentRequest
  property_count: 3
  slug: entur-sales-offer-package-assignment-request
- name: SalesOfferPackagePublicationResponse
  property_count: 7
  slug: entur-sales-offer-package-publication-response
- name: SalesOfferPackageResponse
  property_count: 10
  slug: entur-sales-offer-package-response
- name: SearchAuthorityRequest
  property_count: 3
  slug: entur-search-authority-request
- name: SearchGeoLocationRequest
  property_count: 9
  slug: entur-search-geo-location-request
- name: searchOfferInput
  property_count: 9
  slug: entur-search-offer-input
- name: SearchResponse
  property_count: 6
  slug: entur-search-response
- name: SearchTripPatternRequest
  property_count: 5
  slug: entur-search-trip-pattern-request
- name: SeatingOfferDebugResponse
  property_count: 18
  slug: entur-seating-offer-debug-response
- name: SeatingOfferResponse
  property_count: 15
  slug: entur-seating-offer-response
- name: SeatsAvailabilitiesResponseV1
  property_count: 3
  slug: entur-seats-availabilities-response-v1
- name: SeatsOccupancyResponseV1
  property_count: 1
  slug: entur-seats-occupancy-response-v1
- name: SeatsReservationsResponseV1
  property_count: 3
  slug: entur-seats-reservations-response-v1
- name: SendReceiptRequest
  property_count: 6
  slug: entur-send-receipt-request
- name: SeqCancelSeatRequest
  property_count: 2
  slug: entur-seq-cancel-seat-request
- name: SeqCompanionForSeatResponse
  property_count: 2
  slug: entur-seq-companion-for-seat-response
- name: SeqJourneyQuery
  property_count: 2
  slug: entur-seq-journey-query
- name: SeqProductAttributeRequest
  property_count: 2
  slug: entur-seq-product-attribute-request
- name: SeqRailcarResponseBeta
  property_count: 2
  slug: entur-seq-railcar-response-beta
- name: SeqRailcarResponseV1
  property_count: 2
  slug: entur-seq-railcar-response-v1
- name: SeqRailcarTypeInfoResponseBeta
  property_count: 2
  slug: entur-seq-railcar-type-info-response-beta
- name: SeqRailcarTypeInfoResponseV1
  property_count: 2
  slug: entur-seq-railcar-type-info-response-v1
- name: SeqRailcarTypeResponseBeta
  property_count: 2
  slug: entur-seq-railcar-type-response-beta
- name: SeqRailcarTypeResponseV1
  property_count: 2
  slug: entur-seq-railcar-type-response-v1
- name: SetString
  property_count: 2
  slug: entur-set-string
- name: subscriber
  property_count: 3
  slug: entur-subscriber
- name: SupplementProductRequest
  property_count: 16
  slug: entur-supplement-product-request
- name: SupplementProductResponse
  property_count: 20
  slug: entur-supplement-product-response
- name: SupplementProduct
  property_count: 31
  slug: entur-supplement-product
- name: SupportRequest
  property_count: 7
  slug: entur-support-request
- name: TariffZone
  property_count: 34
  slug: entur-tariff-zone
- name: TemporaryCustomerPostRequest
  property_count: 13
  slug: entur-temporary-customer-post-request
- name: TemporaryCustomerResponse
  property_count: 31
  slug: entur-temporary-customer-response
- name: TerminalRequest
  property_count: 9
  slug: entur-terminal-request
- name: TotalMaterialCompositionCapacityResponseV1
  property_count: 4
  slug: entur-total-material-composition-capacity-response-v1
- name: TransactionByOrder
  property_count: 13
  slug: entur-transaction-by-order
- name: TransactionImportRequest
  property_count: 9
  slug: entur-transaction-import-request
- name: TransactionRequest
  property_count: 10
  slug: entur-transaction-request
- name: Transaction
  property_count: 17
  slug: entur-transaction-response
- name: UpdateDatedServiceJourneyRequest
  property_count: 1
  slug: entur-update-dated-service-journey-request
- name: updateTravellerInput
  property_count: 6
  slug: entur-update-traveller-input
- name: UploadResult
  property_count: 1
  slug: entur-upload-result
- name: UserReceiptResponse
  property_count: 1
  slug: entur-user-receipt-response
- name: VersionRequest
  property_count: 4
  slug: entur-version-request
- name: VersionResponse
  property_count: 8
  slug: entur-version-response
- name: WebhookConfigurationRequest
  property_count: 2
  slug: entur-webhook-configuration-request
- name: WebhookConfigurationResponse
  property_count: 5
  slug: entur-webhook-configuration-response
- name: ZonalStopPlaceDistanceRequest
  property_count: 5
  slug: entur-zonal-stop-place-distance-request
jsonld:
- class_count: 120
  name: Entur Context
  property_count: 304
  slug: entur-context
layout: provider
mcp_servers:
- description: Entur publishes, in its own GitHub org, a Java/Spring AI MCP server described as a "poc mcp using journey-planner and geocoder apis". It wraps the Journey Planner v3 (OpenTripPlanner transmodel GraphQ
  name: Entur OpenTripPlanner MCP (proof of concept)
  slug: entur-opentripplanner-mcp-proof-of-concept
modified: '2026-10-09'
name: Entur
nav: Providers
network: true
overview: 'Entur publishes 37 API contracts, indexed on the [APIs.io](https://apis.io/) network as 199 APIs, including Admin/bucket Invalidation API, Admin/cache API, Amount Of Price Unit Products API, and 196 more. Tagged areas include Company, Public Transport, Journey Planning, Mobility, and Open Data.


  The Entur catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Entur''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 47 more developer resources.'
plans:
- name: Entur Plans Pricing
  plan_count: 0
  slug: entur-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 9
  name: Entur Rate Limits
  slug: entur-rate-limits
rules:
- authorship: provider
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Entur — api guidelines rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 14
  slug: entur-api-guidelines-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Entur API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 5
  slug: entur-rules
scopes:
- name: Entur Scopes
  scope_count: 1
  slug: entur-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 13.3
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.04
  coverage:
    artifact_dirs: 41
    catalog_earned: 91.3
    catalog_earned_first_party: 30.0
    catalog_gap: 23.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 76.5
    contract_quality: 77.4
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 95.4
      derived: 0
      marker_coverage: 0.0
      total: 196
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/entur/entur-2026-10-11T104224.png
security:
- kind: authentication
  name: Entur Authentication
  slug: entur-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Entur Domain Security
  slug: entur-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Entur Vulnerability Disclosure
  slug: entur-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: entur-geocode-locations
  slug: entur-geocode-locations
  url: https://artifacts.apis.io/entur/skills/entur-geocode-locations.md
- name: entur-look-up-stop-places
  slug: entur-look-up-stop-places
  url: https://artifacts.apis.io/entur/skills/entur-look-up-stop-places.md
- name: entur-purchase-travel-sales-v2
  slug: entur-purchase-travel-sales-v2
  url: https://artifacts.apis.io/entur/skills/entur-purchase-travel-sales-v2.md
- name: entur-shared-mobility-bookings
  slug: entur-shared-mobility-bookings
  url: https://artifacts.apis.io/entur/skills/entur-shared-mobility-bookings.md
slug: entur
tags:
- Company
- Public Transport
- Journey Planning
- Mobility
- Open Data
- Norway
- Transit
- GraphQL
website: https://entur.no/
---
