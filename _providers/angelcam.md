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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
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
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 8
  name: AngelCam Agentic Access
  operation_count: 124
  slug: angelcam-agentic-access
  summary_line: 124 operations · 53 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'Endpoints for managing your activated services and assigning them to cameras. A service must first be activated (purchased) for your account, then assigned to a specific camera before it takes effect '
  name: AngelCam Active Service API
  phrasing_intents:
  - id: my-services
    intent: List my active services
    question: Which active services do I have on my account?
  - id: activate-service
    intent: Activate a new service
    question: How do I buy and activate a new service for my account?
  - id: my-service-detail
    intent: Get an active service
    question: What are the details of one of my active services?
  - id: my-service-update
    intent: Change an active service
    question: How do I switch an active service to a different service?
  - id: my-service-cancel
    intent: Cancel an active service
    question: How do I cancel an active service?
  - id: my-service-usage-detail
    intent: Get an active service's usage
    question: Which camera is an active service assigned to?
  - id: my-service-usage-update
    intent: Assign an active service to a camera
    question: How do I assign an active service to a camera?
  phrasing_ops: 7
  slug: angelcam-active-service-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: The angelcameras API from AngelCam — 1 operation(s) for angelcameras.
  name: AngelCam Angelcameras API
  phrasing_intents:
  - id: angelcamera-latest-firmware-get
    intent: Get the latest firmware for a camera model
    question: What is the latest firmware version for my AngelCamera board?
  phrasing_ops: 1
  slug: angelcam-angelcameras-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Manage [Arrow clients](https://github.com/angelcam/arrow-client) — pair them with your account, inspect exposed services, and send commands. **Pairing:** restart the device (pairing mode is active for
  name: AngelCam Arrow Clients API
  phrasing_intents:
  - id: arrow-clients-list
    intent: List Arrow clients paired with my account
    question: Which Arrow clients are paired with my user account?
  - id: arrow-client-pairing-request
    intent: Pair an Arrow client with my account
    question: How do I pair a new Arrow client with my account?
  - id: arrow-client-detail-mac
    intent: Get an Arrow client's details during MAC pairing
    question: What details can I get about an Arrow client during MAC address pairing?
  - id: arrow-client-detail
    intent: Get an Arrow client's details by UUID
    question: How do I look up an Arrow client's details using its UUID?
  - id: arrow-client-unpair
    intent: Unpair an Arrow client
    question: How do I unpair an Arrow client from my account?
  - id: arrow-client-reset-service-table
    intent: Reset an Arrow client's service table
    question: How do I clear all discovered and custom services from an Arrow client?
  - id: arrow-client-scan-network
    intent: Scan the network an Arrow client is on
    question: How do I trigger a network scan on the local network an Arrow client is connected to?
  - id: arrow-client-services
    intent: List services available to an Arrow client
    question: Which services are visible and available to an Arrow client?
  phrasing_ops: 11
  slug: angelcam-arrow-clients-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for managing audio messages. Audio messages are pre-recorded audio clips that can be played through [speakers](#tag/speakers). Audio files are uploaded as Base64-encoded content. Supported f
  name: AngelCam Audio Message API
  phrasing_intents:
  - id: audio-message-list
    intent: List audio messages
    question: What audio messages have I stored?
  - id: create-audio-messages
    intent: Create an audio message
    question: How do I record a new audio message?
  - id: audio-message-detail
    intent: Get an audio message
    question: Can I play back a specific audio message?
  - id: update-audio-message
    intent: Replace an audio message
    question: Can I overwrite an existing audio message?
  phrasing_ops: 4
  slug: angelcam-audio-message-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for managing broadcasting settings and retrieving broadcasting streams. If a camera doesn't have the Broadcasting service activated, all camera broadcasting endpoints will return HTTP 404. T
  name: AngelCam Broadcasting API
  phrasing_intents:
  - id: my-cameras-broadcasting-info
    intent: Get a camera's broadcasting info
    question: Is my camera currently broadcasting?
  - id: my-cameras-broadcasting-start
    intent: Start broadcasting on a camera
    question: How do I start a public live stream from a camera?
  - id: my-cameras-broadcasting-stop
    intent: Stop broadcasting on a camera
    question: How do I stop a camera's live stream?
  phrasing_ops: 3
  slug: angelcam-broadcasting-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'Manage your cameras and access live streams, snapshots, and recordings. Supported codecs: H.264, H.265 (experimental), MJPEG. Live streams are limited to 10 concurrent consumers per camera — use the ['
  name: AngelCam Camera API
  phrasing_intents:
  - id: my-cameras-list
    intent: List my connected cameras
    question: Which cameras have I connected to Angelcam?
  - id: connect-cameras
    intent: Connect a new camera
    question: How do I add a new IP camera to my account?
  - id: my-cameras-detail
    intent: Get a camera's details
    question: What type and connection type does a particular camera use?
  - id: my-cameras-update
    intent: Update a camera's settings
    question: Can I change the stream URL of a camera I already connected?
  - id: my-cameras-remove
    intent: Remove a camera
    question: How do I disconnect and remove a camera from my account?
  phrasing_ops: 5
  slug: angelcam-camera-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: You can share your camera with a guest, this means, you allow guests to view stream from your camera. There is also an option to share also recordings together with live stream. When you adding new gu
  name: AngelCam Camera Guest API
  phrasing_intents:
  - id: my-cameras-guests
    intent: List guests on a camera
    question: Who has been given guest access to my camera?
  - id: my-cameras-guest-create
    intent: Give someone guest access to a camera
    question: How do I let a friend watch my camera?
  - id: my-cameras-guest
    intent: Get one camera guest
    question: What permissions does a specific camera guest have?
  - id: my-cameras-guest-update
    intent: Change a camera guest's permissions
    question: How do I change what a camera guest is allowed to see?
  - id: my-cameras-guest-remove
    intent: Remove a camera guest
    question: How do I revoke someone's guest access to my camera?
  phrasing_ops: 5
  slug: angelcam-camera-guest-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Using these endpoints you can verify if there are camera streams available on specified network address. Detection is asynchronous. For this reason there is one endpoint for initializing stream detect
  name: AngelCam Camera Stream Detection API
  phrasing_intents:
  - id: stream-detection-start
    intent: Start stream detection on a camera
    question: How do I check whether a camera stream is reachable?
  - id: stream-detection-result
    intent: Get stream detection results
    question: Did the stream detection find the camera?
  phrasing_ops: 2
  slug: angelcam-camera-stream-detection-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'Endpoints for reseller users to manage their clients. A reseller can create two types of client accounts: * **Full account** — the client has full control over their cameras and services. * **Limited '
  name: AngelCam Client API
  phrasing_intents:
  - id: my-clients-list
    intent: List my client accounts
    question: Which client accounts do I have access to?
  - id: create-client
    intent: Create a client account
    question: How do I create a new client account for a customer?
  - id: my-client-detail
    intent: Get a client account
    question: What are the details of one client account?
  - id: update-client
    intent: Update a client account
    question: Can I change a client's phone number or invoice setting?
  - id: my-client-invite
    intent: Resend a client's invitation email
    question: A client never got their activation email; can I send it again?
  phrasing_ops: 5
  slug: angelcam-client-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: A clip is a permanent, downloadable excerpt of recorded footage. Unlike a recording stream — which is a temporary playback session — a clip is processed into a file that can be downloaded or shared wi
  name: AngelCam Clip API
  phrasing_intents:
  - id: my-cameras-clips-list
    intent: List a camera's recording clips
    question: What clips has my camera recorded?
  - id: my-cameras-clips-create
    intent: Request a recording clip
    question: How do I record a clip from a camera?
  - id: my-cameras-clips-detail
    intent: Get a recording clip's details
    question: What are the details of a camera clip?
  - id: my-cameras-clips-share
    intent: Email a camera clip
    question: How do I email a clip to someone?
  - id: my-cameras-clips-stream
    intent: Stream a camera clip
    question: How do I stream a clip from a camera?
  phrasing_ops: 5
  slug: angelcam-clip-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Events represent detections reported by cameras or sensors — typically motion detected by a camera or a trigger from an external sensor. Events are the building blocks for [RTS incidents](#tag/inciden
  name: AngelCam Event API
  phrasing_intents:
  - id: camera-events
    intent: List events for a camera
    question: What events has a camera recorded?
  - id: events-create
    intent: Report a security event
    question: How do I report a security event from a sensor through the Event API?
  - id: events-create-get
    intent: Create an event with a GET request
    question: Can I create an event using a GET request when POST isn't possible?
  phrasing_ops: 3
  slug: angelcam-event-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for managing Real Time Security (RTS) incidents. An incident is a security event that has been detected and may require attention. Incidents are created automatically when sensor events or c
  name: AngelCam Incidents API
  phrasing_intents:
  - id: incidents
    intent: List user incidents
    question: What incidents has my account had?
  - id: rts-incident-detail
    intent: Get an incident's details
    question: What happened in a specific incident?
  phrasing_ops: 2
  slug: angelcam-incidents-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for accessing and managing locations. Locations are used to organize cameras into groups. Every camera belongs to exactly one location, and every user has a root location whose ID is availab
  name: AngelCam Location API
  phrasing_intents:
  - id: locations-list
    intent: List camera locations
    question: Which camera locations do I have set up?
  - id: location-detail
    intent: Get a camera location's details
    question: What are the details of one camera location?
  phrasing_ops: 2
  slug: angelcam-location-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: The order API from AngelCam — 3 operation(s) for order.
  name: AngelCam Order API
  phrasing_intents:
  - id: orders
    intent: List billing orders
    question: Which billing orders have I placed?
  - id: order-detail
    intent: Get a billing order
    question: What is the status of a billing order?
  - id: order-items
    intent: List items on a billing order
    question: What was included in a billing order?
  phrasing_ops: 3
  slug: angelcam-order-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for browsing cameras that are publicly accessible. A camera appears here if it has the Broadcasting service active and has been marked as public — either because it uses free public broadcas
  name: AngelCam Public Camera API
  phrasing_intents:
  - id: public-cameras-list
    intent: List public cameras
    question: Which public cameras are available to view?
  - id: public-cameras-detail
    intent: Get a public camera
    question: How do I get the details of one public camera?
  phrasing_ops: 2
  slug: angelcam-public-camera-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Cloud Recording endpoints. Requires the Cloud Recording service to be active on the camera — otherwise all endpoints return 404. A camera can have multiple simultaneous recordings (e.g. continuous + e
  name: AngelCam Recording API
  phrasing_intents:
  - id: my-cameras-recording-info-deprecated
    intent: Get recording info for a camera (deprecated)
    question: How do I get the recording status of a camera with the older endpoint?
  - id: my-cameras-recording-download-deprecated
    intent: Download a recording section for a camera (deprecated)
    question: How do I download a section of a camera's recording with the older endpoint?
  - id: my-cameras-recording-start-deprecated
    intent: Start a camera recording (deprecated)
    question: How do I start recording on a camera with the older endpoint?
  - id: my-cameras-recording-stop-deprecated
    intent: Stop a camera recording (deprecated)
    question: How do I stop recording on a camera with the older endpoint?
  - id: my-cameras-recording-stream-deprecated
    intent: Stream a camera recording (deprecated)
    question: How do I stream a camera's recording with the older endpoint?
  - id: my-cameras-recording-timeline-deprecated
    intent: Get a camera recording timeline (deprecated)
    question: How do I get the recording timeline for a camera with the older endpoint?
  - id: my-cameras-recordings-list
    intent: List recordings on a camera
    question: Which recordings exist on a camera?
  - id: my-cameras-recordings-stream-info
    intent: Get recording stream info (deprecated)
    question: How do I get recording stream info for a streamer with the older endpoint?
  phrasing_ops: 15
  slug: angelcam-recording-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Endpoints for managing notifications. Base object is message. We create a message when something important happens. For example, when a camera goes offline, when a sensor detects motion, etc. When a m
  name: AngelCam Rts Messages API
  phrasing_intents:
  - id: rts-messages
    intent: List messages
    question: What messages have I received?
  - id: rts-message-set-all-read
    intent: Mark all messages as read
    question: How do I mark every message as read?
  - id: rts-message-unread-count
    intent: Count unread messages
    question: How many messages do I have unread?
  - id: rts-message-detail
    intent: Get a message
    question: What does a specific message say?
  - id: rts-message-update
    intent: Mark a message read or unread
    question: How do I mark a single message as read?
  phrasing_ops: 5
  slug: angelcam-rts-messages-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Manage notification methods — email and HTTP webhook. HTTP methods send a signed POST to your URL with a JSON payload on each notification. See the [Webhooks guide](/guides/webhooks/) for payload fiel
  name: AngelCam Rts Notification Methods API
  phrasing_intents:
  - id: rts-notifications-methods
    intent: List notification methods
    question: Which notification methods are set up for my account?
  - id: rts-notification-method-create
    intent: Create a notification method
    question: How do I get my Arrow client notified when a motion is detected?
  - id: rts-notification-method-detail
    intent: Get a notification method
    question: What URL and type does a specific notification method use?
  - id: rts-notification-method-update
    intent: Update a notification method
    question: How do I change the URL a notification method sends to?
  phrasing_ops: 4
  slug: angelcam-rts-notification-methods-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'Endpoints for managing notification rules. Notification rule is a rule that defines when and how we should send message to user. For example, we can create rule that says: "When camera goes offline, s'
  name: AngelCam Rts Notification Rules API
  phrasing_intents:
  - id: rts-notifications-rules
    intent: List motion alert notification rules
    question: Which notification rules are set up for my Arrow clients?
  - id: rts-notification-rule-create
    intent: Create a motion alert notification rule
    question: How do I get an alert sent to a notification method when motion is detected?
  - id: rts-notification-rule-detail
    intent: Get a motion alert notification rule
    question: What notification method and message type does a specific rule use?
  - id: rts-notification-rule-update
    intent: Update a motion alert notification rule
    question: Can I change the notification method on an existing motion alert rule?
  phrasing_ops: 4
  slug: angelcam-rts-notification-rules-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'Global Real Time Security (RTS) settings for your account. The main setting is `incident_ttl`, which controls how long (in [ISO 8601 duration format](#section/Angelcam-API/Time-and-duration-formats)) '
  name: AngelCam Rts Settings API
  phrasing_intents:
  - id: rts-settings-retrieve
    intent: Get RTS settings
    question: What are the current remote trigger settings for my location?
  - id: rts-settings-update
    intent: Update RTS settings
    question: How do I change how long recorded incidents are kept?
  - id: rts-arm
    intent: Arm remote trigger sensing
    question: How do I turn on remote trigger sensing for a location?
  - id: rts-disarm
    intent: Disarm remote trigger sensing
    question: How do I turn off remote trigger sensing?
  phrasing_ops: 4
  slug: angelcam-rts-settings-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: With sensor endpoints you can view, manage and connect sensors to the user account. Sensor can be bind to one particular already connected [camera](#tag/camera) to mark received [events](#tag/event) o
  name: AngelCam Sensor API
  phrasing_intents:
  - id: my-sensors-list
    intent: List my connected sensors
    question: Which sensors are connected to my site?
  - id: connect-sensors
    intent: Connect a new sensor
    question: How do I add a new door or window sensor?
  - id: my-sensors-detail
    intent: Get a sensor
    question: What type and placement does a sensor have?
  - id: my-sensors-update
    intent: Update a sensor
    question: Can I rename an existing sensor?
  - id: my-sensors-remove
    intent: Remove a sensor
    question: How do I disconnect a sensor I no longer use?
  phrasing_ops: 5
  slug: angelcam-sensor-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: A catalog of services available for purchase. Use these endpoints to discover service `code` values before activating a service via the [My services](#tag/active-service) endpoints. Services fall into
  name: AngelCam Service API
  phrasing_intents:
  - id: services
    intent: List billing services
    question: Which billing services are available to me?
  phrasing_ops: 1
  slug: angelcam-service-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'For access to cameras which somebody shared with you. In general everything is same as in my cameras section, see above, there is only one difference. Together with cameras information you get also a '
  name: AngelCam Shared Camera API
  phrasing_intents:
  - id: shared-cameras-list
    intent: List shared cameras
    question: Which cameras have I shared with others?
  - id: shared-cameras-detail
    intent: Get a shared camera
    question: How do I see the details of one shared camera?
  - id: shared-cameras-remove
    intent: Remove a shared camera
    question: How do I stop sharing a camera?
  phrasing_ops: 3
  slug: angelcam-shared-camera-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Recording clips on cameras shared with you. Everything works the same as [My recording clips](#tag/clip) — just replace `cameras` with `shared-cameras` in the endpoint URLs.
  name: AngelCam Shared Camera Clip API
  phrasing_intents:
  - id: shared-cameras-clips-list
    intent: List clips on a shared camera
    question: What clips are on a shared camera?
  - id: shared-cameras-clips-create
    intent: Create a clip on a shared camera
    question: How do I create a clip on a shared camera?
  - id: shared-cameras-clips-detail
    intent: Get a shared camera clip
    question: What are the details of a clip on a shared camera?
  - id: shared-cameras-clips-stream
    intent: Stream a shared camera clip
    question: How do I stream a clip from a shared camera?
  phrasing_ops: 4
  slug: angelcam-shared-camera-clip-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Everything is same as in recording for my own cameras. Just replace `cameras` by `shared-cameras` in every endpoints url.
  name: AngelCam Shared Camera Recording API
  phrasing_intents:
  - id: shared-cameras-recordings-info
    intent: Get recording info for a shared camera
    question: Is a shared camera recording currently available?
  - id: shared-cameras-recordings-stream
    intent: Stream a shared camera's recording
    question: Can I stream recorded footage from a shared camera?
  - id: shared-cameras-recordings-timeline
    intent: Get a shared camera's recording timeline
    question: When did a shared camera record footage?
  phrasing_ops: 3
  slug: angelcam-shared-camera-recording-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'A **space** is the organisational unit in Angelcam — it owns all resources: cameras, locations, recordings, services, and billing. Every API request operates within a space context — by default the us'
  name: AngelCam Space API
  phrasing_intents:
  - id: list-spaces
    intent: List spaces I belong to
    question: Which spaces does my user account belong to?
  - id: get-space
    intent: Get a space's details
    question: What are the details of a specific space?
  - id: get-space-permissions
    intent: List my permissions in a space
    question: What permissions do I have in a given space?
  phrasing_ops: 3
  slug: angelcam-space-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: Manage speakers and trigger audio playback. See the [Speakers guide](/guides/speakers/) for setup instructions, including how to configure an AngelBox as a speaker.
  name: AngelCam Speakers API
  phrasing_intents:
  - id: speaker-list
    intent: List audio speakers
    question: Which speakers are connected to my account?
  - id: connect-speakers
    intent: Connect a new speaker
    question: How do I connect a new speaker to my account?
  - id: speaker-detail
    intent: Get a speaker's details
    question: What setup and protocol does a particular speaker use?
  - id: update-speaker
    intent: Update a speaker's settings
    question: How do I change the endpoint or username of an existing speaker?
  - id: audio-playback-start
    intent: Play audio on a speaker
    question: How do I play a recorded message on a speaker?
  - id: audio-playback-stop
    intent: Stop audio playback on a speaker
    question: How do I stop audio playing on a speaker?
  - id: speaker-test
    intent: Test a speaker's connection
    question: Is my speaker reachable over the network?
  phrasing_ops: 7
  slug: angelcam-speakers-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: 'You normally don''t have to know the `streamer_domain` and `stream_id` path parameter, but use the generated endpoint URLs as reported by the `stream_controls` field in a create-stream response. Those '
  name: AngelCam Stream Controls API
  phrasing_intents:
  - id: recordings-stream-info
    intent: Get a recording stream's playback info
    question: Is a recording stream currently paused or playing?
  - id: recordings-stream-pause
    intent: Pause a recording stream
    question: How do I pause a recording stream?
  - id: recordings-stream-play
    intent: Play a recording stream
    question: How do I resume playback of a recording stream?
  - id: recordings-stream-speed
    intent: Set a recording stream's playback speed
    question: How do I make a recording stream play faster or slower?
  phrasing_ops: 4
  slug: angelcam-stream-controls-api
- baseURL: https://api.angelcam.com/v1
  baseurl_source: declared
  description: The user API from AngelCam — 1 operation(s) for user.
  name: AngelCam User API
  phrasing_intents:
  - id: me
    intent: Get my own user account
    question: Which user account am I signed in as?
  - id: me-delete
    intent: Delete my own user account
    question: How do I delete my own account?
  phrasing_ops: 2
  slug: angelcam-user-api
arazzos:
- description: From a camera, list recordings, read a timeline, create a clip, and share it by email.
  name: Angelcam — create and share a clip
  slug: angelcam-create-and-share-clip
- description: List cameras and retrieve the live-stream URLs for one.
  name: Angelcam — watch a live camera
  slug: angelcam-watch-live-camera
artifact_total: 71
asyncapis:
- description: ''
  name: Angelcam Webhooks
  slug: angelcam-webhooks
collections:
- collection_type: open
  name: Angelcam Active Service API
  slug: open-angelcam-active-service-api
- collection_type: open
  name: Angelcam active-service Angelcameras API
  slug: open-angelcam-angelcameras-api
- collection_type: open
  name: Angelcam active-service Arrow Clients API
  slug: open-angelcam-arrow-clients-api
- collection_type: open
  name: Angelcam active-service Audio Message API
  slug: open-angelcam-audio-message-api
- collection_type: open
  name: Angelcam active-service Broadcasting API
  slug: open-angelcam-broadcasting-api
- collection_type: open
  name: Angelcam active-service Camera API
  slug: open-angelcam-camera-api
- collection_type: open
  name: Angelcam active-service Camera Guest API
  slug: open-angelcam-camera-guest-api
- collection_type: open
  name: Angelcam active-service Camera Stream Detection API
  slug: open-angelcam-camera-stream-detection-api
- collection_type: open
  name: Angelcam active-service Client API
  slug: open-angelcam-client-api
- collection_type: open
  name: Angelcam active-service Clip API
  slug: open-angelcam-clip-api
- collection_type: open
  name: Angelcam active-service Event API
  slug: open-angelcam-event-api
- collection_type: open
  name: Angelcam active-service Incidents API
  slug: open-angelcam-incidents-api
- collection_type: open
  name: Angelcam active-service Location API
  slug: open-angelcam-location-api
- collection_type: open
  name: Angelcam active-service Order API
  slug: open-angelcam-order-api
- collection_type: open
  name: Angelcam active-service Public Camera API
  slug: open-angelcam-public-camera-api
- collection_type: open
  name: Angelcam active-service Recording API
  slug: open-angelcam-recording-api
- collection_type: open
  name: Angelcam active-service Rts Messages API
  slug: open-angelcam-rts-messages-api
- collection_type: open
  name: Angelcam active-service Rts Notification Methods API
  slug: open-angelcam-rts-notification-methods-api
- collection_type: open
  name: Angelcam active-service Rts Notification Rules API
  slug: open-angelcam-rts-notification-rules-api
- collection_type: open
  name: Angelcam active-service Rts Settings API
  slug: open-angelcam-rts-settings-api
- collection_type: open
  name: Angelcam active-service Sensor API
  slug: open-angelcam-sensor-api
- collection_type: open
  name: Angelcam active Service API
  slug: open-angelcam-service-api
- collection_type: open
  name: Angelcam active-service Shared Camera API
  slug: open-angelcam-shared-camera-api
- collection_type: open
  name: Angelcam active-service Shared Camera Clip API
  slug: open-angelcam-shared-camera-clip-api
- collection_type: open
  name: Angelcam active-service Shared Camera Recording API
  slug: open-angelcam-shared-camera-recording-api
- collection_type: open
  name: Angelcam active-service Space API
  slug: open-angelcam-space-api
- collection_type: open
  name: Angelcam active-service Speakers API
  slug: open-angelcam-speakers-api
- collection_type: open
  name: Angelcam active-service Stream Controls API
  slug: open-angelcam-stream-controls-api
- collection_type: open
  name: Angelcam active-service User API
  slug: open-angelcam-user-api
common:
- group: agent
  href: https://artifacts.apis.io/angelcam/mcp/angelcam-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/angelcam-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/angelcam/capabilities/angelcam-capability-edges.yml
  title: AngelCam Business Capability Map
  type: CapabilityMap
  url: capabilities/angelcam-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/angelcam/overlays/angelcam-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/angelcam-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.angelcam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.angelcam.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.angelcam.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.angelcam.com/guides/key-concepts/
- group: auth
  href: https://artifacts.apis.io/angelcam/authentication/angelcam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angelcam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angelcam/scopes/angelcam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/angelcam-scopes.yml
- group: agent
  href: https://artifacts.apis.io/angelcam/mcp/angelcam-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/angelcam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/angelcam/agentic-access/angelcam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/angelcam-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/angelcam/llms/angelcam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelcam-llms.txt
- group: agent
  href: https://artifacts.apis.io/angelcam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/angelcam/asyncapi/angelcam-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/angelcam-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/angelcam/rate-limits/angelcam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angelcam-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/angelcam/errors/angelcam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/angelcam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/angelcam/lifecycle/angelcam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/angelcam-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.angelcam.com
- group: operate
  href: https://artifacts.apis.io/angelcam/lifecycle/angelcam-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/angelcam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/angelcam/conventions/angelcam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angelcam-conventions.yml
- group: design
  href: https://artifacts.apis.io/angelcam/data-model/angelcam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/angelcam-data-model.yml
- group: design
  href: https://artifacts.apis.io/angelcam/conformance/angelcam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/angelcam-conformance.yml
- group: auth
  href: https://artifacts.apis.io/angelcam/security/angelcam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angelcam-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://help.angelcam.com
- group: company
  title: ''
  type: Blog
  url: https://angelcam.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/angelcam
- group: start
  title: ''
  type: Login
  url: https://my.angelcam.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://angelcam.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://angelcam.com/privacy/
- group: company
  title: ''
  type: Website
  url: https://angelcam.com
- group: commercial
  href: https://artifacts.apis.io/angelcam/terms/angelcam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angelcam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angelcam/privacy/angelcam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angelcam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angelcam/eligibility/angelcam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angelcam-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/angelcam/data-license/angelcam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angelcam-data-license.yml
created: '2026-07-17'
description: Angelcam is a cloud video-surveillance platform that connects any IP camera to the cloud — via ONVIF and the open-source Arrow connector — for live viewing, cloud recording, clip creation and sharing, two-way audio, sensors, and Remote Technical Surveillance (RTS) event notifications. The Angelcam RESTful API (HTTPS-only JSON, organised around Spaces, secured with OAuth2 or a Personal Access Token) exposes 90+ endpoints across cameras, recordings, clips, events, Arrow clients, notifications, speakers, and services.
image: https://developers.angelcam.com/assets/logo-angelcam.svg
layout: provider
modified: '2026-07-17'
name: AngelCam
nav: Providers
network: true
overview: 'AngelCam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Active Service API, Angelcameras API, Arrow Clients API, and 26 more. Tagged areas include Company, Video Surveillance, Camera, IP Camera, and Cloud Recording.


  The AngelCam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AngelCam''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, and 28 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 2
  name: AngelCam Rate Limits
  slug: angelcam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: AngelCam API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 11
  slug: angelcam-rules
scopes:
- name: AngelCam Scopes
  scope_count: 51
  slug: angelcam-scopes
  summary_line: 51 scopes · authorizationCode/password
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 63.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/angelcam/angelcam-2026-07-25T200231.png
security:
- kind: authentication
  name: AngelCam Authentication
  slug: angelcam-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: AngelCam Domain Security
  slug: angelcam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create and share an Angelcam recording clip
  slug: angelcam-clip-and-share
  url: https://artifacts.apis.io/angelcam/skills/angelcam-clip-and-share.md
- name: Pair an Angelcam Arrow connector and add a camera
  slug: angelcam-pair-arrow-client
  url: https://artifacts.apis.io/angelcam/skills/angelcam-pair-arrow-client.md
- name: Set up Angelcam RTS event notifications (webhook)
  slug: angelcam-rts-notifications
  url: https://artifacts.apis.io/angelcam/skills/angelcam-rts-notifications.md
- name: Watch an Angelcam live camera stream
  slug: angelcam-watch-camera
  url: https://artifacts.apis.io/angelcam/skills/angelcam-watch-camera.md
slug: angelcam
tags:
- Company
- Video Surveillance
- Camera
- IP Camera
- Cloud Recording
- Video Streaming
- IoT
- ONVIF
- Security
- Webhook
website: https://angelcam.com
---
