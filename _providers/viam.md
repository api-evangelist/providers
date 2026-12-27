---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 8
  name: Viam Agentic Access
  operation_count: 184
  slug: viam-agentic-access
  summary_line: 184 operations · 131 acting · 8 human-in-the-loop
api_count: 13
apis:
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Robotic arms — joint and end-effector control.
  name: Viam Arm API
  phrasing_intents:
  - id: armGetEndPosition
    intent: Get the end effector pose of an arm
    question: Where is the robot arm's end effector right now?
  - id: armMoveToPosition
    intent: Move an arm's end effector to a pose
    question: How do I move the robot arm to a target position?
  - id: armGetJointPositions
    intent: Get the current joint positions of an arm
    question: What joint angles is the robot arm currently at?
  - id: armMoveToJointPositions
    intent: Move an arm to joint positions
    question: How do I move the robot arm to a specific joint configuration?
  - id: armStop
    intent: Stop a robot arm
    question: How do I stop a robot arm that is moving?
  phrasing_ops: 5
  slug: viam-arm-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Audio capture devices.
  name: Viam Audio In API
  phrasing_intents:
  - id: audioInGetAudio
    intent: Capture audio from an input device
    question: How do I capture audio from a microphone or audio input device?
  phrasing_ops: 1
  slug: viam-audio-in-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Audio playback devices.
  name: Viam Audio Out API
  phrasing_intents:
  - id: audioOutPlay
    intent: Play audio on an audio output device
    question: How do I play a sound on a robot's audio output?
  phrasing_ops: 1
  slug: viam-audio-out-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Mobile platforms (wheeled, tracked).
  name: Viam Base API
  phrasing_intents:
  - id: baseMoveStraight
    intent: Move a mobile base forward
    question: How do I drive a mobile base forward a set distance?
  - id: baseSpin
    intent: Spin a mobile base
    question: How do I turn a mobile base in place?
  - id: baseSetPower
    intent: Set power to a mobile base
    question: How do I set the base's linear and angular power?
  - id: baseSetVelocity
    intent: Set velocity for a mobile base
    question: How do I set the base's linear and angular velocity?
  - id: baseStop
    intent: Stop a mobile base
    question: How do I stop a mobile base that is moving?
  phrasing_ops: 5
  slug: viam-base-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Available billing tiers for end-customer billing.
  name: Viam Billing Tiers API
  phrasing_intents:
  - id: getAvailableBillingTiers
    intent: List billing tiers available to an org
    question: Which billing tiers can I subscribe an organization to?
  - id: updateOrganizationBillingTier
    intent: Change an organization's billing tier
    question: How do I upgrade an organization to a higher billing tier?
  - id: getLocationBillingOrganization
    intent: Find which org bills a location
    question: Which billing organization is charged for a given location?
  - id: updateLocationBillingOrganization
    intent: Reassign a location's billing organization
    question: How do I bill a location's usage to a different organization?
  phrasing_ops: 4
  slug: viam-billing-tiers-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Images, video, audio, and other binary blobs captured by cameras and audio components.
  name: Viam Binary Data API
  phrasing_intents:
  - id: binaryDataByFilter
    intent: Query binary data with a filter
    question: How do I fetch binary data items by a filter?
  - id: binaryDataByIDs
    intent: Get binary data items by id
    question: How do I fetch several binary data items at once by their ids?
  - id: deleteBinaryDataByFilter
    intent: Delete binary data items matching a filter
    question: How do I delete binary data items that match a filter?
  - id: deleteBinaryDataByIDs
    intent: Delete binary data items by id
    question: How do I delete specific binary data items by id?
  - id: createBinaryDataSignedURL
    intent: Generate a signed upload URL for binary data
    question: How do I upload a binary file captured on a robot?
  phrasing_ops: 5
  slug: viam-binary-data-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: GPIO boards (Raspberry Pi, Jetson, ESP32).
  name: Viam Board API
  phrasing_intents:
  - id: boardSetGPIO
    intent: Set a GPIO pin high or low
    question: How do I turn a GPIO pin on or off?
  - id: boardGetGPIO
    intent: Read a GPIO pin's value
    question: What value is a GPIO pin currently reporting?
  - id: boardSetPWM
    intent: Set a PWM duty cycle on a pin
    question: How do I control a servo with a PWM signal?
  - id: boardReadAnalogReader
    intent: Read an analog reader value
    question: How do I read a voltage from an analog sensor?
  - id: boardStreamTicks
    intent: Stream digital interrupt ticks for pins
    question: How do I count interrupts on digital pins?
  phrasing_ops: 5
  slug: viam-board-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Physical buttons.
  name: Viam Button API
  phrasing_intents:
  - id: buttonPush
    intent: Trigger a button press
    question: How do I trigger a button press on a robot remotely?
  phrasing_ops: 1
  slug: viam-button-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: 2D image and 3D point cloud sources.
  name: Viam Camera API
  phrasing_intents:
  - id: cameraGetImages
    intent: Capture images from a camera
    question: How do I take a picture with a camera?
  - id: cameraGetPointCloud
    intent: Capture a 3D point cloud from a camera
    question: Can I get a 3D point cloud of what a camera sees?
  - id: cameraGetProperties
    intent: Get a camera's intrinsics and MIME types
    question: What are the intrinsic properties of a camera?
  phrasing_ops: 3
  slug: viam-camera-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Charge an organization or create-and-charge an invoice.
  name: Viam Charges API
  phrasing_intents:
  - id: chargeOrganization
    intent: Charge an organization for usage
    question: How do I bill an end-customer organization for usage outside the standard cycle?
  - id: createInvoiceAndChargeImmediately
    intent: Create an invoice and charge immediately
    question: How do I issue an invoice and charge a customer right away?
  phrasing_ops: 2
  slug: viam-charges-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Direct database connection (MongoDB) for advanced analytics.
  name: Viam Database API
  phrasing_intents:
  - id: getDatabaseConnection
    intent: Get the MongoDB connection string
    question: How do I connect analytics tools to my organization's data database?
  - id: configureDatabaseUser
    intent: Create or rotate a database user
    question: How do I create a new database user for analytics access?
  phrasing_ops: 2
  slug: viam-database-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Curated collections of binary data used for ML training.
  name: Viam Datasets API
  phrasing_intents:
  - id: addBinaryDataToDatasetByIDs
    intent: Add binary data to a dataset
    question: How do I add several images or videos to a dataset at once?
  - id: removeBinaryDataFromDatasetByIDs
    intent: Remove binary data from a dataset
    question: How do I take images out of a dataset without deleting them?
  phrasing_ops: 2
  slug: viam-datasets-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Position encoders.
  name: Viam Encoder API
  phrasing_intents:
  - id: encoderGetPosition
    intent: Read an encoder's position
    question: What is the current position of an encoder?
  - id: encoderResetPosition
    intent: Reset an encoder's zero position
    question: How do I zero an encoder back to zero?
  phrasing_ops: 2
  slug: viam-encoder-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Reusable machine configuration snippets, versioned and shareable across orgs.
  name: Viam Fragments API
  phrasing_intents:
  - id: listFragments
    intent: List configuration fragments
    question: Which configuration fragments exist in my organization?
  - id: createFragment
    intent: Create a configuration fragment
    question: How do I create a reusable configuration fragment?
  - id: getFragment
    intent: Get a configuration fragment
    question: How do I read one fragment's configuration?
  - id: updateFragment
    intent: Update a configuration fragment
    question: Can I change a fragment's configuration?
  - id: deleteFragment
    intent: Delete a configuration fragment
    question: How do I delete a fragment?
  phrasing_ops: 5
  slug: viam-fragments-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Frame system config and pose transformations.
  name: Viam Frame System API
  phrasing_intents:
  - id: frameSystemConfig
    intent: Get the frame system configuration
    question: What is the current frame system configuration of my robot?
  - id: getPose
    intent: Get a component's pose relative to a frame
    question: How do I get the pose of a component relative to a frame?
  - id: transformPose
    intent: Transform a pose from one frame to another
    question: How do I transform a pose from one frame to another?
  - id: transformPCD
    intent: Transform a point cloud between frames
    question: How do I transform a point cloud from one frame to another?
  phrasing_ops: 4
  slug: viam-frame-system-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Linear actuator coordination.
  name: Viam Gantry API
  phrasing_intents:
  - id: gantryMoveToPosition
    intent: Move gantry axes to positions
    question: How do I move a gantry's axes to specific positions in millimetres?
  - id: gantryHome
    intent: Home a gantry
    question: How do I home a gantry back to its reference position?
  phrasing_ops: 2
  slug: viam-gantry-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Custom component with DoCommand-only interface.
  name: Viam Generic API
  phrasing_intents:
  - id: genericDoCommand
    intent: Send a custom command to a generic component
    question: Can I send a custom model-specific command to a generic component?
  phrasing_ops: 1
  slug: viam-generic-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: End-effector grippers.
  name: Viam Gripper API
  phrasing_intents:
  - id: gripperOpen
    intent: Open the robot gripper
    question: How do I open a robot gripper?
  - id: gripperGrab
    intent: Close the gripper and report a grasp
    question: How do I close a robot gripper and check whether it grabbed something?
  - id: gripperIsHoldingSomething
    intent: Check whether the gripper holds something
    question: Is the robot gripper currently holding an object?
  phrasing_ops: 3
  slug: viam-gripper-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Cloud-hosted inference against registry-deployed models.
  name: Viam Inference API
  phrasing_intents:
  - id: getInference
    intent: Run inference on a registry model
    question: How do I run inference against a model I deployed to the ML registry?
  phrasing_ops: 1
  slug: viam-inference-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Invoices and invoice PDFs.
  name: Viam Invoices API
  phrasing_intents:
  - id: getInvoicesSummary
    intent: Summarize an organization's invoices
    question: What invoices has my organization been billed for this month?
  - id: getInvoicePdf
    intent: Download an invoice as a PDF
    question: How do I download an invoice as a PDF?
  - id: sendPaymentRequiredEmail
    intent: Email a payment required notice to an org owner
    question: How do I remind an organization owner that a payment is overdue?
  phrasing_ops: 3
  slug: viam-invoices-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Logical grouping of machines (e.g., a building, site, or robot fleet).
  name: Viam Locations API
  phrasing_intents:
  - id: listLocations
    intent: List locations in an organization
    question: Which robot locations exist under my organization?
  - id: getLocation
    intent: Get a location
    question: What is the name and parent of a specific location?
  - id: createLocation
    intent: Create a location
    question: How do I add a new location to an organization?
  - id: updateLocation
    intent: Rename or re-parent a location
    question: Can I rename an existing location?
  - id: deleteLocation
    intent: Delete a location and its machines
    question: Does deleting a location also remove all the machines under it?
  phrasing_ops: 5
  slug: viam-locations-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: A single viam-server process running on a device. A machine can have multiple parts.
  name: Viam Machine Parts API
  phrasing_intents:
  - id: getRobotParts
    intent: List the parts of a machine
    question: Which viam-server processes make up a particular robot?
  - id: getRobotPart
    intent: Get one machine part
    question: How do I look up a single part on a robot?
  - id: newRobotPart
    intent: Create a part on a machine
    question: How do I add a new process to a robot?
  - id: markPartForRestart
    intent: Restart a machine part
    question: How do I restart a single process on a robot?
  - id: getRobotPartLogs
    intent: Get logs from a machine part
    question: Where do I read the logs of one robot process?
  phrasing_ops: 5
  slug: viam-machine-parts-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: A robot or smart machine running viam-server. Composed of one or more parts.
  name: Viam Machines API
  phrasing_intents:
  - id: listRobots
    intent: List the robots in a location
    question: Which robots are in a given location?
  - id: getRobot
    intent: Get a robot by id
    question: How do I look up one robot by its id?
  - id: newRobot
    intent: Create a robot in a location
    question: How do I add a new robot to a location?
  - id: updateRobot
    intent: Rename or move a robot
    question: Can I rename an existing robot?
  - id: deleteRobot
    intent: Delete a robot
    question: How do I remove a robot from a location?
  phrasing_ops: 5
  slug: viam-machines-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Organization membership, invites, and authorizations (RBAC).
  name: Viam Members API
  phrasing_intents:
  - id: listOrganizationMembers
    intent: List members and pending invites of an organization
    question: Who are the members of my organization and which invites are still pending?
  - id: createOrganizationInvite
    intent: Invite a user to an organization
    question: How do I invite a colleague to my organization?
  - id: deleteOrganizationMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 3
  slug: viam-members-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Device-side ML inference.
  name: Viam ML Model API
  phrasing_intents:
  - id: infer
    intent: Run inference on a deployed ML model
    question: How do I run inference on a model deployed on a robot?
  - id: metadata
    intent: Get a model's input and output tensor schema
    question: What input and output tensors does a deployed model expect?
  phrasing_ops: 2
  slug: viam-ml-model-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Modular component and service lifecycle.
  name: Viam Modules API
  phrasing_intents:
  - id: getModelsFromModules
    intent: List resource models from loaded modules
    question: Which resource models are registered by the modules on my robot?
  - id: restartModule
    intent: Restart a loaded module
    question: Can I restart just one module without rebooting the whole server?
  phrasing_ops: 2
  slug: viam-modules-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Plan and execute motion across components.
  name: Viam Motion API
  phrasing_intents:
  - id: move
    intent: Move a robot base to a pose
    question: How do I drive a robot base to a specific pose?
  - id: moveOnMap
    intent: Move a robot base on a SLAM map
    question: How do I move a robot base to a goal on a SLAM map?
  - id: moveOnGlobe
    intent: Move a robot base to GPS coordinates
    question: How do I drive a robot base to a GPS location?
  - id: getPose
    intent: Get a component's pose relative to a frame
    question: What is the current pose of a robot component?
  - id: stopPlan
    intent: Stop a running motion plan
    question: How do I stop a robot base that is currently moving?
  - id: listPlanStatuses
    intent: List motion plan statuses
    question: Which motion plans are currently running on my robot?
  - id: getPlan
    intent: Get a motion plan by execution id
    question: How do I retrieve a motion plan by its execution id?
  - id: doCommand
    intent: Send a custom command to the motion service
    question: Can I send a model-specific custom command to the motion service?
  phrasing_ops: 8
  slug: viam-motion-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: DC, servo, and stepper motors.
  name: Viam Motor API
  phrasing_intents:
  - id: motorSetPower
    intent: Set a motor's power as a percentage
    question: How do I spin a motor at a fraction of its full power?
  - id: motorGoFor
    intent: Spin a motor for a number of revolutions
    question: How do I make a motor spin for a set number of revolutions at a given RPM?
  - id: motorGoTo
    intent: Move a motor to a target position
    question: How do I move a motor to a specific position in revolutions?
  - id: motorSetRPM
    intent: Spin a motor continuously at a set RPM
    question: How do I make a motor spin continuously at a fixed RPM?
  - id: motorStop
    intent: Stop a motor
    question: How do I stop a motor that is spinning?
  - id: motorIsPowered
    intent: Check whether a motor is powered
    question: Is a motor currently powered on?
  phrasing_ops: 6
  slug: viam-motor-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: GPS, IMU, odometry.
  name: Viam Movement Sensor API
  phrasing_intents:
  - id: movementSensorGetPosition
    intent: Get a movement sensor's GPS position
    question: What latitude, longitude and altitude does my robot's movement sensor report?
  - id: movementSensorGetLinearVelocity
    intent: Get a movement sensor's linear velocity
    question: How fast is my robot moving in m/s according to the movement sensor?
  - id: movementSensorGetAngularVelocity
    intent: Get a movement sensor's angular velocity
    question: How fast is my robot rotating in deg/s?
  - id: movementSensorGetCompassHeading
    intent: Get a movement sensor's compass heading
    question: Which way is my robot facing according to the movement sensor?
  - id: movementSensorGetOrientation
    intent: Get a movement sensor's orientation vector
    question: What orientation vector does my movement sensor report?
  phrasing_ops: 5
  slug: viam-movement-sensor-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: OAuth applications registered against a Viam organization for third-party integrations.
  name: Viam OAuth Apps API
  phrasing_intents:
  - id: createOAuthApp
    intent: Register an OAuth app for an organization
    question: How do I register a new OAuth application for my organization?
  - id: listOAuthApps
    intent: List an organization's OAuth apps
    question: Which OAuth applications are registered under my organization?
  phrasing_ops: 2
  slug: viam-oauth-apps-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Long-running operations executing on the machine.
  name: Viam Operations API
  phrasing_intents:
  - id: getOperations
    intent: List operations running on the machine
    question: Which long-running operations are currently running on my robot?
  - id: cancelOperation
    intent: Cancel a running operation
    question: How do I cancel an operation that is still running on the robot?
  - id: blockForOperation
    intent: Wait for an operation to complete
    question: Can I pause my client until a specific operation finishes?
  phrasing_ops: 3
  slug: viam-operations-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Tenant boundary for Viam — owns locations, machines, members, billing, and registry items.
  name: Viam Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I can access
    question: Which Viam organizations can I see?
  - id: getOrganization
    intent: Get an organization
    question: How do I look up one organization by id?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: updateOrganization
    intent: Rename or rename the public namespace of an organization
    question: How do I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 5
  slug: viam-organizations-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Scheduled MQL aggregation pipelines.
  name: Viam Pipelines API
  phrasing_intents:
  - id: getDataPipeline
    intent: Get a data pipeline
    question: How do I see the schedule and MQL of one data pipeline?
  - id: listDataPipelines
    intent: List data pipelines in an organization
    question: Which data pipelines are scheduled to run in my organization?
  - id: createDataPipeline
    intent: Create a scheduled MQL data pipeline
    question: How do I schedule a machine data pipeline to run every night?
  - id: renameDataPipeline
    intent: Rename a data pipeline
    question: Can I change the name of an existing data pipeline?
  - id: deleteDataPipeline
    intent: Delete a data pipeline
    question: How do I permanently remove a data pipeline?
  - id: enableDataPipeline
    intent: Enable a paused data pipeline
    question: How do I restart a data pipeline that was paused?
  - id: disableDataPipeline
    intent: Disable a running data pipeline
    question: How do I stop a data pipeline from running for now?
  - id: listDataPipelineRuns
    intent: List historical runs of a data pipeline
    question: Did my data pipeline runs succeed or fail in the past?
  phrasing_ops: 8
  slug: viam-pipelines-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Voltage, current, and power measurements.
  name: Viam Power Sensor API
  phrasing_intents:
  - id: powerSensorGetVoltage
    intent: Read a power sensor's voltage
    question: How do I read the voltage from a power sensor on my robot?
  - id: powerSensorGetCurrent
    intent: Read a power sensor's current
    question: How do I read the current a power sensor is measuring?
  - id: powerSensorGetPower
    intent: Read power usage in watts
    question: How many watts is this power sensor reporting right now?
  phrasing_ops: 3
  slug: viam-power-sensor-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Resources (components and services) registered on the machine.
  name: Viam Resources API
  phrasing_intents:
  - id: resourceNames
    intent: List resources registered on the machine
    question: Which robot resources are registered on this machine?
  - id: resourceRPCSubtypes
    intent: List supported resource RPC subtypes
    question: Which resource subtypes does the machine implement?
  phrasing_ops: 2
  slug: viam-resources-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Reusable SQL/MQL queries stored in the cloud.
  name: Viam Saved Queries API
  phrasing_intents:
  - id: createSavedQuery
    intent: Save a SQL or MQL query
    question: How do I save a SQL query so I can run it again later?
  - id: listSavedQueries
    intent: List saved queries in an organization
    question: Which saved queries exist in my organization?
  - id: getSavedQuery
    intent: Get a saved query
    question: How do I retrieve a saved query by its id?
  - id: updateSavedQuery
    intent: Update a saved query
    question: Can I rename a saved query or change its SQL?
  - id: deleteSavedQuery
    intent: Delete a saved query
    question: How do I delete a saved query I no longer need?
  phrasing_ops: 5
  slug: viam-saved-queries-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Location and machine-part secrets used by SDKs to authenticate.
  name: Viam Secrets API
  phrasing_intents:
  - id: createLocationSecret
    intent: Create a location-level secret
    question: How do I give a robot SDK a secret to connect to its location?
  - id: deleteLocationSecret
    intent: Revoke a location secret
    question: How do I revoke a location secret so SDKs can no longer connect?
  - id: getRobotAPIKeys
    intent: List API keys for a robot
    question: Which API keys have access to a particular robot?
  phrasing_ops: 3
  slug: viam-secrets-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Generic sensor readings.
  name: Viam Sensor API
  phrasing_intents:
  - id: sensorGetReadings
    intent: Get readings from a generic sensor
    question: How do I read the latest values from a generic sensor?
  phrasing_ops: 1
  slug: viam-sensor-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Ordered sequences of dataset items for time-series training.
  name: Viam Sequences API
  phrasing_intents:
  - id: createSequence
    intent: Create a sequence of dataset items
    question: How do I group several dataset items into one sequence?
  - id: listSequences
    intent: List sequences in an organization
    question: What sequences have I created in my organization?
  phrasing_ops: 2
  slug: viam-sequences-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Angular-position servos.
  name: Viam Servo API
  phrasing_intents:
  - id: servoMove
    intent: Move a servo to an angle
    question: How do I turn a servo to a specific angle in degrees?
  - id: servoGetPosition
    intent: Get a servo's current position
    question: What angle is a servo currently at?
  phrasing_ops: 2
  slug: viam-servo-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Client sessions with safety-timeout heartbeats.
  name: Viam Sessions API
  phrasing_intents:
  - id: startSession
    intent: Open a session with the machine
    question: How do I open a new session with my robot?
  - id: sendSessionHeartbeat
    intent: Keep a session alive
    question: How do I keep my robot session alive?
  - id: getSessions
    intent: List active machine sessions
    question: Which sessions are currently active on my robot?
  phrasing_ops: 3
  slug: viam-sessions-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Simultaneous Localization And Mapping.
  name: Viam SLAM API
  phrasing_intents:
  - id: getPosition
    intent: Get the robot's pose in the SLAM map
    question: Where is my robot located within its SLAM map?
  - id: getPointCloudMap
    intent: Stream the live point cloud map
    question: Can I stream the live point cloud map from SLAM?
  - id: getInternalState
    intent: Stream the internal SLAM state
    question: Can I stream the internal SLAM state for resume or offline analysis?
  - id: getProperties
    intent: Get SLAM service properties
    question: Is the SLAM service doing mapping or just localization?
  - id: doCommand
    intent: Send a custom command to SLAM
    question: Can I send a model-specific custom command to the SLAM service?
  phrasing_ops: 5
  slug: viam-slam-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Status, version, cloud metadata, and machine state.
  name: Viam Status API
  phrasing_intents:
  - id: getMachineStatus
    intent: Get the machine's overall status
    question: Is my robot running and what state are its resources in?
  - id: getVersion
    intent: Get the viam-server version
    question: Which version of viam-server is running on my device?
  - id: getCloudMetadata
    intent: Get the device's cloud registration
    question: Which organization, location and machine ID is my device registered to?
  - id: shutdown
    intent: Shut down the viam-server
    question: How do I cleanly shut down viam-server on the device?
  - id: stopAll
    intent: Stop all components on the machine
    question: How do I stop every component on my robot at once?
  - id: log
    intent: Submit log entries to the server
    question: How do I send log entries to viam-server?
  phrasing_ops: 6
  slug: viam-status-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Multi-position switches.
  name: Viam Switch API
  phrasing_intents:
  - id: switchSetPosition
    intent: Set a switch's position
    question: How do I turn a switch on or off remotely?
  - id: switchGetPosition
    intent: Get a switch's current position
    question: What position is a switch currently in?
  phrasing_ops: 2
  slug: viam-switch-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Time-series and structured data captured by sensor and movement-sensor components.
  name: Viam Tabular Data API
  phrasing_intents:
  - id: tabularDataByFilter
    intent: Query tabular data with filters
    question: How do I download tabular data for a component between two times?
  - id: tabularDataBySQL
    intent: Query tabular data with SQL
    question: Can I run a SQL query against the hot data store to get tabular data?
  - id: tabularDataByMQL
    intent: Query tabular data with MongoDB Query Language
    question: Can I use MongoDB Query Language to fetch tabular data?
  - id: exportTabularData
    intent: Stream-export tabular data
    question: How do I export tabular data from a component method as a stream?
  - id: getLatestTabularData
    intent: Get the latest tabular data point
    question: What was the most recent tabular data point for a component method?
  - id: deleteTabularData
    intent: Delete tabular data older than a number of days
    question: How do I purge tabular data older than a certain number of days?
  phrasing_ops: 6
  slug: viam-tabular-data-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Bounding boxes and labels applied to binary data items.
  name: Viam Tags API
  phrasing_intents:
  - id: addTagsToBinaryDataByIDs
    intent: Add tags to binary data items
    question: How do I tag several binary data items with a label?
  - id: removeTagsFromBinaryDataByIDs
    intent: Remove tags from binary data items
    question: How do I untag binary data items?
  - id: tagsByFilter
    intent: List unique tags matching a filter
    question: What tags have been used across my data?
  - id: addBoundingBoxToImageByID
    intent: Add a bounding box annotation to an image
    question: How do I draw a bounding box around an object in an image?
  - id: removeBoundingBoxFromImageByID
    intent: Remove a bounding box annotation from an image
    question: How do I remove a bounding box annotation from an image?
  phrasing_ops: 5
  slug: viam-tags-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Built-in TFLite trainers and custom containerized trainers.
  name: Viam Training Jobs API
  phrasing_intents:
  - id: submitTrainingJob
    intent: Train a TFLite model on a dataset
    question: How do I train a TFLite model on my dataset?
  - id: submitCustomTrainingJob
    intent: Submit a custom container training job
    question: Can I run my own containerized training job on a dataset?
  - id: getTrainingJob
    intent: Get a training job
    question: What is the status of a training job I submitted?
  - id: listTrainingJobs
    intent: List training jobs in an organization
    question: Which training jobs have run in my organization?
  - id: cancelTrainingJob
    intent: Cancel a training job
    question: How do I stop a training job that is still running?
  - id: deleteCompletedTrainingJob
    intent: Permanently delete a completed training job
    question: Can I permanently delete a training job and its artifacts once it's done?
  - id: getTrainingJobLogs
    intent: Get logs for a training job
    question: Where can I see the training logs for a job?
  - id: listSupportedContainers
    intent: List supported custom training containers
    question: Which container images can I use for custom training?
  phrasing_ops: 8
  slug: viam-training-jobs-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: TCP tunneling through the machine.
  name: Viam Tunneling API
  phrasing_intents:
  - id: tunnel
    intent: Tunnel TCP traffic through viam-server
    question: How do I tunnel TCP traffic to a robot through viam-server?
  - id: listTunnels
    intent: List active tunnels
    question: Which tunnels are currently active on my robot?
  phrasing_ops: 2
  slug: viam-tunneling-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Streaming and one-shot uploads of captured data.
  name: Viam Upload API
  phrasing_intents:
  - id: dataCaptureUpload
    intent: Upload a batch of captured data
    question: How do I send tabular or binary data captured during a method call to the cloud?
  - id: fileUpload
    intent: Upload an arbitrary file
    question: How do I upload a diagnostics file from a robot?
  - id: streamingDataCaptureUpload
    intent: Stream a large binary capture
    question: How do I stream a long-running video capture over a single upload session?
  phrasing_ops: 3
  slug: viam-upload-api
- baseURL: https://app.viam.com
  baseurl_source: spec
  description: Current-month usage reporting.
  name: Viam Usage API
  phrasing_intents:
  - id: getCurrentMonthUsage
    intent: Get current-month usage and cost
    question: How much usage has my organization racked up this month and what is the projected cost?
  - id: getOrgBillingInformation
    intent: Get an organization's billing information
    question: What is the billing address and contact for my organization?
  phrasing_ops: 2
  slug: viam-usage-api
- baseURL_template: https://{machine_address}
  baseurl_source: spec_template
  description: Detections, classifications, and 3D segmentation.
  name: Viam Vision API
  phrasing_intents:
  - id: getDetectionsFromCamera
    intent: Run object detection on a camera
    question: How do I detect objects in real time from a camera on my robot?
  - id: getDetections
    intent: Run object detection on a provided image
    question: How do I detect objects in a picture I already have?
  - id: getClassificationsFromCamera
    intent: Classify images from a camera
    question: Can I get top classifications from a camera's stream instead of a saved image?
  - id: getClassifications
    intent: Classify an image
    question: How do I run image classification on a photo I already have?
  - id: getObjectPointClouds
    intent: Segment 3D objects from a camera
    question: How do I segment 3D point clouds into separate objects?
  - id: captureAllFromCamera
    intent: Capture images and detections from a camera
    question: Can I get an image, detections and classifications back from a camera in one call?
  - id: getProperties
    intent: Get properties of the vision service
    question: What properties does the vision service report?
  - id: doCommand
    intent: Send a model-specific custom command
    question: How do I send a custom command to a model behind the vision service?
  phrasing_ops: 8
  slug: viam-vision-api
arazzos:
- description: Create a machine in an existing location and add a viam-server part to it.
  name: Viam Add a Machine With a Part
  slug: viam-add-machine-with-part-workflow
- description: Read an arm's pose, move it to a target, verify joints, then stop it.
  name: Viam Arm Move and Verify
  slug: viam-arm-move-and-verify-workflow
- description: Reassign a location's billing org, read usage, and charge the customer.
  name: Viam Bill a Customer Location
  slug: viam-bill-customer-location-workflow
- description: Find binary data by filter, tag the matches, and add them to a dataset.
  name: Viam Curate a Training Dataset
  slug: viam-curate-dataset-workflow
- description: Create a scheduled MQL pipeline, resolve it, enable it, and list its runs.
  name: Viam Data Pipeline Lifecycle
  slug: viam-data-pipeline-lifecycle-workflow
- description: Create a reusable config fragment and restart a machine part to adopt it.
  name: Viam Roll Out a Configuration Fragment
  slug: viam-fragment-rollout-workflow
- description: Inspect a live machine's status, resources, version, and cloud identity.
  name: Viam Machine Health Check
  slug: viam-machine-health-check-workflow
- description: Verify an organization, invite a new member, and confirm the pending invite.
  name: Viam Onboard an Organization Member
  slug: viam-onboard-org-member-workflow
- description: Stand up a brand-new organization, location, and machine in one pass.
  name: Viam Provision a New Fleet
  slug: viam-provision-fleet-workflow
- description: Bootstrap a fresh device onto Wi-Fi and into the Viam cloud over the hotspot.
  name: Viam Provision a Smart Machine
  slug: viam-provision-smart-machine-workflow
- description: Create a saved SQL query, resolve it from the list, read it, and update it.
  name: Viam Saved Query Lifecycle
  slug: viam-saved-query-lifecycle-workflow
- description: Submit a TFLite training job, poll its status, and branch to logs or cancel.
  name: Viam Train and Monitor an ML Model
  slug: viam-train-and-monitor-model-workflow
artifact_total: 188
collections:
- collection_type: postman
  name: Viam Billing API
  slug: postman-viam-billing-api
- collection_type: postman
  name: Viam Component APIs
  slug: postman-viam-component-apis
- collection_type: postman
  name: Viam Data Client API
  slug: postman-viam-data-client-api
- collection_type: postman
  name: Viam Data Pipelines API
  slug: postman-viam-data-pipelines-api
- collection_type: postman
  name: Viam Data Sync API
  slug: postman-viam-data-sync-api
- collection_type: postman
  name: Viam Fleet Management API
  slug: postman-viam-fleet-management-api
- collection_type: postman
  name: Viam Machine Management API
  slug: postman-viam-machine-management-api
- collection_type: postman
  name: Viam ML Inference API
  slug: postman-viam-ml-inference-api
- collection_type: postman
  name: Viam ML Model Service API
  slug: postman-viam-ml-model-service-api
- collection_type: postman
  name: Viam ML Training API
  slug: postman-viam-ml-training-api
- collection_type: postman
  name: Viam Motion Service API
  slug: postman-viam-motion-service-api
- collection_type: postman
  name: Viam Provisioning API
  slug: postman-viam-provisioning-api
- collection_type: postman
  name: Viam SLAM Service API
  slug: postman-viam-slam-service-api
- collection_type: postman
  name: Viam Vision Service API
  slug: postman-viam-vision-service-api
- collection_type: open
  name: Viam Billing Arm API
  slug: open-viam-arm-api
- collection_type: open
  name: Viam Billing Arm Audio In API
  slug: open-viam-audio-in-api
- collection_type: open
  name: Viam Billing Arm Audio Out API
  slug: open-viam-audio-out-api
- collection_type: open
  name: Viam Billing Arm Base API
  slug: open-viam-base-api
- collection_type: open
  name: Viam Billing API
  slug: open-viam-billing-api
- collection_type: open
  name: Viam Billing Arm Billing Tiers API
  slug: open-viam-billing-tiers-api
- collection_type: open
  name: Viam Billing Arm Binary Data API
  slug: open-viam-binary-data-api
- collection_type: open
  name: Viam Billing Arm Board API
  slug: open-viam-board-api
- collection_type: open
  name: Viam Billing Arm Button API
  slug: open-viam-button-api
- collection_type: open
  name: Viam Billing Arm Camera API
  slug: open-viam-camera-api
- collection_type: open
  name: Viam Billing Arm Charges API
  slug: open-viam-charges-api
- collection_type: open
  name: Viam Component APIs
  slug: open-viam-component-apis
- collection_type: open
  name: Viam Data Client API
  slug: open-viam-data-client-api
- collection_type: open
  name: Viam Data Pipelines API
  slug: open-viam-data-pipelines-api
- collection_type: open
  name: Viam Data Sync API
  slug: open-viam-data-sync-api
- collection_type: open
  name: Viam Billing Arm Database API
  slug: open-viam-database-api
- collection_type: open
  name: Viam Billing Arm Datasets API
  slug: open-viam-datasets-api
- collection_type: open
  name: Viam Billing Arm Encoder API
  slug: open-viam-encoder-api
- collection_type: open
  name: Viam Fleet Management API
  slug: open-viam-fleet-management-api
- collection_type: open
  name: Viam Billing Arm Fragments API
  slug: open-viam-fragments-api
- collection_type: open
  name: Viam Billing Arm Frame System API
  slug: open-viam-frame-system-api
- collection_type: open
  name: Viam Billing Arm Gantry API
  slug: open-viam-gantry-api
- collection_type: open
  name: Viam Billing Arm Generic API
  slug: open-viam-generic-api
- collection_type: open
  name: Viam Billing Arm Gripper API
  slug: open-viam-gripper-api
- collection_type: open
  name: Viam Billing Arm Inference API
  slug: open-viam-inference-api
- collection_type: open
  name: Viam Billing Arm Invoices API
  slug: open-viam-invoices-api
- collection_type: open
  name: Viam Billing Arm Locations API
  slug: open-viam-locations-api
- collection_type: open
  name: Viam Machine Management API
  slug: open-viam-machine-management-api
- collection_type: open
  name: Viam Billing Arm Machine Parts API
  slug: open-viam-machine-parts-api
- collection_type: open
  name: Viam Billing Arm Machines API
  slug: open-viam-machines-api
- collection_type: open
  name: Viam Billing Arm Members API
  slug: open-viam-members-api
- collection_type: open
  name: Viam ML Inference API
  slug: open-viam-ml-inference-api
- collection_type: open
  name: Viam Billing Arm ML Model API
  slug: open-viam-ml-model-api
- collection_type: open
  name: Viam ML Model Service API
  slug: open-viam-ml-model-service-api
- collection_type: open
  name: Viam ML Training API
  slug: open-viam-ml-training-api
- collection_type: open
  name: Viam Billing Arm Modules API
  slug: open-viam-modules-api
- collection_type: open
  name: Viam Billing Arm Motion API
  slug: open-viam-motion-api
- collection_type: open
  name: Viam Motion Service API
  slug: open-viam-motion-service-api
- collection_type: open
  name: Viam Billing Arm Motor API
  slug: open-viam-motor-api
- collection_type: open
  name: Viam Billing Arm Movement Sensor API
  slug: open-viam-movement-sensor-api
- collection_type: open
  name: Viam Billing Arm OAuth Apps API
  slug: open-viam-oauth-apps-api
- collection_type: open
  name: Viam Billing Arm Operations API
  slug: open-viam-operations-api
- collection_type: open
  name: Viam Billing Arm Organizations API
  slug: open-viam-organizations-api
- collection_type: open
  name: Viam Billing Arm Pipelines API
  slug: open-viam-pipelines-api
- collection_type: open
  name: Viam Billing Arm Power Sensor API
  slug: open-viam-power-sensor-api
- collection_type: open
  name: Viam Billing Arm Provisioning API
  slug: open-viam-provisioning-api
- collection_type: open
  name: Viam Billing Arm Resources API
  slug: open-viam-resources-api
- collection_type: open
  name: Viam Billing Arm Saved Queries API
  slug: open-viam-saved-queries-api
- collection_type: open
  name: Viam Billing Arm Secrets API
  slug: open-viam-secrets-api
- collection_type: open
  name: Viam Billing Arm Sensor API
  slug: open-viam-sensor-api
- collection_type: open
  name: Viam Billing Arm Sequences API
  slug: open-viam-sequences-api
- collection_type: open
  name: Viam Billing Arm Servo API
  slug: open-viam-servo-api
- collection_type: open
  name: Viam Billing Arm Sessions API
  slug: open-viam-sessions-api
- collection_type: open
  name: Viam Billing Arm SLAM API
  slug: open-viam-slam-api
- collection_type: open
  name: Viam SLAM Service API
  slug: open-viam-slam-service-api
- collection_type: open
  name: Viam Billing Arm Status API
  slug: open-viam-status-api
- collection_type: open
  name: Viam Billing Arm Switch API
  slug: open-viam-switch-api
- collection_type: open
  name: Viam Billing Arm Tabular Data API
  slug: open-viam-tabular-data-api
- collection_type: open
  name: Viam Billing Arm Tags API
  slug: open-viam-tags-api
- collection_type: open
  name: Viam Billing Arm Training Jobs API
  slug: open-viam-training-jobs-api
- collection_type: open
  name: Viam Billing Arm Tunneling API
  slug: open-viam-tunneling-api
- collection_type: open
  name: Viam Billing Arm Upload API
  slug: open-viam-upload-api
- collection_type: open
  name: Viam Billing Arm Usage API
  slug: open-viam-usage-api
- collection_type: open
  name: Viam Billing Arm Vision API
  slug: open-viam-vision-api
- collection_type: open
  name: Viam Vision Service API
  slug: open-viam-vision-service-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viam.com/pricing
- group: company
  title: ''
  type: Website
  url: https://www.viam.com/
- group: other
  href: https://artifacts.apis.io/viam/capabilities/viam-capability-edges.yml
  title: Viam Business Capability Map
  type: CapabilityMap
  url: capabilities/viam-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viam/agentic-access/viam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/viam/security/viam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/viam/authentication/viam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viam-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/viam/overview
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-add-machine-with-part-workflow.yml
  title: Viam Add a Machine With a Part
  type: Arazzo
  url: arazzo/viam-add-machine-with-part-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-arm-move-and-verify-workflow.yml
  title: Viam Arm Move and Verify
  type: Arazzo
  url: arazzo/viam-arm-move-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-bill-customer-location-workflow.yml
  title: Viam Bill a Customer Location
  type: Arazzo
  url: arazzo/viam-bill-customer-location-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-curate-dataset-workflow.yml
  title: Viam Curate a Training Dataset
  type: Arazzo
  url: arazzo/viam-curate-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-data-pipeline-lifecycle-workflow.yml
  title: Viam Data Pipeline Lifecycle
  type: Arazzo
  url: arazzo/viam-data-pipeline-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-fragment-rollout-workflow.yml
  title: Viam Roll Out a Configuration Fragment
  type: Arazzo
  url: arazzo/viam-fragment-rollout-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-machine-health-check-workflow.yml
  title: Viam Machine Health Check
  type: Arazzo
  url: arazzo/viam-machine-health-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-onboard-org-member-workflow.yml
  title: Viam Onboard an Organization Member
  type: Arazzo
  url: arazzo/viam-onboard-org-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-provision-fleet-workflow.yml
  title: Viam Provision a New Fleet
  type: Arazzo
  url: arazzo/viam-provision-fleet-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-provision-smart-machine-workflow.yml
  title: Viam Provision a Smart Machine
  type: Arazzo
  url: arazzo/viam-provision-smart-machine-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-saved-query-lifecycle-workflow.yml
  title: Viam Saved Query Lifecycle
  type: Arazzo
  url: arazzo/viam-saved-query-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/viam/arazzo/viam-train-and-monitor-model-workflow.yml
  title: Viam Train and Monitor an ML Model
  type: Arazzo
  url: arazzo/viam-train-and-monitor-model-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.viam.com
- group: docs
  title: Viam Documentation
  type: Documentation
  url: https://docs.viam.com
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.viam.com/dev/reference/apis/
- group: docs
  title: SDKs
  type: Documentation
  url: https://docs.viam.com/sdks/
- group: start
  title: Viam App
  type: Signup
  url: https://app.viam.com
- group: start
  title: Viam Cloud Console
  type: Sandbox
  url: https://app.viam.com
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.viam.com/pricing
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://docs.viam.com/dev/reference/changelog/
- group: operate
  title: Status
  type: StatusPage
  url: https://status.viam.com
- group: docs
  title: Viam CLI
  type: Documentation
  url: https://docs.viam.com/manage/cli/
- group: build
  title: Viam Robotics GitHub
  type: GitHubOrganization
  url: https://github.com/viamrobotics
- group: other
  title: Viam API Protobuf Definitions
  type: Protobuf
  url: https://github.com/viamrobotics/api
- group: build
  title: Viam RDK (viam-server, Go)
  type: SDKs
  url: https://github.com/viamrobotics/rdk
- group: build
  title: Viam Micro-RDK (microcontroller, Rust)
  type: SDKs
  url: https://github.com/viamrobotics/micro-rdk
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-python-sdk
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-typescript-sdk
- group: build
  title: Rust SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-rust-sdk
- group: build
  title: C++ SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-cpp-sdk
- group: build
  title: Flutter SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-flutter-sdk
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-java-sdk
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-dotnet-sdk
- group: build
  title: Svelte SDK
  type: SDKs
  url: https://github.com/viamrobotics/viam-svelte-sdk
- group: build
  title: Viam Agent
  type: Tools
  url: https://github.com/viamrobotics/agent
- group: build
  title: Viam Module Build GitHub Action
  type: Tools
  url: https://github.com/viamrobotics/build-action
- group: build
  title: Upload Module to Registry
  type: Tools
  url: https://github.com/viamrobotics/upload-module
- group: build
  title: Motion and Spatial Visualization
  type: Tools
  url: https://github.com/viamrobotics/visualization
- group: build
  title: Sample Apps and Templates
  type: CodeExamples
  url: https://github.com/viamrobotics/samples
- group: build
  title: Can Inspection Simulation (Tutorial)
  type: CodeExamples
  url: https://github.com/viamrobotics/can-inspection-simulation
- group: build
  title: Inspection Module Starter (Tutorial)
  type: CodeExamples
  url: https://github.com/viamrobotics/inspection-module-starter
- group: docs
  title: docs.viam.com source
  type: Documentation
  url: https://github.com/viamrobotics/docs
- group: build
  title: Prime UI Library
  type: Tools
  url: https://github.com/viamrobotics/prime
- group: build
  title: Three.js Viam Utilities
  type: Tools
  url: https://github.com/viamrobotics/three
- group: start
  title: Viam Registry (modular components and ML models)
  type: Portal
  url: https://app.viam.com/registry
- group: operate
  title: Viam Discord
  type: Forums
  url: https://discord.gg/viam
- group: company
  title: Blog
  type: Blog
  url: https://www.viam.com/blog
- group: company
  title: Engineering Posts
  type: Blog
  url: https://www.viam.com/post
- group: other
  title: Customer Stories
  type: CaseStudies
  url: https://www.viam.com/customers
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.viam.com/legal/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.viam.com/legal/privacy
- group: auth
  title: Security
  type: TrustCenter
  url: https://www.viam.com/security
- group: operate
  title: Contact
  type: Support
  url: https://www.viam.com/contact
- group: company
  title: Viam on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/viamrobotics
- group: company
  title: Viam on X
  type: Twitter
  url: https://twitter.com/viamrobotics
- group: learn
  title: Viam on YouTube
  type: YouTube
  url: https://www.youtube.com/@ViamRobotics
- group: commercial
  href: https://artifacts.apis.io/viam/plans/viam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/viam/rate-limits/viam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/viam/finops/viam-finops.yml
  title: ''
  type: FinOps
  url: finops/viam-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/viamrobotics/viam-agentic-kit
created: '2026-05-25'
description: Viam is a robotics and edge AI platform founded in 2020 by Eliot Horowitz (MongoDB co-founder and former CTO). It pairs viam-server — a gRPC-based runtime that runs on Linux single-board computers (RDK) and ESP32-class microcontrollers (micro-rdk) — with viam.app, a multi-tenant cloud for fleet management, data capture, ML training, and remote operations. Every hardware component (motors, cameras, sensors, arms) and every machine-level service (motion, vision, SLAM, ML inference, navigation) is exposed through a uniform gRPC contract defined in viamrobotics/api with first-class SDKs for Python, Go, Rust, TypeScript, C++, Java, .NET, and Flutter. A modular registry lets vendors and community contributors publish new hardware drivers, vision models, and services as OCI images or packages that any Viam machine can pull at config time, making physical-world control feel like building a microservice.
examples:
- key_count: 2
  name: Viam Camera Images Example
  slug: viam-camera-images-example
- key_count: 2
  name: Viam Current Month Usage Example
  slug: viam-current-month-usage-example
- key_count: 2
  name: Viam List Machines Example
  slug: viam-list-machines-example
- key_count: 2
  name: Viam List Organizations Example
  slug: viam-list-organizations-example
- key_count: 2
  name: Viam Motion Move On Globe Example
  slug: viam-motion-move-on-globe-example
- key_count: 2
  name: Viam Motor Go For Example
  slug: viam-motor-go-for-example
- key_count: 2
  name: Viam Submit Training Job Example
  slug: viam-submit-training-job-example
- key_count: 2
  name: Viam Tabular By Sql Example
  slug: viam-tabular-by-sql-example
- key_count: 2
  name: Viam Vision Detect From Camera Example
  slug: viam-vision-detect-from-camera-example
features:
- viam-server (RDK) — Go-based runtime for Linux SBCs and servers; the per-machine control plane
- micro-rdk — Rust-based viam-server variant for ESP32-class microcontrollers
- viam-agent — managed system service that installs, configures, and updates viam-server on devices
- viam.app — multi-tenant cloud for fleet management, configuration, and remote control
- gRPC-first API contract shared by every official SDK (Python, Go, Rust, TypeScript, C++, Java, .NET, Flutter)
- Modular registry — pluggable components and services published as OCI images, npm modules, or PyPI packages
- Component APIs covering arm, base, board, button, camera, encoder, gantry, gripper, input controller, motor, movement sensor, pose tracker, power sensor, sensor, servo, switch, audio in/out
- Service APIs for motion planning, vision, SLAM, navigation, data management, ML model inference, sensors aggregation, world state, discovery, and generic services
- Data Management Service captures data at the edge and syncs to the Viam cloud (tabular and binary)
- Data Client API with SQL and MongoDB-MQL query interfaces over captured data
- Data Pipelines for scheduled MQL aggregation into the Viam hot data store
- ML Training cloud jobs (built-in TFLite trainers + custom containerized trainers)
- ML Model Service for edge inference (TFLite, ONNX, Triton)
- Cloud SLAM mapping sessions and Cartographer/ORB-SLAM3 integrations
- Fleet-level fragments, packages, and machine configuration with OTA rollout
- Provisioning over Bluetooth or hotspot via viam-agent and Flutter provisioning widgets
- OAuth apps, API keys, location secrets, RBAC, and SCIM for organization administration
- Billing API supporting custom per-machine, per-data, per-API-call invoicing for end-customers
- Modular registry build pipeline via GitHub Action (multi-arch builds)
- Hardware abstraction enabling write-once / run-on-many-platforms control code
- Free tier with $5/month in included cloud usage; usage-based metering for storage, compute, and egress
- Founded 2020 by Eliot Horowitz (MongoDB co-founder and former CTO)
finops:
- has_sources: true
  method: derived
  name: Viam Finops
  primary_unit: gb
  service_category: ''
  slug: viam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viam.png
json_schemas:
- name: Viam Binary Data Item
  property_count: 13
  slug: viam-binary-data
- name: Viam Location
  property_count: 8
  slug: viam-location
- name: Viam Machine
  property_count: 6
  slug: viam-machine
- name: Viam Organization
  property_count: 6
  slug: viam-organization
- name: Viam Tabular Data Point
  property_count: 12
  slug: viam-tabular-data
jsonld:
- class_count: 35
  name: Viam Context
  property_count: 7
  slug: viam-context
layout: provider
modified: '2026-05-25'
name: Viam
nav: Providers
network: true
overview: 'Viam publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Arm API, Audio In API, Audio Out API, and 48 more. Tagged areas include Robotics, Edge AI, Fleet Management, Computer Vision, and Machine Learning.


  The Viam catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Viam''s developer surface includes pricing, authentication, developer portal, documentation, signup flow, sandbox, changelog, and 60 more developer resources.'
plans:
- name: Viam Plans Pricing
  plan_count: 9
  slug: viam-plans-pricing
- name: Viam Price Estimates
  plan_count: 0
  slug: viam-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Viam Rate Limits
  slug: viam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Viam — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: viam-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Viam API Rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: viam-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.96
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.5
    catalog_earned_first_party: 12.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 13.6
    contract_quality: 71.6
    developer_ergonomics: 67.9
    discoverability: 62.5
    operational_transparency: 38.1
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viam/viam-2026-06-20T201013.png
security:
- kind: authentication
  name: Viam Authentication
  slug: viam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Viam Domain Security
  slug: viam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viam
tags:
- Robotics
- Edge AI
- Fleet Management
- Computer Vision
- Machine Learning
- IoT
- Embedded
- gRPC
website: https://www.viam.com/
---
