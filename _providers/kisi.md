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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 13
  name: KISI Agentic Access
  operation_count: 227
  slug: kisi-agentic-access
  summary_line: 227 operations · 138 acting · 13 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Calendars API from KISI — 1 operation(s) for calendars.
  name: KISI Calendars API
  phrasing_intents:
  - id: fetchSummary
    intent: Summarize a scheduleable's access schedule
    question: What does a door's access schedule look like for a given time window?
  phrasing_ops: 1
  slug: kisi-calendars-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Cameras API from KISI — 3 operation(s) for cameras.
  name: KISI Cameras API
  phrasing_intents:
  - id: fetchCameras
    intent: List cameras
    question: Which cameras are installed at a place?
  - id: createCamera
    intent: Add a camera
    question: How do I add a camera to a place?
  - id: fetchCamera
    intent: Get a camera
    question: What are the details of one camera?
  - id: updateCamera
    intent: Update a camera
    question: Can I rename or reconfigure an existing camera?
  - id: deleteCamera
    intent: Remove a camera
    question: How do I remove a camera?
  - id: fetchVideoLink
    intent: Get a camera's video stream link
    question: Can I get a live video link for a camera?
  phrasing_ops: 6
  slug: kisi-cameras-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Card assignments API from KISI — 5 operation(s) for card assignments.
  name: KISI Card assignments API
  phrasing_intents:
  - id: fetchCardAssignments
    intent: List card assignments
    question: Which access cards are assigned to a user or guest?
  - id: createCardAssignment
    intent: Assign a card to a user or guest
    question: How do I give someone an access card?
  - id: fetchCardAssignment
    intent: Get a card assignment
    question: What are the details of one card assignment?
  - id: updateCardAssignment
    intent: Update a card assignment
    question: Can I change the status of an existing card assignment?
  - id: deleteCardAssignment
    intent: Revoke a card assignment
    question: How do I take away someone's access card?
  - id: activateCardAssignment
    intent: Activate a card assignment
    question: How do I turn on an assigned card?
  - id: deactivateCardAssignment
    intent: Deactivate a card assignment
    question: How do I disable an assigned card?
  - id: activateCardAssignmentWithActivationToken
    intent: Activate a card assignment with a token
    question: Can I activate a card assignment using its activation token?
  phrasing_ops: 8
  slug: kisi-card-assignments-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Cards API from KISI — 7 operation(s) for cards.
  name: KISI Cards API
  phrasing_intents:
  - id: fetchCards
    intent: List access cards
    question: Which access cards are assigned to a user?
  - id: createCard
    intent: Create an access card
    question: How do I issue a new access card?
  - id: fetchCard
    intent: Get an access card
    question: What is the status of a specific card?
  - id: deleteCard
    intent: Delete an access card
    question: How do I permanently remove an access card?
  - id: updateCard
    intent: Update an access card
    question: Can I change a card's details after it is created?
  - id: assignCard
    intent: Assign a card to a user
    question: How do I give a card to a user?
  - id: deassignCard
    intent: Remove a card from a user
    question: Can I take a card away from a user?
  - id: activateCard
    intent: Activate an assigned card
    question: How do I turn on an assigned card?
  phrasing_ops: 10
  slug: kisi-cards-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Input Connections API from KISI — 2 operation(s) for controller input connections.
  name: KISI Controller Input Connections API
  phrasing_intents:
  - id: fetchControllerInputConnections
    intent: List input connections on a controller
    question: Which inputs are connected to a door controller?
  - id: createControllerInputConnection
    intent: Connect an input to a controller
    question: How do I connect a door sensor to a controller?
  - id: fetchControllerInputConnection
    intent: Get one input connection
    question: What are the settings of a specific input connection?
  - id: updateControllerInputConnection
    intent: Change an input connection
    question: Can I change the settings of an existing input connection?
  - id: deleteControllerInputConnection
    intent: Disconnect an input from a controller
    question: How do I disconnect a sensor from a controller?
  phrasing_ops: 5
  slug: kisi-controller-input-connections-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Inputs API from KISI — 1 operation(s) for controller inputs.
  name: KISI Controller Inputs API
  phrasing_intents:
  - id: fetchControllerInputs
    intent: List inputs on a controller
    question: What inputs are configured on a Kisi access control controller?
  phrasing_ops: 1
  slug: kisi-controller-inputs-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Relay Connections API from KISI — 2 operation(s) for controller relay connections.
  name: KISI Controller Relay Connections API
  phrasing_intents:
  - id: fetchControllerRelayConnections
    intent: List relay connections on a controller
    question: Which relays are connected to a door controller?
  - id: createControllerRelayConnection
    intent: Connect a relay to a controller
    question: How do I wire a new relay to a door controller?
  - id: fetchControllerRelayConnection
    intent: Get one relay connection
    question: What are the settings of a specific relay connection?
  - id: updateControllerRelayConnection
    intent: Change a relay connection's settings
    question: Can I change the settings of an existing relay connection?
  - id: deleteControllerRelayConnection
    intent: Disconnect a relay from a controller
    question: How do I remove a relay from a door controller?
  phrasing_ops: 5
  slug: kisi-controller-relay-connections-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Relays API from KISI — 1 operation(s) for controller relays.
  name: KISI Controller Relays API
  phrasing_intents:
  - id: fetchControllerRelays
    intent: List relays on a controller
    question: Which relays are attached to a Kisi access controller?
  phrasing_ops: 1
  slug: kisi-controller-relays-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Wiegand Connections API from KISI — 2 operation(s) for controller wiegand connections.
  name: KISI Controller Wiegand Connections API
  phrasing_intents:
  - id: fetchControllerWiegandConnections
    intent: List Wiegand connections on a controller
    question: Which Wiegand connections are attached to a door controller?
  - id: createControllerWiegandConnection
    intent: Connect a Wiegand reader to a controller
    question: How do I wire a Wiegand reader to a door controller?
  - id: fetchControllerWiegandConnection
    intent: Get one Wiegand connection
    question: What are the settings of a single Wiegand connection?
  - id: deleteControllerWiegandConnection
    intent: Remove a Wiegand connection from a controller
    question: How do I disconnect a Wiegand reader from a controller?
  - id: updateControllerWiegandConnection
    intent: Update a Wiegand connection
    question: Can I change the settings of an existing Wiegand connection?
  phrasing_ops: 5
  slug: kisi-controller-wiegand-connections-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controller Wiegands API from KISI — 1 operation(s) for controller wiegands.
  name: KISI Controller Wiegands API
  phrasing_intents:
  - id: fetchControllerWiegands
    intent: List Wiegand readers on a controller
    question: Which Wiegand readers are attached to a Kisi controller?
  phrasing_ops: 1
  slug: kisi-controller-wiegands-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Controllers API from KISI — 5 operation(s) for controllers.
  name: KISI Controllers API
  phrasing_intents:
  - id: fetchControllers
    intent: List access controllers
    question: Which Kisi access controllers are assigned to a place?
  - id: assignController
    intent: Assign a controller by token
    question: How do I assign a new access controller to a place?
  - id: deassignController
    intent: Deassign a controller
    question: How do I unassign an access controller from a place?
  - id: rebootController
    intent: Reboot an access controller
    question: Can I reboot an access controller remotely?
  - id: fetchController
    intent: Get an access controller
    question: What are the details of one access controller?
  - id: updateController
    intent: Update an access controller
    question: Can I rename an access controller?
  phrasing_ops: 6
  slug: kisi-controllers-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The CSV card imports API from KISI — 2 operation(s) for csv card imports.
  name: KISI CSV card imports API
  phrasing_intents:
  - id: createCsvCardImport
    intent: Import a CSV of cards
    question: How do I bulk import cards from a CSV file?
  - id: fetchCsvCardImport
    intent: Check a CSV card import
    question: Has my CSV card import finished?
  phrasing_ops: 2
  slug: kisi-csv-card-imports-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The CSV user imports API from KISI — 2 operation(s) for csv user imports.
  name: KISI CSV user imports API
  phrasing_intents:
  - id: createCsvUserImport
    intent: Import users from a CSV file
    question: How do I bulk import users from a CSV into Kisi?
  - id: fetchCsvUserImport
    intent: Check a CSV user import
    question: Has my CSV user import finished?
  phrasing_ops: 2
  slug: kisi-csv-user-imports-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Elevator stops API from KISI — 4 operation(s) for elevator stops.
  name: KISI Elevator stops API
  phrasing_intents:
  - id: fetchElevatorStops
    intent: List elevator stops
    question: Which floors can an elevator stop at in a place?
  - id: createElevatorStop
    intent: Add an elevator stop
    question: How do I add a stop to an elevator?
  - id: fetchElevatorStop
    intent: Get an elevator stop
    question: What floor and elevator does a stop belong to?
  - id: updateElevatorStop
    intent: Update an elevator stop
    question: Can I change the floor or elevator of an existing stop?
  - id: deleteElevatorStop
    intent: Delete an elevator stop
    question: How do I remove a stop from an elevator?
  - id: lockDownElevatorStop
    intent: Lock down an elevator stop
    question: How do I lock an elevator stop so it can't be used?
  - id: cancelElevatorStopLockdown
    intent: Cancel a locked-down elevator stop
    question: How do I unlock a stop I locked down?
  phrasing_ops: 7
  slug: kisi-elevator-stops-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Elevators API from KISI — 2 operation(s) for elevators.
  name: KISI Elevators API
  phrasing_intents:
  - id: fetchElevators
    intent: List elevators
    question: Which elevators are installed in a place?
  - id: createElevator
    intent: Add an elevator
    question: How do I add a new elevator?
  - id: fetchElevator
    intent: Get an elevator
    question: What are the details of one elevator?
  - id: updateElevator
    intent: Update an elevator
    question: Can I rename an existing elevator?
  - id: deleteElevator
    intent: Delete an elevator
    question: How do I remove an elevator?
  phrasing_ops: 5
  slug: kisi-elevators-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Event sets API from KISI — 2 operation(s) for event sets.
  name: KISI Event sets API
  phrasing_intents:
  - id: createEventSet
    intent: Create an event set for pagination
    question: How do I create a set of events I can paginate through later?
  - id: fetchEventSet
    intent: Fetch an event set
    question: How do I check whether an event set has finished processing?
  phrasing_ops: 2
  slug: kisi-event-sets-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Events API from KISI — 2 operation(s) for events.
  name: KISI Events API
  phrasing_intents:
  - id: fetchEventMetadata
    intent: Get metadata about events
    question: What does the events API return for each event?
  - id: fetchEventTypes
    intent: List event types
    question: Which event types can I filter events by?
  phrasing_ops: 2
  slug: kisi-events-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Floors API from KISI — 2 operation(s) for floors.
  name: KISI Floors API
  phrasing_intents:
  - id: fetchFloors
    intent: List the floors in a place
    question: What floors are set up in a place?
  - id: createFloor
    intent: Create a floor
    question: How do I add a new floor to the access system?
  - id: fetchFloor
    intent: Get a floor
    question: How do I look up one floor by ID?
  - id: updateFloor
    intent: Update a floor
    question: Can I rename or reorder an existing floor?
  phrasing_ops: 4
  slug: kisi-floors-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Group elevator stops API from KISI — 2 operation(s) for group elevator stops.
  name: KISI Group elevator stops API
  phrasing_intents:
  - id: fetchGroupElevatorStops
    intent: List a group's elevator stops
    question: Which elevator stops are configured for a group?
  - id: createGroupElevatorStop
    intent: Add an elevator stop to a group
    question: How do I add an elevator stop to a group?
  - id: fetchGroupElevatorStop
    intent: Get one elevator stop
    question: What are the details of a single elevator stop?
  - id: deleteGroupElevatorStop
    intent: Delete an elevator stop
    question: How do I remove an elevator stop from a group?
  phrasing_ops: 4
  slug: kisi-group-elevator-stops-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Group links API from KISI — 2 operation(s) for group links.
  name: KISI Group links API
  phrasing_intents:
  - id: fetchGroup_links
    intent: List group links
    question: Which group links exist for a group?
  - id: createGroupLink
    intent: Create a group link
    question: How do I create a group link for a group?
  - id: deleteGroupLink
    intent: Delete a group link
    question: How do I remove a group link?
  phrasing_ops: 3
  slug: kisi-group-links-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Group locks API from KISI — 2 operation(s) for group locks.
  name: KISI Group locks API
  phrasing_intents:
  - id: fetchGroupLocks
    intent: List locks in a group
    question: Which locks are in a particular group?
  - id: createGroupLock
    intent: Add a lock to a group
    question: How do I add a lock to a group?
  - id: fetchGroupLock
    intent: Get a group lock
    question: What are the details of one lock in a group?
  - id: deleteGroupLock
    intent: Remove a lock from a group
    question: How do I remove a lock from a group?
  phrasing_ops: 4
  slug: kisi-group-locks-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Group terminals API from KISI — 2 operation(s) for group terminals.
  name: KISI Group terminals API
  phrasing_intents:
  - id: fetchGroupTerminals
    intent: List a group's terminals
    question: Which terminals are assigned to a security group?
  - id: createGroupTerminal
    intent: Assign a terminal to a group
    question: How do I assign a terminal to a security group?
  - id: fetchGroupTerminal
    intent: Get one group terminal
    question: What are the details of a single terminal in a group?
  - id: deleteGroupTerminal
    intent: Remove a terminal from a group
    question: How do I take a terminal out of a security group?
  phrasing_ops: 4
  slug: kisi-group-terminals-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Group zones API from KISI — 2 operation(s) for group zones.
  name: KISI Group zones API
  phrasing_intents:
  - id: fetchGroupZones
    intent: List zones assigned to a group
    question: Which zones are assigned to a particular access group?
  - id: createGroupZone
    intent: Assign a zone to an access group
    question: How do I give an access group a zone?
  - id: fetchGroupZone
    intent: Get an assigned zone
    question: What zone is assigned to a group?
  - id: deleteGroupZone
    intent: Remove a zone from a group
    question: How do I take a zone away from an access group?
  phrasing_ops: 4
  slug: kisi-group-zones-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Groups API from KISI — 2 operation(s) for groups.
  name: KISI Groups API
  phrasing_intents:
  - id: fetchGroups
    intent: List access groups
    question: Which access groups exist in my Kisi account?
  - id: createGroup
    intent: Create an access group
    question: How do I create a new access group?
  - id: fetchGroup
    intent: Get an access group
    question: What are the details of one access group?
  - id: updateGroup
    intent: Update an access group
    question: Can I rename an existing access group?
  - id: deleteGroup
    intent: Delete an access group
    question: How do I remove an access group?
  phrasing_ops: 5
  slug: kisi-groups-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Guests API from KISI — 2 operation(s) for guests.
  name: KISI Guests API
  phrasing_intents:
  - id: fetchGuests
    intent: List guests
    question: Who are the guests registered in Kisi?
  - id: createGuest
    intent: Add a guest
    question: How do I add a new guest to Kisi?
  - id: fetchGuest
    intent: Get a guest
    question: How do I look up one guest by ID?
  - id: deleteGuest
    intent: Delete a guest
    question: How do I remove a guest from Kisi?
  phrasing_ops: 4
  slug: kisi-guests-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Holiday calendars API from KISI — 2 operation(s) for holiday calendars.
  name: KISI Holiday calendars API
  phrasing_intents:
  - id: fetchHolidays
    intent: Get holidays for a region
    question: What public holidays are observed in a region?
  - id: fetchRegions
    intent: List holiday regions
    question: Which regions have holiday calendars?
  phrasing_ops: 2
  slug: kisi-holiday-calendars-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Integrations API from KISI — 2 operation(s) for integrations.
  name: KISI Integrations API
  phrasing_intents:
  - id: fetchIntegrations
    intent: List integrations
    question: Which integrations are set up for my place?
  - id: createIntegration
    intent: Connect a third-party service
    question: How do I link a new integration to Kisi?
  - id: fetchIntegration
    intent: Get an integration
    question: What are the settings of one integration?
  - id: updateIntegration
    intent: Update an integration
    question: Can I change the settings of an existing integration?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I remove an integration?
  phrasing_ops: 5
  slug: kisi-integrations-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Invites API from KISI — 1 operation(s) for invites.
  name: KISI Invites API
  phrasing_intents:
  - id: createInvite
    intent: Create a guest invite
    question: How do I send a guest a one-time access invite to our building?
  phrasing_ops: 1
  slug: kisi-invites-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Locks API from KISI — 9 operation(s) for locks.
  name: KISI Locks API
  phrasing_intents:
  - id: fetchLocks
    intent: List locks
    question: Which locks are online and unlocked?
  - id: createLock
    intent: Create a lock
    question: How do I add a new smart lock to Kisi?
  - id: fetchLock
    intent: Get a lock
    question: What is the current state of one lock?
  - id: updateLock
    intent: Update a lock
    question: Can I change the settings of an existing lock?
  - id: deleteLock
    intent: Delete a lock
    question: How do I remove a smart lock from Kisi?
  - id: firstToArriveLock
    intent: Activate first to arrive side effects
    question: How do I turn on the side effects that make the first person to arrive unlock the door?
  - id: lastToLeaveLock
    intent: Reset first to arrive and disable scheduled unlock
    question: How do I reset the first-to-arrive side effects on a lock?
  - id: unlockLock
    intent: Unlock a lock
    question: How do I unlock a smart lock remotely?
  phrasing_ops: 12
  slug: kisi-locks-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Logins API from KISI — 7 operation(s) for logins.
  name: KISI Logins API
  phrasing_intents:
  - id: fetchLogins
    intent: List login keys
    question: Which API keys and device logins do I have?
  - id: createLogin
    intent: Create an API key
    question: How do I generate an API key for a user?
  - id: deleteLogin
    intent: Delete a login key
    question: How do I revoke an API key?
  - id: promoteLogin
    intent: Make a login the primary one
    question: How do I make a login the primary one?
  - id: resolveLogin
    intent: Resolve a provisional login
    question: How do I turn a provisional login into a real one?
  - id: fetchCurrentLogin
    intent: Get my current login
    question: Which login am I currently using?
  - id: updateCurrentLogin
    intent: Update my current login
    question: How do I change the details of my current login?
  - id: deleteCurrentLogin
    intent: Revoke my current login
    question: How do I revoke the login I am currently using?
  phrasing_ops: 10
  slug: kisi-logins-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Members API from KISI — 2 operation(s) for members.
  name: KISI Members API
  phrasing_intents:
  - id: fetchMembers
    intent: List access members
    question: Which people have access to a given place?
  - id: createMember
    intent: Add a new access member
    question: How do I add a new person to the access list?
  - id: fetchMember
    intent: Get an access member
    question: What details are stored for one member?
  - id: updateMember
    intent: Update an access member
    question: Can I change a member's details?
  - id: deleteMember
    intent: Remove an access member
    question: How do I revoke someone's access?
  phrasing_ops: 5
  slug: kisi-members-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Organizations API from KISI — 13 operation(s) for organizations.
  name: KISI Organizations API
  phrasing_intents:
  - id: fetchOrganizations
    intent: List organizations I can access
    question: Which organizations can I see in Kisi?
  - id: fetchPublicOrganization
    intent: Look up an organization by its domain
    question: How do I find an organization when I only know its domain name?
  - id: findOrganizations
    intent: Find organizations tied to my email
    question: How do I find all the organizations my email is linked to?
  - id: fetchCurrentOrganization
    intent: Get the organization I'm signed in to
    question: Which organization am I currently using?
  - id: updateCurrentOrganization
    intent: Update my current organization
    question: How do I change the settings of the organization I'm signed in to?
  - id: fetchCurrentOrganizationSettings
    intent: Get settings of my current organization
    question: What settings are configured on the organization I'm signed in to?
  - id: fetchCurrentOrganizationDashboard
    intent: Get the dashboard of my current organization
    question: What does the dashboard of my current organization show?
  - id: generateNextCertificate
    intent: Generate the next certificate for my organization
    question: How do I generate the next certificate for my organization?
  phrasing_ops: 14
  slug: kisi-organizations-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Places API from KISI — 6 operation(s) for places.
  name: KISI Places API
  phrasing_intents:
  - id: fetchPlaces
    intent: List places
    question: Which places do I have set up in Kisi?
  - id: createPlace
    intent: Create a place
    question: How do I add a new place to Kisi?
  - id: fetchPlace
    intent: Get a place
    question: What are the details of one place?
  - id: updatePlace
    intent: Update a place
    question: Can I rename or reconfigure an existing place?
  - id: deletePlace
    intent: Delete a place
    question: How do I remove a place I no longer use?
  - id: lockDownPlace
    intent: Lock down a place
    question: How do I lock down a place so no one can access it?
  - id: cancelPlaceLockdown
    intent: Cancel a place lockdown
    question: How do I undo the lockdown of a place?
  - id: favoritePlace
    intent: Favorite a place
    question: How do I mark a place as a favorite?
  phrasing_ops: 9
  slug: kisi-places-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Presences API from KISI — 1 operation(s) for presences.
  name: KISI Presences API
  phrasing_intents:
  - id: fetchPresences
    intent: Get user presence at a place on a date
    question: Who was present at a place on a given day?
  phrasing_ops: 1
  slug: kisi-presences-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Readers API from KISI — 6 operation(s) for readers.
  name: KISI Readers API
  phrasing_intents:
  - id: fetchReaders
    intent: List readers
    question: Which readers are installed at a place?
  - id: assignReader
    intent: Assign a reader by its token
    question: How do I pair a new reader to a lock using its token?
  - id: deassignReader
    intent: Unassign a reader
    question: How do I unassign a reader from a lock?
  - id: resetTamperedState
    intent: Reset a reader's tampered state
    question: How do I clear the tamper alarm on a reader?
  - id: rebootReader
    intent: Reboot a reader
    question: How do I reboot a reader remotely?
  - id: fetchReader
    intent: Get a reader
    question: What model and status is a specific reader?
  - id: updateReader
    intent: Update a reader
    question: How do I rename a reader?
  phrasing_ops: 7
  slug: kisi-readers-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Reports API from KISI — 3 operation(s) for reports.
  name: KISI Reports API
  phrasing_intents:
  - id: fetchReports
    intent: List reports
    question: Which reports have been created in Kisi?
  - id: createReport
    intent: Create a report
    question: How do I create a new report?
  - id: fetchReport
    intent: Get a report
    question: What are the details of one report?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report?
  - id: downloadReport
    intent: Get a download URL for a report
    question: How do I download a report?
  phrasing_ops: 5
  slug: kisi-reports-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Role assignments API from KISI — 2 operation(s) for role assignments.
  name: KISI Role assignments API
  phrasing_intents:
  - id: fetchRoleAssignments
    intent: List role assignments
    question: Which users have a given role at a place?
  - id: createRoleAssignment
    intent: Assign a role to a user
    question: How do I give a user a role at a place?
  - id: fetchRoleAssignment
    intent: Get a role assignment
    question: What role and scope does a specific assignment have?
  - id: updateRoleAssignment
    intent: Change a role assignment
    question: Can I change the scope of an existing role assignment?
  - id: deleteRoleAssignment
    intent: Revoke a role assignment
    question: How do I take a role away from a user?
  phrasing_ops: 5
  slug: kisi-role-assignments-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Roles API from KISI — 2 operation(s) for roles.
  name: KISI Roles API
  phrasing_intents:
  - id: fetchRoles
    intent: List access roles
    question: What access roles are defined in Kisi?
  - id: fetchRole
    intent: Get an access role
    question: How do I look up one role by ID?
  phrasing_ops: 2
  slug: kisi-roles-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Scheduled reports API from KISI — 2 operation(s) for scheduled reports.
  name: KISI Scheduled reports API
  phrasing_intents:
  - id: fetchScheduledReports
    intent: List scheduled reports
    question: Which scheduled reports are set up in Kisi?
  - id: createScheduledReport
    intent: Create a scheduled report
    question: How do I schedule a report to run automatically?
  - id: fetchScheduledReport
    intent: Get a scheduled report
    question: What are the settings of one scheduled report?
  - id: updateScheduledReport
    intent: Update a scheduled report
    question: Can I change the schedule of an existing report?
  - id: deleteScheduledReport
    intent: Delete a scheduled report
    question: How do I stop a scheduled report from running?
  phrasing_ops: 5
  slug: kisi-scheduled-reports-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Schedules API from KISI — 2 operation(s) for schedules.
  name: KISI Schedules API
  phrasing_intents:
  - id: fetchSchedules
    intent: List time schedules
    question: Which schedules allow access to a door during certain hours?
  - id: createSchedule
    intent: Create a time schedule
    question: How do I create a schedule that unlocks a door at certain times?
  - id: fetchSchedule
    intent: Get one schedule
    question: What times does a specific schedule cover?
  - id: updateSchedule
    intent: Update a schedule
    question: Can I change the times on an existing schedule?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I remove a schedule from a door?
  phrasing_ops: 5
  slug: kisi-schedules-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The SCRAM API from KISI — 1 operation(s) for scram.
  name: KISI SCRAM API
  phrasing_intents:
  - id: fetchOfflineCertificate
    intent: Get the current login's offline certificate
    question: How do I get the offline certificate for the login I'm currently using?
  phrasing_ops: 1
  slug: kisi-scram-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Shares API from KISI — 2 operation(s) for shares.
  name: KISI Shares API
  phrasing_intents:
  - id: fetchShares
    intent: List legacy shares (deprecated)
    question: Can I still list shares through the deprecated shares endpoint?
  - id: createShare
    intent: Create a legacy share (deprecated)
    question: Can I still create a share through the deprecated shares endpoint?
  - id: fetchShare
    intent: Get a legacy share (deprecated)
    question: Can I still fetch a single share through the deprecated shares endpoint?
  - id: updateShare
    intent: Update a legacy share (deprecated)
    question: Can I still update a share through the deprecated shares endpoint?
  - id: deleteShare
    intent: Delete a legacy share (deprecated)
    question: Can I still delete a share through the deprecated shares endpoint?
  phrasing_ops: 5
  slug: kisi-shares-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Signed upload URLs API from KISI — 1 operation(s) for signed upload urls.
  name: KISI Signed upload URLs API
  phrasing_intents:
  - id: createSignedUploadURL
    intent: Create a signed upload URL
    question: How do I get a temporary URL to upload a file to Kisi?
  phrasing_ops: 1
  slug: kisi-signed-upload-urls-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Team memberships API from KISI — 2 operation(s) for team memberships.
  name: KISI Team memberships API
  phrasing_intents:
  - id: fetchTeamMemberships
    intent: List team memberships
    question: Which members belong to which teams in Kisi?
  - id: createTeamMembership
    intent: Add a member to a team
    question: How do I add a person to a team?
  - id: fetchTeamMembership
    intent: Get a team membership
    question: What team and role does a specific membership record have?
  - id: deleteTeamMembership
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  phrasing_ops: 4
  slug: kisi-team-memberships-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Teams API from KISI — 2 operation(s) for teams.
  name: KISI Teams API
  phrasing_intents:
  - id: fetchTeams
    intent: List access teams
    question: Which access teams exist in my account?
  - id: createTeam
    intent: Create an access team
    question: How do I create a new access team?
  - id: fetchTeam
    intent: Get an access team
    question: What are the details of one access team?
  - id: updateTeam
    intent: Update an access team
    question: How do I rename an existing team?
  - id: deleteTeam
    intent: Delete an access team
    question: How do I remove an access team?
  phrasing_ops: 5
  slug: kisi-teams-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Terminals API from KISI — 3 operation(s) for terminals.
  name: KISI Terminals API
  phrasing_intents:
  - id: fetchTerminals
    intent: List terminals
    question: Which terminals are set up in my Kisi account?
  - id: createTerminal
    intent: Add a terminal
    question: How do I add a new terminal to a place?
  - id: fetchTerminal
    intent: Get a terminal
    question: What are the details of one terminal?
  - id: updateTerminal
    intent: Update a terminal
    question: How do I rename or reconfigure an existing terminal?
  - id: deleteTerminal
    intent: Delete a terminal
    question: How do I remove a terminal I no longer use?
  - id: triggerTerminal
    intent: Trigger a terminal
    question: How do I make a terminal ring or unlock remotely?
  phrasing_ops: 6
  slug: kisi-terminals-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Users API from KISI — 9 operation(s) for users.
  name: KISI Users API
  phrasing_intents:
  - id: fetchUsers
    intent: List users
    question: Which users have access to a particular place?
  - id: createUser
    intent: Create a user
    question: How do I add a new person to Kisi?
  - id: fetchUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user
    question: Can I change a user's name or email?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove someone from Kisi?
  - id: fetchCurrentUser
    intent: Get my own user profile
    question: What are my own user details?
  - id: updateCurrentUser
    intent: Update my own user
    question: Can I change my own name or email?
  - id: deleteCurrentUser
    intent: Delete my own user
    question: How do I delete my own Kisi account?
  phrasing_ops: 15
  slug: kisi-users-api
- baseURL: https://api.kisi.io
  baseurl_source: declared
  description: The Wireless locks API from KISI — 1 operation(s) for wireless locks.
  name: KISI Wireless locks API
  phrasing_intents:
  - id: fetchWirelessLocks
    intent: List wireless locks
    question: Which wireless locks are paired with a given gateway?
  phrasing_ops: 1
  slug: kisi-wireless-locks-api
artifact_total: 109
collections:
- collection_type: open
  name: Kisi Calendars API
  slug: open-kisi-calendars-api
- collection_type: open
  name: Kisi Calendars Cameras API
  slug: open-kisi-cameras-api
- collection_type: open
  name: Kisi Calendars Card assignments API
  slug: open-kisi-card-assignments-api
- collection_type: open
  name: Kisi Calendars Cards API
  slug: open-kisi-cards-api
- collection_type: open
  name: Kisi Calendars Controller Input Connections API
  slug: open-kisi-controller-input-connections-api
- collection_type: open
  name: Kisi Calendars Controller Inputs API
  slug: open-kisi-controller-inputs-api
- collection_type: open
  name: Kisi Calendars Controller Relay Connections API
  slug: open-kisi-controller-relay-connections-api
- collection_type: open
  name: Kisi Calendars Controller Relays API
  slug: open-kisi-controller-relays-api
- collection_type: open
  name: Kisi Calendars Controller Wiegand Connections API
  slug: open-kisi-controller-wiegand-connections-api
- collection_type: open
  name: Kisi Calendars Controller Wiegands API
  slug: open-kisi-controller-wiegands-api
- collection_type: open
  name: Kisi Calendars Controllers API
  slug: open-kisi-controllers-api
- collection_type: open
  name: Kisi Calendars CSV card imports API
  slug: open-kisi-csv-card-imports-api
- collection_type: open
  name: Kisi Calendars CSV user imports API
  slug: open-kisi-csv-user-imports-api
- collection_type: open
  name: Kisi Calendars Elevator stops API
  slug: open-kisi-elevator-stops-api
- collection_type: open
  name: Kisi Calendars Elevators API
  slug: open-kisi-elevators-api
- collection_type: open
  name: Kisi Calendars Event sets API
  slug: open-kisi-event-sets-api
- collection_type: open
  name: Kisi Calendars Events API
  slug: open-kisi-events-api
- collection_type: open
  name: Kisi Calendars Floors API
  slug: open-kisi-floors-api
- collection_type: open
  name: Kisi Calendars Group elevator stops API
  slug: open-kisi-group-elevator-stops-api
- collection_type: open
  name: Kisi Calendars Group links API
  slug: open-kisi-group-links-api
- collection_type: open
  name: Kisi Calendars Group locks API
  slug: open-kisi-group-locks-api
- collection_type: open
  name: Kisi Calendars Group terminals API
  slug: open-kisi-group-terminals-api
- collection_type: open
  name: Kisi Calendars Group zones API
  slug: open-kisi-group-zones-api
- collection_type: open
  name: Kisi Calendars Groups API
  slug: open-kisi-groups-api
- collection_type: open
  name: Kisi Calendars Guests API
  slug: open-kisi-guests-api
- collection_type: open
  name: Kisi Calendars Holiday calendars API
  slug: open-kisi-holiday-calendars-api
- collection_type: open
  name: Kisi Calendars Integrations API
  slug: open-kisi-integrations-api
- collection_type: open
  name: Kisi Calendars Invites API
  slug: open-kisi-invites-api
- collection_type: open
  name: Kisi Calendars Locks API
  slug: open-kisi-locks-api
- collection_type: open
  name: Kisi Calendars Logins API
  slug: open-kisi-logins-api
- collection_type: open
  name: Kisi Calendars Members API
  slug: open-kisi-members-api
- collection_type: open
  name: Kisi Calendars Organizations API
  slug: open-kisi-organizations-api
- collection_type: open
  name: Kisi Calendars Places API
  slug: open-kisi-places-api
- collection_type: open
  name: Kisi Calendars Presences API
  slug: open-kisi-presences-api
- collection_type: open
  name: Kisi Calendars Readers API
  slug: open-kisi-readers-api
- collection_type: open
  name: Kisi Calendars Reports API
  slug: open-kisi-reports-api
- collection_type: open
  name: Kisi Calendars Role assignments API
  slug: open-kisi-role-assignments-api
- collection_type: open
  name: Kisi Calendars Roles API
  slug: open-kisi-roles-api
- collection_type: open
  name: Kisi Calendars Scheduled reports API
  slug: open-kisi-scheduled-reports-api
- collection_type: open
  name: Kisi Calendars Schedules API
  slug: open-kisi-schedules-api
- collection_type: open
  name: Kisi Calendars SCRAM API
  slug: open-kisi-scram-api
- collection_type: open
  name: Kisi Calendars Shares API
  slug: open-kisi-shares-api
- collection_type: open
  name: Kisi Calendars Signed upload URLs API
  slug: open-kisi-signed-upload-urls-api
- collection_type: open
  name: Kisi Calendars Team memberships API
  slug: open-kisi-team-memberships-api
- collection_type: open
  name: Kisi Calendars Teams API
  slug: open-kisi-teams-api
- collection_type: open
  name: Kisi Calendars Terminals API
  slug: open-kisi-terminals-api
- collection_type: open
  name: Kisi Calendars Users API
  slug: open-kisi-users-api
- collection_type: open
  name: Kisi Calendars Wireless locks API
  slug: open-kisi-wireless-locks-api
common:
- group: commercial
  href: https://artifacts.apis.io/kisi/plans/kisi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kisi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kisi/capabilities/kisi-capability-edges.yml
  title: KISI Business Capability Map
  type: CapabilityMap
  url: capabilities/kisi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://getkisi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kisi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kisi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.getkisi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kisi.io/quick_start/admins/
- group: operate
  title: ''
  type: Support
  url: https://help.kisi.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.getkisi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getkisi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.kisi.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getkisi.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getkisi.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kisi-inc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kisi.io
- group: operate
  href: https://artifacts.apis.io/kisi/lifecycle/kisi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kisi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kisi/lifecycle/kisi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kisi-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getkisi.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getkisi.com/
- group: design
  href: https://artifacts.apis.io/kisi/conformance/kisi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kisi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kisi/security/kisi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kisi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kisi/authentication/kisi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kisi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kisi/scopes/kisi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kisi-scopes.yml
- group: design
  href: https://artifacts.apis.io/kisi/conventions/kisi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kisi-conventions.yml
- group: design
  href: https://artifacts.apis.io/kisi/errors/kisi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kisi-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/kisi/rate-limits/kisi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kisi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kisi/data-model/kisi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kisi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kisi/agentic-access/kisi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kisi-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/kisi/mcp/kisi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kisi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kisi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kisi/llms/kisi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kisi-llms.txt
- group: other
  href: https://artifacts.apis.io/kisi/overlays/kisi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kisi-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/kisi/terms/kisi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kisi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kisi/privacy/kisi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kisi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kisi/eligibility/kisi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kisi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kisi/ai-preferences/kisi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kisi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kisi/data-license/kisi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kisi-data-license.yml
created: '2026-07-17'
description: Kisi is a cloud-based physical access control platform that combines hardware controllers and readers with software dashboards and a full REST API to manage building access, doors, locks, elevators, groups, members, access cards, visitor management, video surveillance, and security analytics. The Kisi API (OpenAPI 3.1, production host https://api.kisi.io) exposes 227 operations across 47 resource families, with header/OAuth2 authentication, offset/limit pagination, documented rate limits, RFC 8594 deprecation signaling, and a published Trust Center (SOC 2 Type 2, ISO/IEC 27001:2022, GDPR, NDAA). Kisi is a Point Nine portfolio company; this profile was enriched from Kisi's public developer surface.
finops:
- has_sources: true
  method: derived
  name: KISI Finops
  primary_unit: device
  service_category: ''
  slug: kisi-finops
  template: false
image: https://getkisi.com/favicon.svg
layout: provider
modified: '2026-07-20'
name: KISI
nav: Providers
network: true
overview: 'KISI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Calendars API, Cameras API, Card assignments API, and 45 more. Tagged areas include Company, Physical Access Control, Security, Identity, and IoT.


  The KISI catalog on APIs.io includes 1 Spectral governance ruleset.


  KISI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: KISI Plans Pricing
  plan_count: 9
  slug: kisi-plans-pricing
- name: KISI Price Estimates
  plan_count: 0
  slug: kisi-price-estimates
random_paper: 32
rate_limits:
- limit_count: 0
  name: KISI Rate Limits
  slug: kisi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: KISI API Rules
  rule_count: 70
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 11
  slug: kisi-rules
scopes:
- name: KISI Scopes
  scope_count: 0
  slug: kisi-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.7
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 64.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 48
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
    score: 0.0
screenshot: https://apis.io/screenshots/kisi/kisi-2026-07-25T223853.png
security:
- kind: authentication
  name: KISI Authentication
  slug: kisi-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: KISI Domain Security
  slug: kisi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: KISI Trust Center
  slug: kisi-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Export and page through access events
  slug: kisi-export-access-events
  url: https://artifacts.apis.io/kisi/skills/kisi-export-access-events.md
- name: Issue and activate an access card
  slug: kisi-issue-and-activate-card
  url: https://artifacts.apis.io/kisi/skills/kisi-issue-and-activate-card.md
- name: Onboard a member and grant door access
  slug: kisi-onboard-member-access
  url: https://artifacts.apis.io/kisi/skills/kisi-onboard-member-access.md
slug: kisi
tags:
- Company
- Physical Access Control
- Security
- Identity
- IoT
- Building Management
- Access Control
- Software-as-a-Service
website: https://getkisi.com
---
