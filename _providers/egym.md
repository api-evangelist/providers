---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: EGYM Agentic Access
  operation_count: 117
  slug: egym-agentic-access
  summary_line: 117 operations · 59 acting
api_count: 8
apis:
- description: Authorization-and-capture API for booking platforms. A Wellpass member generates a single-use booking code in the Wellpass app for a specific gym; the partner platform validates the code (dryRun true)
  name: EGYM Pay with Wellpass API
  slug: pay-with-wellpass
- description: Official hosted Model Context Protocol server published by EGYM at developer.egym.com/mcp and documented on the portal with copy-paste Codex configuration. Exposes six tools over the API catalog and d
  name: EGYM Documentation MCP Server
  slug: mcp-docs
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: API for submitting cardio measurements
  name: EGYM 1. Cardio Measurements API
  phrasing_intents:
  - id: submitVo2MaxMeasurement
    intent: Submit a VO2 max measurement
    question: How do I record a VO2 max reading from a workout?
  - id: submitRestingHeartRateMeasurement
    intent: Submit a resting heart rate measurement
    question: How do I log my resting heart rate?
  - id: submitBloodPressureMeasurement
    intent: Submit a blood pressure measurement
    question: How do I record a blood pressure reading?
  phrasing_ops: 3
  slug: egym-1-cardio-measurements-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: API for submitting workouts
  name: EGYM 2. Workouts API
  phrasing_intents:
  - id: submitWorkout
    intent: Submit a member's completed workout
    question: How do I record a member's completed workout at a gym?
  phrasing_ops: 1
  slug: egym-2-workouts-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The alive API from EGYM — 1 operation(s) for alive.
  name: EGYM Alive API
  phrasing_intents:
  - id: postAlive
    intent: Ping the gym system to keep it connected
    question: How do I tell EGYM my API client is still running?
  phrasing_ops: 1
  slug: egym-alive-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Background export jobs that produce downloadable JSON, JSONL, or CSV files.
  name: EGYM Asynchronous exports API
  phrasing_intents:
  - id: createAsyncExportJob
    intent: Export event data as a file
    question: How do I export event data for a date range?
  - id: getAsyncExportJobStatus
    intent: Check an async export job
    question: Has my async export finished?
  phrasing_ops: 2
  slug: egym-asynchronous-exports-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Body Measurement API from EGYM — 2 operation(s) for body measurement.
  name: EGYM Body Measurement API
  phrasing_intents:
  - id: createBodyMeasurement
    intent: Record a body measurement from a machine
    question: How do I send a body measurement from a gym machine to EGYM cloud?
  - id: getUserBodyMeasurements
    intent: Get a user's latest body measurements
    question: What is the user's latest body fat, weight and BMI reading?
  - id: getUserBodyHistory
    intent: Get a user's body measurement history
    question: What has my body measurement history looked like over time?
  phrasing_ops: 3
  slug: egym-body-measurement-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Cardio Measurement API from EGYM — 2 operation(s) for cardio measurement.
  name: EGYM Cardio Measurement API
  phrasing_intents:
  - id: createCardioMeasurement
    intent: Submit a cardio measurement from a machine
    question: How do I send a cardio measurement from a treadmill to EGYM?
  - id: getUserCardioMeasurements
    intent: Get the user's latest cardio measurement
    question: What is my most recent cardio measurement?
  - id: getUserCardioHistory
    intent: Get a user's cardio measurement history
    question: Where can I see all my cardio measurements?
  phrasing_ops: 3
  slug: egym-cardio-measurement-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Cardio Test API from EGYM — 3 operation(s) for cardio test.
  name: EGYM Cardio Test API
  phrasing_intents:
  - id: updateTest
    intent: Add a step to a cardio test
    question: How do I record a step in a cardio test with a perceived exertion level?
  - id: postponeReminder
    intent: Postpone a cardio test reminder
    question: How do I delay the reminder for a cardio test?
  - id: initialiseTest
    intent: Start a cardio test for a user
    question: How do I start a cardio test for a user?
  phrasing_ops: 3
  slug: egym-cardio-test-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Cardio Workouts API from EGYM — 2 operation(s) for cardio workouts.
  name: EGYM Cardio Workouts API
  phrasing_intents:
  - id: createWorkout_1
    intent: Submit a cardio workout from a machine
    question: How do I send a cardio workout from a fitness machine to the API?
  - id: findAllTrainingPlans_1
    intent: List cardio training plans
    question: What cardio training plans are available?
  phrasing_ops: 2
  slug: egym-cardio-workouts-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Flexibility Measurement API from EGYM — 2 operation(s) for flexibility measurement.
  name: EGYM Flexibility Measurement API
  phrasing_intents:
  - id: createFlexibilityMeasurement
    intent: Record a flexibility measurement
    question: How do I send a flexibility measurement from a gym machine to EGYM?
  - id: getUserFlexibilityMeasurements
    intent: Get a user's latest flexibility measurement
    question: What is the user's most recent flexibility measurement?
  - id: getUserFlexibilityHistory
    intent: Get a user's flexibility history
    question: What flexibility measurements has a member recorded?
  phrasing_ops: 3
  slug: egym-flexibility-measurement-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The gym API from EGYM — 2 operation(s) for gym.
  name: EGYM Gym API
  phrasing_intents:
  - id: getGymProduct
    intent: List products available to activate
    question: Which products can I activate for a user at my gym?
  - id: getGymProductByProductId
    intent: Get a product's details
    question: What are the details of a specific product?
  phrasing_ops: 2
  slug: egym-gym-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to transmit the information to EGYM, that a specific member is currently in the gym. Based on that information several business logics are built, to provide a seamless trai
  name: EGYM Gym Visit API
  phrasing_intents:
  - id: checkout
    intent: Record a gym check out
    question: How do I tell the gym system a member just left?
  - id: checkin
    intent: Record a gym check in
    question: How do I log a member's arrival at the gym?
  - id: checkAdmission
    intent: Check if a corporate member can enter
    question: Can I verify a corporate fitness member is allowed to enter the gym?
  - id: getCorporateFitnessMemberAccounts
    intent: List corporate fitness members leaving
    question: Which corporate fitness members are leaving this gym in a date range?
  phrasing_ops: 4
  slug: egym-gym-visit-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Image API from EGYM — 1 operation(s) for image.
  name: EGYM Image API
  phrasing_intents:
  - id: getImage
    intent: Get an equipment image
    question: Can I fetch a picture of a piece of gym equipment by its ID?
  phrasing_ops: 1
  slug: egym-image-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Operations related to L2 level of integration
  name: EGYM L2 API
  phrasing_intents:
  - id: searchClasses
    intent: Search group exercise classes by date
    question: Which group exercise classes are scheduled at a location between two dates?
  - id: getClassDetails
    intent: Get a group exercise class's details
    question: What are the details of a group exercise class?
  phrasing_ops: 2
  slug: egym-l2-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Operations related to L3 level of integration
  name: EGYM L3 API
  phrasing_intents:
  - id: getClassDetails
    intent: Get a group class's details
    question: What are the details of a group exercise class?
  - id: addAttendeeToClass
    intent: Book an exerciser on a class
    question: How do I book an exerciser into a group class?
  - id: updateBooking
    intent: Change an exerciser's booking on a class
    question: How do I change an exerciser's booking on a class?
  - id: removeAttendeeFromClass
    intent: Cancel an exerciser's class booking
    question: How do I cancel an exerciser's booking on a class?
  - id: addAttendeeToWaitlist
    intent: Add an exerciser to a class waitlist
    question: How do I add an exerciser to a class waitlist?
  - id: removeAttendeeFromWaitlist
    intent: Remove an exerciser from a class waitlist
    question: How do I remove an exerciser from a class waitlist?
  - id: getExerciserClassSchedule
    intent: Get an exerciser's class schedule
    question: What classes is an exerciser booked into?
  phrasing_ops: 7
  slug: egym-l3-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Machine API from EGYM — 1 operation(s) for machine.
  name: EGYM Machine API
  phrasing_intents:
  - id: machineHeartbeat
    intent: Send a machine heartbeat
    question: How does a fitness machine report its status to the server?
  phrasing_ops: 1
  slug: egym-machine-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to retrieve measurements with corresponding metrics. Additional permissions are required to access these endpoints.
  name: EGYM Measurements API
  phrasing_intents:
  - id: getStrengthMeasurements
    intent: Get strength measurements for a date range
    question: How do I pull a client's strength measurements between two dates?
  - id: getCardioMeasurements
    intent: Get cardio measurements for a date range
    question: How do I pull a client's cardio measurements between two dates?
  - id: getBodyMeasurement
    intent: Get body measurements for a date range
    question: How do I pull a client's body measurements between two dates?
  phrasing_ops: 3
  slug: egym-measurements-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to create and update member accounts and their membership information.
  name: EGYM Member Account API
  phrasing_intents:
  - id: retrieveAccount
    intent: Get a member account
    question: How do I look up a gym member's account by ID?
  - id: updateAccount
    intent: Replace a member account's details
    question: How do I overwrite a member's email, name and membership in one call?
  - id: eraseAccountMembershipData
    intent: Delete a member account
    question: How do I permanently delete a gym member's account?
  - id: partialUpdate
    intent: Change a few fields on a member account
    question: Can I change just a member's date of birth without resending everything?
  - id: uploadImage
    intent: Upload a member's profile picture
    question: How do I set a gym member's profile photo?
  - id: deleteImage
    intent: Remove a member's profile picture
    question: How do I clear a gym member's profile photo?
  - id: listAccounts
    intent: List gym member accounts
    question: Which gym members have been updated recently?
  - id: publishAccount
    intent: Create a member account
    question: How do I add a new gym member to the system?
  phrasing_ops: 14
  slug: egym-member-account-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Note that NFC API endpoints are in beta as we've been tuning setup processes on both EGYM and partner sides.
  name: EGYM Member Account NFC API
  phrasing_intents:
  - id: getAccountNfcToken
    intent: Get a member's NFC token
    question: How do I read the NFC token stored on a member's account?
  - id: assignAccountNfcToken
    intent: Assign an NFC token to a member account
    question: How do I link an NFC token to a member's account?
  - id: deleteAccountNfcToken
    intent: Remove a member's NFC token
    question: How do I remove the NFC token from a member's account?
  - id: getByNfc
    intent: Find an account by NFC
    question: Which member account is linked to a given NFC tag?
  phrasing_ops: 4
  slug: egym-member-account-nfc-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operation are needed to assign and retrieve member account roles
  name: EGYM Member Account Roles API
  phrasing_intents:
  - id: getRoles
    intent: List the roles on an account
    question: What roles does a given account have in the gym?
  - id: assignRoles
    intent: Set an account's roles
    question: How do I make an account a gym owner?
  phrasing_ops: 2
  slug: egym-member-account-roles-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Operations with RFIDs
  name: EGYM Member RFIDs API
  phrasing_intents:
  - id: getUserRfids
    intent: List a user's RFID tags
    question: Which RFID tags are assigned to a member?
  - id: updateUsersRfids
    intent: Replace a user's RFID list
    question: How do I clear all RFID tags from a member?
  - id: addRFIDToUser
    intent: Add an RFID tag to a user
    question: How do I add a new RFID to a member?
  - id: getByRfid
    intent: Find the account behind an RFID
    question: Which member owns a given RFID tag?
  - id: deleteRfid
    intent: Remove an RFID from a user
    question: How do I remove a single RFID from a member?
  phrasing_ops: 5
  slug: egym-member-rfids-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to migrate members from V1 API to V2 API.
  name: EGYM Migrating members API
  phrasing_intents:
  - id: migrate
    intent: Migrate a membership from the legacy API
    question: How do I migrate a member's account from the old EGYM API using their legacy user ID?
  phrasing_ops: 1
  slug: egym-migrating-members-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Open Exercise Workouts API from EGYM — 1 operation(s) for open exercise workouts.
  name: EGYM Open Exercise Workouts API
  phrasing_intents:
  - id: create
    intent: Submit an open-exercise workout
    question: How do I submit an open-exercise workout from a standalone machine?
  phrasing_ops: 1
  slug: egym-open-exercise-workouts-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Partners API from EGYM — 1 operation(s) for partners.
  name: EGYM Partners API
  phrasing_intents:
  - id: info
    intent: Get partner information for my credentials
    question: Which partner information is linked to the credentials I'm using?
  phrasing_ops: 1
  slug: egym-partners-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Operations on EGYM products. Currently available products are EGYM Smart Strength (Machine Admission) and EGYM+
  name: EGYM Products booking API
  phrasing_intents:
  - id: userProducts
    intent: List products activated for a user
    question: Which products are activated for a member at their gym?
  - id: productBooking
    intent: Activate or update a product booking
    question: How do I activate a product for a user at a gym?
  - id: listGymProducts
    intent: List products available to activate
    question: What products can I activate for a user at a gym?
  - id: productDetails
    intent: Get details of a product
    question: What are the details of a specific product?
  - id: deactivateUserProduct
    intent: Deactivate a product for a user
    question: How do I deactivate a product for a member?
  phrasing_ops: 5
  slug: egym-products-booking-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Send push notifications to EGYM mobile apps
  name: EGYM Push notifications API
  phrasing_intents:
  - id: sendPushNotificationByAccountId
    intent: Send a push notification to an account
    question: How do I push a message to a gym account?
  - id: sendPushNotificationByMembershipId
    intent: Send a push notification to a membership
    question: How do I notify a gym member by membership ID?
  phrasing_ops: 2
  slug: egym-push-notifications-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Resource API from EGYM — 2 operation(s) for resource.
  name: EGYM Resource API
  phrasing_intents:
  - id: getTermsAndConditions
    intent: Get the EGYM terms and conditions
    question: What are the EGYM terms and conditions in a given language?
  - id: getPrivacyPolicy
    intent: Get the EGYM privacy policy
    question: Where can I read the EGYM privacy policy?
  phrasing_ops: 2
  slug: egym-resource-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Statistics API from EGYM — 2 operation(s) for statistics.
  name: EGYM Statistics API
  phrasing_intents:
  - id: getUserActivityInformation
    intent: Get a user's activity level summary
    question: What is my current activity level on EGYM?
  - id: getWorkoutPoints
    intent: Get a user's activity points
    question: How many EGYM activity points do I have?
  phrasing_ops: 2
  slug: egym-statistics-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The Strength Workouts API from EGYM — 2 operation(s) for strength workouts.
  name: EGYM Strength Workouts API
  phrasing_intents:
  - id: createWorkout
    intent: Record a strength workout
    question: How do I record a strength workout from my equipment?
  - id: findAllTrainingPlans
    intent: List strength training plans
    question: What strength training plans are available?
  phrasing_ops: 2
  slug: egym-strength-workouts-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Immediate paginated JSON exports for weekly analytics and recent event data.
  name: EGYM Synchronous exports API
  phrasing_intents:
  - id: getAnalyticsExport
    intent: Export weekly analytics
    question: How do I get weekly analytics for my gym location?
  - id: getSmartStrengthWorkoutsExport
    intent: Export recent Smart Strength workouts
    question: Can I export the Smart Strength workouts members did this month?
  - id: getSmartStrengthAssessmentsExport
    intent: Export recent Smart Strength assessments
    question: How do I export members' Smart Strength assessments?
  - id: getFlexibilityMeasurementsExport
    intent: Export recent flexibility measurements
    question: Can I export flexibility measurements from my gym?
  - id: getBodyMeasurementsExport
    intent: Export recent body measurements
    question: How do I export body measurements from my gym location?
  - id: getOptedOutUsersExport
    intent: Export members who opted out of data sharing
    question: Which members have opted out of health data sharing?
  phrasing_ops: 6
  slug: egym-synchronous-exports-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The task API from EGYM — 2 operation(s) for task.
  name: EGYM Task API
  phrasing_intents:
  - id: getTask
    intent: List uncompleted tasks
    question: What tasks are still open for my gym?
  - id: postTask
    intent: Create a task
    question: How do I create a task for a gym member?
  - id: putTaskByTaskId
    intent: Update a task
    question: How do I mark a task as completed?
  - id: getTaskByTaskId
    intent: Get a task
    question: What is the status of one task?
  phrasing_ops: 4
  slug: egym-task-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to create and update trainer tasks.
  name: EGYM Trainer Task API
  phrasing_intents:
  - id: getTask
    intent: Get a trainer task
    question: What is the due date and author of a trainer task?
  - id: updateTask
    intent: Update a trainer task
    question: Can I change the due date of a trainer task?
  - id: getTasks
    intent: List trainer tasks
    question: Which trainer tasks were modified since a certain date?
  - id: createTask
    intent: Create a trainer task
    question: How do I assign a trainer task to a member?
  phrasing_ops: 4
  slug: egym-trainer-task-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The User API from EGYM — 9 operation(s) for user.
  name: EGYM User API
  phrasing_intents:
  - id: getUser
    intent: Get the current user's profile
    question: How do I see my own user profile in eGym?
  - id: updateUser
    intent: Update the current user's profile
    question: How do I change my own name, date of birth or gender?
  - id: acceptTermsAndConditions
    intent: Accept the eGym Terms and Conditions
    question: How do I record that a member accepted the Terms and Conditions?
  - id: uploadUserImage
    intent: Set the user's avatar
    question: How do I upload a profile photo for a member?
  - id: assignRfid
    intent: Assign an RFID to a user
    question: How do I assign an RFID to a member?
  - id: postUserPublish
    intent: Publish a gym member's data
    question: How do I publish a new member's details to EGYM?
  - id: getUserProfile
    intent: Look up a gym member by ID, email, RFID or membership ID
    question: How do I find a member's profile by their email address?
  - id: getUserProduct
    intent: List products activated for a member
    question: Which products are active for a member right now?
  phrasing_ops: 11
  slug: egym-user-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: The User Details API from EGYM — 1 operation(s) for user details.
  name: EGYM User Details API
  phrasing_intents:
  - id: getUserDetails
    intent: Get user details for a gym location
    question: Can I pull the user details for a specific gym location?
  phrasing_ops: 1
  slug: egym-user-details-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: Operations with webhooks
  name: EGYM Webhooks API
  phrasing_intents:
  - id: getWebhookById
    intent: Get a webhook entry
    question: How do I look up one webhook entry by its ID?
  - id: updateWebhook
    intent: Change a webhook's URL or secret
    question: Can I rotate the secret on an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from being called?
  - id: getAllWebhooks
    intent: List a gym's webhooks
    question: Which webhooks are configured for my gym?
  - id: createWebhook
    intent: Create a webhook
    question: How do I register a new webhook URL for my app?
  - id: triggerWebhook
    intent: Send a test event to a webhook
    question: How do I test that my webhook URL receives events?
  phrasing_ops: 6
  slug: egym-webhooks-api
- baseURL: https://mms.api.egym.com
  baseurl_source: declared
  description: These operations are needed to retrieve workouts. Additional permissions are required to access these endpoints.
  name: EGYM Workouts API
  phrasing_intents:
  - id: getWorkouts
    intent: List workouts in an account
    question: Can I pull all workouts from an account?
  phrasing_ops: 1
  slug: egym-workouts-api
- baseURL: https://developer.egym.com/mcp
  baseurl_source: declared
  description: The OAuth API from EGYM — 2 operation(s) for oauth.
  name: EGYM O Auth API
  phrasing_intents:
  - id: createToken
    intent: Log in and get an access token
    question: How do I log in and get an access token for the equipment vendor API?
  - id: wellKnown
    intent: Get the JWK set for JWT verification
    question: Where do I get the public keys to verify JWTs from the equipment vendor API?
  phrasing_ops: 2
  slug: egym-oauth-api
artifact_total: 62
asyncapis:
- description: ''
  name: Egym Events Webhooks
  slug: egym-events-webhooks
- description: DERIVED, NOT PUBLISHED BY EGYM. EGYM documents its webhook surface in prose at https://developer.egym.com/general/webhooks and manages subscriptions through the MMS API V2 OpenAPI document, but publis
  name: EGYM MMS Webhook Events
  slug: egym-mms-events-asyncapi
collections:
- collection_type: open
  name: Canonical GroupX Classes API
  slug: open-egym-canonical-groupx-classes
- collection_type: open
  name: DATA EXPORT API
  slug: open-egym-data-export
- collection_type: open
  name: Data Hub API
  slug: open-egym-data-hub
- collection_type: open
  name: Equipment Vendor API (for server-to-server cases)
  slug: open-egym-equipment-vendor-server
- collection_type: open
  name: Equipment Vendor API (for standalone clients)
  slug: open-egym-equipment-vendor-standalone
- collection_type: open
  name: MMS API v1
  slug: open-egym-mms-api-v1
- collection_type: open
  name: MMS API V2
  slug: open-egym-mms-api-v2
- collection_type: open
  name: OpenAPI definition
  slug: open-egym-user-connect
common:
- group: other
  href: https://artifacts.apis.io/egym/capabilities/egym-capability-edges.yml
  title: EGYM Business Capability Map
  type: CapabilityMap
  url: capabilities/egym-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-mms-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-mms-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-data-hub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-data-hub-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-data-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-data-export-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-equipment-vendor-standalone-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-equipment-vendor-standalone-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-equipment-vendor-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-equipment-vendor-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-user-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-user-connect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/egym/agentic-access/egym-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/egym-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://egym.com/int
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.egym.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.egym.com/general/general-info
- group: docs
  title: ''
  type: APIReference
  url: https://developer.egym.com/mms-api-v2/apis/mms-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.egym.com/mms-api-v2/guide
- group: operate
  title: ''
  type: Support
  url: https://egym.com/int/contact
- group: company
  title: ''
  type: Blog
  url: https://egym.com/us/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/egym
- group: commercial
  title: ''
  type: Pricing
  url: https://egym.com/int/contact
- group: start
  title: ''
  type: SignUp
  url: https://developer.egym.com/general/general-info
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.egym.com/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://egym.com/int/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://egym.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.egym.com/mms-api-v2/change-log
- group: agent
  href: https://artifacts.apis.io/egym/llms/egym-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/egym-llms.txt
- group: auth
  href: https://artifacts.apis.io/egym/authentication/egym-authentication.yml
  title: ''
  type: Authentication
  url: authentication/egym-authentication.yml
- group: auth
  href: https://artifacts.apis.io/egym/scopes/egym-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/egym-scopes.yml
- group: design
  href: https://artifacts.apis.io/egym/conventions/egym-conventions.yml
  title: ''
  type: Conventions
  url: conventions/egym-conventions.yml
- group: operate
  href: https://artifacts.apis.io/egym/rate-limits/egym-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/egym-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/egym/plans/egym-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/egym-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/egym/errors/egym-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/egym-problem-types.yml
- group: design
  href: https://artifacts.apis.io/egym/errors/egym-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/egym-error-codes.yml
- group: design
  href: https://artifacts.apis.io/egym/lifecycle/egym-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/egym-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/egym/lifecycle/egym-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/egym-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/egym/changelog/egym-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/egym-changelog.yml
- group: design
  href: https://artifacts.apis.io/egym/asyncapi/egym-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/egym-events-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/egym/asyncapi/egym-mms-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/egym-mms-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/egym/conformance/egym-conformance.yml
  title: ''
  type: Conformance
  url: conformance/egym-conformance.yml
- group: design
  href: https://artifacts.apis.io/egym/data-model/egym-data-model.yml
  title: ''
  type: DataModel
  url: data-model/egym-data-model.yml
- group: build
  href: https://artifacts.apis.io/egym/packages/egym-packages.yml
  title: ''
  type: Packages
  url: packages/egym-packages.yml
- group: build
  href: https://artifacts.apis.io/egym/packages/egym-packages.yml
  title: ''
  type: SDKs
  url: packages/egym-packages.yml
- group: design
  href: https://artifacts.apis.io/egym/components/egym-components.yml
  title: ''
  type: Components
  url: components/egym-components.yml
- group: agent
  href: https://artifacts.apis.io/egym/well-known/egym-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/egym-well-known.yml
- group: auth
  href: https://artifacts.apis.io/egym/security/egym-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egym-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/egym/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/egym/conventions/egym-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/egym-conventions.yml
- group: start
  href: https://artifacts.apis.io/egym/sandbox/egym-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/egym-sandbox.yml
- group: build
  href: https://artifacts.apis.io/egym/errors/egym-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/egym-decline-codes.yml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-mms-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-mms-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/egym/overlays/egym-canonical-groupx-classes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egym-canonical-groupx-classes-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/egym/mcp/egym-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/egym-mcp.yml
- group: build
  href: https://artifacts.apis.io/egym/mcp/egym-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/egym-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/egym/openapi/_original/egym-mms-api-v2-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/egym-mms-api-v2-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/egym/terms/egym-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/egym-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/egym/eligibility/egym-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/egym-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/egym/ai-preferences/egym-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/egym-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/egym/data-license/egym-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/egym-data-license.yml
created: '2026-08-12'
description: 'EGYM is a Munich-headquartered fitness and health technology company that builds the connected-gym platform used by commercial fitness operators worldwide: Smart Strength and Smart Flex networked equipment, the EGYM Genius AI training engine, the EGYM Fitness Hub and Trainer apps, and the EGYM Wellpass / Corporate Fitness membership network that lets employers give staff access to thousands of partner venues. For developers, EGYM operates a public developer portal at developer.egym.com covering eight machine-readable APIs across three integration audiences — member-management-system (MMS) vendors syncing members, memberships, RFID/NFC credentials, check-ins, products and trainer tasks into EGYM Cloud; equipment vendors submitting body, cardio and flexibility measurements from devices or backends; and analytics consumers exporting workout and measurement data. EGYM also publishes an official documentation MCP server, an llms.txt, a written AI-agent instruction page, a dated
  change log, published rate limits and a documented webhook event catalog.'
finops:
- has_sources: true
  method: derived
  name: EGYM Finops
  primary_unit: ''
  service_category: ''
  slug: egym-finops
  template: true
image: https://developer.egym.com/assets/egym-logo.60dd444402b44525ca41f7a89573481ea8fffc6f40134e177d7b3a7f13d6e6b2.9c1bb791.svg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.egym.com over HTTP; 6 tools listed.
  name: EGYM MCP Server
  slug: egym-api-docs
modified: '2026-09-16'
name: EGYM
nav: Providers
network: true
overview: 'EGYM publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including 1. Cardio Measurements API, 2. Workouts API, Alive API, and 35 more. Tagged areas include Company, Fitness, Health, Wellness, and Corporate Wellness.


  The EGYM catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  EGYM''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 48 more developer resources.'
plans:
- name: EGYM Plans Pricing
  plan_count: 0
  slug: egym-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: EGYM Rate Limits
  slug: egym-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: EGYM API Rules
  rule_count: 70
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 26
  slug: egym-rules
scopes:
- name: EGYM Scopes
  scope_count: 0
  slug: egym-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 12.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 41
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 62.7
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 94.4
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/egym/egym-2026-08-17T080915.png
security:
- kind: authentication
  name: EGYM Authentication
  slug: egym-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: EGYM Domain Security
  slug: egym-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Export EGYM workout, measurement and analytics data
  slug: egym-export-analytics-data
  url: https://artifacts.apis.io/egym/skills/egym-export-analytics-data.md
- name: Authenticate a member at equipment and submit measurements
  slug: egym-submit-equipment-measurements
  url: https://artifacts.apis.io/egym/skills/egym-submit-equipment-measurements.md
- name: Subscribe to EGYM gym and equipment events
  slug: egym-subscribe-to-events
  url: https://artifacts.apis.io/egym/skills/egym-subscribe-to-events.md
- name: Sync gym members into EGYM Cloud
  slug: egym-sync-member-accounts
  url: https://artifacts.apis.io/egym/skills/egym-sync-member-accounts.md
- name: Onboard and admit an EGYM Wellpass corporate-fitness member
  slug: egym-wellpass-checkin
  url: https://artifacts.apis.io/egym/skills/egym-wellpass-checkin.md
slug: egym
tags:
- Company
- Fitness
- Health
- Wellness
- Corporate Wellness
- Connected Equipment
- Gym Management
- Member Management
- Check-in
- Measurements
- Workouts
- Analytics
- Webhook
- Germany
website: https://egym.com/int
---
