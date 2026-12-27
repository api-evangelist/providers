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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: wss://ws.rhombussystems.com:8443/websocket
  baseurl_source: declared
  description: Real-time organization change events delivered over a STOMP 1.2 session framed on a secure WebSocket. Clients subscribe to /topic/change/{orgUuid} and receive a MESSAGE frame for every entity change i
  name: Rhombus Console WebSocket API
  slug: rhombus-systems-console-websocket-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Access Control Integrations Webservice API from Rhombus Systems — 101 operation(s) for access control integrations webservice.
  name: Rhombus Systems Access Control Integrations Webservice API
  phrasing_intents:
  - id: connectHoneywellElements
    intent: Connect Honeywell Elements access control
    question: How do I connect my Honeywell Elements access control system to Rhombus?
  - id: connectHoneywellNetBox
    intent: Activate Honeywell NetBox access control
    question: How do I activate the Honeywell NetBox integration for my doors?
  - id: createOrUpdateHoneywellNetBoxIntegration
    intent: Create or update the on-prem NetBox integration
    question: How does the on-prem NetBox connector activate its integration?
  - id: createOrUpdateHoneywellOnGuardIntegration
    intent: Create or update the Honeywell OnGuard integration
    question: How do I activate Honeywell OnGuard access control from the OnGuard side?
  - id: deleteAmtIntegration
    intent: Delete the AMT badge integration
    question: How do I delete the AMT badge integration from Rhombus?
  - id: deleteAvigilonAltaIntegrationV2
    intent: Delete the Avigilon Alta badge integration (V2)
    question: How do I delete the Avigilon Alta badge integration with the V2 endpoint?
  - id: deleteBoulevardIntegration
    intent: Delete the Boulevard integration
    question: Can I delete my Boulevard integration settings?
  - id: deleteBrivoIntegration
    intent: Delete the Brivo badge integration
    question: How do I delete a Brivo badge integration?
  phrasing_ops: 101
  slug: rhombus-systems-access-control-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Access Control Webservice API from Rhombus Systems — 65 operation(s) for access control webservice.
  name: Rhombus Systems Access Control Webservice API
  phrasing_intents:
  - id: addUsersToAccessControlGroup
    intent: Add users to an access control group
    question: How do I put several users into an access control group at once?
  - id: assignAccessControlCredential
    intent: Assign an unassigned credential to a user
    question: How do I give an unassigned access badge to a person?
  - id: create35BitCorp1000StdCredential
    intent: Create a 35-bit HID Corp1000 badge
    question: How do I issue a 35-bit HID Corp1000 badge for a user?
  - id: create48BitCorp1000StdCredential
    intent: Create a 48-bit HID Corp1000 badge
    question: How do I issue a 48-bit HID Corp1000 badge?
  - id: createAccessControlCredentialByHexValueAndType
    intent: Create a credential from a hex value and type
    question: How do I import an unauthorized badge event as a credential?
  - id: createAccessControlGroup
    intent: Create an access control group
    question: How do I create a new access control group?
  - id: createAccessGrant
    intent: Create a location access grant
    question: How do I grant a user access to a location?
  - id: createAccessRevocation
    intent: Create a location access revocation
    question: How do I revoke a user's access to a location?
  phrasing_ops: 65
  slug: rhombus-systems-access-control-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Alarm Monitoring Keypad Webservice API from Rhombus Systems — 5 operation(s) for alarm monitoring keypad webservice.
  name: Rhombus Systems Alarm Monitoring Keypad Webservice API
  phrasing_intents:
  - id: claimKeypadActivationToken
    intent: Claim a keypad activation token
    question: How do I connect a new keypad to Rhombus services?
  - id: getKeypadsForLocation
    intent: List keypads at a location
    question: Which keypads are registered at a given location?
  - id: getKeypadsForOrg
    intent: List all keypads registered to an organization
    question: Which keypads are registered to my organization?
  - id: unregisterKeypad
    intent: Unregister a keypad
    question: How do I disconnect a keypad from Rhombus services?
  - id: updateKeypad
    intent: Update a keypad's settings
    question: How do I change the arm countdown on a keypad?
  phrasing_ops: 5
  slug: rhombus-systems-alarm-monitoring-keypad-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Alert Monitoring Webservice API from Rhombus Systems — 11 operation(s) for alert monitoring webservice.
  name: Rhombus Systems Alert Monitoring Webservice API
  phrasing_intents:
  - id: cancelThreatCase
    intent: Cancel a threat case
    question: How do I cancel a threat case that was opened in alert monitoring?
  - id: createCustomPinForLocation
    intent: Create a custom PIN for a location
    question: Can I set a custom PIN code for a location's alert monitoring?
  - id: createPinForLocation
    intent: Create a PIN for a location
    question: How do I create a default PIN for a location's alert monitoring?
  - id: deletePinForLocation
    intent: Delete a PIN from a location
    question: How do I remove a PIN from a location's alert monitoring?
  - id: disableMonitoringForLocation
    intent: Disable alert monitoring for a location
    question: How do I turn off alert monitoring for a location?
  - id: dismissThreatCase
    intent: Dismiss a threat case
    question: How do I dismiss a threat case without escalating it?
  - id: enableMonitoringForLocation
    intent: Enable alert monitoring for a location
    question: How do I turn alert monitoring back on for a location?
  - id: escalateThreatCaseToAlarm
    intent: Escalate a threat case to an alarm
    question: How do I turn a threat case into an alarm?
  phrasing_ops: 11
  slug: rhombus-systems-alert-monitoring-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The AudioGateway Webservice API from Rhombus Systems — 10 operation(s) for audiogateway webservice.
  name: Rhombus Systems AudioGateway Webservice API
  phrasing_intents:
  - id: deleteAudioGateway
    intent: Remove an audio gateway from the organization
    question: How do I delete an audio gateway from my organization?
  - id: getAudioSeekpoints
    intent: Get seek points for audio gateway recordings
    question: Where can I find the seek points for an audio gateway's recordings?
  - id: getAudioGatewayConfig
    intent: Get an audio gateway's configuration
    question: What are the current settings of an audio gateway?
  - id: getFullAudioGatewayState
    intent: Get detailed state of an audio gateway
    question: What is the full state of an audio gateway, including its audio settings?
  - id: getAudioGatewayMediaUris
    intent: Get media URIs for an audio gateway
    question: Where do I get the media URIs to retrieve an audio gateway's footage?
  - id: getMinimalAudioGatewayStateList
    intent: List basic state of all audio gateways
    question: What is the current state of every audio gateway in my organization?
  - id: getAudioGatewayPresenceWindows
    intent: Get stored video presence windows for an audio gateway
    question: Which time windows does an audio gateway have stored video for?
  - id: getAudioGatewayUptimeWindows
    intent: Get uptime windows for an audio gateway
    question: When was an audio gateway online during a given time window?
  phrasing_ops: 10
  slug: rhombus-systems-audiogateway-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The AudioPlayback Webservice API from Rhombus Systems — 6 operation(s) for audioplayback webservice.
  name: Rhombus Systems AudioPlayback Webservice API
  phrasing_intents:
  - id: cancelLoopingAudioPlayback
    intent: Stop looping audio on devices
    question: How do I stop an audio clip from looping on my audio gateways?
  - id: deleteAudioUploadMetadata
    intent: Delete audio clip metadata
    question: How do I remove the metadata for an uploaded audio clip?
  - id: getAudioUploadMetadataForOrg
    intent: List audio clip metadata for the org
    question: What audio clips has my organization uploaded?
  - id: playAudioUpload
    intent: Play an uploaded audio clip
    question: How do I play an uploaded audio clip through my audio gateways?
  - id: updateAudioUploadMetadata
    intent: Update audio clip metadata
    question: How do I change the description or display name of an uploaded audio clip?
  - id: uploadAudioText
    intent: Synthesize text into audio
    question: How do I turn a text message into audio that plays on my gateways?
  phrasing_ops: 6
  slug: rhombus-systems-audioplayback-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Badge Reader Webservice API from Rhombus Systems — 2 operation(s) for badge reader webservice.
  name: Rhombus Systems Badge Reader Webservice API
  phrasing_intents:
  - id: deleteBadgeReader
    intent: Remove a badge reader from the organization
    question: How do I delete a badge reader from my organization?
  - id: rebootBadgeReader
    intent: Reboot a badge reader
    question: How do I reboot a badge reader?
  phrasing_ops: 2
  slug: rhombus-systems-badge-reader-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The BLE Webservice API from Rhombus Systems — 1 operation(s) for ble webservice.
  name: Rhombus Systems BLE Webservice API
  phrasing_intents:
  - id: getBaseStations
    intent: List base stations for BLE sensors
    question: Which base stations are available for my BLE sensors?
  phrasing_ops: 1
  slug: rhombus-systems-ble-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Button Webservice API from Rhombus Systems — 8 operation(s) for button webservice.
  name: Rhombus Systems Button Webservice API
  phrasing_intents:
  - id: createRuleForButton
    intent: Create a rule for a button sensor
    question: How do I set up a rule that triggers when a button is pressed?
  - id: deleteRuleForButton
    intent: Delete a rule for a button sensor
    question: How do I remove a rule from a button sensor?
  - id: getButtonPressEventsForSensor
    intent: List button press events for a sensor
    question: What button presses has a sensor recorded?
  - id: getButtonRulesForOrg
    intent: Get button rules across an organization
    question: What button rules are configured across my whole organization?
  - id: getMinimalButtonStateList
    intent: Get basic state of all button sensors
    question: Can I get a lightweight state summary for every button sensor in my org?
  - id: getRulesForButton
    intent: List rules for a button sensor
    question: Which rules are set on a particular button sensor?
  - id: updateButtonConfig
    intent: Change a button sensor's configuration
    question: How do I change the configuration of a button sensor?
  - id: updateButtonDetails
    intent: Update a button sensor's details
    question: How do I rename a button sensor or change its floor?
  phrasing_ops: 8
  slug: rhombus-systems-button-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Camera Webservice API from Rhombus Systems — 61 operation(s) for camera webservice.
  name: Rhombus Systems Camera Webservice API
  phrasing_intents:
  - id: cameraCalibrateFloorplanProjection
    intent: Calibrate a camera's floorplan projection
    question: How do I project camera detections onto a floorplan?
  - id: createCustomFootageSeekpoints
    intent: Create custom footage seekpoints
    question: How do I mark custom seekpoints in a camera's footage?
  - id: createFootageBoundingBoxes
    intent: Create activity bounding boxes for footage
    question: How do I draw bounding boxes around activity in a camera's footage?
  - id: createProtectedSharedLiveVideoStream
    intent: Share a password-protected live stream
    question: How do I share a camera's live feed with a password?
  - id: createProtectedSharedVideoWall
    intent: Create a password-protected video wall
    question: How do I share a camera video wall that needs a password?
  - id: createCameraRawHttpStream
    intent: Create a raw HTTP stream for a camera
    question: How do I stream a camera's video over raw HTTP?
  - id: createCameraSharedLiveVideoStream
    intent: Share an unprotected live stream
    question: How do I share a camera's live feed without a password?
  - id: createSharedVideoWall
    intent: Create an unprotected video wall
    question: Can I share camera feeds in a video wall without a password?
  phrasing_ops: 61
  slug: rhombus-systems-camera-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The ClaimKey Webservice API from Rhombus Systems — 3 operation(s) for claimkey webservice.
  name: Rhombus Systems ClaimKey Webservice API
  phrasing_intents:
  - id: findClaimKeysByClientOrg
    intent: Find claim keys claimed by a client
    question: Which claim keys has a client organization claimed?
  - id: findClaimKeysByOrg
    intent: List claim keys for my organization
    question: What license claim keys does my organization hold?
  - id: getClaimKey
    intent: Get one claim key
    question: What are the term dates of a specific claim key?
  phrasing_ops: 3
  slug: rhombus-systems-claimkey-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Climate Webservice API from Rhombus Systems — 12 operation(s) for climate webservice.
  name: Rhombus Systems Climate Webservice API
  phrasing_intents:
  - id: deleteEnvironmentalGateway
    intent: Delete an environmental gateway
    question: How do I remove an environmental gateway from my organization?
  - id: getClimateEventsForSensor
    intent: List climate events for a sensor
    question: What temperature and humidity events has a sensor recorded?
  - id: getClimatePresenceWindows
    intent: Get climate presence windows for a sensor
    question: When has a sensor been present in a room?
  - id: getConfig
    intent: Get a climate sensor's configuration
    question: What configuration is set on a climate sensor?
  - id: getEnvironmentalGatewayShadows
    intent: List shadows of all environmental gateways
    question: What do the shadows of all my environmental gateways look like?
  - id: getEventsForEnvironmentalGateway
    intent: List events for an environmental gateway
    question: What events has an environmental gateway reported?
  - id: getMinimalClimateStateList
    intent: List basic state of all environmental sensors
    question: What is the basic state of every environmental sensor in my org?
  - id: getMinimalEnvironmentalGatewayStates
    intent: List basic states of all environmental gateways
    question: What are the basic states of all the environmental gateways in my org?
  phrasing_ops: 12
  slug: rhombus-systems-climate-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Component Webservice API from Rhombus Systems — 62 operation(s) for component webservice.
  name: Rhombus Systems Component Webservice API
  phrasing_intents:
  - id: addAccessControlledDoorLabel
    intent: Create a label for an access controlled door
    question: How do I create a label that can be assigned to an access controlled door?
  - id: createAccessControlledDoor
    intent: Create an access controlled door
    question: How do I set up a door that can be locked or unlocked by a device?
  - id: createAccessControlledDoorSeekpoints
    intent: Create custom seekpoints for an access door
    question: How do I set custom seekpoints for an access controlled door?
  - id: createIntegratedDoorPositionIndicator
    intent: Create a door position indicator
    question: How do I add a door status indicator for a keypad or panel?
  - id: createIntegratedDoorRelay
    intent: Create a door relay
    question: How do I create a component that opens a door on command?
  - id: createIntegratedGenericButton
    intent: Create a generic button
    question: How do I create a generic button component for a device?
  - id: createIntegratedGenericInput
    intent: Create a generic digital input
    question: How do I add a generic digital input to a device?
  - id: createIntegratedGenericRelay
    intent: Create a generic digital relay
    question: How do I create a generic digital relay on a keypad?
  phrasing_ops: 62
  slug: rhombus-systems-component-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Customer Webservice API from Rhombus Systems — 6 operation(s) for customer webservice.
  name: Rhombus Systems Customer Webservice API
  phrasing_intents:
  - id: deleteAllNotificationSnoozeSettings
    intent: Clear all notification snooze settings
    question: How do I clear every notification snooze setting at once?
  - id: deleteNotificationSnoozeSettingForComponentComposite
    intent: Remove a snooze for a component composite
    question: How do I stop snoozing notifications for a component composite?
  - id: deleteNotificationSnoozeSettingForDevice
    intent: Remove a snooze for a device
    question: How do I end the snooze on a single device?
  - id: deleteNotificationSnoozeSettingForLocation
    intent: Remove a snooze for a location
    question: How do I stop snoozing notifications for a location?
  - id: getUserSnoozedNotificationSettings
    intent: Get current and planned notification snoozes
    question: Which notifications have I snoozed, and when do the snoozes end?
  - id: updateCurrentUserNotificationSettings
    intent: Update my notification settings
    question: How do I turn off summary emails for myself?
  phrasing_ops: 6
  slug: rhombus-systems-customer-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Developer Webservice API from Rhombus Systems — 4 operation(s) for developer webservice.
  name: Rhombus Systems Developer Webservice API
  phrasing_intents:
  - id: createEventListener
    intent: Create an event listener
    question: How do I get my app notified when a device event happens?
  - id: deleteEventListener
    intent: Delete an event listener
    question: How do I stop my app from getting device event notifications?
  - id: getAllEventListeners
    intent: List all event listeners
    question: Which event listeners are currently registered for my account?
  - id: getEventListenersForDevice
    intent: List event listeners for a device
    question: Which event listeners are attached to one device?
  phrasing_ops: 4
  slug: rhombus-systems-developer-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Device Config Webservice API from Rhombus Systems — 2 operation(s) for device config webservice.
  name: Rhombus Systems Device Config Webservice API
  phrasing_intents:
  - id: getFacetedConfig
    intent: Get a device's configuration
    question: What is the current configuration of a camera?
  - id: updateFacetedConfig
    intent: Update a device's configuration
    question: Can I change a camera's settings through the device configuration API?
  phrasing_ops: 2
  slug: rhombus-systems-device-config-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Door Controller Webservice API from Rhombus Systems — 2 operation(s) for door controller webservice.
  name: Rhombus Systems Door Controller Webservice API
  phrasing_intents:
  - id: registerDiscoveredRhombusReader
    intent: Register a reader discovered by a door controller
    question: How do I register a Rhombus reader that a door controller found?
  - id: updateDoorControllerDetails
    intent: Update a door controller's details
    question: How do I change the name or location of a door controller?
  phrasing_ops: 2
  slug: rhombus-systems-door-controller-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Door Webservice API from Rhombus Systems — 4 operation(s) for door webservice.
  name: Rhombus Systems Door Webservice API
  phrasing_intents:
  - id: getDoorEventsForSensor
    intent: List door open and close events for a sensor
    question: How do I see when a door was opened or closed?
  - id: getDoorPresenceWindows
    intent: Get stored video windows for a door sensor
    question: Can I get the stored video windows for a door sensor?
  - id: getMinimalDoorStateList
    intent: Get basic state of all door sensors
    question: What is the current open or closed state of every door sensor?
  - id: updateDoorSensorDetails
    intent: Update a door sensor's details
    question: How do I rename a door sensor or change its description?
  phrasing_ops: 4
  slug: rhombus-systems-door-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Doorbell Camera Webservice API from Rhombus Systems — 10 operation(s) for doorbell camera webservice.
  name: Rhombus Systems Doorbell Camera Webservice API
  phrasing_intents:
  - id: doorbellCameraCalibrateFloorplanProjection
    intent: Generate a homography for floorplan detection projection
    question: How do I project doorbell detections onto a floorplan?
  - id: createRuleForDoorbellCamera
    intent: Create a doorbell camera rule
    question: How do I create a rule that triggers when the doorbell camera detects motion?
  - id: createDoorbellCameraSharedLiveVideoStream
    intent: Share a live stream from a doorbell camera
    question: How do I share a live video stream from a doorbell camera?
  - id: deleteDoorbellCamera
    intent: Remove a doorbell camera from the organization
    question: How do I remove a doorbell camera from my organization?
  - id: deleteRuleForDoorbellCamera
    intent: Delete a rule from a doorbell camera
    question: How do I delete a rule from a doorbell camera?
  - id: findComponentEventsForDoorbellCamera
    intent: List events for a doorbell camera
    question: What events have happened on a doorbell camera recently?
  - id: findComponentSeekPointsForDoorbellCamera
    intent: Find seek points on a doorbell camera
    question: Where can I seek within a doorbell camera's video?
  - id: findDoorbellCameraSharedLiveVideoStreams
    intent: List shared live streams for a doorbell camera
    question: Which live streams have been shared for a doorbell camera?
  phrasing_ops: 10
  slug: rhombus-systems-doorbell-camera-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Elevator Webservice API from Rhombus Systems — 6 operation(s) for elevator webservice.
  name: Rhombus Systems Elevator Webservice API
  phrasing_intents:
  - id: addAccessControlledElevatorLandingLabel
    intent: Create a label for an access-controlled elevator landing
    question: How do I create a label I can assign to an access-controlled elevator landing?
  - id: findAccessControlledElevatorLandingShadows
    intent: List shadows of access-controlled elevator landings
    question: Which access-controlled elevator landings have been removed but still exist as shadows?
  - id: findAccessControlledElevatorLandingShadowsByLocation
    intent: List shadows of elevator landings in a location
    question: What access-controlled elevator landing shadows are in a given location?
  - id: findAccessControlledElevatorLandingsByLocation
    intent: Find active elevator landings in a location
    question: Which access-controlled elevators have landings in a specific location?
  - id: getAccessControlledElevatorLandingLabelsForOrg
    intent: List elevator landing labels for my organization
    question: What elevator landing labels exist across my whole organization?
  - id: removeAccessControlledElevatorLandingLabel
    intent: Remove a label from an elevator landing
    question: How do I take a label off an access-controlled elevator landing?
  phrasing_ops: 6
  slug: rhombus-systems-elevator-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Event Search Webservice API from Rhombus Systems — 2 operation(s) for event search webservice.
  name: Rhombus Systems Event Search Webservice API
  phrasing_intents:
  - id: getCameraOrDoorbellCameraSeekpoints
    intent: Get seekpoints for a camera or doorbell
    question: Can I get the seekpoint timestamps for a doorbell camera?
  - id: getDeprecatedEventSeekpoints
    intent: Search seekpoints for access control and motion events
    question: How do I find seekpoints from access-controlled doors?
  phrasing_ops: 2
  slug: rhombus-systems-event-search-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Event Webservice API from Rhombus Systems — 42 operation(s) for event webservice.
  name: Rhombus Systems Event Webservice API
  phrasing_intents:
  - id: createSharedClipGroupV3
    intent: Share several clips in one page
    question: How do I let a partner view a batch of clips together?
  - id: deleteAlertMonitoringThreatCase
    intent: Delete alert monitoring threat cases
    question: How do I clear out threat cases from alert monitoring?
  - id: deleteAlertMonitoringThreatCaseByStatus
    intent: Delete threat cases by status
    question: How do I clear out only the closed threat cases?
  - id: deleteSavedClip
    intent: Delete a saved clip
    question: How do I delete a saved clip?
  - id: deleteSharedClipGroupV2
    intent: Delete a shared clip page
    question: How do I take down a shared clip page?
  - id: dismissAllPolicyAlertsForDevice
    intent: Dismiss all policy alerts on devices
    question: How do I clear every policy alert on a set of devices?
  - id: dismissAllPolicyAlertsV2
    intent: Dismiss all policy alerts in the organization
    question: How do I wipe the whole policy alert queue for my organization at once?
  - id: dismissPolicyAlertV2
    intent: Dismiss a single policy alert
    question: How do I dismiss one policy alert?
  phrasing_ops: 42
  slug: rhombus-systems-event-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Export Webservice API from Rhombus Systems — 16 operation(s) for export webservice.
  name: Rhombus Systems Export Webservice API
  phrasing_intents:
  - id: exportAudit
    intent: Download the audit log
    question: How do I pull the system audit trail for a time window?
  - id: exportClimateEvents
    intent: Download the climate sensor event log
    question: How do I get climate sensor events for a single sensor?
  - id: exportCountReports
    intent: Download a people count report
    question: How do I get a people count report for a location over a date range?
  - id: exportDiagnostic
    intent: Download the diagnostic log
    question: How do I pull diagnostic events for a time window?
  - id: exportDoorEvents
    intent: Download the door event log
    question: How do I get door events for a single door sensor?
  - id: exportEnvironmentalGatewayEvents
    intent: Download environmental gateway event log
    question: How do I get environmental gateway events for a device?
  - id: exportInventory
    intent: Download the device inventory
    question: How do I export the inventory of my cameras and other devices?
  - id: exportMotionEvents
    intent: Download motion events for a sensor
    question: How do I get motion events from a motion sensor?
  phrasing_ops: 16
  slug: rhombus-systems-export-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Face Recognition Event Webservice API from Rhombus Systems — 4 operation(s) for face recognition event webservice.
  name: Rhombus Systems Face Recognition Event Webservice API
  phrasing_intents:
  - id: deleteFaceEvent
    intent: Delete a face recognition event
    question: How do I delete a face recognition event?
  - id: findFaceEventsByOrg
    intent: Find face recognition events for an organization
    question: Which face events has my organization seen?
  - id: getFaceEvent
    intent: Get a face recognition event
    question: What details are stored on a face event?
  - id: updateFaceEvent
    intent: Update a face recognition event
    question: How do I correct the name on a face event?
  phrasing_ops: 4
  slug: rhombus-systems-face-recognition-event-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Face Recognition Matchmaker Webservice API from Rhombus Systems — 9 operation(s) for face recognition matchmaker webservice.
  name: Rhombus Systems Face Recognition Matchmaker Webservice API
  phrasing_intents:
  - id: createFaceMatchmakerFromSighting
    intent: Create a face matchmaker from a sighting
    question: How do I turn a face sighting into a matchmaker?
  - id: deleteFaceMatchmaker
    intent: Delete a face matchmaker
    question: How do I remove a face matchmaker?
  - id: findFaceMatchmakersByOrg
    intent: Find face matchmakers in an org
    question: Which face matchmakers exist in my organization?
  - id: findFaceMatchmakersByPerson
    intent: List face matchmakers for a person
    question: What face matchmakers exist for a given person?
  - id: findFaceUploadMetadataByTransaction
    intent: Find face upload metadata for a transaction
    question: What face images were uploaded in a given transaction?
  - id: getFaceMatchingConfig
    intent: Get face matching configuration
    question: What matching configuration is face recognition using?
  - id: getFaceMatchmaker
    intent: Get a face matchmaker
    question: How do I retrieve one face matchmaker?
  - id: updateFaceMatchingConfig
    intent: Update face matching configuration
    question: How do I raise the confidence threshold for automatic face matches?
  phrasing_ops: 9
  slug: rhombus-systems-face-recognition-matchmaker-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Face Recognition Person Webservice API from Rhombus Systems — 8 operation(s) for face recognition person webservice.
  name: Rhombus Systems Face Recognition Person Webservice API
  phrasing_intents:
  - id: addPersonLabel
    intent: Add a label to a face recognition person
    question: How do I tag a person in face recognition with a label?
  - id: createPerson
    intent: Create a face recognition person
    question: How do I add a new person to face recognition?
  - id: deletePerson
    intent: Delete a face recognition person
    question: How do I remove a person from face recognition?
  - id: findPeopleByOrg
    intent: List all face recognition people in my org
    question: Who has been added to face recognition across my whole organization?
  - id: findPersonLabelsByOrg
    intent: List all person labels in my organization
    question: What labels are available for tagging people in my organization?
  - id: getPerson
    intent: Get a face recognition person
    question: How do I look up a face recognition person by UUID?
  - id: removePersonLabel
    intent: Remove a label from a face recognition person
    question: How do I untag a person in face recognition?
  - id: updatePerson
    intent: Update a face recognition person
    question: How do I change a face recognition person's details?
  phrasing_ops: 8
  slug: rhombus-systems-face-recognition-person-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Feature Webservice API from Rhombus Systems — 5 operation(s) for feature webservice.
  name: Rhombus Systems Feature Webservice API
  phrasing_intents:
  - id: getDeviceEventTypes
    intent: List the event types a device can report
    question: Which event types can a device report, depending on its enabled features?
  - id: getDeviceFeatures
    intent: Get the enabled features of one device
    question: Which features are enabled on a specific device?
  - id: getDeviceFeaturesList
    intent: Get enabled features for several devices
    question: What features are enabled across a list of devices?
  - id: getFeatureCompatabilityMatrix
    intent: Get the feature compatibility matrix
    question: Which Rhombus features are compatible with each other?
  - id: updateDeviceFeatures
    intent: Enable or disable features on a device
    question: How do I turn a feature on or off for a device?
  phrasing_ops: 5
  slug: rhombus-systems-feature-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Guest Management Kiosk Webservice API from Rhombus Systems — 1 operation(s) for guest management kiosk webservice.
  name: Rhombus Systems Guest Management Kiosk Webservice API
  phrasing_intents:
  - id: updateKiosk
    intent: Update kiosk settings
    question: How do I change the settings on a kiosk?
  phrasing_ops: 1
  slug: rhombus-systems-guest-management-kiosk-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Help Webservice API from Rhombus Systems — 7 operation(s) for help webservice.
  name: Rhombus Systems Help Webservice API
  phrasing_intents:
  - id: sendFeedback
    intent: Send feedback about the system
    question: How do I send feedback about the Rhombus system?
  - id: getOpenTickets
    intent: List open support tickets
    question: What support tickets are still open for my organization?
  - id: getOpenTicketsV2
    intent: List open tickets within a date range
    question: Which open tickets were raised between two dates?
  - id: processRMA
    intent: Open a return merchandise authorization
    question: How do I open an RMA for a faulty camera?
  - id: createTicket
    intent: Open a support ticket
    question: How do I open a support ticket for a device issue?
  - id: createTicketWithFile
    intent: Open a support ticket with a file
    question: Can I attach a file when opening a support ticket?
  - id: triageDevice
    intent: Troubleshoot a device connection or recording issue
    question: How do I triage a camera that stopped recording?
  phrasing_ops: 7
  slug: rhombus-systems-help-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Incident Management Integrations Webservice API from Rhombus Systems — 34 operation(s) for incident management integrations webservice.
  name: Rhombus Systems Incident Management Integrations Webservice API
  phrasing_intents:
  - id: deleteDiceIntegration
    intent: Delete a Dice integration
    question: How do I stop Dice from being used with my incidents?
  - id: deleteEmailIntegration
    intent: Delete an email alert integration
    question: Can I stop email alerts going out to our inbox?
  - id: deleteInformacastIntegration
    intent: Delete an Informacast integration
    question: How do I stop Informacast from being triggered by my incidents?
  - id: deleteLumeoIntegration
    intent: Delete a Lumeo integration
    question: How do I stop Lumeo from getting incident alerts?
  - id: deleteMattermostIntegration
    intent: Delete a Mattermost alert integration
    question: Can I stop Mattermost from receiving incident alerts?
  - id: deleteMicrosoftTeamsIntegrationV2
    intent: Delete the Microsoft Teams v2 alert integration
    question: Can I delete the v2 Microsoft Teams alert integration?
  - id: deleteMicrosoftTeamsUser
    intent: Delete a Microsoft Teams user's configuration
    question: How do I remove the configuration for a Microsoft Teams user?
  - id: deleteOpenAIIntegration
    intent: Delete an OpenAI integration
    question: How do I stop OpenAI from being used with my incidents?
  phrasing_ops: 34
  slug: rhombus-systems-incident-management-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Integrations Webservice API from Rhombus Systems — 32 operation(s) for integrations webservice.
  name: Rhombus Systems Integrations Webservice API
  phrasing_intents:
  - id: deleteAmtIntegrationDep
    intent: Delete the AMT badge integration
    question: How do I remove the AMT badge integration from my account?
  - id: deleteDeviceIntegrationDep
    intent: Delete a device integration
    question: How do I disconnect the device integration?
  - id: deleteMattermostIntegrationDep
    intent: Delete the Mattermost alert integration
    question: How do I stop Mattermost from getting alerts?
  - id: deleteOpenAIIntegrationDep
    intent: Delete the OpenAI integration
    question: How do I disconnect OpenAI from my account?
  - id: deleteWebhookIntegrationDep
    intent: Delete the outbound webhook alert integration
    question: How do I delete the outbound webhook alert integration?
  - id: deleteWebhookIntegrationV2Dep
    intent: Delete the entire webhook integration (V2)
    question: How do I delete the entire webhook integration in one call?
  - id: getAmtReadersDep
    intent: List AMT readers for badge integration
    question: Which AMT readers can I assign to cameras for badge integration?
  - id: getApiTokenApplicationsDep
    intent: List open API token requests
    question: Which API token requests are still open for my organization?
  phrasing_ops: 32
  slug: rhombus-systems-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Internal Webservice API from Rhombus Systems — 1 operation(s) for internal webservice.
  name: Rhombus Systems Internal Webservice API
  phrasing_intents:
  - id: sendShipmentShippedEmail
    intent: Send a shipment shipped email
    question: Can I trigger a shipped email for a shipment through the internal API?
  phrasing_ops: 1
  slug: rhombus-systems-internal-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The IoT Integrations Webservice API from Rhombus Systems — 12 operation(s) for iot integrations webservice.
  name: Rhombus Systems IoT Integrations Webservice API
  phrasing_intents:
  - id: deleteHaloIntegration
    intent: Delete the Halo Smart Sensor integration
    question: How do I remove the Halo Smart Sensor integration from my account?
  - id: deleteIntuifaceIntegration
    intent: Delete the Intuiface integration
    question: How do I delete the Intuiface integration?
  - id: deleteOmnialertIntegration
    intent: Delete the Omnialert integration
    question: How do I delete the Omnialert emergency notification integration?
  - id: deleteShellyIntegration
    intent: Delete the Shelly integration
    question: How do I delete the Shelly rules engine integration?
  - id: deleteTritonIntegration
    intent: Delete the Triton audio sensor integration
    question: How do I delete the Triton audio sensor integration?
  - id: getOmnialertIntegration
    intent: Get the Omnialert integration
    question: What are the settings of my Omnialert emergency notification integration?
  - id: getShellyIntegration
    intent: Get the Shelly integration
    question: What are the settings of my Shelly rules engine integration?
  - id: updateHaloIntegration
    intent: Update the Halo Smart Sensor integration
    question: How do I change the settings of the Halo Smart Sensor integration?
  phrasing_ops: 12
  slug: rhombus-systems-iot-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The License Webservice API from Rhombus Systems — 16 operation(s) for license webservice.
  name: Rhombus Systems License Webservice API
  phrasing_intents:
  - id: assignACUDoorLicense
    intent: Assign an access-controlled door license
    question: How do I assign an access-controlled door license to a door?
  - id: assignAlertMonitoringLicense
    intent: Assign an alert monitoring license
    question: How do I assign alert monitoring to a location?
  - id: assignDeviceLicense
    intent: Assign or unassign a device license
    question: How do I assign a license to a camera or device?
  - id: assignGuestManagementLicense
    intent: Assign a guest management license
    question: How do I assign guest management to a location?
  - id: assignLicense
    intent: Assign an add-on license to a device
    question: How do I attach an add-on license to a device?
  - id: findAssignedLicensesByLocation
    intent: List licenses assigned to a location
    question: Which licenses are assigned to a location and its sub-locations?
  - id: getACUDoorLicenses
    intent: List access controlled door licenses
    question: Which access control door licenses does my organization have?
  - id: getACUDoorLicensesForClientOrg
    intent: List access-controlled door licenses for a client
    question: What door licenses are available to a client organization?
  phrasing_ops: 16
  slug: rhombus-systems-license-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Location Webservice API from Rhombus Systems — 13 operation(s) for location webservice.
  name: Rhombus Systems Location Webservice API
  phrasing_intents:
  - id: addLocationLabel
    intent: Add a label to a location
    question: How do I tag a location with a label?
  - id: createlocation
    intent: Create a location
    question: How do I add a new location to my organization?
  - id: deleteLocation
    intent: Delete a location
    question: How do I remove a location from my organization?
  - id: geoCode
    intent: Geocode an address
    question: How do I get latitude and longitude for an address?
  - id: getLocation
    intent: Get a location
    question: How do I look up a location by its UUID?
  - id: getLocationLabelsForOrg
    intent: List all location labels in my organization
    question: What location labels exist in my organization?
  - id: getLocations
    intent: List locations in the organization
    question: How do I list all locations in my organization?
  - id: getLocationsAssociatedToLocationLabelsByOrg
    intent: Find locations grouped by their labels
    question: Which locations in my organization carry location labels?
  phrasing_ops: 13
  slug: rhombus-systems-location-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Lockdown Plan Webservice API from Rhombus Systems — 17 operation(s) for lockdown plan webservice.
  name: Rhombus Systems Lockdown Plan Webservice API
  phrasing_intents:
  - id: activateLockdownForLocation
    intent: Activate lockdown at a location
    question: How do I trigger a lockdown at a location?
  - id: createLocationLockdownPlan
    intent: Create a location lockdown plan
    question: How do I create a lockdown plan for a location?
  - id: createLockdownRuleForLocation
    intent: Create a lockdown rule for a location
    question: How do I set up a lockdown plan rule for a room or entrance?
  - id: deactivateLockdownForLocation
    intent: Deactivate lockdown at a location
    question: How do I turn off lockdown at a location?
  - id: deleteLocationLockdownState
    intent: Stop tracking lockdown state at a location
    question: How do I stop tracking lockdown state for a location?
  - id: deleteLockdownPlan
    intent: Delete a lockdown plan
    question: How do I delete a lockdown plan?
  - id: deleteLockdownRuleForLocation
    intent: Delete a lockdown rule at a location
    question: How do I remove a lockdown rule from a location?
  - id: disableLockdownTestModeForLocation
    intent: Disable lockdown test mode at a location
    question: How do I turn off lockdown test mode at a location?
  phrasing_ops: 17
  slug: rhombus-systems-lockdown-plan-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Logistics Webservice API from Rhombus Systems — 4 operation(s) for logistics webservice.
  name: Rhombus Systems Logistics Webservice API
  phrasing_intents:
  - id: getActiveRMAs
    intent: List device UUIDs for active RMAs
    question: Which devices have active return material authorizations?
  - id: getRMAs
    intent: List all RMAs
    question: What return authorizations have been issued for my devices?
  - id: getShipments
    intent: List shipments
    question: Which devices have been shipped out recently?
  - id: getWarrantyApprovedRMAs
    intent: List warranty-approved RMAs
    question: Which RMAs were approved under warranty?
  phrasing_ops: 4
  slug: rhombus-systems-logistics-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Media Device Webservice API from Rhombus Systems — 1 operation(s) for media device webservice.
  name: Rhombus Systems Media Device Webservice API
  phrasing_intents:
  - id: getBulkMediaDeviceDetails
    intent: Get media details for video devices
    question: How do I get media information for several video-supporting devices at once?
  phrasing_ops: 1
  slug: rhombus-systems-media-device-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The OAuth Webservice API from Rhombus Systems — 6 operation(s) for oauth webservice.
  name: Rhombus Systems OAuth Webservice API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth authorization flow
    question: How do I begin the OAuth authorization flow for my application?
  - id: deleteApplication
    intent: Delete an OAuth application
    question: How do I delete an OAuth application I registered?
  - id: getAllApplicationsForOrg
    intent: List OAuth applications for an organization
    question: Which OAuth applications are registered on my Rhombus organization?
  - id: getApplicationByClientId
    intent: Get an OAuth application by client ID
    question: How do I look up one OAuth application by its client ID?
  - id: submitApplication
    intent: Register a new OAuth application
    question: How do I register a new OAuth application with Rhombus?
  - id: updateApplication
    intent: Update an OAuth application
    question: How do I change the redirect URI of an existing OAuth application?
  phrasing_ops: 6
  slug: rhombus-systems-oauth-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Occupancy Webservice API from Rhombus Systems — 4 operation(s) for occupancy webservice.
  name: Rhombus Systems Occupancy Webservice API
  phrasing_intents:
  - id: getMinimalOccupancySensorStateList
    intent: Get basic state of all proximity tags
    question: What is the current occupancy state of every proximity tag in my organization?
  - id: getOccupancyEventsForSensor
    intent: Get recent events for a proximity tag
    question: How do I see recent occupancy events for one proximity tag?
  - id: getOccupancyPresenceWindows
    intent: Get stored video presence windows for a sensor
    question: Where can I get the stored video presence windows for a proximity tag?
  - id: updateOccupancySensorDetails
    intent: Update an occupancy sensor's details
    question: How do I rename or reposition an occupancy sensor?
  phrasing_ops: 4
  slug: rhombus-systems-occupancy-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Org Integrations Webservice API from Rhombus Systems — 4 operation(s) for org integrations webservice.
  name: Rhombus Systems Org Integrations Webservice API
  phrasing_intents:
  - id: getApiTokens
    intent: List an organization's API tokens
    question: Which API keys have been issued to my organization?
  - id: getOrgIntegrations
    intent: List organization integrations (legacy)
    question: What third-party integrations are connected to my organization?
  - id: getOrgIntegrationsV2
    intent: List organization integrations (V2)
    question: Which integrations are connected to my organization through the V2 endpoint?
  - id: revokeApiToken
    intent: Revoke an organization API token
    question: How do I permanently remove an API key from my organization?
  phrasing_ops: 4
  slug: rhombus-systems-org-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Org Webservice API from Rhombus Systems — 47 operation(s) for org webservice.
  name: Rhombus Systems Org Webservice API
  phrasing_intents:
  - id: claimActivationToken
    intent: Claim an activation token for an organization
    question: How do I claim an activation token for my organization?
  - id: claimShipmentRegistrationToken
    intent: Claim a shipment registration token
    question: How do I claim a shipment registration token for an organization?
  - id: createOrUpdateHealthNotificationRule
    intent: Create or update a health notification rule
    question: How do I set up a time- or size-based health notification rule?
  - id: createPendingRegistration
    intent: Create a pending hardware registration
    question: How do I register a device that hasn't connected yet?
  - id: deleteCloudArchivingConfig
    intent: Delete a cloud archiving config
    question: How do I remove a cloud archiving configuration?
  - id: deleteHealthNotificationRule
    intent: Delete a health notification rule
    question: How do I delete a time- or size-based health notification rule?
  - id: deleteKeypadLogo
    intent: Remove the keypad logo
    question: How do I clear the custom logo shown on keypads?
  - id: deleteRhombusKeyLogo
    intent: Remove the Rhombus Key logo
    question: How do I clear the custom logo on Rhombus Key?
  phrasing_ops: 47
  slug: rhombus-systems-org-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Partner Webservice API from Rhombus Systems — 22 operation(s) for partner webservice.
  name: Rhombus Systems Partner Webservice API
  phrasing_intents:
  - id: createPartnerClient
    intent: Create a client account
    question: How do I create a new client account for a customer?
  - id: customizeClient
    intent: Customize a client account
    question: How do I apply partner customizations to a client account?
  - id: customizeClientDevice
    intent: Customize a client device
    question: How do I change the audio or video settings on a client's device?
  - id: deletePartnerClient
    intent: Delete a client account
    question: How do I delete a client account I no longer manage?
  - id: partner_getApiTokenApplications
    intent: List open API token requests
    question: Which API token requests are still open for my organization?
  - id: partner_getApiTokens
    intent: List API tokens for a partner
    question: What API keys have been issued to my partner account?
  - id: getClaimKeysForPartnerOrg
    intent: Get claim keys for a partner organization
    question: What claim keys belong to my partner organization?
  - id: getClientDevices
    intent: List devices for one client
    question: Which devices are registered to a specific client?
  phrasing_ops: 22
  slug: rhombus-systems-partner-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Permission Webservice API from Rhombus Systems — 10 operation(s) for permission webservice.
  name: Rhombus Systems Permission Webservice API
  phrasing_intents:
  - id: createPartnerPermissionGroup
    intent: Create a partner permission group
    question: How do I create a permission group for my partner users?
  - id: createPermissionGroup
    intent: Create a user permission group
    question: How do I create a permission group for my own users?
  - id: deletePartnerPermissionGroup
    intent: Delete a partner permission group
    question: How do I delete a permission group I created for partner users?
  - id: deletePermissionGroup
    intent: Delete a user permission group
    question: How do I delete a permission group for my own users?
  - id: getPartnerPermissionGroups
    intent: List the partner permission groups for my organization
    question: Which partner permission groups are set up for my organization?
  - id: getPermissionGroups
    intent: List all permission groups in the organization
    question: Which permission groups exist in my organization?
  - id: getPermissionsForCurrentPartner
    intent: Check what the current partner user can access
    question: What permissions does the partner user behind my partner API token have?
  - id: getPermissionsForCurrentUser
    intent: Check what my user or API token can access
    question: Which devices and features is my user or API token allowed to use?
  phrasing_ops: 10
  slug: rhombus-systems-permission-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Policy Webservice API from Rhombus Systems — 54 operation(s) for policy webservice.
  name: Rhombus Systems Policy Webservice API
  phrasing_intents:
  - id: createAccessControlledDoorPolicy
    intent: Create a policy for an access controlled door
    question: How do I create a policy for an access controlled door?
  - id: createAudioPolicy
    intent: Create a policy for an audio gateway
    question: How do I create a policy for an audio gateway?
  - id: createCameraPolicy
    intent: Create a policy for a camera
    question: How do I create a policy for a camera?
  - id: createClimatePolicy
    intent: Create a policy for a climate sensor
    question: How do I create a policy for a climate sensor?
  - id: createDoorPolicy
    intent: Create a policy for a door sensor
    question: How do I create a policy for a door sensor?
  - id: createOccupancyPolicy
    intent: Create a policy for an occupancy sensor
    question: How do I create a policy for an occupancy sensor?
  - id: createPolicyAddendumForLocation
    intent: Add a policy addendum to a location
    question: How do I add a policy addendum to a location for a set of activities?
  - id: createPolicyAddendumsForDevices
    intent: Add policy addendums to several devices
    question: How do I add a policy addendum to a list of devices?
  phrasing_ops: 54
  slug: rhombus-systems-policy-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Proximity Webservice API from Rhombus Systems — 4 operation(s) for proximity webservice.
  name: Rhombus Systems Proximity Webservice API
  phrasing_intents:
  - id: getLocomotionEventsForTag
    intent: Get locomotion events for a tag
    question: How do I see when a tagged person moved?
  - id: getMinimalProximityStateList
    intent: List basic state of all proximity tags
    question: Can I get a basic state summary for every proximity tag at once?
  - id: getProximityEventsForTags
    intent: Get recent proximity events for a tag
    question: How do I see recent proximity events for a tag?
  - id: updateProximitySensorDetails
    intent: Update a proximity tag's details
    question: How do I rename or re-image a proximity tag?
  phrasing_ops: 4
  slug: rhombus-systems-proximity-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The RapidSOS Webservice API from Rhombus Systems — 1 operation(s) for rapidsos webservice.
  name: Rhombus Systems RapidSOS Webservice API
  phrasing_intents:
  - id: getNearbyFeeds
    intent: Find RapidSOS feeds near a location
    question: Which RapidSOS feeds are closest to a latitude and longitude?
  phrasing_ops: 1
  slug: rhombus-systems-rapidsos-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Relay Webservice API from Rhombus Systems — 27 operation(s) for relay webservice.
  name: Rhombus Systems Relay Webservice API
  phrasing_intents:
  - id: addThirdPartyCameraViaOnvif
    intent: Probe and provision a third-party camera over ONVIF
    question: How do I auto-provision a third-party camera by probing its IP over ONVIF?
  - id: assignThirdPartyCameraToNVR
    intent: Assign a discovered camera to an NVR
    question: How do I assign a camera I discovered to an NVR?
  - id: assignThirdPartyCameraToRelayCamera
    intent: Assign a camera to a relay camera
    question: How do I assign a discovered camera to a relay camera?
  - id: assignThirdPartyMultiFacetCameraToNVR
    intent: Assign a multi-sensor third-party camera to an NVR
    question: How do I attach a multi-sensor camera to an NVR so each lens shows separately?
  - id: authenticateThirdPartyCamera
    intent: Validate credentials for a third-party camera
    question: How do I test that the RTSP credentials for a third-party camera work?
  - id: createThirdPartyCameraPassword
    intent: Create a saved password for a third-party camera
    question: How do I save a password for a third-party camera?
  - id: deleteThirdPartyCameraDiscovery
    intent: Delete a third-party camera discovery
    question: How do I remove a camera discovery that has no assignments?
  - id: deleteThirdPartyCameraPassword
    intent: Delete a saved third-party camera password
    question: How do I remove a saved password for a third-party camera?
  phrasing_ops: 27
  slug: rhombus-systems-relay-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Report Webservice API from Rhombus Systems — 30 operation(s) for report webservice.
  name: Rhombus Systems Report Webservice API
  phrasing_intents:
  - id: getAuditFeed
    intent: Get the organization's audit log
    question: What has changed in my Rhombus organization recently?
  - id: getBatchThresholdCrossingCountReport
    intent: Count threshold crossings for devices
    question: How many times did my devices cross a threshold in a time window?
  - id: getCountReport
    intent: Get a deprecated face count report
    question: Is the older face count report still available?
  - id: getCountReportV2
    intent: Get face count reports
    question: How many face events happened in a given interval?
  - id: getCountReports
    intent: Get face event counts for a time range
    question: How many people walked through this door in the last day?
  - id: getCountReportsForDevicesAtLocation
    intent: Get face counts per device at a location
    question: How many face events happened at each device in a location?
  - id: getCustomEventsBinaryCounts
    intent: Count boolean custom event values
    question: How many times did a custom prompt return true or false?
  - id: getCustomEventsNumericCounts
    intent: Aggregate numeric custom event values
    question: What is the average, min and max of numeric custom event values?
  phrasing_ops: 30
  slug: rhombus-systems-report-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Rules Records Webservice API from Rhombus Systems — 3 operation(s) for rules records webservice.
  name: Rhombus Systems Rules Records Webservice API
  phrasing_intents:
  - id: deleteRulesEventRecord
    intent: Delete a rules event record
    question: How do I remove a rules event record from the history?
  - id: getLatestRulesEventRecords
    intent: Get the latest rules event records
    question: What were the most recent rules events triggered?
  - id: getRulesEventRecords
    intent: Find rules event records
    question: Which rules events happened between two times?
  phrasing_ops: 3
  slug: rhombus-systems-rules-records-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Rules Webservice API from Rhombus Systems — 10 operation(s) for rules webservice.
  name: Rhombus Systems Rules Webservice API
  phrasing_intents:
  - id: createRule
    intent: Create a rule
    question: How do I create a new rule that fires when a door is opened?
  - id: deleteIncomingWebhookToken
    intent: Revoke an incoming webhook trigger token
    question: How do I stop an incoming webhook URL from firing rules?
  - id: deleteRule
    intent: Delete a rule
    question: How do I delete a rule I no longer need?
  - id: deleteRulePauseSetting
    intent: Delete a rule pause setting
    question: How do I clear a scheduled pause on a rule?
  - id: generateIncomingWebhookToken
    intent: Generate an incoming webhook trigger URL
    question: How do I get a public URL that fires an incoming webhook rule when I POST to it?
  - id: getRulePauseSettings
    intent: Get current and planned rule pauses
    question: Which rules are currently paused or scheduled to pause?
  - id: getRulesFiltered
    intent: List rules of certain types or for certain devices
    question: Which rules are of a particular type?
  - id: getRulesForOrg
    intent: List all rules in the organization
    question: What rules exist across my whole organization?
  phrasing_ops: 10
  slug: rhombus-systems-rules-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Scene Query Webservice API from Rhombus Systems — 9 operation(s) for scene query webservice.
  name: Rhombus Systems Scene Query Webservice API
  phrasing_intents:
  - id: adHocPrompt
    intent: Run a saved scene query prompt ad-hoc
    question: How do I run a saved prompt on a camera right now?
  - id: createPromptConfiguration
    intent: Create a scene query prompt configuration
    question: How do I save a new prompt configuration for a camera?
  - id: deletePromptConfiguration
    intent: Delete a scene query prompt configuration
    question: How do I remove a prompt configuration I no longer use?
  - id: findAllPromptConfigurations
    intent: List all scene query prompt configurations
    question: What scene query prompt configurations are set up in my account?
  - id: getPromptConfiguration
    intent: Get one scene query prompt configuration
    question: What prompt text and schedule does a saved prompt use?
  - id: optimizePromptChat
    intent: Optimize a scene query prompt interactively
    question: Can I chat with Gemini to refine a scene query prompt?
  - id: selectiveUpdatePromptConfiguration
    intent: Update fields of a prompt configuration
    question: Can I deactivate a prompt without deleting it?
  - id: triggerPrompt
    intent: Run a custom scene query prompt on a device
    question: How do I trigger a custom scene query prompt on a camera?
  phrasing_ops: 9
  slug: rhombus-systems-scene-query-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Schedule Webservice API from Rhombus Systems — 12 operation(s) for schedule webservice.
  name: Rhombus Systems Schedule Webservice API
  phrasing_intents:
  - id: createAbsoluteSchedule
    intent: Create an absolute schedule
    question: How do I schedule a camera to record at a fixed time every day?
  - id: createRelativeDateTimeIntervalsSchedule
    intent: Create a one-time relative schedule
    question: Can I schedule a camera for a single event that starts a set time after motion is detected?
  - id: createRelativeSchedule
    intent: Create a realtime relative schedule
    question: How do I set up a camera to record for a fixed duration after motion is detected?
  - id: createWeeklySchedule
    intent: Create a weekly schedule
    question: How do I schedule a camera to record every weekday at a set time?
  - id: deleteScheduleV2
    intent: Delete a schedule
    question: How do I remove a schedule I no longer need?
  - id: findAbsoluteSchedule
    intent: Find an absolute schedule
    question: Can I look up an absolute schedule by its UUID?
  - id: findRelativeDateTimeIntervalsSchedule
    intent: Find a one-time relative schedule
    question: Can I look up a one-time relative datetime schedule by UUID?
  - id: findRelativeSchedule
    intent: Find a relative schedule
    question: Can I look up a relative schedule by its UUID?
  phrasing_ops: 12
  slug: rhombus-systems-schedule-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Search Webservice API from Rhombus Systems — 4 operation(s) for search webservice.
  name: Rhombus Systems Search Webservice API
  phrasing_intents:
  - id: searchLicensePlates
    intent: Fuzzy search license plate sightings
    question: How do I find license plate sightings with a partial plate number?
  - id: searchObjectsByColor
    intent: Search objects by color
    question: How do I find objects seen on camera that match a color?
  - id: searchSimilarObjectEmbeddings
    intent: Find objects similar to an embedding
    question: How do I find objects similar to a detected embedding?
  - id: searchSimilarObjectEmbeddingsByText
    intent: Find objects similar to text
    question: How do I find objects similar to a description like red sedan?
  phrasing_ops: 4
  slug: rhombus-systems-search-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Sensor Webservice API from Rhombus Systems — 3 operation(s) for sensor webservice.
  name: Rhombus Systems Sensor Webservice API
  phrasing_intents:
  - id: getSensorFootageSensorSeekpointsForCamera
    intent: Get sensor seekpoints for a camera
    question: Where can I find the sensor events detected by a camera over a time range?
  - id: getFootageSensorSeekpointsForLocation
    intent: Get sensor seekpoints for a location
    question: Which sensor events happened at a location during a time window?
  - id: getFootageSensorSeekpointsForSensor
    intent: Get seekpoints for camera activity
    question: How do I find the times when a camera detected movement?
  phrasing_ops: 3
  slug: rhombus-systems-sensor-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Service Management Integrations Webservice API from Rhombus Systems — 14 operation(s) for service management integrations webservice.
  name: Rhombus Systems Service Management Integrations Webservice API
  phrasing_intents:
  - id: createEnvoyInvite
    intent: Create an Envoy visitor invite
    question: How do I create an Envoy invite for a visitor?
  - id: deleteEnvoyIntegration
    intent: Delete the Envoy badge integration
    question: How do I remove the Envoy badge integration from my account?
  - id: deleteEnvoyIntegrationV2
    intent: Delete the Envoy integration (V2)
    question: Is there a V2 endpoint for deleting the Envoy integration?
  - id: deleteToastIntegration
    intent: Delete the Toast integration
    question: How do I disconnect my Toast integration?
  - id: deleteToastIntegrationV2
    intent: Delete the Toast integration (V2)
    question: Is there a V2 endpoint for deleting the Toast integration?
  - id: getCalendlyEventDetails
    intent: Get Calendly event details
    question: How do I get the details of a Calendly event?
  - id: getEnvoyIntegration
    intent: Get the Envoy integration
    question: Which Envoy integration settings are configured on my account?
  - id: getToastIntegration
    intent: Get the Toast integration
    question: Which Toast integration settings are configured on my account?
  phrasing_ops: 14
  slug: rhombus-systems-service-management-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Storage Integrations Webservice API from Rhombus Systems — 18 operation(s) for storage integrations webservice.
  name: Rhombus Systems Storage Integrations Webservice API
  phrasing_intents:
  - id: deleteAwsIntegration
    intent: Delete an AWS S3 clip storage integration
    question: Can I disconnect the S3 bucket where my Rhombus clips are stored?
  - id: deleteBoxIntegration
    intent: Delete a Box clip storage integration
    question: Can I stop saving my clips to Box?
  - id: deleteDropboxIntegration
    intent: Delete a Dropbox clip storage integration
    question: How do I unlink Dropbox from my clip storage?
  - id: deleteGoogleIntegration
    intent: Delete the original Google Drive clip integration
    question: Can I remove the older Google Drive clip storage integration?
  - id: deleteGoogleIntegrationV2
    intent: Delete a Google Drive V2 clip integration
    question: How do I remove the Google Drive V2 clip storage link?
  - id: deleteOffice365Integration
    intent: Delete an Office 365 SharePoint clip integration
    question: Can I disconnect SharePoint from my clip storage?
  - id: getGoogleIntegration
    intent: Get the Google Drive clip storage integration
    question: Is Google Drive currently set up for my clip storage?
  - id: initiateDropboxOAuth
    intent: Start Dropbox OAuth for clip storage
    question: How do I connect my Dropbox account for saving clips?
  phrasing_ops: 18
  slug: rhombus-systems-storage-integrations-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The TvOs Config Webservice API from Rhombus Systems — 3 operation(s) for tvos config webservice.
  name: Rhombus Systems TvOs Config Webservice API
  phrasing_intents:
  - id: getTvOsConfig
    intent: Get one Apple TV client config
    question: How do I read the detailed settings of one Apple TV client configuration?
  - id: getTvOsConfigsForOrg
    intent: List all Apple TV client configurations
    question: Which Apple TV client configurations exist for my organization?
  - id: updateTvOsConfig
    intent: Update an Apple TV client config
    question: How do I change the settings of an Apple TV client configuration?
  phrasing_ops: 3
  slug: rhombus-systems-tvos-config-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Upload Webservice API from Rhombus Systems — 7 operation(s) for upload webservice.
  name: Rhombus Systems Upload Webservice API
  phrasing_intents:
  - id: uploadBadgeTemplateImages
    intent: Upload images for badge templates
    question: How do I upload logo images for employee badge templates?
  - id: bulkUploadUserProfilePhotos
    intent: Upload many user profile pictures at once
    question: Can I upload dozens of user profile pictures in one request?
  - id: uploadCompanyLogo
    intent: Upload a company logo
    question: How do I upload my company's logo?
  - id: uploadNewFloorPlan
    intent: Upload a new floorplan image
    question: How do I upload a new floorplan for a location?
  - id: uploadGuestManagementDocument
    intent: Upload a guest management document
    question: How do I upload a guest management PDF for e-signature?
  - id: uploadKeypadLogo
    intent: Upload a keypad device logo
    question: How do I upload a logo for keypad devices?
  - id: uploadRhombusKeyLogo
    intent: Upload a Rhombus key device logo
    question: How do I upload a logo for Rhombus key devices?
  phrasing_ops: 7
  slug: rhombus-systems-upload-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The User Metadata Webservice API from Rhombus Systems — 8 operation(s) for user metadata webservice.
  name: Rhombus Systems User Metadata Webservice API
  phrasing_intents:
  - id: createUserMetadataFieldTemplate
    intent: Create a template for user metadata fields
    question: How do I add a new custom field for user data that every user can fill in?
  - id: deleteUserMetadataField
    intent: Remove a user's value for a metadata field
    question: How do I clear a custom field value for one user without deleting the field template?
  - id: deleteUserMetadataFieldTemplate
    intent: Delete a user metadata field template and its data
    question: How do I permanently remove a custom user field and all the user values for it?
  - id: findAllUserMetadataFieldsByOrg
    intent: Get every user's metadata values across the org
    question: How can I pull every user's custom metadata values across the whole org in one call?
  - id: findUserMetadataFieldTemplates
    intent: List custom user metadata field templates
    question: Which custom user metadata field templates does my org have?
  - id: findUserMetadataFields
    intent: Get a user's metadata field values
    question: What custom field values has a specific user saved?
  - id: saveUserMetadataFields
    intent: Save custom metadata values for a user
    question: How do I save custom field values for a user?
  - id: updateUserMetadataFieldTemplate
    intent: Update a user metadata field template
    question: Can I change the description of an existing user metadata field?
  phrasing_ops: 8
  slug: rhombus-systems-user-metadata-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The User Webservice API from Rhombus Systems — 12 operation(s) for user webservice.
  name: Rhombus Systems User Webservice API
  phrasing_intents:
  - id: updateCurrentUserNotificationSettings
    intent: Update my own notification settings
    question: How do I stop receiving summary emails myself?
  - id: assignEmailToUser
    intent: Assign an email to a user
    question: How do I attach an email address to a user who doesn't have one yet?
  - id: createUser
    intent: Create a user in the organization
    question: How do I add a new employee to my organization?
  - id: deleteUser
    intent: Delete a user from the organization
    question: How do I remove a user from my organization?
  - id: getPartnerUsersInOrg
    intent: List partner users in my organization
    question: Which partner users have access to my organization and what permissions do they have?
  - id: getUsersInOrg
    intent: List all users in my organization
    question: Who are all the users in my organization, with their notification settings?
  - id: updatePartnerUser
    intent: Update a partner user's details
    question: How do I change a partner user's name or MFA setting?
  - id: updatePartnerUserNotificationSettings
    intent: Update a partner user's notification settings
    question: How do I change how often a partner user gets summary emails?
  phrasing_ops: 12
  slug: rhombus-systems-user-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Vehicle Webservice API from Rhombus Systems — 12 operation(s) for vehicle webservice.
  name: Rhombus Systems Vehicle Webservice API
  phrasing_intents:
  - id: addVehicleLabel
    intent: Add a label to a vehicle
    question: How do I tag a license plate as a company car?
  - id: associateEventsToVehicle
    intent: Associate events with a saved vehicle
    question: How do I link past events to a vehicle I saved later?
  - id: deleteVehicle
    intent: Delete a saved vehicle
    question: How do I remove a vehicle I saved by mistake?
  - id: getRecentVehicleEvents
    intent: List recent vehicle events across devices
    question: What vehicles were detected recently across my cameras?
  - id: getRecentVehicleEventsByLocation
    intent: List recent vehicle events at a location
    question: Which vehicles were detected at a specific location recently?
  - id: getRecentVehicleEventsForVehicle
    intent: List recent events for one vehicle
    question: What has my saved vehicle been detected doing recently?
  - id: getVehicleEvents
    intent: Search vehicle events across the organization
    question: Which vehicles were detected with a fuzzy license plate match?
  - id: getVehicleLabelsForOrg
    intent: List vehicle labels in my organization
    question: What vehicle labels are set up in my organization?
  phrasing_ops: 12
  slug: rhombus-systems-vehicle-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Video Webservice API from Rhombus Systems — 21 operation(s) for video webservice.
  name: Rhombus Systems Video Webservice API
  phrasing_intents:
  - id: cancelSplice
    intent: Cancel a spliced clip (legacy)
    question: Can I cancel a spliced clip with the older cancelSplice endpoint?
  - id: cancelSpliceV2
    intent: Cancel spliced clips
    question: Can I cancel several spliced clips at once?
  - id: createSharedTimelapseGroup
    intent: Share multiple timelapses in one link
    question: Can I share several timelapses together in a single link?
  - id: deleteSharedTimelapseGroup
    intent: Delete a shared timelapse link
    question: Can I delete a shared timelapse link?
  - id: deleteTimelapseClips
    intent: Delete timelapse clips
    question: Can I delete a timelapse clip?
  - id: generateRangedTimelapseClip
    intent: Generate a timelapse from device time ranges
    question: Can I generate a timelapse where each camera only contributes during its own time ranges?
  - id: generateTimelapseClip
    intent: Generate a timelapse
    question: Can I generate a timelapse of a camera's footage over a time range?
  - id: getExactFrameData
    intent: Get a frame's bytes at a timestamp
    question: Can I fetch the raw bytes of a frame at a specific time?
  phrasing_ops: 21
  slug: rhombus-systems-video-webservice-api
- baseURL: https://api2.rhombussystems.com/api
  baseurl_source: declared
  description: The Webhook Integrations Webservice API from Rhombus Systems — 7 operation(s) for webhook integrations webservice.
  name: Rhombus Systems Webhook Integrations Webservice API
  phrasing_intents:
  - id: deleteWebhookIntegration
    intent: Delete an outbound webhook integration
    question: How do I stop Rhombus from sending alerts to my webhook URL?
  - id: deleteWebhookIntegrationV2
    intent: Delete a webhook integration permanently
    question: Can I permanently wipe out my whole webhook integration with the V2 delete call?
  - id: getWebhookIntegration
    intent: Get a webhook integration
    question: What settings does my webhook integration have?
  - id: subscribeZapierWebhook
    intent: Subscribe a Zapier webhook
    question: How do I send door sensor events to Zapier?
  - id: unsubscribeZapierWebhook
    intent: Unsubscribe a Zapier webhook
    question: How do I stop Zapier from receiving my webhook alerts?
  - id: updateWebhookIntegration
    intent: Update an outbound webhook integration
    question: How do I change the URL of an existing webhook integration?
  - id: updateWebhookIntegrationV2
    intent: Update a preexisting webhook (v2)
    question: Can I change the URL of a webhook I already set up?
  phrasing_ops: 7
  slug: rhombus-systems-webhook-integrations-webservice-api
artifact_total: 85
asyncapis:
- description: ''
  name: Rhombus Systems Webhooks
  slug: rhombus-systems-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rhombus-systems/capabilities/rhombus-systems-capability-edges.yml
  title: Rhombus Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/rhombus-systems-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rhombus-systems/overlays/rhombus-systems-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rhombus-systems-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/security/rhombus-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rhombus-systems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/security/rhombus-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhombus-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/authentication/rhombus-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rhombus-systems-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rhombus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.rhombus.community/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.rhombus.community/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.rhombus.community/_llms/en/api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.rhombus.community/index.md
- group: operate
  title: ''
  type: Support
  url: https://www.rhombus.community/
- group: company
  title: ''
  type: Blog
  url: https://www.rhombus.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RhombusSystems
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rhombus.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://console.rhombus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rhombus.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rhombus.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rhombus.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.rhombus.com/trust/
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/security/rhombus-systems-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rhombus-systems-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/rhombus-systems/packages/rhombus-systems-packages.yml
  title: ''
  type: Packages
  url: packages/rhombus-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/rhombus-systems/packages/rhombus-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/rhombus-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/rhombus-systems/cli/rhombus-systems-cli.yml
  title: ''
  type: CLI
  url: cli/rhombus-systems-cli.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/components/rhombus-systems-components.yml
  title: ''
  type: Components
  url: components/rhombus-systems-components.yml
- group: agent
  href: https://artifacts.apis.io/rhombus-systems/well-known/rhombus-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rhombus-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/rhombus-systems/well-known/rhombus-systems-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/rhombus-systems-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/well-known/rhombus-systems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rhombus-systems-security.txt
- group: agent
  href: https://artifacts.apis.io/rhombus-systems/mcp/rhombus-systems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rhombus-systems-mcp.yml
- group: build
  href: https://artifacts.apis.io/rhombus-systems/mcp/rhombus-systems-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rhombus-systems-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/rhombus-systems/a2a/rhombus-systems-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rhombus-systems-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rhombus-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rhombus-systems/llms/rhombus-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhombus-systems-llms.txt
- group: design
  href: https://artifacts.apis.io/rhombus-systems/conformance/rhombus-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rhombus-systems-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rhombus-systems/conformance/rhombus-systems-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rhombus-systems-conformance.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/errors/rhombus-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rhombus-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/lifecycle/rhombus-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rhombus-systems-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rhombus-systems/lifecycle/rhombus-systems-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rhombus-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/conventions/rhombus-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rhombus-systems-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rhombus-systems/changelog/rhombus-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rhombus-systems-changelog.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/data-model/rhombus-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rhombus-systems-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/rhombus-systems/plans/rhombus-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rhombus-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rhombus-systems/rate-limits/rhombus-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rhombus-systems-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rhombus-systems/asyncapi/rhombus-systems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rhombus-systems-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/rhombus-systems/asyncapi/rhombus-systems-console-websocket-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/rhombus-systems-console-websocket-asyncapi.json
- group: commercial
  href: https://artifacts.apis.io/rhombus-systems/terms/rhombus-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rhombus-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rhombus-systems/privacy/rhombus-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhombus-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rhombus-systems/compliance/rhombus-systems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rhombus-systems-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rhombussystems/claude-code-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.rhombus.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rhombus.com/.well-known/agent-skills/index.json
created: '2026-08-26'
description: 'Rhombus Systems is a Sacramento, California enterprise physical-security platform that unifies AI-powered security cameras, door access control, environmental and IoT sensors, audio gateways and TMA Five Diamond alarm monitoring in a single cloud console. The platform is API-first: every feature in the web console, mobile apps and firmware is backed by the same public REST API, which publishes an OpenAPI 3.0 contract of 952 operations across 64 service groups covering cameras and video streaming, access control credentials and doors, lockdown plans, face recognition, license plate and vehicle recognition, scene query, occupancy and reporting, policy alerts, webhooks, partner/MSP org management, and SAML SSO with SCIM provisioning. Rhombus also ships an AsyncAPI 3.0 contract for its STOMP-over-WebSocket change-event stream, an RFC 9727 API catalog, RFC 9728/8414 OAuth discovery, an A2A agent card, an llms.txt family, a Model Context Protocol server, a Go CLI, a React SDK, and
  a published Claude Code skills library.'
finops:
- has_sources: true
  method: derived
  name: Rhombus Systems Finops
  primary_unit: camera
  service_category: ''
  slug: rhombus-systems-finops
  template: false
image: https://rhombus.com/img/meta-homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.rhombus.community requiring an API key; 3 tools listed.
  name: Rhombus Systems MCP Server
  slug: rhombus-systems-mcp-yml
modified: '2026-08-26'
name: Rhombus Systems
nav: Providers
network: true
overview: 'Rhombus Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Rhombus Console WebSocket API, Access Control Integrations Webservice API, Access Control Webservice API, and 62 more. Tagged areas include Physical Security, Video Surveillance, Access Control, IoT Sensors, and Cloud Video Management.


  The Rhombus Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rhombus Systems'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Rhombus Systems Plans Pricing
  plan_count: 12
  slug: rhombus-systems-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Rhombus Systems Rate Limits
  slug: rhombus-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Rhombus Systems API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 18
  slug: rhombus-systems-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.85
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 66.1
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 63.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 64
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/rhombus-systems/rhombus-systems-2026-09-02T153758.png
security:
- kind: authentication
  name: Rhombus Systems Authentication
  slug: rhombus-systems-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Rhombus Systems Domain Security
  slug: rhombus-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rhombus Systems Vulnerability Disclosure
  slug: rhombus-systems-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rhombus Systems Trust Center
  slug: rhombus-systems-trust-center
  summary_line: SOC 2, GDPR, HIPAA, PCI, BIPA, PIPEDA, CMMC, NIST, CJIS, NDAA, TAA
skill_count: 10
skills:
- name: rhombus-cli
  slug: rhombus-systems-cli-skill
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-cli-skill.md
- name: rhombus-cross-client-reporting
  slug: rhombus-systems-cross-client-reporting
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-cross-client-reporting.md
- name: rhombus-deployment-context
  slug: rhombus-systems-deployment-context
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-deployment-context.md
- name: rhombus-edge-streaming
  slug: rhombus-systems-edge-streaming
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-edge-streaming.md
- name: rhombus-mind
  slug: rhombus-systems-mind
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-mind.md
- name: rhombus-partner-cli
  slug: rhombus-systems-partner-cli
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-partner-cli.md
- name: rhombus-partner-onboarding
  slug: rhombus-systems-partner-onboarding
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-partner-onboarding.md
- name: rhombus-api
  slug: rhombus-systems-rhombus-api
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-rhombus-api.md
- name: rhombus-sdk-codegen
  slug: rhombus-systems-sdk-codegen
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-sdk-codegen.md
- name: rhombus-webhook-receiver
  slug: rhombus-systems-webhook-receiver
  url: https://artifacts.apis.io/rhombus-systems/skills/rhombus-systems-webhook-receiver.md
slug: rhombus-systems
tags:
- Physical Security
- Video Surveillance
- Access Control
- IoT Sensors
- Cloud Video Management
- Alarm Monitoring
- Computer Vision
- Building Management
- Security Cameras
- Company
- Real-Time
- A2A
website: https://www.rhombus.com/
---
