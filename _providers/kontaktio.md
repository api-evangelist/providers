---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 3
  name: Kontakt.io Agentic Access
  operation_count: 96
  slug: kontaktio-agentic-access
  summary_line: 96 operations · 42 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Buildings API from Kontakt.io — 2 operation(s) for buildings.
  name: Kontakt.io Buildings API
  phrasing_intents:
  - id: get-locations-buildings
    intent: List buildings
    question: Which buildings are in my Kio Cloud account?
  - id: get-v2-locations-buildings-id
    intent: Get a building
    question: How do I look up one building by ID?
  phrasing_ops: 2
  slug: kontaktio-buildings-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Campuses API from Kontakt.io — 2 operation(s) for campuses.
  name: Kontakt.io Campuses API
  phrasing_intents:
  - id: get-locations-campuses
    intent: List campuses
    question: Which campuses exist in my Kio Cloud account?
  - id: getV2LocationsCampusesById
    intent: Get a campus and its buildings
    question: What buildings and floors are in a specific campus?
  phrasing_ops: 2
  slug: kontaktio-campuses-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Colocations API from Kontakt.io — 1 operation(s) for colocations.
  name: Kontakt.io Colocations API
  phrasing_intents:
  - id: get-v3-novid-colocations
    intent: List devices that shared a room
    question: Which devices were in the same room as an infected device?
  phrasing_ops: 1
  slug: kontaktio-colocations-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: Commands are a special type of Configs used for initiating some management tasks, e.g. entering bootloader mode
  name: Kontakt.io Command API
  phrasing_intents:
  - id: getCommandEncrypt
    intent: Create encrypted commands for devices
    question: How do I send a reset command to several devices encrypted for each?
  phrasing_ops: 1
  slug: kontaktio-command-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: 'Pending configs represent new values for beacon settings that should be applied to actual devices via e.g. Kontakt.io Administration Apps. Creating a new config does not automatically change anything '
  name: Kontakt.io Config API
  phrasing_intents:
  - id: getConfig
    intent: List pending configurations for devices
    question: Which pending configurations are waiting to be applied to my beacons?
  - id: postConfigCreate
    intent: Create or update pending beacon configurations
    question: How do I change a beacon's settings without touching it?
  - id: getConfigEncrypt
    intent: Encrypt pending configurations for Bluetooth download
    question: How do I get the encrypted config payload to apply a beacon setting over Bluetooth?
  - id: postConfigDelete
    intent: Delete pending beacon configurations
    question: How do I remove pending settings from beacons I no longer manage?
  - id: postConfigExport
    intent: Export pending beacon configurations
    question: Can I export pending beacon configs to a CSV file?
  - id: postConfigImport
    intent: Import beacon configurations from a CSV
    question: How do I bulk import beacon settings from a CSV file?
  - id: getConfigReadall
    intent: Read a beacon's raw configuration
    question: What is the current raw state of a beacon?
  - id: getConfigByFileNameCsv
    intent: Download an exported beacon config CSV
    question: Where do I download the CSV file of exported beacon configs?
  phrasing_ops: 8
  slug: kontaktio-config-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: 'NOTE: this set of endpoints has been superseded by External Devices functionality. These endpoints provide a way to integrate 3rd party Bluetooth-enabled scanning devices into Kontakt.io platform. As '
  name: Kontakt.io Device (3rd party) API
  phrasing_intents:
  - id: postDeviceVendorMerakiCreate
    intent: Add a Meraki integration
    question: How do I connect my Meraki controller to Kontakt.io so it can feed data streams?
  - id: postDeviceVendorMerakiUpdate
    intent: Update a Meraki integration
    question: Can I rotate the API key or secret on an existing Meraki integration?
  - id: postDeviceVendorMerakiDelete
    intent: Remove a Meraki integration
    question: How do I disconnect my Meraki controller from Kontakt.io?
  phrasing_ops: 3
  slug: kontaktio-device-3rd-party-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: The Device resource represents Kontakt.io devices assigned to a particular Kontakt.io Panel account, as well as devices shared with that account from different accounts.
  name: Kontakt.io Device API
  phrasing_intents:
  - id: getDevice
    intent: List devices I can access
    question: Which beacons and readers do I have access to in Kio Cloud?
  - id: postDeviceDecrypt
    intent: Decrypt secure responses from devices
    question: How do I read the values a device returned in a secure READALL response?
  - id: postDeviceUpdate
    intent: Send a secure response or edit virtual attributes
    question: How do I apply a new configuration to a device by sending its secure response?
  - id: getDeviceUnassignedByManagerId
    intent: List devices not assigned to a venue
    question: Which devices of my manager have not been assigned to any venue?
  - id: postDeviceByUniqueIdAccess
    intent: Grant managers access to a device
    question: How do I give a manager access to a device?
  - id: getDeviceByUniqueIdAccess
    intent: List managers with access to a device
    question: Who has access to a particular device?
  - id: deleteDeviceByUniqueIdAccessByEmail
    intent: Revoke a manager's access to a device
    question: How do I revoke a manager's access to a device?
  - id: postBulkDeviceAccess
    intent: Bulk grant or revoke access to devices
    question: How do I give access to many devices matching a BQL query at once?
  phrasing_ops: 12
  slug: kontaktio-device-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: These endpoints are designed to assist with storing metadata associated with Portal Beams
  name: Kontakt.io Device (Portal Beam) API
  phrasing_intents:
  - id: postPortalbeamImage
    intent: Store or erase a Portal Beam image
    question: How do I upload a calibration image to a Portal Beam?
  - id: getPortalbeamImage
    intent: List Portal Beam images
    question: What image data is stored on my Portal Beams?
  - id: postPortalbeamStitching
    intent: Stitch two Portal Beams
    question: How do I stitch two Portal Beams together?
  - id: getPortalbeamStitching
    intent: Get stitching between Portal Beams
    question: Which Portal Beams are stitched together?
  - id: deletePortalbeamStitching
    intent: Unstitch two Portal Beams
    question: How do I remove stitching between two Portal Beams?
  phrasing_ops: 5
  slug: kontaktio-device-portal-beam-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: The device tags
  name: Kontakt.io Device tags API
  phrasing_intents:
  - id: getTags
    intent: List device tags
    question: Which tags are assigned to my devices?
  phrasing_ops: 1
  slug: kontaktio-device-tags-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: Helper resources for working with Eddystone beacons
  name: Kontakt.io Eddystone API
  phrasing_intents:
  - id: postEddystone
    intent: Decrypt an Eddystone encrypted telemetry frame
    question: How do I decrypt an encrypted telemetry packet from an Eddystone beacon?
  - id: getNamespaces
    intent: List Eddystone UID namespaces
    question: Which Eddystone UID namespaces are being broadcast by my beacons?
  phrasing_ops: 2
  slug: kontaktio-eddystone-api
- baseURL: https://api.cloud.us.kontakt.io/entity-management
  baseurl_source: contract
  description: The entity-integration API from Kontakt.io — 2 operation(s) for entity-integration.
  name: Kontakt.io Entity Integration API
  phrasing_intents:
  - id: createUpdateEntities
    intent: Import or update staff and assets
    question: How do I bulk load staff and asset entities into Kontakt.io?
  - id: entityDetails
    intent: Get an entity's configuration
    question: What type and status is a given entity?
  phrasing_ops: 2
  slug: kontaktio-entity-integration-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: External Device feature is a method of adding arbitrary external devices to the system. Such devices have MAC, unique id, and other virtual attributes, but they cannot be managed (configured).
  name: Kontakt.io External Device API
  phrasing_intents:
  - id: postDeviceDelete
    intent: Delete an external device
    question: How do I remove an external device from Kio Cloud?
  - id: postDeviceExternal
    intent: Import an external device
    question: How do I bring an external device into Kio Cloud?
  - id: postDeviceExternalImport
    intent: Import external devices in bulk
    question: How do I bulk import external devices from a CSV?
  - id: getDeviceExternalImport
    intent: Check the status of an external device import
    question: Has my batch of external devices finished importing?
  - id: deleteDeviceExternalImportByJobKey
    intent: Cancel an external device import job
    question: Can I cancel an external device import that is still running?
  phrasing_ops: 5
  slug: kontaktio-external-device-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: Firmware resources
  name: Kontakt.io Firmware API
  phrasing_intents:
  - id: getFirmware
    intent: Get firmware for devices
    question: What firmware version is installed on my devices?
  - id: getFirmwareByFirmwareVersion
    intent: Get a firmware version
    question: Which devices support a given firmware version?
  - id: getFirmwareByFirmwareVersionFile
    intent: Download a firmware file
    question: How do I download the firmware file for a version?
  phrasing_ops: 3
  slug: kontaktio-firmware-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Floors API from Kontakt.io — 1 operation(s) for floors.
  name: Kontakt.io Floors API
  phrasing_intents:
  - id: get-locations-floors
    intent: List floors in a location
    question: Which floors are in a location?
  phrasing_ops: 1
  slug: kontaktio-floors-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Footfall Spaces API from Kontakt.io — 1 operation(s) for footfall spaces.
  name: Kontakt.io Footfall Spaces API
  phrasing_intents:
  - id: get-v2-locations-spaces
    intent: List footfall spaces
    question: Which footfall spaces are set up for people traffic counting?
  phrasing_ops: 1
  slug: kontaktio-footfall-spaces-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Gateways API from Kontakt.io — 1 operation(s) for gateways.
  name: Kontakt.io Gateways API
  phrasing_intents:
  - id: get-v2-locations-gateways
    intent: List gateways by floor
    question: Which gateways are located on which floors?
  phrasing_ops: 1
  slug: kontaktio-gateways-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Location Images API from Kontakt.io — 1 operation(s) for location images.
  name: Kontakt.io Location Images API
  phrasing_intents:
  - id: get-v3-locations-images
    intent: Get a location image
    question: Can I download a floor plan image for a location?
  phrasing_ops: 1
  slug: kontaktio-location-images-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: Managers represent user accounts that can manage Kontakt.io Devices. Everyone can freely create an account on [Kontakt.io Web Panel](https://panel.kontakt.io) and then use it to work with this API.
  name: Kontakt.io Manager API
  phrasing_intents:
  - id: getManager
    intent: List managers and subordinates
    question: Which managers and subordinate managers exist in my Kio Cloud account?
  phrasing_ops: 1
  slug: kontaktio-manager-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Occupancy API from Kontakt.io — 1 operation(s) for occupancy.
  name: Kontakt.io Occupancy API
  phrasing_intents:
  - id: getV3Occupancy
    intent: Get current occupancy across all locations
    question: How full are my locations right now?
  phrasing_ops: 1
  slug: kontaktio-occupancy-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: 'The Occupancy: Footfall API from Kontakt.io — 2 operation(s) for occupancy: footfall.'
  name: 'Kontakt.io Occupancy: Footfall API'
  phrasing_intents:
  - id: get-v3-occupancy-spaces
    intent: Get current footfall occupancy for spaces
    question: How many people are in each footfall space right now?
  - id: get-v3-occupancy-spaces-history
    intent: Get footfall occupancy history
    question: What was the footfall occupancy at a space over a past period?
  phrasing_ops: 2
  slug: kontaktio-occupancy-footfall-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: 'The Occupancy: Room API from Kontakt.io — 2 operation(s) for occupancy: room.'
  name: 'Kontakt.io Occupancy: Room API'
  phrasing_intents:
  - id: get-v3-occupancy-rooms
    intent: Get current room occupancy
    question: How many people are in each room right now?
  - id: get-v2-occupancy-roomId
    intent: Get room occupancy history
    question: What was the occupancy of a room over a past time period?
  phrasing_ops: 2
  slug: kontaktio-occupancy-room-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: 'The Occupancy: Seats API from Kontakt.io — 2 operation(s) for occupancy: seats.'
  name: 'Kontakt.io Occupancy: Seats API'
  phrasing_intents:
  - id: get-v3-occupancy-room-attributes
    intent: Get current seat occupancy per room
    question: Which seats in each room are currently occupied?
  - id: get-v3-occupancy-room-attributes-history
    intent: Get seat occupancy history for a room
    question: What was the seat occupancy history for a room over a date range?
  phrasing_ops: 2
  slug: kontaktio-occupancy-seats-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: An Order represents all devices that have been purchased in Kontakt.io Web Store in a single transaction. Before these devices can be used with Kontakt.io platform, they need to be added to Kontakt.io
  name: Kontakt.io Order API
  phrasing_intents:
  - id: getOrder
    intent: List unassigned device IDs for an order
    question: Which devices are still unassigned on an order?
  - id: postOrderClaim
    intent: Claim an order's devices
    question: How do I claim an order so its devices are assigned to my account?
  - id: getOrderClaim
    intent: Track an order's claim progress
    question: Has the claim on my order finished yet?
  phrasing_ops: 3
  slug: kontaktio-order-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Positions API from Kontakt.io — 2 operation(s) for positions.
  name: Kontakt.io Positions API
  phrasing_intents:
  - id: get-positions
    intent: Get a device's last known position
    question: Where was a BLE beacon last seen?
  - id: get-positions-history
    intent: Get a device's location history
    question: Can I see where a beacon has been over time?
  phrasing_ops: 2
  slug: kontaktio-positions-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Presences API from Kontakt.io — 2 operation(s) for presences.
  name: Kontakt.io Presences API
  phrasing_intents:
  - id: get-presences
    intent: List devices currently present in a location
    question: Which devices are currently in a room or building?
  - id: get-presences-history
    intent: Get a device's presence history in a location
    question: How do I see where a device has been over a time period?
  phrasing_ops: 2
  slug: kontaktio-presences-api
- baseURL: https://dm-api.cloud.us.kontakt.io
  baseurl_source: declared
  description: List of iBeacon Proximity UUIDs used on beacons belonging to a Manager
  name: Kontakt.io Proximities API
  phrasing_intents:
  - id: getProximities
    intent: List iBeacon proximity UUIDs
    question: Which iBeacon proximity UUIDs are broadcast by my beacons?
  phrasing_ops: 1
  slug: kontaktio-proximities-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Rooms API from Kontakt.io — 2 operation(s) for rooms.
  name: Kontakt.io Rooms API
  phrasing_intents:
  - id: get-locations-rooms
    intent: List rooms
    question: Which rooms are in a particular building?
  - id: get-v2-locations-room-sensors
    intent: List room sensors
    question: Which sensors are installed in each room?
  phrasing_ops: 2
  slug: kontaktio-rooms-api
- baseURL: https://api.cloud.us.kontakt.io/spaces
  baseurl_source: contract
  description: The Spaces API from Kontakt.io — 2 operation(s) for spaces.
  name: Kontakt.io Spaces API
  phrasing_intents:
  - id: spacesList
    intent: List virtual spaces
    question: Which virtual spaces have I defined in Smart Location?
  - id: getSpace
    intent: Get a virtual space
    question: How do I look up one virtual space by id?
  phrasing_ops: 2
  slug: kontaktio-spaces-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Stream API from Kontakt.io — 9 operation(s) for stream.
  name: Kontakt.io Stream API
  phrasing_intents:
  - id: get-v3-channels
    intent: List configured stream channels
    question: Which AWS Kinesis, Azure Event Hub or IBM Watson channels are configured for streaming?
  - id: post-v3-channels
    intent: Create a stream channel
    question: How do I create a Kinesis or Event Hub channel for streaming?
  - id: get-v3-channels-id
    intent: Get a stream channel's configuration
    question: What is the configuration of a specific stream channel?
  - id: delete-v3-channels-id
    intent: Delete a stream channel
    question: How do I delete a stream channel I no longer use?
  - id: patch-v3-channels-id
    intent: Update a stream channel
    question: Can I rename or reconfigure an existing stream channel?
  - id: get-v3-streams-subscriptions-telemetry
    intent: Get the telemetry stream subscription
    question: Which channels does my telemetry stream subscription connect to?
  - id: post-v3-streams-subscriptions-telemetry
    intent: Create a telemetry stream subscription
    question: How do I start receiving telemetry data over a stream?
  - id: patch-v3-streams-subscriptions-telemetry
    intent: Update a telemetry stream subscription
    question: Can I add channels to my existing telemetry subscription?
  phrasing_ops: 24
  slug: kontaktio-stream-api
- baseURL: https://apps.cloud.us.kontakt.io
  baseurl_source: contract
  description: The Telemetry API from Kontakt.io — 1 operation(s) for telemetry.
  name: Kontakt.io Telemetry API
  phrasing_intents:
  - id: get-telemetry
    intent: Get location telemetry for a tracking ID
    question: How do I get the location telemetry for a Smart Badge over a time window?
  phrasing_ops: 1
  slug: kontaktio-telemetry-api
artifact_total: 101
asyncapis:
- description: ''
  name: Kontaktio Streams Events
  slug: kontaktio-streams-events
common:
- group: agent
  href: https://artifacts.apis.io/kontaktio/agentic-access/kontaktio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kontaktio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/rules/kontaktio-rules.yml
  title: ''
  type: Spectral
  url: rules/kontaktio-rules.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/json-ld/kontaktio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kontaktio-context.jsonld
- group: design
  href: https://artifacts.apis.io/kontaktio/vocabulary/kontaktio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kontaktio-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/kontaktio/security/kontaktio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kontaktio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kontaktio/security/kontaktio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kontaktio-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/kontaktio/lifecycle/kontaktio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kontaktio-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/hosts/kontaktio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kontaktio-hosts.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/vendors/kontaktio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kontaktio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://kontakt.io/why-kontakt-io/newsroom/
- group: auth
  href: https://artifacts.apis.io/kontaktio/security/kontaktio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kontaktio-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/capabilities/kontaktio-capability-edges.yml
  title: Kontakt.io Business Capability Map
  type: CapabilityMap
  url: capabilities/kontaktio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/kontaktio/security/kontaktio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kontaktio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kontaktio/authentication/kontaktio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kontaktio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kontakt.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kontakt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kontakt.io/docs/dev-ctr-device-api/a09dcbf0d03de-device-management-api-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kontakt.io/docs/dev-ctr-device-api/40960a0b6f340-device-management-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.kontakt.io/docs/dev-ctr-device-api/e1e3f6ec0e943-authentication
- group: operate
  title: ''
  type: Support
  url: https://support.kontakt.io/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://kontakt.io/resources/content-hub/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kontaktio
- group: start
  title: ''
  type: SignUp
  url: https://app.cloud.us.kontakt.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kontakt.io/legal-documents/terms-of-sale-and-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kontakt.io/legal-documents/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kontakt.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kontakt.io/
- group: auth
  title: ''
  type: Compliance
  url: https://kontakt.io/legal-documents/security/
- group: build
  href: https://artifacts.apis.io/kontaktio/packages/kontaktio-packages.yml
  title: ''
  type: Packages
  url: packages/kontaktio-packages.yml
- group: build
  href: https://artifacts.apis.io/kontaktio/packages/kontaktio-packages.yml
  title: ''
  type: SDKs
  url: packages/kontaktio-packages.yml
- group: agent
  href: https://artifacts.apis.io/kontaktio/well-known/kontaktio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kontaktio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kontaktio/mcp/kontaktio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kontaktio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kontaktio/llms/kontaktio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kontaktio-llms.txt
- group: other
  href: https://artifacts.apis.io/kontaktio/overlays/kontaktio-device-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kontaktio-device-management-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kontaktio/conformance/kontaktio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kontaktio-conformance.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/errors/kontaktio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kontaktio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/lifecycle/kontaktio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kontaktio-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kontaktio/scopes/kontaktio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kontaktio-scopes.yml
- group: start
  href: https://artifacts.apis.io/kontaktio/sandbox/kontaktio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kontaktio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/conventions/kontaktio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kontaktio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kontaktio/changelog/kontaktio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kontaktio-changelog.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/data-model/kontaktio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kontaktio-data-model.yml
- group: design
  href: https://artifacts.apis.io/kontaktio/asyncapi/kontaktio-streams-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/kontaktio-streams-events.yml
- group: agent
  href: https://artifacts.apis.io/kontaktio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/kontaktio/rate-limits/kontaktio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kontaktio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kontaktio/plans/kontaktio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kontaktio-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/kontaktio/terms/kontaktio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kontaktio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/privacy/kontaktio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kontaktio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/compliance/kontaktio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kontaktio-compliance.yml
- group: other
  href: https://artifacts.apis.io/kontaktio/eligibility/kontaktio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kontaktio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kontaktio/data-license/kontaktio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kontaktio-data-license.yml
created: '2026-08-23'
description: 'Kontakt.io is an AI-powered real-time location system (RTLS) and IoT platform for healthcare operations, founded in 2013 with offices in New York and Krakow. Its Kio Cloud platform combines BLE/UWB tags, badges, gateways and sensors with software for asset tracking, staff safety, patient flow, room and seat occupancy, and environmental telemetry. Developers integrate through the Kontakt.io Developer Center, which publishes four OpenAPI contracts: a Device Management API for provisioning, configuring and firmware-upgrading devices, a Location & Occupancy API for real-time and historical positions, presences, occupancy and telemetry plus a Streams API for event subscriptions, a Spaces API, and an Entity Management Integration API for batch import of staff and asset entities. Kio Cloud runs in US and UK regions and ships iOS and Android SDKs.'
finops:
- has_sources: true
  method: derived
  name: Kontakt.io Finops
  primary_unit: ''
  service_category: ''
  slug: kontaktio-finops
  template: true
image: https://kontakt.io/app/uploads/2025/06/why-kontakt-hero-image-scaled-1.jpg
json_schemas:
- name: Building
  property_count: 1
  slug: kontaktio-building
- name: Campus-List
  property_count: 1
  slug: kontaktio-campus-list
- name: Campus
  property_count: 8
  slug: kontaktio-campus
- name: Colocated devices
  property_count: 1
  slug: kontaktio-colocated-devices-list
- name: Company
  property_count: 4
  slug: kontaktio-company
- name: DeviceAccessBulkJobResponse
  property_count: 5
  slug: kontaktio-device-access-bulk-job-response
- name: DeviceAccessResponse
  property_count: 6
  slug: kontaktio-device-access-response
- name: Device
  property_count: 84
  slug: kontaktio-device
- name: Decrypted Eddystone-TLM packet
  property_count: 5
  slug: kontaktio-eddystone-decrypted
- name: Encrypted Config/Command
  property_count: 2
  slug: kontaktio-encrypted-config
- name: EntityCreateDto
  property_count: 7
  slug: kontaktio-entity-create-update-dto
- name: EntityCreateUpdateResult
  property_count: 3
  slug: kontaktio-entity-create-update-result
- name: EntityDetails
  property_count: 5
  slug: kontaktio-entity-details
- name: ExternalDeviceImportJobResetResponse
  property_count: 2
  slug: kontaktio-external-device-import-job-reset-response
- name: ExternalDeviceImportResponse
  property_count: 3
  slug: kontaktio-external-device-import-response
- name: Firmware (Core Parameters)
  property_count: 7
  slug: kontaktio-firmware-core
- name: Firmware
  property_count: 12
  slug: kontaktio-firmware
- name: Floor-Gateways
  property_count: 1
  slug: kontaktio-floor-gateways
- name: Floors
  property_count: 1
  slug: kontaktio-floors
- name: New Beacon Config
  property_count: 53
  slug: kontaktio-new-beacon-config
- name: NewExternalDevice
  property_count: 12
  slug: kontaktio-new-external-device
- name: New Gateway Config
  property_count: 4
  slug: kontaktio-new-gateway-config
- name: Occupancy-Footfall-Current
  property_count: 1
  slug: kontaktio-occupancy-footfall-current
- name: Occupancy-Footfall-History
  property_count: 1
  slug: kontaktio-occupancy-footfall-history
- name: OccupancyImage
  property_count: 5
  slug: kontaktio-occupancy-image
- name: Occupancy-Room-Attributes-Current
  property_count: 1
  slug: kontaktio-occupancy-room-attributes-current
- name: Occupancy-Room-Attributes-History
  property_count: 1
  slug: kontaktio-occupancy-room-attributes-history
- name: Occupancy-Room-Current
  property_count: 2
  slug: kontaktio-occupancy-room-current
- name: Occupancy-Room-History
  property_count: 1
  slug: kontaktio-occupancy-room-history
- name: OrderManagementResponse
  property_count: 1
  slug: kontaktio-order-management-response
- name: Page
  property_count: 0
  slug: kontaktio-page
- name: PendingBeaconConfig
  property_count: 55
  slug: kontaktio-pending-beacon-config
- name: PendingGatewayConfig
  property_count: 5
  slug: kontaktio-pending-gateway-config
- name: Position Device History
  property_count: 1
  slug: kontaktio-position-device-history
- name: Position Device
  property_count: 1
  slug: kontaktio-position-device
- name: Presence-Device
  property_count: 1
  slug: kontaktio-presence-device
- name: Presence-History-Devices
  property_count: 1
  slug: kontaktio-presence-history-devices
- name: Room-Sensors
  property_count: 1
  slug: kontaktio-room-sensors
- name: Rooms
  property_count: 1
  slug: kontaktio-rooms
- name: Search Metadata
  property_count: 9
  slug: kontaktio-search-meta
- name: Space
  property_count: 4
  slug: kontaktio-space
- name: StitchingConfig
  property_count: 2
  slug: kontaktio-stitching-config
- name: StitchingPair
  property_count: 2
  slug: kontaktio-stitching-pair
- name: Stream eventHub GET
  property_count: 7
  slug: kontaktio-stream-channel-event-hub
- name: Stream kinesis GET
  property_count: 7
  slug: kontaktio-stream-channel-kinesis
- name: Stream watson GET
  property_count: 7
  slug: kontaktio-stream-channel-watson
- name: Event Hub channel PATCH
  property_count: 3
  slug: kontaktio-stream-patch-eventhub-channel
- name: Kinesis channel PATCH
  property_count: 3
  slug: kontaktio-stream-patch-kinesis-channel
- name: Watson channel PATCH
  property_count: 3
  slug: kontaktio-stream-patch-watson-channel
- name: Telemetry Data Model
  property_count: 1
  slug: kontaktio-telemetry
- name: UniqueId
  property_count: 0
  slug: kontaktio-unique-id
- name: Device Update via Secure Response
  property_count: 3
  slug: kontaktio-update-device-secure-response-request
- name: Update Device Virtual Attributes
  property_count: 17
  slug: kontaktio-update-device-virtual-attributes-request
jsonld:
- class_count: 104
  name: Kontaktio Context
  property_count: 201
  slug: kontaktio-context
layout: provider
mcp_servers:
- description: Remote MCP server at kontakt.io over HTTP requiring OAuth.
  name: Kontakt.io MCP Server
  slug: kontakt-io-mcp
modified: '2026-08-23'
name: Kontakt.io
nav: Providers
network: true
overview: 'Kontakt.io publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Buildings API, Campuses API, Colocations API, and 27 more. Tagged areas include Company, IoT, RTLS, Healthcare, and Asset Tracking.


  The Kontakt.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kontakt.io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 44 more developer resources.'
plans:
- name: Kontakt.io Plans Pricing
  plan_count: 0
  slug: kontaktio-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Kontakt.io Rate Limits
  slug: kontaktio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Kontakt.io API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: kontaktio-rules
scopes:
- name: Kontakt.io Scopes
  scope_count: 4
  slug: kontaktio-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 12.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.84
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 71.5
    discoverability: 81.7
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/kontaktio/kontaktio-2026-09-02T150120.png
security:
- kind: authentication
  name: Kontakt.io Authentication
  slug: kontaktio-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kontakt.io Domain Security
  slug: kontaktio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kontakt.io Vulnerability Disclosure
  slug: kontaktio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kontakt.io Trust Center
  slug: kontaktio-trust-center
  summary_line: SOC 2 Type II, HIPAA Security Rule / HITECH, GDPR
skill_count: 5
skills:
- name: kontaktio-configure-realtime-stream
  slug: kontaktio-configure-realtime-stream
  url: https://artifacts.apis.io/kontaktio/skills/kontaktio-configure-realtime-stream.md
- name: kontaktio-import-staff-and-assets
  slug: kontaktio-import-staff-and-assets
  url: https://artifacts.apis.io/kontaktio/skills/kontaktio-import-staff-and-assets.md
- name: kontaktio-monitor-room-occupancy
  slug: kontaktio-monitor-room-occupancy
  url: https://artifacts.apis.io/kontaktio/skills/kontaktio-monitor-room-occupancy.md
- name: kontaktio-provision-and-configure-devices
  slug: kontaktio-provision-and-configure-devices
  url: https://artifacts.apis.io/kontaktio/skills/kontaktio-provision-and-configure-devices.md
- name: kontaktio-track-device-location
  slug: kontaktio-track-device-location
  url: https://artifacts.apis.io/kontaktio/skills/kontaktio-track-device-location.md
slug: kontaktio
tags:
- Company
- IoT
- RTLS
- Healthcare
- Asset Tracking
- Location
- Occupancy
- Bluetooth
- Device Management
- Telemetry
- Sensors
- Streaming
website: https://kontakt.io/
---
