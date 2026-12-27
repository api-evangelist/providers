---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 139
  human_in_the_loop: 2
  name: Stellantis Agentic Access
  operation_count: 296
  slug: stellantis-agentic-access
  summary_line: 296 operations · 139 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Stellantis Connected Vehicle API
  name: Connected Vehicle API
  slug: connected-vehicle-api
- baseURL: https://server/api/connectedcar/v1
  baseurl_source: contract
  description: Allows to organize the vehicles (of the owner) by group(s) according to functional criteria. Groups allow collective action on a set of vehicles, such as subscription to a monitor or a data stream (*r
  name: Stellantis Grouping API
  phrasing_intents:
  - id: createGroup
    intent: Create a vehicle group
    question: How do I group several vehicles together?
  - id: getDGrps
    intent: List vehicle groups
    question: Which vehicle groups have I created?
  - id: getDSForFid
    intent: Get a vehicle group
    question: What vehicles are in a particular group?
  - id: deleteDS
    intent: Delete a vehicle group
    question: How do I delete a vehicle group?
  - id: addRmVhlGrp
    intent: Add or remove vehicles from a group
    question: How do I add a vehicle to a group?
  phrasing_ops: 5
  slug: stellantis-grouping-api
- baseURL: https://server/api/connectedcar/v1
  baseurl_source: contract
  description: Describe the data stream feature allowing the publication of defined stream data on the associated output channel
  name: Stellantis Data Stream API
  phrasing_intents:
  - id: getDSForChIdDid
    intent: Get a vehicle data stream
    question: How do I read a single data stream from a vehicle channel?
  - id: updateeDatastream
    intent: Update a vehicle data stream
    question: How do I change the callback or attributes of a vehicle data stream?
  - id: deleteCH
    intent: Delete a vehicle data stream
    question: How do I stop receiving data from a vehicle data stream?
  - id: subscribeDatastream
    intent: Subscribe to a vehicle data stream
    question: How do I start receiving a vehicle data stream?
  - id: getDSListForFid
    intent: List vehicle data streams
    question: Which data streams are subscribed on a vehicle channel?
  - id: setVehicleDataStreamStatus
    intent: Set a vehicle data stream status
    question: How do I pause or resume a vehicle data stream?
  phrasing_ops: 6
  slug: stellantis-data-stream-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: Authentication endpoint for obtaining and refreshing access tokens.
  name: Stellantis Auth API
  phrasing_intents:
  - id: Auth_Token
    intent: Get an OAuth2 access token
    question: How do I exchange a username and password for an access token?
  - id: token
    intent: Get an auth token via username and password headers
    question: Can I fetch an auth token by sending the username and password in the headers?
  - id: optionsV1AuthToken
    intent: Describe the v1 auth token endpoint
    question: What does the v1 auth token endpoint accept?
  - id: postV4AuthToken
    intent: Fetch an auth token for a user
    question: How do I get an auth token for a user using their secret key?
  - id: postV4AuthBankidBegin
    intent: Start a BankID verification
    question: How do I start a BankID verification for a user?
  - id: postV4AuthBankidBeginOnFile
    intent: Start a BankID-on-file verification
    question: How do I start a BankID-on-file verification?
  - id: getV4AuthBankidProgress
    intent: Check a BankID verification progress
    question: Has the user finished their BankID verification?
  - id: postV4AuthBankidCancel
    intent: Cancel a BankID verification
    question: Can I cancel a BankID verification that is still in progress?
  phrasing_ops: 8
  slug: stellantis-auth-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Bugs API from Stellantis — 1 operation(s) for bugs.
  name: Stellantis Bugs API
  phrasing_intents:
  - id: bugs
    intent: Report a connected vehicle bug
    question: How do I report a bug in my connected vehicle?
  - id: optionsV1Bugs
    intent: Describe the bugs endpoint
    question: What does the /v1/bugs endpoint accept?
  phrasing_ops: 2
  slug: stellantis-bugs-api
- baseURL: https://server/api/connectedcar/v1
  baseurl_source: declared
  description: Access to attributes and IoT data associated with the vehicle.
  name: Stellantis Vehicles API
  slug: stellantis-cloud-data-treatment-api
- baseURL: https://127.0.0.1
  baseurl_source: contract
  description: The Cloud Docg Device Management API from Stellantis — 8 operation(s) for cloud docg device management.
  name: Stellantis Cloud Docg Device Management API
  slug: stellantis-cloud-docg-device-management-api
- baseURL: https://hapi-nc.int.nafta.fcagsdp.com
  baseurl_source: contract
  description: The Cloud Notification Center API from Stellantis — 49 operation(s) for cloud notification center.
  name: Stellantis Cloud Notification Center API
  phrasing_intents:
  - id: getV1NotificationRichcontent
    intent: List rich content notification templates
    question: Which rich content templates are available for notifications?
  - id: postV1NotificationRichcontent
    intent: Import rich content notification templates
    question: How do I upload a file of rich content notification templates?
  - id: getV1NotificationTemplate
    intent: List notification templates
    question: What notification templates are available?
  - id: postV1NotificationTemplate
    intent: Import notification templates
    question: How do I upload a file of notification templates?
  - id: getV1NonregisteredvehiclesVehicleidNotifications
    intent: Get notifications for a non-registered vehicle
    question: What notifications has a non-registered vehicle received?
  - id: postV1NonregisteredvehiclesVehicleidNotifications
    intent: Send a notification to a non-registered vehicle
    question: How do I send a notification to a non-registered vehicle?
  - id: getV1NotificationGroupingGroup
    intent: Get a notification grouping
    question: What details are stored for a notification grouping?
  - id: getV1NotificationPlaceholderKey
    intent: Export a notification placeholder
    question: What placeholder values are defined for notifications?
  phrasing_ops: 62
  slug: stellantis-cloud-notification-center-api
- baseURL: https://api-cert.groupe-psa.com/connectedcar/v3
  baseurl_source: declared
  description: Access to Vehicles details & onboard capabilities
  name: Stellantis Capabilities API
  phrasing_intents:
  - id: getVehiclesCapabilities
    intent: List a vehicle's characteristics and capabilities
    question: What features and capabilities does a specific vehicle have?
  - id: getFleets
    intent: List fleets owned by a partner
    question: Which fleets does my partner account own?
  - id: getFleet
    intent: Get information about one fleet
    question: What details are stored for a single fleet?
  - id: getVehiclesByDevice
    intent: List vehicles in a fleet
    question: Which vehicles belong to a given fleet?
  - id: getVehicleByid
    intent: Get detailed information about one vehicle
    question: What detailed information is available for a single vehicle?
  - id: getCarLastPosition
    intent: Get a vehicle's latest GPS position
    question: Where is a specific vehicle located right now?
  - id: getVehicleCollision
    intent: List a vehicle's collisions
    question: What collisions has a vehicle been involved in?
  - id: getVehicleCollisionById
    intent: Get one vehicle collision
    question: What happened in a specific collision recorded for a vehicle?
  phrasing_ops: 47
  slug: stellantis-connected-car-b2b-api
- baseURL: https://api.mpsa.com/api/connectedcar/v2
  baseurl_source: contract
  description: The Connected Car B2C API from Stellantis — 0 operation(s) for connected car b2c.
  name: Stellantis Connected Car B2C API
  slug: stellantis-connected-car-b2c-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Data API from Stellantis — 2 operation(s) for data.
  name: Stellantis Data API
  phrasing_intents:
  - id: getV1ByVinData
    intent: Get live sensor data for a vehicle
    question: How do I read live sensor data for a car by VIN?
  - id: optionsV1ByVinData
    intent: Describe the live data endpoint for a vehicle
    question: What does the live sensor data endpoint for a car accept?
  - id: getV1ByVinDataLastknown
    intent: Get the last known sensor data for a vehicle
    question: What was the last known reading for a car's sensors?
  - id: optionsV1ByVinDataLastknown
    intent: Describe the last known data endpoint for a vehicle
    question: What does the last known sensor data endpoint accept?
  phrasing_ops: 4
  slug: stellantis-data-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Feedback API from Stellantis — 1 operation(s) for feedback.
  name: Stellantis Feedback API
  phrasing_intents:
  - id: feedback
    intent: Send vehicle feedback
    question: How do I send a complaint or suggestion about my connected car?
  - id: optionsV1Feedback
    intent: Describe the feedback endpoint
    question: What does the v1 feedback endpoint accept?
  phrasing_ops: 2
  slug: stellantis-feedback-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Geofence Breaches API from Stellantis — 1 operation(s) for geofence breaches.
  name: Stellantis Geofence Breaches API
  phrasing_intents:
  - id: getV1GeofenceBreaches
    intent: List geofence breaches
    question: Which vehicles breached a geofence recently?
  - id: optionsV1GeofenceBreaches
    intent: Describe the geofence breaches endpoint
    question: What does the geofence breaches endpoint accept?
  phrasing_ops: 2
  slug: stellantis-geofence-breaches-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Geofence Collection API from Stellantis — 6 operation(s) for geofence collection.
  name: Stellantis Geofence Collection API
  phrasing_intents:
  - id: postV1GeofenceCollection
    intent: Create a geofence collection
    question: How do I create a new geofence collection for my fleet?
  - id: optionsV1GeofenceCollection
    intent: Describe the geofence collection endpoint
    question: What does the geofence collection endpoint accept?
  - id: postV1GeofenceCollectionBatchCleanUp
    intent: Clean up a geofence collection
    question: How do I clean up a geofence collection that is no longer used?
  - id: optionsV1GeofenceCollectionBatchCleanUp
    intent: Describe the geofence collection batch cleanup
    question: What does the geofence collection batch cleanup endpoint accept?
  - id: optionsV1GeofenceCollectionByCollection
    intent: Describe a geofence collection
    question: Which geofences belong to a given collection?
  - id: postV1GeofenceCollectionByCollectionBatchDeleteGeofence
    intent: Delete several geofences from a collection
    question: How do I remove a batch of geofences from a collection?
  - id: optionsV1GeofenceCollectionByCollectionBatchDeleteGeofence
    intent: Describe deleting geofences from a collection
    question: What does the batch geofence delete endpoint accept?
  - id: postV1GeofenceCollectionByCollectionBatchPutGeofence
    intent: Add several geofences to a collection
    question: How do I add a batch of geofences to a collection?
  phrasing_ops: 11
  slug: stellantis-geofence-collection-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Geofencing Notifications API from Stellantis — 6 operation(s) for geofencing notifications.
  name: Stellantis Geofencing Notifications API
  phrasing_intents:
  - id: postV1GeofencingNotificationsDisable
    intent: Disable geofencing notifications for a vehicle
    question: How do I stop geofencing notifications for a car?
  - id: optionsV1GeofencingNotificationsDisable
    intent: Describe the geofencing disable endpoint
    question: What does the geofencing notifications disable endpoint accept?
  - id: postV1GeofencingNotificationsEnable
    intent: Enable geofencing notifications for a vehicle
    question: How do I turn geofencing notifications back on for a car?
  - id: optionsV1GeofencingNotificationsEnable
    intent: Describe the geofencing enable endpoint
    question: What does the geofencing notifications enable endpoint accept?
  - id: postV1GeofencingNotificationsSubscribe
    intent: Subscribe to geofencing notifications
    question: How do I get geofencing notifications sent to an email or phone?
  - id: optionsV1GeofencingNotificationsSubscribe
    intent: Describe the geofencing subscribe endpoint
    question: What does the geofencing notifications subscribe endpoint accept?
  - id: getV1GeofencingNotificationsSubscription
    intent: Get a vehicle's geofencing notification subscription
    question: Is geofencing notifications enabled for a car and collection?
  - id: postV1GeofencingNotificationsSubscription
    intent: Create a geofencing notification subscription
    question: How do I create a geofencing notification subscription for a vehicle?
  phrasing_ops: 14
  slug: stellantis-geofencing-notifications-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Hackathon Register API from Stellantis — 1 operation(s) for hackathon register.
  name: Stellantis Hackathon Register API
  phrasing_intents:
  - id: postHackathonRegister
    intent: Register for the hackathon
    question: How do I register a team for the hackathon?
  - id: optionsHackathonRegister
    intent: Describe the hackathon register endpoint
    question: What does the hackathon register endpoint accept?
  phrasing_ops: 2
  slug: stellantis-hackathon-register-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Hackathon Unsubscribe API from Stellantis — 1 operation(s) for hackathon unsubscribe.
  name: Stellantis Hackathon Unsubscribe API
  phrasing_intents:
  - id: getHackathonUnsubscribe
    intent: Get the hackathon unsubscribe link
    question: Where do I unsubscribe from the hackathon?
  phrasing_ops: 1
  slug: stellantis-hackathon-unsubscribe-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Popup API from Stellantis — 1 operation(s) for popup.
  name: Stellantis Popup API
  phrasing_intents:
  - id: postV1ByVinPopup
    intent: Show a popup on a connected vehicle
    question: How do I send a popup message to a driver's infotainment screen?
  - id: optionsV1ByVinPopup
    intent: Describe the popup endpoint for a VIN
    question: What does the popup endpoint on a vehicle's screen accept?
  phrasing_ops: 2
  slug: stellantis-popup-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Remote API from Stellantis — 1 operation(s) for remote.
  name: Stellantis Remote API
  phrasing_intents:
  - id: postV1ByVinRemote
    intent: Send a remote command to a vehicle
    question: How do I lock or unlock a car remotely with the remote API?
  - id: optionsV1ByVinRemote
    intent: Describe the remote command endpoint
    question: What does the remote command endpoint accept for a vehicle VIN?
  phrasing_ops: 2
  slug: stellantis-remote-api
- baseURL: https://api.stellantis-developers.com
  baseurl_source: declared
  description: The Stream API from Stellantis — 2 operation(s) for stream.
  name: Stellantis Stream API
  phrasing_intents:
  - id: getV1StreamByVin
    intent: Get a vehicle's data stream
    question: How do I start streaming a car's data over the API?
  - id: postV1StreamByVin
    intent: Start a data stream for a vehicle
    question: How do I begin streaming data from a car's connected services?
  - id: deleteV1StreamByVin
    intent: Stop a vehicle's data stream
    question: How do I stop streaming a car's data?
  - id: optionsV1StreamByVin
    intent: Describe a vehicle's stream endpoints
    question: Which endpoints accept a car's data stream?
  - id: postV1StreamByVinRemove
    intent: Remove one stream endpoint for a vehicle
    question: How do I stop sending a car's stream to one endpoint?
  - id: optionsV1StreamByVinRemove
    intent: Describe removing a stream endpoint
    question: What does removing an endpoint from a VIN's stream return?
  phrasing_ops: 6
  slug: stellantis-stream-api
artifact_total: 61
common:
- group: other
  href: https://artifacts.apis.io/stellantis/capabilities/stellantis-capability-edges.yml
  title: Stellantis Business Capability Map
  type: CapabilityMap
  url: capabilities/stellantis-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/stellantis/errors/stellantis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stellantis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stellantis/rules/stellantis-rules.yml
  title: ''
  type: Spectral
  url: rules/stellantis-rules.yml
- group: design
  href: https://artifacts.apis.io/stellantis/json-ld/stellantis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stellantis-context.jsonld
- group: design
  href: https://artifacts.apis.io/stellantis/vocabulary/stellantis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stellantis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stellantis/conformance/stellantis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stellantis-conformance.yml
- group: other
  href: https://artifacts.apis.io/stellantis/hosts/stellantis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellantis-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellantis/vendors/stellantis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellantis-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.stellantis.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stellantis
- group: auth
  href: https://artifacts.apis.io/stellantis/security/stellantis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellantis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stellantis.com
created: '2026-10-13'
description: Stellantis is a global automotive manufacturing corporation formed in 2021 through the merger of Fiat Chrysler Automobiles and PSA Group. It designs, manufactures, and sells a wide range of vehicles under 14 iconic brands, including Abarth, Alfa Romeo, Chrysler, Citroën, Dodge, DS Automobiles, Fiat, Jeep, Lancia, Maserati, Opel, Peugeot, Ram, and Vauxhall. The company focuses on innovative mobility solutions, sustainability, and advanced technology platforms, operating worldwide with a strong presence in Europe, North America, and Latin America. Its corporate website provides extensive information on its strategy, governance, brand portfolio, and sustainability initiatives.
json_schemas:
- name: AddStreamingEndpoint
  property_count: 1
  slug: stellantis-add-streaming-endpoint
- name: BatchDeleteGeofence
  property_count: 1
  slug: stellantis-batch-delete-geofence
- name: BatchPutGeofence
  property_count: 2
  slug: stellantis-batch-put-geofence
- name: BeginBankIdOnFileVerificationResult
  property_count: 3
  slug: stellantis-begin-bank-id-on-file-verification-result
- name: BeginBankIdVerificationResult
  property_count: 4
  slug: stellantis-begin-bank-id-verification-result
- name: BugsResponse
  property_count: 1
  slug: stellantis-bugs-response
- name: Bugs
  property_count: 1
  slug: stellantis-bugs
- name: CancelBankIdVerificationRequest
  property_count: 1
  slug: stellantis-cancel-bank-id-verification-request
- name: CreateGeofenceCollectionResponse
  property_count: 2
  slug: stellantis-create-geofence-collection-response
- name: CreateGeofenceCollection
  property_count: 1
  slug: stellantis-create-geofence-collection
- name: CreateGeofencingSubscription
  property_count: 2
  slug: stellantis-create-geofencing-subscription
- name: DataStream
  property_count: 3
  slug: stellantis-data-stream
- name: DataStreamStatusSetter
  property_count: 1
  slug: stellantis-data-stream-status-setter
- name: DeleteGeofencingSubscription
  property_count: 2
  slug: stellantis-delete-geofencing-subscription
- name: DisableGeofencingNotifications
  property_count: 2
  slug: stellantis-disable-geofencing-notifications
- name: Empty Schema
  property_count: 0
  slug: stellantis-empty
- name: EnableGeofencingNotifications
  property_count: 2
  slug: stellantis-enable-geofencing-notifications
- name: FeedbackResponse
  property_count: 1
  slug: stellantis-feedback-response
- name: Feedback
  property_count: 1
  slug: stellantis-feedback
- name: FetchTokenRequest
  property_count: 2
  slug: stellantis-fetch-token-request
- name: GetBankIdVerificationProgressResult
  property_count: 4
  slug: stellantis-get-bank-id-verification-progress-result
- name: GroupMaintain
  property_count: 3
  slug: stellantis-group-maintain
- name: GroupObj
  property_count: 2
  slug: stellantis-group-obj
- name: MonitorParameter
  property_count: 4
  slug: stellantis-monitor-parameter
- name: Position
  property_count: 3
  slug: stellantis-position
- name: RemoteCallbackSubscribe
  property_count: 5
  slug: stellantis-remote-callback-subscribe
- name: RemoteCommand
  property_count: 2
  slug: stellantis-remote-command
- name: Remote
  property_count: 10
  slug: stellantis-remote
- name: RemoveStreamingEndpoint
  property_count: 1
  slug: stellantis-remove-streaming-endpoint
- name: SendLivePopupRequest
  property_count: 3
  slug: stellantis-send-live-popup-request
- name: Status
  property_count: 26
  slug: stellantis-status
- name: SubscribeToGeofencingNotifications
  property_count: 5
  slug: stellantis-subscribe-to-geofencing-notifications
- name: Token
  property_count: 2
  slug: stellantis-token
- name: UnsubscribeFromGeofencingNotifications
  property_count: 5
  slug: stellantis-unsubscribe-from-geofencing-notifications
- name: Vehicle
  property_count: 9
  slug: stellantis-vehicle
jsonld:
- class_count: 86
  name: Stellantis Context
  property_count: 135
  slug: stellantis-context
layout: provider
modified: '2026-10-13'
name: Stellantis
nav: Providers
network: true
overview: 'Stellantis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Grouping API, Data Stream API, Auth API, and 17 more. Tagged areas include Company, Automotive, Manufacturing, Mobility, and Sustainability.


  The Stellantis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stellantis'' developer surface includes documentation and 11 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Stellantis API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: stellantis-rules
scopes:
- name: Stellantis Scopes
  scope_count: 53
  slug: stellantis-scopes
  summary_line: 53 scopes · implicit
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 63.6
      derived: 3
      marker_coverage: 13.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stellantis/stellantis-2026-11-03T143813.png
security:
- kind: authentication
  name: Stellantis Authentication
  slug: stellantis-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Stellantis Domain Security
  slug: stellantis-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stellantis
tags:
- Company
- Automotive
- Manufacturing
- Mobility
- Sustainability
website: https://www.stellantis.com
---
