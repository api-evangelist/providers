---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: TagoIO Agentic Access
  operation_count: 107
  slug: tago-io-agentic-access
  summary_line: 107 operations · 65 acting
api_count: 1
apis:
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Roles, permissions, and sharing (Profile Token).
  name: TagoIO Access Management API
  phrasing_intents:
  - id: getPolicyList
    intent: List access policies
    question: What access policies exist in my profile?
  - id: createPolicy
    intent: Create a policy for users or analyses
    question: How do I create a policy that limits what a user or analysis can do?
  - id: updatePolicy
    intent: Update an access policy
    question: Can I deactivate a policy without deleting it?
  - id: deletePolicy
    intent: Delete an access policy
    question: How do I remove a policy I no longer need?
  phrasing_ops: 4
  slug: tago-io-access-management-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Account-level operations (Profile Token).
  name: TagoIO Account API
  phrasing_intents:
  - id: getAccountResourcesAllocation
    intent: Get account resource allocation
    question: How much of each resource does my account have allocated?
  - id: updateTheAccountResourcesAllocation
    intent: Update account resource allocation
    question: Can I change how many resources my account is allocated?
  - id: loginToAccount
    intent: Log in to my account
    question: How do I log in to my TagoIO account?
  - id: getAccountInformation
    intent: Get my account information
    question: What company, language and timezone are on my account?
  - id: editAccount
    intent: Edit my account details
    question: Can I change my company name or timezone on my account?
  phrasing_ops: 5
  slug: tago-io-account-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: The Backup API from TagoIO — 3 operation(s) for backup.
  name: TagoIO Backup API
  phrasing_intents:
  - id: createProfileBackup
    intent: Start a backup of a profile
    question: How do I generate a backup of my profile?
  - id: listProfileBackups
    intent: List a profile's backups
    question: Which backups exist for my profile and what status are they in?
  - id: downloadProfileBackup
    intent: Download a completed backup
    question: How do I download a backup I already generated?
  - id: deleteProfileBackup
    intent: Delete a backup
    question: How do I permanently remove a backup?
  phrasing_ops: 4
  slug: tago-io-backup-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: The Configuration Param API from TagoIO — 2 operation(s) for configuration param.
  name: TagoIO Configuration Param API
  phrasing_intents:
  - id: listDeviceParams
    intent: List a device's parameters
    question: Which parameters are set on a device?
  - id: createAndEditDeviceParams
    intent: Create or edit a device parameter
    question: How do I set a parameter value on a device?
  - id: deleteDeviceParam
    intent: Delete a device parameter
    question: How do I remove a parameter from a device?
  phrasing_ops: 3
  slug: tago-io-configuration-param-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage dashboards (Profile Token).
  name: TagoIO Dashboards API
  phrasing_intents:
  - id: getInformation
    intent: Get a dashboard's settings
    question: What settings does a particular dashboard have?
  - id: editDashboard
    intent: Edit a dashboard's settings
    question: How do I rename a dashboard or change its icon?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  - id: listDashboards
    intent: List my dashboards
    question: Which dashboards do I have in my profile?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: duplicateDashboard
    intent: Duplicate a dashboard
    question: How do I copy an existing dashboard?
  - id: generatePublicToken
    intent: Share a dashboard publicly
    question: How do I share a dashboard with anyone without an account?
  - id: listAnalysisRelatedToDashboard
    intent: List analyses on a dashboard
    question: Which analyses are attached to a dashboard?
  phrasing_ops: 9
  slug: tago-io-dashboards-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Endpoints that act as a device using a Device Token (device-level permissions).
  name: TagoIO Device Data API
  phrasing_intents:
  - id: currentDeviceInformation
    intent: Get the current device's information
    question: What is the current device's ID and name?
  - id: getData
    intent: Get stored device data
    question: How do I read data my device has stored?
  - id: editData
    intent: Edit stored device data
    question: How do I change a stored data record on my device?
  - id: sendData
    intent: Send new data from the device
    question: How do I send a new reading from my device?
  - id: deleteData
    intent: Delete stored device data
    question: How do I remove stored data from my device?
  - id: getConfigurationParameters
    intent: Get device configuration parameters
    question: What settings or URLs are configured for this device?
  - id: markAConfigurationParameterAsRead
    intent: Mark a config parameter as read
    question: How do I mark a configuration parameter as read?
  phrasing_ops: 7
  slug: tago-io-device-data-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage device tokens (Profile Token).
  name: TagoIO Device Tokens API
  phrasing_intents:
  - id: listOfTokens
    intent: List a device's tokens
    question: What tokens are issued to a device?
  - id: createToken
    intent: Create a device token
    question: How do I generate a new token for a device?
  - id: deleteToken
    intent: Delete a device token
    question: How do I revoke a device token?
  phrasing_ops: 3
  slug: tago-io-device-tokens-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage devices using a Profile Token (admin-level).
  name: TagoIO Devices API
  phrasing_intents:
  - id: listOfDevices
    intent: List my devices
    question: Which devices do I have in my profile?
  - id: createNewDevice
    intent: Create a device
    question: How do I create a new device on a network and connector?
  - id: deviceInformation
    intent: Get a device's information
    question: What type, network and connector is a given device?
  - id: editDevice
    intent: Edit a device
    question: How do I rename a device or change its network?
  - id: deleteDevice
    intent: Delete a device
    question: How do I delete a device from my profile?
  - id: convertDeviceType
    intent: Convert a device between mutable and immutable
    question: Can I convert an empty device to immutable storage?
  - id: deviceDataAmount
    intent: Count a device's stored data
    question: How many data items are stored on a device?
  - id: emptyADeviceSData
    intent: Empty a device's storage
    question: How do I clear all data from a device?
  phrasing_ops: 12
  slug: tago-io-devices-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage Dictionary Slugs and Keys for TagoRUN (Profile Token).
  name: TagoIO Dictionary API
  phrasing_intents:
  - id: getDictionaryList
    intent: List dictionaries
    question: Which dictionaries are available in my account?
  - id: createDictionary
    intent: Create a dictionary
    question: How do I create a new dictionary for my app?
  - id: getDictionaryDetails
    intent: Get a dictionary's details
    question: What is the fallback language of a dictionary?
  - id: updateDictionary
    intent: Update a dictionary
    question: How do I change the fallback language of an existing dictionary?
  - id: deleteDictionary
    intent: Delete a dictionary
    question: How do I delete a dictionary I no longer use?
  - id: updateDictionaryLanguage
    intent: Update one language in a dictionary
    question: How do I add or replace the Spanish translations in a dictionary?
  - id: getDictionaryLanguageDetails
    intent: Get one language of a dictionary
    question: What are the Spanish translations in a dictionary?
  phrasing_ops: 7
  slug: tago-io-dictionary-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage entities (Profile Token).
  name: TagoIO Entity API
  phrasing_intents:
  - id: listEntities
    intent: List data entities
    question: What data entities exist in my account?
  - id: createEntity
    intent: Create a data entity
    question: How do I define a new data entity with its own schema?
  - id: getEntityInfo
    intent: Get a data entity's details
    question: What is the schema and tags of a data entity?
  - id: updateEntity
    intent: Update a data entity's name or tags
    question: Can I rename an existing data entity?
  - id: deleteEntity
    intent: Delete a data entity
    question: How do I delete a data entity?
  - id: updateEntitySchema
    intent: Change a data entity's schema
    question: Can I change the schema of an existing entity?
  phrasing_ops: 6
  slug: tago-io-entity-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Operations specific to managing entitie stored data (Profile Token)
  name: TagoIO Entity Data API
  phrasing_intents:
  - id: getEntityDataAmount
    intent: Count the data rows in an entity
    question: How many data rows are stored in an entity?
  - id: getEntityData
    intent: List an entity's data rows
    question: How do I read the stored data rows of an entity?
  - id: editEntityData
    intent: Update an existing entity data row
    question: How do I change an existing data row in an entity?
  - id: addEntityData
    intent: Add a new data row to an entity
    question: How do I add a new row of data to an entity?
  - id: deleteEntityData
    intent: Delete an entity's data rows
    question: How do I delete all the stored data rows of an entity?
  - id: exportEntityData
    intent: Export an entity's data to a file
    question: How do I export an entity's data to a file?
  phrasing_ops: 6
  slug: tago-io-entity-data-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: File storage operations (Profile Token).
  name: TagoIO Files API
  phrasing_intents:
  - id: getProfileFileList
    intent: List my profile files
    question: Which files are stored in my profile?
  - id: editAFile
    intent: Move a file in my profile
    question: How do I move a file to a different folder in my profile?
  - id: uploadFilePart
    intent: Upload a file
    question: How do I upload a file to my profile?
  - id: deleteAFile
    intent: Delete a file
    question: How do I delete a file from my profile?
  - id: editPermission
    intent: Change file permissions
    question: How do I change who can access a file in my profile?
  - id: fileCopy
    intent: Copy a file
    question: How do I make a copy of a file in my profile?
  phrasing_ops: 6
  slug: tago-io-files-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Operations specific to immutable device type (Profile Token).
  name: TagoIO Immutable Device API
  phrasing_intents:
  - id: listOfChunks
    intent: List a device's data chunks
    question: What data chunks have been stored on a device?
  - id: exportAChunkAsCsvToFiles
    intent: Export a device chunk as CSV to Files
    question: How do I export a device's data chunk as a CSV file?
  - id: deleteChunk
    intent: Delete a device data chunk
    question: How do I delete a data chunk from a device?
  phrasing_ops: 3
  slug: tago-io-immutable-device-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Import/Export Operations for devices (Profile Token).
  name: TagoIO Import/Export API
  phrasing_intents:
  - id: exportDataToCsvInFiles
    intent: Export a device's data to CSV files
    question: How do I back up a device's data as CSV files?
  - id: importDataFromACsvInFiles
    intent: Import data into a device from CSV files
    question: How do I restore a device's data from CSV files?
  phrasing_ops: 2
  slug: tago-io-import-export-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Endpoints that act as a network using a Network Token (network-level permissions).
  name: TagoIO Network Ingest API
  phrasing_intents:
  - id: getDeviceTokenWithSerialNumberAuthorization
    intent: Resolve a device token by serial and auth key
    question: How do I get a device token when the same serial number exists in several profiles?
  - id: getDeviceTokenWithSerialNumber
    intent: Resolve a device token by serial only
    question: What happens if a serial number is used in more than one profile?
  - id: editDeviceConfigurationParameter
    intent: Edit a device's configuration parameters
    question: How do I change a device's configuration parameters over the network?
  - id: sendDataUsingNetwork
    intent: Send data to TagoIO over the network
    question: How do I send data to TagoIO using the network payload parser?
  phrasing_ops: 4
  slug: tago-io-network-ingest-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage notifications (Profile Token).
  name: TagoIO Notifications API
  phrasing_intents:
  - id: createNotification
    intent: Send a notification to a user
    question: How do I push a notification to a user's Run app?
  - id: listOfNotifications
    intent: List a user's notifications
    question: What notifications has a user received?
  - id: editNotification
    intent: Edit a notification
    question: Can I change the message of a notification after it's sent?
  - id: deleteNotification
    intent: Delete a notification
    question: How do I remove a notification from a user's Run app?
  phrasing_ops: 4
  slug: tago-io-notifications-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage your own profile settings (Profile Token).
  name: TagoIO Profile API
  phrasing_intents:
  - id: getAProfileStatistics
    intent: Get a profile's statistics
    question: How do I see a profile's statistics for a specific date?
  - id: getAProfileSummary
    intent: Get a profile's summary
    question: What does a profile summary include?
  - id: getAProfileDetails
    intent: Get a profile's settings
    question: Where can I see a profile's settings?
  - id: configureProfileService
    intent: Configure SMS and email services
    question: How do I set up SMS messaging for a profile?
  - id: testProfileService
    intent: Send a test message to a configured service
    question: How do I test that my SMS service is working?
  - id: generateProfileToken
    intent: Generate a profile token
    question: How do I generate a new token for a profile?
  - id: getTags
    intent: List tags used on a profile
    question: What tags are in use on my profile?
  phrasing_ops: 7
  slug: tago-io-profile-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Usage statistics and billing (Profile Token).
  name: TagoIO Statistics / Billing API
  phrasing_intents:
  - id: getTheAccountPlan
    intent: Get my account's plan
    question: Which billing plan is my account on?
  phrasing_ops: 1
  slug: tago-io-statistics-billing-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: The Tago RUN API from TagoIO — 2 operation(s) for tago run.
  name: TagoIO Tago RUN API
  phrasing_intents:
  - id: getRunSettings
    intent: Get TagoRUN settings
    question: What settings does TagoRUN currently have?
  - id: editSettings
    intent: Edit TagoRUN settings
    question: How do I rename my TagoRUN instance?
  - id: loginAsUser
    intent: Get a user token for TagoRUN
    question: How do I get a user token to call TagoRUN endpoints?
  phrasing_ops: 3
  slug: tago-io-tago-run-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: The Upload API from TagoIO — 1 operation(s) for upload.
  name: TagoIO Upload API
  phrasing_intents:
  - id: uploadFilePart
    intent: Upload a file
    question: How do I upload a file to TagoIO?
  phrasing_ops: 1
  slug: tago-io-upload-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage TagoRUN users (Profile Token).
  name: TagoIO Users API
  phrasing_intents:
  - id: userInformation
    intent: Get a user's profile
    question: What company and language is a user set to?
  - id: editUser
    intent: Update a user's profile
    question: How do I deactivate a user?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from Run?
  - id: listUsers
    intent: List users
    question: Which users are active in a given company?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Run?
  phrasing_ops: 5
  slug: tago-io-users-api
- baseURL: https://api.us-e1.tago.io/
  baseurl_source: declared
  description: Manage widgets (Profile Token).
  name: TagoIO Widgets API
  phrasing_intents:
  - id: getWidgetInformation
    intent: Get a dashboard widget's JSON
    question: What settings and data instructions does a dashboard widget use?
  - id: editWidget
    intent: Edit a dashboard widget
    question: How do I rename a widget on my dashboard?
  - id: deleteWidget
    intent: Delete a dashboard widget
    question: How do I remove a widget from a dashboard?
  - id: getWidgetData
    intent: Resolve data for a widget
    question: What data does a widget need to display?
  - id: createDashboardWidget
    intent: Create a widget on a dashboard
    question: How do I add a new widget to a dashboard?
  - id: generateToken
    intent: Generate a public token for a widget
    question: How do I embed a dashboard widget in an external website?
  phrasing_ops: 6
  slug: tago-io-widgets-api
artifact_total: 80
collections:
- collection_type: postman
  name: TagoIO Access Management API
  slug: postman-tago-io-access-management-api
- collection_type: postman
  name: TagoIO Access Management Account API
  slug: postman-tago-io-account-api
- collection_type: postman
  name: TagoIO Access Management Backup API
  slug: postman-tago-io-backup-api
- collection_type: postman
  name: TagoIO Access Management Configuration Param API
  slug: postman-tago-io-configuration-param-api
- collection_type: postman
  name: TagoIO Access Management Dashboards API
  slug: postman-tago-io-dashboards-api
- collection_type: postman
  name: TagoIO Access Management Device Data API
  slug: postman-tago-io-device-data-api
- collection_type: postman
  name: TagoIO Access Management Device Tokens API
  slug: postman-tago-io-device-tokens-api
- collection_type: postman
  name: TagoIO Access Management Devices API
  slug: postman-tago-io-devices-api
- collection_type: postman
  name: TagoIO Access Management Dictionary API
  slug: postman-tago-io-dictionary-api
- collection_type: postman
  name: TagoIO Access Management Entity API
  slug: postman-tago-io-entity-api
- collection_type: postman
  name: TagoIO Access Management Entity Data API
  slug: postman-tago-io-entity-data-api
- collection_type: postman
  name: TagoIO Access Management Files API
  slug: postman-tago-io-files-api
- collection_type: postman
  name: TagoIO Access Management Immutable Device API
  slug: postman-tago-io-immutable-device-api
- collection_type: postman
  name: TagoIO Access Management Import/Export API
  slug: postman-tago-io-import-export-api
- collection_type: postman
  name: TagoIO Access Management Network Ingest API
  slug: postman-tago-io-network-ingest-api
- collection_type: postman
  name: TagoIO Access Management Notifications API
  slug: postman-tago-io-notifications-api
- collection_type: postman
  name: TagoIO Access Management Profile API
  slug: postman-tago-io-profile-api
- collection_type: postman
  name: TagoIO Access Management Statistics / Billing API
  slug: postman-tago-io-statistics-billing-api
- collection_type: postman
  name: TagoIO Access Management Tago RUN API
  slug: postman-tago-io-tago-run-api
- collection_type: postman
  name: TagoIO Access Management Upload API
  slug: postman-tago-io-upload-api
- collection_type: postman
  name: TagoIO Access Management Users API
  slug: postman-tago-io-users-api
- collection_type: postman
  name: TagoIO Access Management Widgets API
  slug: postman-tago-io-widgets-api
- collection_type: open
  name: TagoIO Access Management API
  slug: open-tago-io-access-management-api
- collection_type: open
  name: TagoIO Access Management Account API
  slug: open-tago-io-account-api
- collection_type: open
  name: TagoIO Access Management Backup API
  slug: open-tago-io-backup-api
- collection_type: open
  name: TagoIO Access Management Configuration Param API
  slug: open-tago-io-configuration-param-api
- collection_type: open
  name: TagoIO Access Management Dashboards API
  slug: open-tago-io-dashboards-api
- collection_type: open
  name: TagoIO Access Management Device Data API
  slug: open-tago-io-device-data-api
- collection_type: open
  name: TagoIO Access Management Device Tokens API
  slug: open-tago-io-device-tokens-api
- collection_type: open
  name: TagoIO Access Management Devices API
  slug: open-tago-io-devices-api
- collection_type: open
  name: TagoIO Access Management Dictionary API
  slug: open-tago-io-dictionary-api
- collection_type: open
  name: TagoIO Access Management Entity API
  slug: open-tago-io-entity-api
- collection_type: open
  name: TagoIO Access Management Entity Data API
  slug: open-tago-io-entity-data-api
- collection_type: open
  name: TagoIO Access Management Files API
  slug: open-tago-io-files-api
- collection_type: open
  name: TagoIO Access Management Immutable Device API
  slug: open-tago-io-immutable-device-api
- collection_type: open
  name: TagoIO Access Management Import/Export API
  slug: open-tago-io-import-export-api
- collection_type: open
  name: TagoIO Access Management Network Ingest API
  slug: open-tago-io-network-ingest-api
- collection_type: open
  name: TagoIO Access Management Notifications API
  slug: open-tago-io-notifications-api
- collection_type: open
  name: TagoIO Access Management Profile API
  slug: open-tago-io-profile-api
- collection_type: open
  name: TagoIO Access Management Statistics / Billing API
  slug: open-tago-io-statistics-billing-api
- collection_type: open
  name: TagoIO Access Management Tago RUN API
  slug: open-tago-io-tago-run-api
- collection_type: open
  name: TagoIO Access Management Upload API
  slug: open-tago-io-upload-api
- collection_type: open
  name: TagoIO Access Management Users API
  slug: open-tago-io-users-api
- collection_type: open
  name: TagoIO Access Management Widgets API
  slug: open-tago-io-widgets-api
common:
- group: other
  href: https://artifacts.apis.io/tago-io/capabilities/tago-io-capability-edges.yml
  title: TagoIO Business Capability Map
  type: CapabilityMap
  url: capabilities/tago-io-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tagoio/overview
- group: agent
  href: https://artifacts.apis.io/tago-io/agentic-access/tago-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tago-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tago-io/security/tago-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tago-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tago-io/security/tago-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tago-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tago-io/authentication/tago-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tago-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tago.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tago.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tago-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tago.io
- group: company
  title: ''
  type: Blog
  url: https://tago.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tago.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tago.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.tago.io/
- group: other
  title: ''
  type: X
  url: https://x.com/tagoio
- group: other
  title: ''
  type: Developers
  url: https://tago.io/developers
- group: build
  title: ''
  type: SDKJavaScript
  url: https://github.com/tago-io/sdk-js
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/tago-io/sdk-python
- group: build
  title: ''
  type: CLI
  url: https://github.com/tago-io/tagoio-cli
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/tago-io/refs/heads/main/plans/tago-io-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/tago-io/refs/heads/main/rate-limits/tago-io-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/tago-io/refs/heads/main/finops/tago-io-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tago-io/refs/heads/main/vocabulary/tago-io-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/tago-io/refs/heads/main/json-ld/tago-io-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tago-io/mcp-server
created: '2026-06-12'
description: TagoIO is an IoT cloud application development platform that enables businesses to build, deploy, and manage IoT applications with a comprehensive REST API. The platform provides full programmatic control over devices, dashboards, data storage, analysis scripts, alerts, and user management. TagoIO exposes regional REST API endpoints covering device data ingestion, entity management, access control policies, and file storage, all secured with token-based authentication. Plans range from a free tier supporting five devices up to an enterprise-grade TagoDeploy option supporting millions of devices with dedicated cloud instances and customizable rate limits.
examples:
- key_count: 4
  name: TagoIO List Devices Example
  slug: tago-io-list-devices-example
- key_count: 4
  name: TagoIO Send Device Data Example
  slug: tago-io-send-device-data-example
finops:
- has_sources: true
  method: derived
  name: TagoIO Finops
  primary_unit: subscription
  service_category: ''
  slug: tago-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tago-io.png
json_schemas:
- name: TagoIO Device Data Item
  property_count: 10
  slug: tago-io-device-data-item
- name: TagoIO Device
  property_count: 14
  slug: tago-io-device
jsonld:
- class_count: 34
  name: Tago Io Context
  property_count: 11
  slug: tago-io-context
layout: provider
modified: '2026-06-12'
name: TagoIO
nav: Providers
network: true
overview: 'TagoIO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Access Management API, Account API, Backup API, and 19 more. Tagged areas include IoT, Devices, Data Storage, Dashboards, and Analysis.


  The TagoIO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TagoIO''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, CLI, and 19 more developer resources.'
plans:
- name: TagoIO Plans Pricing
  plan_count: 7
  slug: tago-io-plans-pricing
- name: TagoIO Price Estimates
  plan_count: 0
  slug: tago-io-price-estimates
random_paper: 8
rate_limits:
- limit_count: 7
  name: TagoIO Rate Limits
  slug: tago-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TagoIO — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tago-io-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.55
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.3
    catalog_earned_first_party: 12.0
    catalog_gap: 36.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 76.0
    developer_ergonomics: 40.0
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tago-io/tago-io-2026-06-20T194853.png
security:
- kind: authentication
  name: TagoIO Authentication
  slug: tago-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: TagoIO Domain Security
  slug: tago-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: TagoIO Trust Center
  slug: tago-io-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: tago-io
tags:
- IoT
- Devices
- Data Storage
- Dashboards
- Analysis
- Alerts
- MQTT
- Telemetry
website: https://tago.io/
---
