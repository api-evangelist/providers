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
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
- acting_count: 111
  human_in_the_loop: 0
  name: Bringg Agentic Access
  operation_count: 151
  slug: bringg-agentic-access
  summary_line: 151 operations · 111 acting
api_count: 3
apis:
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Administration API from Bringg — 1 operation(s) for administration.
  name: Bringg Administration API
  phrasing_intents:
  - id: getCompanies
    intent: List merchants the caller can access
    question: Which merchants or companies can I access in Bringg?
  phrasing_ops: 1
  slug: bringg-administration-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Analytics API from Bringg — 2 operation(s) for analytics.
  name: Bringg Analytics API
  phrasing_intents:
  - id: analyticsReports
    intent: Get an analytics report
    question: How do I fetch the analytics report for a scheduled report?
  - id: getReport
    intent: Download a scheduled analytics report
    question: How do I download the latest version of a scheduled analytics report?
  phrasing_ops: 2
  slug: bringg-analytics-api
- baseURL: https://app.bringg.com
  baseurl_source: contract
  description: The Authentication API from Bringg — 2 operation(s) for authentication.
  name: Bringg Authentication API
  phrasing_intents:
  - id: getToken
    intent: Exchange partner credentials for a partner access token
    question: How does a fleet partner get an access token to call Bringg from its side?
  - id: getMerchantCredentials
    intent: Get merchant-specific credentials for the fleet partner
    question: Where does a fleet partner get the merchant credentials Bringg issued to it?
  phrasing_ops: 2
  slug: bringg-authentication-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Blackouts API from Bringg — 4 operation(s) for blackouts.
  name: Bringg Blackouts API
  phrasing_intents:
  - id: createExclusionWindow
    intent: Create a delivery blackout window
    question: How do I block off a time when deliveries can't be scheduled?
  - id: updateExclusionWindow
    intent: Update a delivery blackout window
    question: Can I change an existing blackout window?
  - id: deleteExclusionWindow
    intent: Delete a delivery blackout window
    question: How do I remove a delivery blackout?
  - id: getExclusionWindows
    intent: List delivery blackout windows
    question: Which delivery blackout windows are set up?
  phrasing_ops: 4
  slug: bringg-blackouts-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Bulk API from Bringg — 3 operation(s) for bulk.
  name: Bringg Bulk API
  phrasing_intents:
  - id: prepareResource
    intent: Prepare a bulk resource for upload
    question: How do I prepare a JSONL file for a bulk upload?
  - id: processResource
    intent: Process a bulk resource
    question: How do I process a bulk resource after uploading it?
  - id: getProcessResource
    intent: Get bulk processing status and results
    question: Did my bulk resource process successfully?
  phrasing_ops: 3
  slug: bringg-bulk-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Customers API from Bringg — 5 operation(s) for customers.
  name: Bringg Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer record
    question: How do I add a new customer to Bringg?
  - id: updateCustomer
    intent: Update a customer record
    question: Can I change a customer's address or phone number?
  - id: createBlacklistedCustomerUser
    intent: Block a driver from a customer
    question: How do I stop a specific driver from delivering to a customer?
  - id: deleteBlacklistedCustomerUser
    intent: Remove a driver from a customer's blacklist
    question: How do I let a blocked driver deliver to a customer again?
  - id: getBlacklistedCustomerUsers
    intent: List drivers blocked from a customer
    question: Which drivers are blocked from delivering to a customer?
  phrasing_ops: 5
  slug: bringg-customers-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Delivery Blocks API from Bringg — 8 operation(s) for delivery blocks.
  name: Bringg Delivery Blocks API
  phrasing_intents:
  - id: createDeliveryBlock
    intent: Create a delivery block
    question: How do I create a shift slot for a delivery driver?
  - id: updateDeliveryBlock
    intent: Update a delivery block
    question: Can I change the time of an existing delivery block?
  - id: deleteDeliveryBlock
    intent: Delete a delivery block
    question: How do I remove a delivery block?
  - id: getDeliveryBlock
    intent: Get a delivery block
    question: What are the details of one delivery block?
  - id: assignDeliveryBlock
    intent: Assign a driver to a delivery block
    question: How do I assign a driver to a delivery block?
  - id: unassignDeliveryBlock
    intent: Unassign a driver from a delivery block
    question: How do I take a driver off a delivery block?
  - id: usersDeliveryBlocks
    intent: List a driver's delivery blocks
    question: Which delivery blocks are assigned to a specific driver?
  - id: teamDeliveryBlocks
    intent: List a team's delivery blocks
    question: What delivery blocks are scheduled for a team?
  phrasing_ops: 8
  slug: bringg-delivery-blocks-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Delivery Slots API from Bringg — 2 operation(s) for delivery slots.
  name: Bringg Delivery Slots API
  phrasing_intents:
  - id: createPlannedDeliveryWindow
    intent: Create a delivery slot
    question: How do I open a new delivery slot for a customer?
  - id: updatePlannedDeliveryWindow
    intent: Update a delivery slot
    question: Can I change an existing delivery slot's time?
  phrasing_ops: 2
  slug: bringg-delivery-slots-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Floating Inventory API from Bringg — 4 operation(s) for floating inventory.
  name: Bringg Floating Inventory API
  phrasing_intents:
  - id: upsertFloatingInventory
    intent: Create or update floating inventory
    question: How do I add floating inventory that isn't tied to an order?
  - id: softDeleteFloatingInventory
    intent: Soft delete floating inventory
    question: Can I remove floating inventory without deleting it from the database?
  - id: massDeleteFloatingInventory
    intent: Delete floating inventory in bulk
    question: How do I bulk delete floating inventory items?
  - id: massCustodyChangeFloatingInventory
    intent: Move floating inventory to vehicle custody
    question: How do I hand over floating inventory items to a vehicle?
  phrasing_ops: 4
  slug: bringg-floating-inventory-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Inventory API from Bringg — 2 operation(s) for inventory.
  name: Bringg Inventory API
  phrasing_intents:
  - id: createInventory
    intent: Create an inventory item for an order
    question: How do I record the inventory item I shipped with an order?
  - id: updateInventory
    intent: Update an inventory item
    question: Can I change the quantity or details of an inventory item on an order?
  phrasing_ops: 2
  slug: bringg-inventory-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Operations API from Bringg — 1 operation(s) for operations.
  name: Bringg Operations API
  phrasing_intents:
  - id: asyncOperationStatus
    intent: Check an asynchronous operation's status
    question: How do I check whether a long-running operation has finished?
  phrasing_ops: 1
  slug: bringg-operations-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Order Configurations API from Bringg — 2 operation(s) for order configurations.
  name: Bringg Order Configurations API
  phrasing_intents:
  - id: createTaskConfiguration
    intent: Create an order configuration
    question: How do I define the driver actions and operational capabilities for a new order type?
  - id: updateTaskConfiguration
    intent: Update an order configuration
    question: Can I change the operational capabilities of an existing order configuration?
  phrasing_ops: 2
  slug: bringg-order-configurations-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Packages API from Bringg — 6 operation(s) for packages.
  name: Bringg Packages API
  phrasing_intents:
  - id: createPackage
    intent: Create a package for an order
    question: How do I add a package to an order?
  - id: updatePackage
    intent: Update an existing package
    question: Can I change the details of a package that already exists?
  - id: upsertPackage
    intent: Create or update a package by external id
    question: Can I create a package if it doesn't exist yet, or update it if it does?
  - id: deletePackage
    intent: Delete a package
    question: How do I remove a package from an order?
  - id: getPackage
    intent: Get a package's details
    question: Can I look up a package by its ID?
  - id: getTaskPackages
    intent: List all packages on an order
    question: Which packages are on a particular order?
  phrasing_ops: 6
  slug: bringg-packages-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Parking Spots API from Bringg — 5 operation(s) for parking spots.
  name: Bringg Parking Spots API
  phrasing_intents:
  - id: createParkingSpot
    intent: Create a parking spot for vehicles
    question: How do I add a parking spot for delivery vehicles?
  - id: updateParkingSpot
    intent: Update a parking spot
    question: How do I change an existing parking spot?
  - id: deleteParkingSpot
    intent: Delete a parking spot
    question: How do I remove a parking spot?
  - id: getParkingSpotById
    intent: Get a parking spot
    question: How do I look up one parking spot by id?
  - id: getAllParkingSpots
    intent: List all parking spots
    question: Which parking spots are defined for vehicles?
  phrasing_ops: 5
  slug: bringg-parking-spots-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Planned Routes API from Bringg — 2 operation(s) for planned routes.
  name: Bringg Planned Routes API
  phrasing_intents:
  - id: createPlannedRoute
    intent: Create a planned route identifier
    question: How do I create a planned route identifier?
  - id: updatePlannedRoute
    intent: Update a planned route identifier
    question: Can I rename an existing planned route identifier?
  phrasing_ops: 2
  slug: bringg-planned-routes-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Quotes API from Bringg — 1 operation(s) for quotes.
  name: Bringg Quotes API
  phrasing_intents:
  - id: getQuotes
    intent: Get delivery quotes and availability
    question: Can I get delivery quotes and availability for an order before creating it?
  phrasing_ops: 1
  slug: bringg-quotes-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Recurring Orders API from Bringg — 3 operation(s) for recurring orders.
  name: Bringg Recurring Orders API
  phrasing_intents:
  - id: createRecurrentOrderTemplate
    intent: Create a recurring order template
    question: How do I set up a recurring order template for a customer?
  - id: deleteRecurrentOrderTemplate
    intent: Delete a recurring order template
    question: How do I delete a recurring order template?
  - id: getRecurrentOrderTemplatesByCustomer
    intent: List a customer's recurring order templates
    question: Which recurring order templates exist for a customer?
  phrasing_ops: 3
  slug: bringg-recurring-orders-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Routes API from Bringg — 4 operation(s) for routes.
  name: Bringg Routes API
  phrasing_intents:
  - id: assignRunDriver
    intent: Assign a driver to a route
    question: How do I assign a driver to a route so it can fulfill its orders?
  - id: assignRunVehicle
    intent: Assign a vehicle to a route
    question: How do I assign a vehicle to a route instance?
  - id: unassignRunDriver
    intent: Remove a driver from a route
    question: How do I take a driver off a route without deleting the route?
  - id: unassignRunVehicle
    intent: Remove a vehicle from a route
    question: How do I take a vehicle off a route without deleting the route?
  phrasing_ops: 4
  slug: bringg-routes-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Service Areas API from Bringg — 8 operation(s) for service areas.
  name: Bringg Service Areas API
  phrasing_intents:
  - id: createServiceArea
    intent: Create a service area polygon
    question: How do I define a new delivery area with a polygon?
  - id: updateServiceArea
    intent: Update a service area
    question: Can I change the polygon of an existing service area?
  - id: getServiceArea
    intent: Get a service area
    question: What polygon and settings does a service area have?
  - id: getServiceAreas
    intent: List service areas
    question: Which service areas exist in Bringg?
  - id: deleteServiceArea
    intent: Delete a service area
    question: How do I remove a service area?
  - id: createTeamServiceArea
    intent: Assign teams to a service area
    question: How do I assign teams to a service area?
  - id: getTeamsServiceAreas
    intent: List team-service-area assignments
    question: Which teams are assigned to which service areas?
  - id: updateTeamServiceArea
    intent: Change teams assigned to a service area
    question: Can I replace the teams on a service area?
  phrasing_ops: 8
  slug: bringg-service-areas-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Service Plans API from Bringg — 4 operation(s) for service plans.
  name: Bringg Service Plans API
  phrasing_intents:
  - id: createServicePlan
    intent: Create a service plan
    question: How do I define a service level and time window for deliveries with a service plan?
  - id: updateServicePlan
    intent: Update a service plan
    question: Can I change the time window on an existing service plan?
  - id: getServicePlan
    intent: Get a service plan
    question: What time window and requirements does a particular service plan have?
  - id: getServicePlans
    intent: List service plans
    question: Which service plans are configured for my delivery hub?
  phrasing_ops: 4
  slug: bringg-service-plans-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Shifts API from Bringg — 2 operation(s) for shifts.
  name: Bringg Shifts API
  phrasing_intents:
  - id: startShift
    intent: Start a driver's shift
    question: How do I record that a driver has started their shift?
  - id: endShift
    intent: End a driver's shift
    question: How do I record that a driver has finished their shift?
  phrasing_ops: 2
  slug: bringg-shifts-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Teams API from Bringg — 8 operation(s) for teams.
  name: Bringg Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my delivery fleet?
  - id: updateTeam
    intent: Update a team
    question: Can I rename or change an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I remove a team from my account?
  - id: getTeam
    intent: Get a team
    question: What details are stored for one team?
  - id: teamIndex
    intent: List all teams
    question: Which teams exist in my merchant account?
  - id: createTeamServiceArea
    intent: Assign teams to a service area
    question: How do I assign teams to a service area?
  - id: getTeamsServiceAreas
    intent: Get team-service-area assignments
    question: Which teams are assigned to each service area?
  - id: updateTeamServiceArea
    intent: Change teams on a service area
    question: Can I swap the teams on a service area?
  phrasing_ops: 8
  slug: bringg-teams-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Users API from Bringg — 6 operation(s) for users.
  name: Bringg Users API
  phrasing_intents:
  - id: createUser
    intent: Create a driver or dispatcher user
    question: How do I add a new driver or dispatcher to Bringg?
  - id: updateUser
    intent: Update a user's details
    question: Can I change a driver's name or email?
  - id: getUser
    intent: Get a user
    question: How do I look up a driver or shift user by their id?
  - id: getUsers
    intent: List all users
    question: Who are all the drivers and dispatchers in the system?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a driver or shift user from the system?
  - id: createUserType
    intent: Create a custom user role
    question: How do I create a new custom role like driver or dispatcher for the shift users?
  phrasing_ops: 6
  slug: bringg-users-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Vehicle Profiles API from Bringg — 5 operation(s) for vehicle profiles.
  name: Bringg Vehicle Profiles API
  phrasing_intents:
  - id: createVehicleType
    intent: Create a vehicle profile
    question: How do I define a new vehicle type with capacity and constraints?
  - id: updateVehicleType
    intent: Update a vehicle profile
    question: Can I change the capacity or constraints of an existing vehicle profile?
  - id: destroyVehicleType
    intent: Delete a vehicle profile
    question: How do I remove a vehicle type definition I no longer use?
  - id: getVehicleType
    intent: Get a vehicle profile
    question: What capacity and constraints does a specific vehicle profile have?
  - id: getVehicleTypes
    intent: List vehicle profiles
    question: Which vehicle profiles are defined in Bringg?
  phrasing_ops: 5
  slug: bringg-vehicle-profiles-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Drivers API from Bringg — 15 operation(s) for drivers.
  name: Bringg Drivers API
  phrasing_intents:
  - id: assignTask
    intent: Assign an order to a driver
    question: How do I assign a specific order to a driver?
  - id: assignRunDriver
    intent: Assign a driver to a route
    question: How do I assign a driver to a route so their orders are fulfilled?
  - id: unassignRunDriver
    intent: Remove a driver from a route
    question: How do I take a driver off a route without deleting the route?
  - id: createBlacklistedCustomerUser
    intent: Block a driver from a customer
    question: How do I stop a driver from delivering to a particular customer?
  - id: deleteBlacklistedCustomerUser
    intent: Remove a driver-customer blacklist entry
    question: How do I let a driver deliver to a customer again after blocking them?
  - id: getBlacklistedCustomerUsers
    intent: List driver-customer blacklist entries
    question: Which drivers are blocked from delivering to a customer?
  - id: logoffUser
    intent: Log a driver out of the driver app
    question: How do I log a driver out of the Bringg Driver App?
  - id: generateDriverQrCode
    intent: Generate a driver login QR code
    question: How do I generate a QR code for a driver to log in to the app?
  phrasing_ops: 15
  slug: bringg-drivers-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Notes API from Bringg — 3 operation(s) for notes.
  name: Bringg Notes API
  phrasing_intents:
  - id: createNote
    intent: Add a note to an order or waypoint
    question: How do I attach a note to a delivery order or waypoint?
  - id: updateNote
    intent: Edit an existing note
    question: Can I change the text of a note I already added?
  - id: noteAdded
    intent: Add a note or proof of delivery to an order
    question: How do I add a proof of delivery photo or signature to an order?
  phrasing_ops: 3
  slug: bringg-notes-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Orders API from Bringg — 22 operation(s) for orders.
  name: Bringg Orders API
  phrasing_intents:
  - id: createTask
    intent: Create an order
    question: How do I create a new delivery order with waypoints and a team?
  - id: updateTask
    intent: Update an order
    question: Can I change the waypoints or inventory on an existing order?
  - id: getTask
    intent: Get an order
    question: What are the full details of a specific order?
  - id: getOpenTasks
    intent: List open orders
    question: Which orders are still open and not completed or cancelled?
  - id: getPostOptimizationTasks
    intent: Get orders after optimization
    question: What do my orders look like after route optimization?
  - id: getOpenOrdersByCustomer
    intent: List a customer's open orders
    question: Which orders does a particular customer still have open?
  - id: startTask
    intent: Mark an order as started
    question: How do I tell Bringg a driver has started an order?
  - id: endTask
    intent: Mark an order as completed
    question: How do I mark an order as completed?
  phrasing_ops: 22
  slug: bringg-orders-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Vehicles API from Bringg — 8 operation(s) for vehicles.
  name: Bringg Vehicles API
  phrasing_intents:
  - id: assignRunVehicle
    intent: Assign a vehicle to a route run
    question: How do I put a vehicle on a route instance?
  - id: unassignRunVehicle
    intent: Remove a vehicle from a route run
    question: How do I take a vehicle off a route?
  - id: massCustodyChangeFloatingInventory
    intent: Move floating inventory to vehicle custody
    question: How do I move several floating inventory items to a vehicle?
  - id: createVehicle
    intent: Create a vehicle record
    question: How do I add a new vehicle to Bringg?
  - id: updateVehicle
    intent: Update a vehicle record
    question: How do I change a vehicle's details?
  - id: deleteVehicle
    intent: Delete a vehicle
    question: How do I remove a vehicle from the system?
  - id: getVehicleById
    intent: Get a vehicle by id
    question: How do I look up a single delivery vehicle by id?
  - id: getAllVehicles
    intent: List all vehicles
    question: Which vehicles are in the system?
  phrasing_ops: 8
  slug: bringg-vehicles-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Waypoints API from Bringg — 6 operation(s) for waypoints.
  name: Bringg Waypoints API
  phrasing_intents:
  - id: checkIn
    intent: Record a driver's arrival at a waypoint
    question: How do I mark that a driver has arrived at an order's destination?
  - id: checkOut
    intent: Record a driver leaving a waypoint
    question: How do I mark that a driver has left an order's destination?
  - id: massCheckout
    intent: Check out several orders at once
    question: Can I trigger checkout for many orders that share the same checkout location?
  - id: partnerCheckIn
    intent: Record a partner driver's arrival
    question: How do I record that a partner driver arrived at a location?
  - id: partnerCheckOut
    intent: Record a partner driver leaving
    question: How do I record that a partner driver left a location?
  - id: clusterCheckInCheckOut
    intent: Record bulk arrivals or departures for clustered orders
    question: Can I report multiple arrivals or departures for clustered orders in one call?
  phrasing_ops: 6
  slug: bringg-waypoints-api
- baseURL: https://us2-admin-api.bringg.com
  baseurl_source: declared
  description: The Webhooks API from Bringg — 7 operation(s) for webhooks.
  name: Bringg Webhooks API
  phrasing_intents:
  - id: getUndeliveredWebhooks
    intent: Report webhooks that failed to deliver
    question: Which webhooks did Bringg send but never get a confirmation for?
  - id: webhookDeliveryCreated
    intent: Notify of a new delivery to fulfill
    question: How does Bringg tell me a new delivery has been assigned to my fleet?
  - id: webhookGetQuote
    intent: Request a delivery quote
    question: How does Bringg ask for a price and ETA for a delivery?
  - id: webhookOrderUpdated
    intent: Notify of an order update
    question: How do I get notified when a delivery order changes?
  - id: webhookOrderCancelled
    intent: Notify of a cancelled delivery
    question: How does Bringg tell me a delivery was cancelled?
  - id: webhookMerchantRegistered
    intent: Notify of a new merchant
    question: How does Bringg tell me a new merchant signed up for my fleet?
  - id: webhookReturnDeliveryCreated
    intent: Notify of a return delivery
    question: How does Bringg tell me a return delivery has been created?
  phrasing_ops: 7
  slug: bringg-webhooks-api
artifact_total: 141
asyncapis:
- description: Bringg sends server-to-server webhook callbacks to subscriber URLs when events occur on orders, drivers, runs, customers, and waypoints. Bringg retries failed deliveries three times before recording t
  name: Bringg Webhooks
  slug: bringg-webhooks-asyncapi
collections:
- collection_type: postman
  name: Bringg Delivery Hub Administration API
  slug: postman-bringg-administration-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Analytics API
  slug: postman-bringg-analytics-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Authentication API
  slug: postman-bringg-authentication-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Blackouts API
  slug: postman-bringg-blackouts-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Bulk API
  slug: postman-bringg-bulk-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Customers API
  slug: postman-bringg-customers-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Delivery Blocks API
  slug: postman-bringg-delivery-blocks-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Delivery Slots API
  slug: postman-bringg-delivery-slots-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Drivers API
  slug: postman-bringg-drivers-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Floating Inventory API
  slug: postman-bringg-floating-inventory-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Inventory API
  slug: postman-bringg-inventory-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Notes API
  slug: postman-bringg-notes-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Operations API
  slug: postman-bringg-operations-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Order Configurations API
  slug: postman-bringg-order-configurations-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Orders API
  slug: postman-bringg-orders-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Packages API
  slug: postman-bringg-packages-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Parking Spots API
  slug: postman-bringg-parking-spots-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Planned Routes API
  slug: postman-bringg-planned-routes-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Quotes API
  slug: postman-bringg-quotes-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Recurring Orders API
  slug: postman-bringg-recurring-orders-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Routes API
  slug: postman-bringg-routes-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Service Areas API
  slug: postman-bringg-service-areas-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Service Plans API
  slug: postman-bringg-service-plans-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Shifts API
  slug: postman-bringg-shifts-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Teams API
  slug: postman-bringg-teams-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Users API
  slug: postman-bringg-users-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Vehicle Profiles API
  slug: postman-bringg-vehicle-profiles-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Vehicles API
  slug: postman-bringg-vehicles-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Waypoints API
  slug: postman-bringg-waypoints-api
- collection_type: postman
  name: Bringg Delivery Hub Administration Webhooks API
  slug: postman-bringg-webhooks-api
- collection_type: open
  name: Bringg Delivery Hub Administration API
  slug: open-bringg-administration-api
- collection_type: open
  name: Bringg Delivery Hub Administration Analytics API
  slug: open-bringg-analytics-api
- collection_type: open
  name: Bringg Delivery Hub Administration Authentication API
  slug: open-bringg-authentication-api
- collection_type: open
  name: Bringg Delivery Hub Administration Blackouts API
  slug: open-bringg-blackouts-api
- collection_type: open
  name: Bringg Delivery Hub Administration Bulk API
  slug: open-bringg-bulk-api
- collection_type: open
  name: Bringg Delivery Hub Administration Customers API
  slug: open-bringg-customers-api
- collection_type: open
  name: Bringg Delivery Hub Administration Delivery Blocks API
  slug: open-bringg-delivery-blocks-api
- collection_type: open
  name: Bringg Delivery Hub API
  slug: open-bringg-delivery-hub-api
- collection_type: open
  name: Bringg Delivery Hub Administration Delivery Slots API
  slug: open-bringg-delivery-slots-api
- collection_type: open
  name: Bringg Delivery Hub Administration Drivers API
  slug: open-bringg-drivers-api
- collection_type: open
  name: Bringg Drivers and Shifts API
  slug: open-bringg-drivers-shifts-api
- collection_type: open
  name: Bringg Fleet Partners (Self-Integrated Fleets) API
  slug: open-bringg-fleet-partners-api
- collection_type: open
  name: Bringg Delivery Hub Administration Floating Inventory API
  slug: open-bringg-floating-inventory-api
- collection_type: open
  name: Bringg Delivery Hub Administration Inventory API
  slug: open-bringg-inventory-api
- collection_type: open
  name: Bringg Delivery Hub Administration Notes API
  slug: open-bringg-notes-api
- collection_type: open
  name: Bringg Delivery Hub Administration Operations API
  slug: open-bringg-operations-api
- collection_type: open
  name: Bringg Delivery Hub Administration Order Configurations API
  slug: open-bringg-order-configurations-api
- collection_type: open
  name: Bringg Delivery Hub Administration Orders API
  slug: open-bringg-orders-api
- collection_type: open
  name: Bringg Delivery Hub Administration Packages API
  slug: open-bringg-packages-api
- collection_type: open
  name: Bringg Delivery Hub Administration Parking Spots API
  slug: open-bringg-parking-spots-api
- collection_type: open
  name: Bringg Delivery Hub Administration Planned Routes API
  slug: open-bringg-planned-routes-api
- collection_type: open
  name: Bringg Delivery Hub Administration Quotes API
  slug: open-bringg-quotes-api
- collection_type: open
  name: Bringg Delivery Hub Administration Recurring Orders API
  slug: open-bringg-recurring-orders-api
- collection_type: open
  name: Bringg Delivery Hub Administration Routes API
  slug: open-bringg-routes-api
- collection_type: open
  name: Bringg Delivery Hub Administration Service Areas API
  slug: open-bringg-service-areas-api
- collection_type: open
  name: Bringg Delivery Hub Administration Service Plans API
  slug: open-bringg-service-plans-api
- collection_type: open
  name: Bringg Delivery Hub Administration Shifts API
  slug: open-bringg-shifts-api
- collection_type: open
  name: Bringg Delivery Hub Administration Teams API
  slug: open-bringg-teams-api
- collection_type: open
  name: Bringg Delivery Hub Administration Users API
  slug: open-bringg-users-api
- collection_type: open
  name: Bringg Delivery Hub Administration Vehicle Profiles API
  slug: open-bringg-vehicle-profiles-api
- collection_type: open
  name: Bringg Delivery Hub Administration Vehicles API
  slug: open-bringg-vehicles-api
- collection_type: open
  name: Bringg Delivery Hub Administration Waypoints API
  slug: open-bringg-waypoints-api
- collection_type: open
  name: Bringg Delivery Hub Administration Webhooks API
  slug: open-bringg-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/bringg/changelog/bringg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bringg-changelog.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bringg.com/reference
- group: design
  href: https://artifacts.apis.io/bringg/rules/bringg-rules.yml
  title: ''
  type: Spectral
  url: rules/bringg-rules.yml
- group: design
  href: https://artifacts.apis.io/bringg/rules/bringg-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bringg-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bringg/rules/bringg-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bringg-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bringg/vocabulary/bringg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bringg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bringg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bringg/asyncapi/bringg-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/bringg-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.bringg.com/
- group: design
  href: https://artifacts.apis.io/bringg/conformance/bringg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bringg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bringg/llms/bringg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bringg-llms.txt
- group: agent
  href: https://artifacts.apis.io/bringg/well-known/bringg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bringg-well-known.yml
- group: other
  href: https://artifacts.apis.io/bringg/hosts/bringg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bringg-hosts.yml
- group: other
  href: https://artifacts.apis.io/bringg/vendors/bringg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bringg-vendors.yml
- group: build
  href: https://artifacts.apis.io/bringg/packages/bringg-packages.yml
  title: ''
  type: Packages
  url: packages/bringg-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bringg.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bringg.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bringg.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.bringg.com/
- group: other
  href: https://artifacts.apis.io/bringg/capabilities/bringg-capability-edges.yml
  title: Bringg Business Capability Map
  type: CapabilityMap
  url: capabilities/bringg-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bringg/overview
- group: agent
  href: https://artifacts.apis.io/bringg/agentic-access/bringg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bringg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bringg/security/bringg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bringg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bringg/security/bringg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bringg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bringg/authentication/bringg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bringg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bringg/scopes/bringg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bringg-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bringg.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bringg.com
- group: docs
  title: Bringg API Reference
  type: Documentation
  url: https://developers.bringg.com/reference/welcome-to-bringgs-api-reference
- group: docs
  title: Bringg API Documentation (legacy v2.0)
  type: Documentation
  url: https://developers.bringg.com/v2.0/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bringg.com/docs/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.bringg.com/docs/bringg-api-access-management
- group: auth
  title: ''
  type: Authentication
  url: https://developers.bringg.com/docs/oauth-20-urls
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.bringg.com/docs/errors
- group: design
  title: ''
  type: Webhooks
  url: https://developers.bringg.com/docs/bringg-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://developers.bringg.com/reference/webhooks-index
- group: docs
  title: Webhook Authentication Methods
  type: Documentation
  url: https://developers.bringg.com/docs/webhook-authentication-methods
- group: docs
  title: Data Formatting
  type: Documentation
  url: https://developers.bringg.com/docs/data-formatting
- group: docs
  title: Bringg Device Requirements
  type: Documentation
  url: https://developers.bringg.com/docs/bringg-system-requirements
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.bringg.com/reference/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bringg.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.bringg.com/reference/terms-of-service
- group: other
  title: ''
  type: KnowledgeBase
  url: https://help.bringg.com
- group: company
  title: ''
  type: Blog
  url: https://www.bringg.com/resources/blog
- group: start
  title: Bringg Platform
  type: Portal
  url: https://www.bringg.com/platform/
- group: start
  title: Bringg Carrier Network
  type: Portal
  url: https://www.bringg.com/carrier-network/
- group: start
  title: About Bringg
  type: Portal
  url: https://www.bringg.com/about/
- group: build
  title: Bringg Dispatcher SDK (JavaScript)
  type: SDKs
  url: https://developers.bringg.com/docs/dashboard-sdk-resources
- group: build
  title: Bringg iOS Driver SDK
  type: SDKs
  url: https://github.com/bringg/Bringg-iOS-DriverSDK
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bringg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bringg
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bringg
- group: commercial
  href: https://artifacts.apis.io/bringg/plans/bringg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bringg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bringg/rate-limits/bringg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bringg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bringg/finops/bringg-finops.yml
  title: ''
  type: FinOps
  url: finops/bringg-finops.yml
- group: other
  title: ''
  type: Modules
  url: ''
created: '2026-05-25T00:00:00.000Z'
description: Bringg is a last-mile delivery and fulfillment orchestration platform headquartered in Tel Aviv (founded 2013, CEO Guy Bloch). The Bringg platform combines modular software (Shopping Experience, Plan, Dispatch, Drive, Delivery Experience, Automation Center, Intelligence, Connect) with the Bringg Carrier Network — 250+ pre-integrated third-party, crowdsourced, and autonomous carriers across 70+ countries — to give enterprise retailers and logistics providers a single integration point for orchestrating own-fleet and partner-fleet deliveries. Bringg's developer surface exposes a REST Delivery Hub API for orders/runs/customers/teams/service areas/service plans/delivery slots/blackouts/inventory/packages, a Drivers & Shifts API for users/shifts/delivery-blocks/vehicles, a Fleet Partners API for self-integrated carriers, 50+ outbound webhook event types, and JavaScript/iOS/Android SDKs powering the Dispatcher and Driver apps. All HTTP APIs use OAuth 2.0 Client Credentials Grant against
  region-specific GCP base URLs (US2/US3/US4, EU2/EU3) — visible on status.bringg.com. Bringg counts 800+ customers including Best Buy, AutoZone, ASDA, Wegmans, FedEx Office, Metro, uBreakiFix, and B&Q, and processes 200 million annual deliveries.
examples:
- key_count: 2
  name: Bringg Create Task Example
  slug: bringg-create-task-example
features:
- Last-mile delivery orchestration across own fleet and third-party fleets in a single platform
- Modular product suite — Shopping Experience, Plan, Dispatch, Drive, Delivery Experience
- Bringg Connect carrier network with 250+ third-party, crowdsourced, and autonomous carriers across 70+ countries
- Automation Center for no-code workflow automation
- Intelligence module for dashboards, reporting, and cost/profit/driver-performance insights
- REST APIs for orders, runs, drivers, vehicles, service areas, service plans, planned delivery windows, blackouts, packages, inventory, floating inventory
- 50+ outbound webhook event types covering order, driver, run, customer, waypoint, and inventory lifecycle
- OAuth 2.0 Client Credentials Grant authentication with configurable token TTLs (default 30 min write, 4 hr read)
- Regional deployments on Google Cloud Platform (US2, US3, US4, EU2, EU3) with per-region status and billing
- JSONL bulk upload pipeline (prepare/upload/process/results) for large data loads
- Bringg Driver App (iOS, Android) with offline support, geofence-powered visibility, and configurable workflows
- Bringg Dispatcher web app and JavaScript SDK for embedded dispatch UX
- Bringg Services — tokenless, GUID-based URLs for limited merchant operations without auth
- Quotes and Availability API for multi-carrier quoting before order placement
- Recurring orders, delivery blocks, vehicle profiles, parking spots, and service-area polygons
- Statuspage at status.bringg.com with per-region component status across 13 components (Auth, API, Customer Experience, Delivery Partners, Dispatch, Driver App, Geolocation, Infrastructure, Inventory, Notifications, Planning, Reporting, Billing)
- Used by enterprise retailers including Best Buy, AutoZone, ASDA, Wegmans, FedEx Office, Metro, uBreakiFix, and B&Q
- 800+ customers and 200 million annual deliveries
finops:
- has_sources: true
  method: generated
  name: Bringg Finops
  primary_unit: ''
  service_category: ''
  slug: bringg-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bringg.png
integrations:
- category: Carriers and crowdsourced fleets
  examples:
  - DoorDash
  - Postmates
  - Uber
  - Lyft
  - Glovo
  - Bringg Carrier Network 250+
- category: OMS / ERP
  description: REST APIs and webhooks for OMS/ERP synchronization.
- category: eCommerce
  description: Order intake and shopping-experience integration.
- category: WMS / TMS
  description: Warehouse and transportation system integration.
json_schemas:
- name: Bringg Customer
  property_count: 16
  slug: bringg-customer
- name: Bringg Driver (User)
  property_count: 12
  slug: bringg-driver
- name: Bringg Order (Task)
  property_count: 20
  slug: bringg-order
- name: Bringg Run (Route)
  property_count: 11
  slug: bringg-run
- name: Bringg Waypoint
  property_count: 14
  slug: bringg-waypoint
json_structures:
- name: Bringg Order Structure
  property_count: 8
  slug: bringg-order-structure
jsonld:
- class_count: 24
  name: Bringg Context
  property_count: 0
  slug: bringg-context
layout: provider
modified: '2026-05-25'
name: Bringg
nav: Providers
network: true
overview: 'Bringg publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Administration API, Analytics API, Authentication API, and 27 more. Tagged areas include Last Mile Delivery, Delivery Orchestration, Fulfillment, Logistics, and Retail.


  The Bringg catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Bringg''s developer surface includes changelog, API reference, support, authentication, developer portal, documentation, getting-started guide, and 48 more developer resources.'
plans:
- name: Bringg Plans Pricing
  plan_count: 1
  slug: bringg-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Bringg Rate Limits
  slug: bringg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Bringg — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: bringg-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bringg — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bringg-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Bringg API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: bringg-rules
scopes:
- name: Bringg Scopes
  scope_count: 25
  slug: bringg-scopes
  summary_line: 25 scopes · clientCredentials
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.9
  coverage:
    artifact_dirs: 38
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 69.8
    developer_ergonomics: 65.7
    discoverability: 80.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bringg/bringg-2026-06-20T173708.png
security:
- kind: authentication
  name: Bringg Authentication
  slug: bringg-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bringg Domain Security
  slug: bringg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bringg Trust Center
  slug: bringg-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: bringg-create-assign-start-order
  slug: bringg-create-assign-start-order
  url: https://artifacts.apis.io/bringg/skills/bringg-create-assign-start-order.md
- name: bringg-delivery-slots
  slug: bringg-delivery-slots
  url: https://artifacts.apis.io/bringg/skills/bringg-delivery-slots.md
slug: bringg
solutions:
- description: Enable same-day, scheduled, and curbside fulfillment for enterprise retailers.
  name: Retail Same-Day Delivery
- description: Orchestrate return pickups and reverse logistics.
  name: Returns
- description: Plug into 250+ pre-integrated third-party fleets through a single integration.
  name: Carrier Network Access
- description: Equip drivers with the Bringg Driver App, optimized routes, and geofence-aware workflows.
  name: Driver Productivity
tags:
- Last Mile Delivery
- Delivery Orchestration
- Fulfillment
- Logistics
- Retail
- Dispatch
- Routing
- Driver App
- Carrier Network
- Fleet Management
- Supply Chain
- E-Commerce
- Same-Day Delivery
- Curbside Pickup
- Returns
- Delivery
website: https://www.bringg.com/
---
