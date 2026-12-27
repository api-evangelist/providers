---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 144
  human_in_the_loop: 1
  name: Portbase Agentic Access
  operation_count: 208
  slug: portbase-agentic-access
  summary_line: 208 operations · 144 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.cargo-controller-export.pcs.portbase.com/api
  baseurl_source: declared
  description: Manage and retrieve bookings for an organisation
  name: Portbase Bookings API
  phrasing_intents:
  - id: subscribe
    intent: Subscribe to a booking
    question: How do I subscribe my organisation to a booking by its booking number?
  - id: getBySubscriptionId
    intent: Get a booking dossier
    question: How do I open the dossier for a booking I subscribed to?
  phrasing_ops: 2
  slug: portbase-bookings-api
- baseURL: https://api.cargo-controller.pcs.portbase.com
  baseurl_source: contract
  description: The Cargo Controller Import API API from Portbase — 2 operation(s) for cargo controller import api.
  name: Portbase Cargo Controller Import API
  phrasing_intents:
  - id: track_1
    intent: Track cargo for real-time updates
    question: How do I track a shipment so I get real-time updates?
  - id: trackedBls_1
    intent: Get tracked cargo details
    question: How do I look up tracked cargo after missing a webhook?
  phrasing_ops: 2
  slug: portbase-cargo-controller-import-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Commercial Release API API from Portbase — 6 operation(s) for commercial release api.
  name: Portbase Commercial Release API
  phrasing_intents:
  - id: _01_declareCommercialRelease
    intent: Declare a container's commercial release
    question: How do I tell the terminal a container can be released to a customer?
  - id: _02_cancelCommercialRelease
    intent: Cancel a commercial release
    question: How do I cancel a commercial release that was declared by mistake?
  - id: _03_acceptCommercialRelease
    intent: Accept a commercial release (not for terminals)
    question: Should terminals use accept to confirm a commercial release?
  - id: _04_rejectCommercialRelease
    intent: Reject a commercial release
    question: How do I reject a commercial release with a reason?
  - id: _05_registerCustomer
    intent: Register a customer as a release-to party
    question: How do I register a forwarder as a customer that can pick up containers?
  - id: _06_deleteCustomer
    intent: Remove a customer from an organisation
    question: How do I remove a carrier or forwarder from my organisation's customers?
  phrasing_ops: 6
  slug: portbase-commercial-release-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: This is a API for sending Bill of Ladings.
  name: Portbase Consignments API
  phrasing_intents:
  - id: c01StraightBillOfLadingSingleFiling
    intent: File a straight bill of lading for single filing
    question: How do I file a straight bill of lading for a single customs filing?
  - id: c02MasterBillOfLadingSingleFiling
    intent: File master and house bills of lading for single filing
    question: Can I file both master and house bills of lading in one F11 filing?
  - id: c03MasterBillOfLadingMultipleFiling
    intent: File a master bill of lading for multiple filings
    question: How do I file a master bill of lading when different parties send separate filings?
  - id: c04StraightBillOfLadingMultpleFiling
    intent: File a straight bill of lading for multiple filings
    question: Can I file a straight bill of lading across several separate filings?
  - id: c05MasterBillOfLadingRoadFiling
    intent: File a road bill of lading
    question: How do I file a bill of lading for goods transported by road?
  - id: c06temporaryStorageDeclaration
    intent: File a temporary storage declaration
    question: How do I declare goods for temporary storage in a Dutch port?
  - id: c08MasterBillOfLadingNoFiling
    intent: File a master bill of lading without customs filing
    question: Can I file a master bill of lading without reporting to customs?
  - id: c09FilingInvalidate
    intent: Invalidate a previously sent filing
    question: Can I cancel a bill of lading filing I already sent?
  phrasing_ops: 10
  slug: portbase-consignments-api-api
- baseURL: https://api.cargo-controller-export.pcs.portbase.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Event API API from Portbase — 1 operation(s) for event api.
  name: Portbase Event API
  phrasing_intents:
  - id: getJwks
    intent: Get the webhook signing keys
    question: How do I verify that a webhook came from Portbase?
  phrasing_ops: 1
  slug: portbase-event-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: The Forwarder API API from Portbase — 3 operation(s) for forwarder api.
  name: Portbase Forwarder API
  phrasing_intents:
  - id: _01_processShipments
    intent: Declare shipments and authorise operators
    question: How do I declare a batch of shipments and authorise the operators who move them?
  - id: _03_forwardShipment
    intent: Forward a shipment to another inland operator
    question: How do I hand a shipment over to another inland operator?
  - id: _03b_cancelShipmentForwarding
    intent: Cancel a shipment's forwarding
    question: How do I stop a shipment from being forwarded to another inland operator?
  phrasing_ops: 3
  slug: portbase-forwarder-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Harbour Dues API API from Portbase — 1 operation(s) for harbour dues api.
  name: Portbase Harbour Dues API
  phrasing_intents:
  - id: sendInvoices
    intent: Send harbour dues invoices to PCS
    question: How do I send harbour dues invoices to PCS for a visit?
  phrasing_ops: 1
  slug: portbase-harbour-dues-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: This endpoint can be used by the integral planner Nextlogic to update the planning information.
  name: Portbase Integral Planning API
  phrasing_intents:
  - id: _01_planVoyage
    intent: Update an integrally planned voyage
    question: How do I change the status of an integrally planned voyage?
  - id: _02_planVisit
    intent: Update a visit on an integrally planned voyage
    question: How do I change the status of a visit on an integrally planned voyage?
  - id: _03_planHandling
    intent: Update handling planning
    question: Can I change the handling status of a container in an integral plan?
  phrasing_ops: 3
  slug: portbase-integral-planning-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: API for the declarant to create, update, move, detach or cancel attached handlings (handlings that are connected to a visit and voyage).
  name: Portbase Operator API - handlings API
  phrasing_intents:
  - id: _01_createAttachedHandling
    intent: Create a handling on a visit
    question: How do I register a container handling on a barge, rail or road visit?
  - id: _02_updateAttachedHandling
    intent: Update a handling on a visit
    question: How do I change the details of a handling already on a visit?
  - id: _03_detach
    intent: Detach a handling from a visit
    question: How do I detach a handling from its visit without cancelling it?
  - id: _04_cancelAnyHandling
    intent: Cancel any handling
    question: How do I cancel a handling regardless of whether it is attached or detached?
  - id: _05_move
    intent: Move a container handling to a visit
    question: How do I move a container handling from one visit to another?
  - id: _11_createDetachedHandling
    intent: Create a handling not attached to a visit
    question: How do I register a container handling at a terminal without a visit?
  - id: _12_updateDetachedHandling
    intent: Update a detached handling
    question: How do I change the ETA of a handling not attached to any visit?
  - id: _13_getDetachedHandlings
    intent: Get a detached handling
    question: What are the details of a handling not attached to any visit?
  phrasing_ops: 12
  slug: portbase-operator-api-handlings-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: The Operator API - rail-only API from Portbase — 1 operation(s) for operator api - rail-only.
  name: Portbase Operator API - rail-only API
  phrasing_intents:
  - id: _01_registerTrainComposition
    intent: Register a train's composition for a visit
    question: How do I register the wagons making up a train for a rail visit?
  phrasing_ops: 1
  slug: portbase-operator-api-rail-only-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: The Operator API - road-only API from Portbase — 4 operation(s) for operator api - road-only.
  name: Portbase Operator API - road-only API
  phrasing_intents:
  - id: _01_roadPreNotify
    intent: Prenotify a new handling at a terminal
    question: How do I prenotify a new handling at a terminal for a truck visit?
  - id: _02_roadUpgrade
    intent: Upgrade a detached handling to a pre-notification
    question: How do I turn a detached handling into a pre-notification?
  - id: _03_roadCreateVisit
    intent: Create a visit and prenotify a handling
    question: How do I create a visit and prenotify a handling on an existing voyage?
  - id: _04_createRemainOnTruckHandling
    intent: Create a handling for a non-pcs visit
    question: How do I create a handling for a container that stays on the truck?
  phrasing_ops: 4
  slug: portbase-operator-api-road-only-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Endpoint to create new visits by a declarant, update, move or cancel them. A special operation to indicate the load-discharge list is finalized is also available, to let the terminal know that after r
  name: Portbase Operator API - visits API
  phrasing_intents:
  - id: _01_createVisit
    intent: Create a barge or rail visit
    question: How do I register a barge visit for a voyage?
  - id: _02_updateVisit
    intent: Update a barge, rail or road visit
    question: Can I change the details of an existing visit?
  - id: _03_cancelVisit
    intent: Cancel a barge, rail or road visit
    question: How do I cancel a visit that is no longer needed?
  - id: _04_moveVisit
    intent: Move a visit to another voyage
    question: Can I move a barge visit to a different voyage?
  - id: _05_finalizeLoadDischargeList
    intent: Finalize a load-discharge list
    question: How do I lock a load-discharge list after the terminal reopened it?
  - id: _06_sendLoadDischargeList
    intent: Send a load-discharge list before cargo cut-off
    question: Can I send a load-discharge list to an ECT-owned terminal before cargo cut-off?
  phrasing_ops: 6
  slug: portbase-operator-api-visits-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: API for the declarant to create new voyages, update or cancel them. Special operations are also available to indicate that the voyage contains visits where restrictions apply (i.e. due to reefers).
  name: Portbase Operator API - voyages API
  phrasing_intents:
  - id: _01_createVoyage
    intent: Create a barge or rail voyage
    question: How do I create a barge or rail voyage?
  - id: _02_updateVoyage
    intent: Update a barge, rail or road voyage
    question: How do I change an existing barge or rail voyage?
  - id: _03_cancelVoyage
    intent: Cancel a barge or rail voyage
    question: How do I cancel a barge or rail voyage?
  - id: _04_updateRestrictions
    intent: Set integral planning visit order for a voyage
    question: How do I force visits on a barge voyage to stay in a certain order?
  - id: _05_updateRestrictionGroups
    intent: Set visit groups with AND/OR logic for a voyage
    question: How do I group visits on a barge voyage with AND or OR logic?
  - id: _06_getVoyage
    intent: Get a barge, rail or road voyage
    question: How do I look up a barge, rail or road voyage?
  - id: _07_updateCargoDeclarants
    intent: Add or change cargo declarants on a voyage
    question: How do I set who declares cargo for a voyage?
  phrasing_ops: 7
  slug: portbase-operator-api-voyages-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Api defining the operations a terminal/barge operator can do to retrieve organisation configuration. Basically these operations retrieve configuration data such as bollards, fixedwindows etc.
  name: Portbase Organisation Data API
  phrasing_intents:
  - id: _01_getBollards
    intent: List bollards at a terminal
    question: Which bollards are at my terminal?
  phrasing_ops: 1
  slug: portbase-organisation-data-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Port Authority API API from Portbase — 18 operation(s) for port authority api.
  name: Portbase Port Authority API
  phrasing_intents:
  - id: acceptHealth
    intent: Accept a health declaration
    question: Can the port authority accept a ship's health declaration?
  - id: acceptSecurity
    intent: Accept a security declaration
    question: Can the port authority accept a ship's security declaration?
  - id: acceptVisit
    intent: Accept a port visit declaration
    question: Can the port authority accept a vessel's visit declaration?
  - id: acceptWaste
    intent: Accept a waste declaration
    question: Can the port authority accept a waste declaration for a visit?
  - id: addBerthVisitAfter
    intent: Insert a berth visit after another
    question: Can I insert a berth visit after a specific berth visit?
  - id: changeBertVisitLocation
    intent: Move a berth visit to another berth
    question: Can I move a berth visit to a different berth?
  - id: p07acceptDangerousGoods
    intent: Accept a dangerous goods declaration
    question: Can the port authority accept a dangerous goods declaration?
  - id: processAta
    intent: Register an ATA using the legacy endpoint
    question: Is there an older endpoint for registering an ATA for a berth visit?
  phrasing_ops: 18
  slug: portbase-port-authority-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Port Call Optimization API API from Portbase — 1 operation(s) for port call optimization api.
  name: Portbase Port Call Optimization API
  phrasing_intents:
  - id: registerPassage
    intent: Register a vessel passage
    question: How do I register a vessel's passage with its actual time of arrival?
  phrasing_ops: 1
  slug: portbase-port-call-optimization-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Port to Port API API from Portbase — 3 operation(s) for port to port api.
  name: Portbase Port to Port API
  phrasing_intents:
  - id: cancelCall
    intent: Cancel a vessel call
    question: How do I cancel a vessel call that was already scheduled?
  - id: submitTimestamps
    intent: Submit a vessel's timestamps to the next port
    question: How does Port A send a vessel's ETA and PTA to Port B?
  - id: subscribe
    intent: Subscribe to vessel timestamp events
    question: How does a port subscribe to receive a vessel's timestamps from the previous port?
  phrasing_ops: 3
  slug: portbase-port-to-port-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Portbase uses reference data within the API calls for instance barges, shipping companies, container sizetypes etc. With this Reference Data API you can retrieve the data to be used in the API calls f
  name: Portbase Reference Data API
  phrasing_intents:
  - id: _01_findShippingCompanies
    intent: Find shipping companies
    question: Which shipping companies can handle my container visit?
  - id: _02_getShippingCompany
    intent: Look up one shipping company
    question: What details are stored for a single carrier?
  - id: _02b_getShippingCompanies
    intent: List all shipping companies
    question: What carriers are available for my visit?
  - id: _03_findBarges
    intent: Find barges
    question: Which river barges match a name or ID?
  - id: _04_getBarge
    intent: Look up one barge
    question: What details are stored for a single river barge?
  - id: _05_findLocations
    intent: Find locations
    question: Which ports or locations match a keyword?
  - id: _05b_getLocation
    intent: Look up one location
    question: What details are stored for a single location?
  - id: _06_findSizeTypes
    intent: Find container size types
    question: Which container sizes are available?
  phrasing_ops: 43
  slug: portbase-reference-data-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Deprecated Road API. Please upgrade to Operator API endpoints.
  name: Portbase Road API V1 API
  phrasing_intents:
  - id: _01_createVisit_1
    intent: Create a road visit
    question: How do I register a truck's visit to a terminal by road?
  - id: _04_getVisitByUuid
    intent: Get a road visit
    question: What is the status of a road visit I created?
  - id: _05_deleteRoadVisit
    intent: Delete a road visit
    question: How do I cancel a road visit I no longer need?
  - id: _02_updateRoadVisitEta
    intent: Update a road visit's ETA
    question: How do I change the expected arrival time of a road visit?
  - id: _03_getRoadVisitEquipments
    intent: List equipment on a road visit
    question: Which containers are attached to a road visit?
  - id: _06_updateRoadVisitEquipments
    intent: Attach equipment to a road visit
    question: How do I attach containers to a road visit?
  - id: _11_createEquipment
    intent: Register a container on a visit
    question: How do I register a container on a road visit?
  - id: _13_getEquipmentByUuid
    intent: Get a container
    question: What is the status of a container I registered?
  phrasing_ops: 16
  slug: portbase-road-api-v1-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Deprecated Road API. Please upgrade to Operator API endpoints.
  name: Portbase Road API V2 API
  phrasing_intents:
  - id: _01_createVisit_2
    intent: Create a road visit
    question: How do I register a truck's visit to a terminal by road?
  - id: _04_getVisitByUuid_1
    intent: Get a road visit
    question: What is the status of a road visit I created?
  - id: _05_deleteRoadVisit_1
    intent: Delete a road visit
    question: Can I cancel a road visit that hasn't arrived yet?
  - id: _02_updateRoadVisitEta_1
    intent: Update a road visit's ETA
    question: How do I change the expected arrival time of a road visit?
  - id: _03_getRoadVisitEquipments_1
    intent: List equipment on a road visit
    question: Which containers are attached to a road visit?
  - id: _06_updateRoadVisitEquipments_1
    intent: Attach equipment to a road visit
    question: How do I attach containers to a road visit?
  - id: _11_createEquipment_1
    intent: Create equipment on a visit
    question: How do I register a container on a road visit?
  - id: _13_getEquipmentByUuid_1
    intent: Get equipment
    question: What are the details of a container I registered?
  phrasing_ops: 15
  slug: portbase-road-api-v2-api
- baseURL: https://api.cargo-controller.pcs.portbase.com
  baseurl_source: contract
  description: The Secure Chain API API from Portbase — 2 operation(s) for secure chain api.
  name: Portbase Secure Chain API
  phrasing_intents:
  - id: nominateInlandOperators_1
    intent: Nominate an inland operator for a track request
    question: How do I nominate an inland operator for a Bill of Lading I'm tracking?
  - id: assignCargoDirector
    intent: Assign a new cargo director for equipment
    question: How do I hand over cargo director responsibility for certain equipment?
  phrasing_ops: 2
  slug: portbase-secure-chain-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Ship Operator API - other API from Portbase — 5 operation(s) for ship operator api - other.
  name: Portbase Ship Operator API - other API
  phrasing_intents:
  - id: cancelPax
    intent: Cancel crew and passenger lists
    question: Can I cancel all crew and passenger lists for a visit?
  - id: declarePax
    intent: Declare crew and passenger lists
    question: How do I declare the crew and passenger list for a visit?
  - id: declareSecurity
    intent: Declare security information
    question: How do I declare security information for a visit?
  - id: declareShipStores
    intent: Declare ship's stores
    question: How do I declare the ship's stores for a visit?
  - id: declareWaste
    intent: Declare waste
    question: How do I declare waste for a visit?
  phrasing_ops: 5
  slug: portbase-ship-operator-api-other-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: This api can be used for settling the terminal planning with the stevedores. <br>The happy flow consists preferably of the next steps:<ul> <li>declare terminal plannings</li> <li>update terminal plann
  name: Portbase Ship Operator API - terminal planning API
  phrasing_intents:
  - id: approveTerminalPlanning
    intent: Approve a terminal planning proposal
    question: How do I approve a terminal planning proposal for a visit?
  - id: declareTerminalPlannings
    intent: Declare terminal planning for a visit
    question: How do I declare terminal planning for a vessel visit?
  - id: finishTerminalPlanning
    intent: Finish a visit's terminal planning cycle
    question: How do I close the planning cycle for a visit?
  - id: getVisit
    intent: Get a visit's terminal planning
    question: What terminal planning has been declared for a visit?
  - id: updateTerminalPlanning
    intent: Update a visit's terminal planning
    question: How do I change the ETA or terminal visits in a visit's planning?
  phrasing_ops: 5
  slug: portbase-ship-operator-api-terminal-planning-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Ship Operator API - visit API from Portbase — 6 operation(s) for ship operator api - visit.
  name: Portbase Ship Operator API - visit API
  phrasing_intents:
  - id: createVisit
    intent: Create a port visit without declaring it
    question: How do I record a vessel's visit to a port without sending it to customs yet?
  - id: declareVisit
    intent: Declare a visit to port authority and customs
    question: How do I submit a port visit declaration to customs?
  - id: getVisit_1
    intent: Get a version of a declared visit
    question: How do I see an earlier version of a visit I declared?
  - id: saveVisit
    intent: Save a visit before declaring it
    question: How do I save a visit I'm still preparing?
  - id: updatePreviousAndNextPorts
    intent: Change a visit's previous and next ports
    question: Can I change a visit's previous and next ports without re-declaring it?
  - id: updateVisit
    intent: Update a declared visit
    question: How do I change a visit that has already been declared?
  - id: cancelVisit
    intent: Cancel a visit
    question: How do I cancel a visit I no longer need?
  phrasing_ops: 7
  slug: portbase-ship-operator-api-visit-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Ship to Shore API API from Portbase — 2 operation(s) for ship to shore api.
  name: Portbase Ship to Shore API
  phrasing_intents:
  - id: cancel
    intent: Cancel submitted port clearance data
    question: Can I cancel port clearance data I already submitted?
  - id: submit
    intent: Submit a vessel's port clearance data
    question: How do I submit a vessel's port clearance data for a port visit?
  phrasing_ops: 2
  slug: portbase-ship-to-shore-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Terminal API API from Portbase — 1 operation(s) for terminal api.
  name: Portbase Terminal API
  phrasing_intents:
  - id: acceptVisit_1
    intent: Register actual discharge weights for bulk consignments
    question: How do I record the actual discharged weight for a bulk cargo visit?
  phrasing_ops: 1
  slug: portbase-terminal-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Api defining the operations a terminal can do for handlings. Basically these operations supply feedback to the declarant about the status of the handling.
  name: Portbase Terminal API - handlings API
  phrasing_intents:
  - id: _01_acceptHandling
    intent: Accept or reject a container handling
    question: How do I tell the terminal a container handling is accepted or blocked?
  - id: _02_rejectHandling
    intent: Reject a container handling
    question: How do I reject a container handling the terminal won't accept?
  - id: _03_completeHandling
    intent: Mark a container handling as completed
    question: How do I notify the terminal a container handling is finished?
  - id: _04_completeExtraHandling
    intent: Register an extra loaded or discharged handling
    question: How do I record a container that was loaded or discharged without a pre-notification?
  - id: _05_getBookingNumber
    intent: Get a booking number for a handling
    question: What booking number was assigned to a container handling?
  - id: _06_acceptRoadHandling
    intent: Accept a road handling
    question: How do I accept a handling attached to a road transport vehicle?
  - id: _10_updateNotifications
    intent: Update notifications for a handling
    question: How do I change the notifications sent for a handling?
  phrasing_ops: 7
  slug: portbase-terminal-api-handlings-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: Api defining the operations a terminal can do to respond on visit requests from the declarant. The terminal supplies feedback if a visit is accepted and can be planned, rejected or completed.
  name: Portbase Terminal API - visits API
  phrasing_intents:
  - id: _01_acceptVisit_Post
    intent: Accept or plan a visit
    question: How do I accept a visit request from a terminal?
  - id: _02_acceptVisit_Patch
    intent: Update an accepted visit
    question: How do I change the planned visit data on a visit I already accepted?
  - id: _03_rejectVisit
    intent: Reject a visit request
    question: How do I reject a visit request from a terminal?
  - id: _04_processVisit
    intent: Acknowledge a visit request
    question: How do I acknowledge a visit request without accepting it?
  - id: _05_updateVisitStatus_Post
    intent: Update visit status without accepting
    question: How do I update a visit's status without accepting it?
  - id: _06_updateVisitStatus_Patch
    intent: Patch a visit's status without accepting
    question: How do I patch a visit's status without accepting it?
  - id: _07_completeVisit
    intent: Mark a visit as completed
    question: How do I mark a visit as completed?
  - id: _08_acceptVisitCancellation
    intent: Accept a visit cancellation
    question: How do I accept a visit cancellation request?
  phrasing_ops: 12
  slug: portbase-terminal-api-visits-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: This API can be used to receive **real-time** updates about the voyages, visits and (detached) handlings. To achieve these real-time updates the API uses a mechanism called 'long polling'. When you se
  name: Portbase Tracking API
  phrasing_intents:
  - id: _01_listen
    intent: Listen to voyage and detached handling updates
    question: How do I get real-time updates on voyages and detached container handling?
  - id: _03_updatePosition
    intent: Report a processed message batch
    question: How do I stop receiving messages I already processed?
  - id: _04_resetPosition
    intent: Reset a tracker's position
    question: Can I move a client tracker back to an earlier message?
  - id: _05_disconnectClient
    intent: Disconnect a tracking client
    question: How do I disconnect a tracking client so others can take its segments?
  - id: _06_listen
    intent: Listen to shipment updates
    question: How do I get real-time updates on container shipments?
  - id: _07_listenAll
    intent: Listen to all updates
    question: How do I get real-time updates on shipments, voyages and detached handling together?
  - id: _09_listenRoadVoyages
    intent: Listen to road voyage updates
    question: How do I get real-time updates on road voyages?
  phrasing_ops: 7
  slug: portbase-tracking-api-api
- baseURL: https://api.portbase.com/hcn
  baseurl_source: contract
  description: The Traction Supplier API API from Portbase — 1 operation(s) for traction supplier api.
  name: Portbase Traction Supplier API
  phrasing_intents:
  - id: _01_updateTransportVisitStatus
    intent: Update a rail visit's transport status
    question: How do I mark a rail visit as loaded or delivered?
  phrasing_ops: 1
  slug: portbase-traction-supplier-api-api
- baseURL: https://api.portbase.com/portvisit
  baseurl_source: contract
  description: The Waste Collector API API from Portbase — 4 operation(s) for waste collector api.
  name: Portbase Waste Collector API
  phrasing_intents:
  - id: cancelWasteCollection
    intent: Cancel a registered waste collection
    question: Can I cancel a waste collection that has already been registered?
  - id: completeWasteCollection
    intent: Record the actual times for a waste collection
    question: How do I mark a waste collection as completed with its real start and end times?
  - id: registerWasteCollection
    intent: Register a waste collection
    question: How do I register a waste collection for a vessel visit?
  - id: submitFinancialsForWasteCollection
    intent: Submit financial data for a waste collection
    question: How do I submit the financials for a waste collection?
  phrasing_ops: 4
  slug: portbase-waste-collector-api-api
- baseURL: https://api.cargo-controller.pcs.portbase.com
  baseurl_source: contract
  description: The Webhook Events API from Portbase — 0 operation(s) for webhook events.
  name: Portbase Webhook Events API
  slug: portbase-webhook-events-api
artifact_total: 71
asyncapis:
- description: ''
  name: Portbase Webhooks
  slug: portbase-webhooks
common:
- group: other
  href: https://artifacts.apis.io/portbase/capabilities/portbase-capability-edges.yml
  title: Portbase Business Capability Map
  type: CapabilityMap
  url: capabilities/portbase-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/portbase/well-known/portbase-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portbase-status-security.txt
- group: auth
  href: https://artifacts.apis.io/portbase/well-known/portbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portbase-security.txt
- group: auth
  href: https://artifacts.apis.io/portbase/well-known/portbase-portbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portbase-portbase-security.txt
- group: build
  href: https://artifacts.apis.io/portbase/integrations/portbase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/portbase-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/portbase/agentic-access/portbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portbase-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/portbase/rules/portbase-rules.yml
  title: ''
  type: Spectral
  url: rules/portbase-rules.yml
- group: design
  href: https://artifacts.apis.io/portbase/json-ld/portbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/portbase/vocabulary/portbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portbase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portbase/asyncapi/portbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/portbase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/portbase/data-model/portbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portbase-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portbase/changelog/portbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/portbase/conventions/portbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/portbase-conventions.yml
- group: auth
  href: https://artifacts.apis.io/portbase/security/portbase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/portbase-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/portbase/lifecycle/portbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/portbase-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/portbase/errors/portbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portbase/conformance/portbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/portbase/overlays/portbase-cargo-controller-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/portbase-cargo-controller-export-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/portbase/well-known/portbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/portbase/hosts/portbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/portbase/vendors/portbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portbase-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.portbase.com/en/news/interview-goreefers/
- group: auth
  href: https://artifacts.apis.io/portbase/authentication/portbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portbase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.portbase.com/en/
- group: auth
  href: https://artifacts.apis.io/portbase/security/portbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/portbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/portbase/security/portbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portbase-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.portbase.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.portbase.com/en/community-solutions/getting-started-with-portbase/system-links/
- group: operate
  title: ''
  type: Support
  url: https://support.portbase.com/hc/en-gb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.portbase.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.portbase.com/en/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.portbase.com/en/news-knowledge/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.portbase.com/en/community-solutions/costs/
- group: start
  title: ''
  type: SignUp
  url: https://www.portbase.com/en/register/
- group: start
  title: ''
  type: Login
  url: https://login.pcs.portbase.com/?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portbase.com/en/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portbase.com/en/privacy-statement/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portbase
- group: operate
  title: ''
  type: Contact
  url: https://www.portbase.com/en/contact/
- group: other
  href: https://artifacts.apis.io/portbase/privacy/portbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/portbase-privacy-policy.yml
created: '2026-10-18'
description: Portbase is the Port Community System (PCS) organisation of the Port of Rotterdam Authority and the Port of Amsterdam, digitally connecting the Dutch port community - terminals, shipping companies, transporters, forwarders and government - so that goods and data flows through the Dutch ports and connected chains run efficiently, sustainably and securely. It offers web services and system interfaces (APIs, AS2, sFTP, SMTP and webhooks) for services such as Cargo Controller Import/Export, notifications and cargo declarations, documented in its support centre.
finops:
- has_sources: true
  method: derived
  name: Portbase Finops
  primary_unit: ''
  service_category: ''
  slug: portbase-finops
  template: true
image: https://www.portbase.com/wp-content/uploads/2024/04/20180206-_H4A8907-1-scaled.jpg
json_schemas:
- name: ApiOrganisationBL
  property_count: 8
  slug: portbase-api-organisation-bl
- name: BatchTrackRequest
  property_count: 1
  slug: portbase-batch-track-request
- name: BookingDossier
  property_count: 6
  slug: portbase-booking-dossier
- name: InputCommercialReleaseData
  property_count: 13
  slug: portbase-com-portbase-bezoekschip-common-api-commercialrelease-input-input-commercial-release-data
- name: BezoekschipOrganisation
  property_count: 19
  slug: portbase-com-portbase-bezoekschip-common-api-common-authentication-bezoekschip-organisation
- name: GetAnyUpdates
  property_count: 7
  slug: portbase-com-portbase-bezoekschip-common-api-common-get-any-updates
- name: Visit
  property_count: 22
  slug: portbase-com-portbase-bezoekschip-common-api-external-visit-api-visit
- name: GetVisitUpdates
  property_count: 5
  slug: portbase-com-portbase-bezoekschip-common-api-visit-get-visit-updates
- name: ContainerListItem
  property_count: 17
  slug: portbase-container-list-item
- name: EquipmentCreateRequest
  property_count: 14
  slug: portbase-equipment-create-request
- name: EquipmentUpdateRequest
  property_count: 14
  slug: portbase-equipment-update-request
- name: GetHinterlandUpdates
  property_count: 5
  slug: portbase-get-hinterland-updates
- name: GetRoadVoyageUpdates
  property_count: 5
  slug: portbase-get-road-voyage-updates
- name: ImportConsignment
  property_count: 10
  slug: portbase-import-consignment
- name: Shipment
  property_count: 6
  slug: portbase-shipment
- name: SubscribeDto
  property_count: 3
  slug: portbase-subscribe-dto
- name: SubscriptionId
  property_count: 1
  slug: portbase-subscription-id
- name: Terminal
  property_count: 24
  slug: portbase-terminal
- name: TrackResponse
  property_count: 3
  slug: portbase-track-response
- name: TransferRequest
  property_count: 3
  slug: portbase-transfer-request
jsonld:
- class_count: 120
  name: Portbase Context
  property_count: 295
  slug: portbase-context
layout: provider
modified: '2026-10-18'
name: Portbase
nav: Providers
network: true
overview: 'Portbase publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Bookings API, Cargo Controller Import API, Commercial Release API, and 29 more. Tagged areas include Company, Port Community System, Logistics, Maritime, and Shipping.


  The Portbase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Portbase''s developer surface includes changelog, authentication, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Portbase Plans Pricing
  plan_count: 0
  slug: portbase-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Portbase Rate Limits
  slug: portbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Portbase API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 15
  slug: portbase-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 6.3
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/portbase/portbase-2026-11-03T141413.png
security:
- kind: authentication
  name: Portbase Authentication
  slug: portbase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Portbase Domain Security
  slug: portbase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Portbase Vulnerability Disclosure
  slug: portbase-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 9
skills:
- name: portbase-bookings-subscribe-and-retrieve
  slug: portbase-bookings-subscribe-and-retrieve
  url: https://artifacts.apis.io/portbase/skills/portbase-bookings-subscribe-and-retrieve.md
- name: declare-a-barge-voyage
  slug: portbase-declare-a-barge-voyage
  url: https://artifacts.apis.io/portbase/skills/portbase-declare-a-barge-voyage.md
- name: declare-a-vessel-visit
  slug: portbase-declare-a-vessel-visit
  url: https://artifacts.apis.io/portbase/skills/portbase-declare-a-vessel-visit.md
- name: file-a-bill-of-lading-consignment
  slug: portbase-file-a-bill-of-lading-consignment
  url: https://artifacts.apis.io/portbase/skills/portbase-file-a-bill-of-lading-consignment.md
- name: portbase-forward-shipment
  slug: portbase-forward-shipment
  url: https://artifacts.apis.io/portbase/skills/portbase-forward-shipment.md
- name: prenotify-a-road-container-visit
  slug: portbase-prenotify-a-road-container-visit
  url: https://artifacts.apis.io/portbase/skills/portbase-prenotify-a-road-container-visit.md
- name: subscribe-to-an-export-booking
  slug: portbase-subscribe-to-an-export-booking
  url: https://artifacts.apis.io/portbase/skills/portbase-subscribe-to-an-export-booking.md
- name: track-bills-of-lading-for-import
  slug: portbase-track-bills-of-lading-for-import
  url: https://artifacts.apis.io/portbase/skills/portbase-track-bills-of-lading-for-import.md
- name: portbase-track-cargo-import
  slug: portbase-track-cargo-import
  url: https://artifacts.apis.io/portbase/skills/portbase-track-cargo-import.md
slug: portbase
tags:
- Company
- Port Community System
- Logistics
- Maritime
- Shipping
- Supply Chain
- Customs
- Netherlands
website: https://www.portbase.com/en/
---
