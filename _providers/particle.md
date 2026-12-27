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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 1
  name: Particle Agentic Access
  operation_count: 155
  slug: particle-agentic-access
  summary_line: 155 operations · 76 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Authentication API from Particle — 3 operation(s) for authentication.
  name: Particle Authentication API
  phrasing_intents:
  - id: DeleteAccessToken
    intent: Revoke one access token
    question: How do I revoke a single access token I no longer need?
  - id: DeleteActiveAccessTokens
    intent: Revoke all active access tokens
    question: How do I revoke every active access token at once?
  - id: DeleteCurrentAccessToken
    intent: Revoke the current access token
    question: How do I revoke the token I am currently using?
  - id: GetCurrentAccessToken
    intent: Get the current access token
    question: Which access token am I currently using?
  phrasing_ops: 4
  slug: particle-authentication-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Configuration API from Particle — 2 operation(s) for configuration.
  name: Particle Configuration API
  phrasing_intents:
  - id: GetProductConfigSchema
    intent: Get a product's configuration schema
    question: What configuration values can I set on a product?
  - id: DeleteProductConfigSchema
    intent: Remove a product's configuration schema
    question: Can I revert a product's configuration schema to the Tracker Edge defaults?
  - id: SetProductConfigSchema
    intent: Set a product's configuration schema
    question: How do I change the default configuration schema for a product?
  - id: GetDeviceConfigSchema
    intent: Get a device's configuration schema
    question: What configuration values can I set on one device?
  - id: DeleteDeviceConfigSchema
    intent: Remove a device's configuration schema
    question: Can I revert a device's configuration schema to the product's defaults?
  - id: SetDeviceSchema
    intent: Set a device's configuration schema
    question: How do I change the configuration schema of one device?
  phrasing_ops: 6
  slug: particle-configuration-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Customers API from Particle — 3 operation(s) for customers.
  name: Particle Customers API
  phrasing_intents:
  - id: PostOauthToken
    intent: Generate a customer access token
    question: How do I get a customer-scoped access token for my organization?
  - id: deleteCustomer
    intent: Delete a customer from a product
    question: How do I remove a customer from a product and revoke their tokens?
  - id: updateCustomerPassword
    intent: Change a customer's password
    question: How do I reset a customer's password in a product?
  - id: CreateCustomer
    intent: Create a customer with implicit grant
    question: How do I create a customer from a web browser using implicit grant?
  - id: ListProductCustomers
    intent: List customers in a product
    question: Who are the customers in my product?
  phrasing_ops: 5
  slug: particle-customers-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Devices API from Particle — 9 operation(s) for devices.
  name: Particle Devices API
  phrasing_intents:
  - id: ClaimDevice
    intent: Claim a new device
    question: How do I claim a new device to my account?
  - id: ListDevices
    intent: List my devices
    question: Which devices do I have access to?
  - id: GetProductDevice
    intent: Get a product device's info
    question: What basic info is stored for a device in my product?
  - id: unclaimDevice
    intent: Unclaim a device
    question: How do I give up ownership of a device?
  - id: GetDevice
    intent: Get a device's info
    question: What custom variables and functions does a device expose?
  - id: putV1DevicesByDeviceId
    intent: Rename, note or set signal on a device
    question: Can I rename a device or change its signal strength?
  - id: GetV1Serial_numbersSerial_number
    intent: Look up a device by serial number
    question: How do I find the device ID from a serial number?
  - id: listDevicesForProduct
    intent: List devices in a product
    question: Which devices are part of my product?
  phrasing_ops: 12
  slug: particle-devices-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Diagnostics API from Particle — 4 operation(s) for diagnostics.
  name: Particle Diagnostics API
  phrasing_intents:
  - id: updateDeviceDiagnostics
    intent: Refresh a device's vitals
    question: How do I get a device to send a fresh set of vitals to the cloud?
  - id: getLastDeviceDiagnostics
    intent: Get a device's latest vitals
    question: What were the most recent vitals a device reported?
  - id: getAllDeviceDiagnostics
    intent: List a device's vitals history
    question: Where can I see all the vitals a device has sent over time?
  - id: getCellularNetworkStatus
    intent: Check a SIM's cell tower connection
    question: Is my device's SIM currently connected to a cell tower?
  phrasing_ops: 4
  slug: particle-diagnostics-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Env API from Particle — 4 operation(s) for env.
  name: Particle Env API
  phrasing_intents:
  - id: listEnv
    intent: List environment variables
    question: Which environment variables are set for my product?
  - id: patchEnv
    intent: Bulk update environment variables
    question: Can I change several environment variables in one request?
  - id: setEnv
    intent: Set one environment variable
    question: How do I set a single environment variable for a product?
  - id: deleteEnv
    intent: Delete an environment variable
    question: How do I remove an environment variable from a product?
  - id: renderEnv
    intent: Render effective environment variables
    question: What values would my devices actually receive for environment variables?
  - id: reviewEnvRollout
    intent: Review pending environment variable changes
    question: What environment variable changes are waiting to roll out?
  - id: startEnvRollout
    intent: Roll out environment variables to devices
    question: How do I push updated environment variables to my devices?
  phrasing_ops: 7
  slug: particle-env-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Events API from Particle — 6 operation(s) for events.
  name: Particle Events API
  phrasing_intents:
  - id: GetEvents
    intent: Stream all events matching a prefix
    question: How do I stream every event from all my devices that starts with a given prefix?
  - id: GetDeviceEvents
    intent: Stream events for a device prefix
    question: How do I watch a stream of device events like battery or location?
  - id: getV1DevicesByDeviceIdEventsByEventPrefix
    intent: Stream events for one device
    question: How do I stream only the events from a single device?
  - id: GetProductEvents
    intent: Stream a product's events
    question: How do I stream events from every device in a product?
  - id: CreateEvent
    intent: Publish an event from a device
    question: How do I publish an event from a device over the cloud?
  - id: PublishProductEvent
    intent: Publish an event to a product stream
    question: How do I publish an event that goes to every device in a product?
  phrasing_ops: 6
  slug: particle-events-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Firmware API from Particle — 3 operation(s) for firmware.
  name: Particle Firmware API
  phrasing_intents:
  - id: UpdateDeviceFirmware
    intent: Flash a device with a firmware bundle
    question: How do I flash a device with a firmware bundle?
  - id: compileSource
    intent: Compile source code into a firmware binary
    question: How do I compile source code into a firmware binary?
  - id: listBuildTargets
    intent: List firmware build targets
    question: Which firmware versions can I compile against?
  phrasing_ops: 3
  slug: particle-firmware-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The FleetHealth API from Particle — 5 operation(s) for fleethealth.
  name: Particle FleetHealth API
  phrasing_intents:
  - id: getOnlineMetrics
    intent: Get device connection health
    question: How many devices in my product are currently online?
  - id: getEventsMetrics
    intent: Get device event traffic
    question: How much event traffic is my device fleet sending?
  - id: getIntegrationMetrics
    intent: Get integration request outcomes
    question: Did my device fleet's outbound integrations succeed or fail?
  - id: getFunctionsMetrics
    intent: Get cloud function call health metrics
    question: How often are cloud function calls succeeding across my fleet?
  - id: getVariablesMetrics
    intent: Get cloud variable read health
    question: Are cloud variable reads from my fleet succeeding?
  phrasing_ops: 5
  slug: particle-fleethealth-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Groups API from Particle — 5 operation(s) for groups.
  name: Particle Groups API
  phrasing_intents:
  - id: updateDeviceGroups
    intent: Assign groups to a device
    question: How do I put a device into a group?
  - id: batchAssignDeviceGroups
    intent: Add or remove groups across many devices
    question: Can I add a group to every device in a product in one call?
  - id: getDeviceGroup
    intent: Get a device group's details
    question: How many devices are in a particular group?
  - id: updateDeviceGroup
    intent: Edit a device group's name, color or description
    question: Can I rename a device group?
  - id: deleteDeviceGroup
    intent: Delete a device group
    question: What happens to devices when I delete their group?
  - id: getDeviceGroups
    intent: List a product's device groups
    question: Which groups exist in my product?
  - id: createDeviceGroup
    intent: Create a device group
    question: How do I create a new group to organize devices?
  - id: getDeviceGroupsImpact
    intent: Estimate how many devices a group action would affect
    question: How many devices would get a firmware update if I release to a group?
  phrasing_ops: 8
  slug: particle-groups-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Integrations API from Particle — 3 operation(s) for integrations.
  name: Particle Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are set up on my account?
  - id: enableGoogleCloudMapsIntegration
    intent: Enable a Google Maps integration
    question: How do I connect Google Maps to my devices?
  - id: PostV1IntegrationsIntegrationidTest
    intent: Test an integration
    question: How do I check that an integration is working?
  - id: Delete_Integration
    intent: Delete an integration
    question: How do I stop an integration from triggering?
  - id: PutV1IntegrationsIntegrationid
    intent: Edit a Google Maps integration
    question: How do I change the settings of a Google Maps integration?
  - id: Get_Integration
    intent: Get an integration
    question: What are the settings of one integration?
  phrasing_ops: 6
  slug: particle-integrations-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Ledger API from Particle — 6 operation(s) for ledger.
  name: Particle Ledger API
  phrasing_intents:
  - id: GetV1LedgersLedgernameInstancesScopevalueVersions
    intent: List a ledger instance's versions
    question: Which versions exist for a ledger instance?
  - id: GetV1Ledgers
    intent: List ledger definitions
    question: What ledger definitions exist in my organization?
  - id: PostV1Ledgers
    intent: Create a ledger definition
    question: How do I create a new ledger definition?
  - id: GetV1LedgersLedgername
    intent: Get a ledger definition
    question: What are the settings of a specific ledger definition?
  - id: PutV1LedgersLedgername
    intent: Update a ledger definition
    question: How do I change an existing ledger definition?
  - id: DeleteV1LedgersLedgername
    intent: Archive a ledger definition
    question: How do I archive a ledger definition?
  - id: GetV1LedgersLedgernameInstances
    intent: List ledger instances
    question: What ledger instances exist for a ledger?
  - id: GetV1LedgersLedgernameInstancesScopevalue
    intent: Get a ledger instance
    question: What data does a specific ledger instance hold?
  phrasing_ops: 11
  slug: particle-ledger-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Location API from Particle — 3 operation(s) for location.
  name: Particle Location API
  phrasing_intents:
  - id: GetFleetLocations
    intent: Get the fleet-wide location summary
    question: How far apart are the devices in my product's fleet?
  - id: GetLocations
    intent: Query latest or historical device locations
    question: What are the latest locations of all devices in a product?
  - id: getLocation
    intent: Get one device's location
    question: What is the last known location of a single device?
  phrasing_ops: 3
  slug: particle-location-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Logic API from Particle — 7 operation(s) for logic.
  name: Particle Logic API
  phrasing_intents:
  - id: GetV1LogicFunctionsLogicfunctionidStats
    intent: Get a logic function's execution stats
    question: How many times has a particular logic function run and what were its results?
  - id: PostV1LogicExecute
    intent: Execute a logic function
    question: How do I run a logic function on my devices?
  - id: GetV1LogicFunctions
    intent: List logic functions
    question: Which logic functions are available in my sandbox?
  - id: PostV1LogicFunctions
    intent: Create a logic function
    question: How do I create a new logic function?
  - id: GetV1LogicFunctionsLogicfunctionid
    intent: Get a logic function
    question: What does a specific logic function contain?
  - id: PutV1LogicFunctionsLogicfunctionid
    intent: Update a logic function
    question: How do I edit an existing logic function?
  - id: DeleteV1LogicFunctionsLogicfunctionid
    intent: Delete a logic function
    question: How do I delete a logic function?
  - id: GetV1LogicFunctionsLogicfunctionidRuns
    intent: List runs of a logic function
    question: What runs have been executed for a logic function?
  phrasing_ops: 10
  slug: particle-logic-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Organizations API from Particle — 3 operation(s) for organizations.
  name: Particle Organizations API
  phrasing_intents:
  - id: listOrganizationsForUser
    intent: List organizations I belong to
    question: Which organizations does my account have access to?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: listOrgProducts
    intent: List products in an organization
    question: Which products belong to a given organization?
  phrasing_ops: 3
  slug: particle-organizations-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The ProductFirmware API from Particle — 4 operation(s) for productfirmware.
  name: Particle ProductFirmware API
  phrasing_intents:
  - id: getProductFirmwareVersion
    intent: Get a product firmware version
    question: How do I fetch a specific firmware version for a product?
  - id: editProductFirmware
    intent: Edit a product firmware version
    question: Can I change a firmware version I already uploaded for a product?
  - id: deleteProductFirmware
    intent: Delete an unreleased product firmware version
    question: How do I remove a firmware version that hasn't been released yet?
  - id: listAllProductFirmwares
    intent: List all product firmware versions
    question: Which firmware versions exist for a product?
  - id: uploadProductFirmware
    intent: Upload a new product firmware version
    question: How do I upload a new firmware version to a product?
  - id: downloadProductFirmwareBinary
    intent: Download a product firmware binary
    question: How do I download the original binary of a product firmware version?
  - id: releaseProductFirmware
    intent: Release a product firmware version to the fleet
    question: How do I push a firmware version out to all my product devices?
  phrasing_ops: 7
  slug: particle-productfirmware-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Products API from Particle — 5 operation(s) for products.
  name: Particle Products API
  phrasing_intents:
  - id: listProducts
    intent: List products I have access to
    question: Which Particle products can I access?
  - id: GetProduct
    intent: Get a product's details
    question: What are the details of a product?
  - id: listUsersForProductOrOrg
    intent: List team members of a product
    question: Who are the team members on a product?
  - id: createProgrammaticUser
    intent: Create a programmatic API user
    question: How do I create an API user with a non-expiring token?
  - id: updateProductOrOrgTeamMember
    intent: Update a team member's role
    question: Can I change a team member's role?
  - id: removeTeamMember
    intent: Remove a team member
    question: How do I remove someone from a product?
  - id: regenerateProductOrOrgProgrammaticUserToken
    intent: Regenerate a programmatic user's token
    question: How do I rotate a programmatic user's token?
  - id: getV1ProductsByProductIdOrSlugDevices
    intent: List devices in a product fleet
    question: Which devices are in my product fleet?
  phrasing_ops: 11
  slug: particle-products-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Quarantine API from Particle — 2 operation(s) for quarantine.
  name: Particle Quarantine API
  phrasing_intents:
  - id: denyQuarantinedDevice
    intent: Remove a quarantined device from a product
    question: How do I permanently deny a device that was quarantined in my product?
  - id: approveQuarantinedDevice
    intent: Approve a quarantined device
    question: How do I release a device from quarantine?
  phrasing_ops: 2
  slug: particle-quarantine-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Search API from Particle — 2 operation(s) for search.
  name: Particle Search API
  phrasing_intents:
  - id: searchOrg
    intent: Search my organization for devices, products and SIMs
    question: How do I find a device or SIM in my organization?
  - id: searchSandbox
    intent: Search my sandbox for devices, products and SIMs
    question: Can I search my sandbox for devices and SIMs?
  phrasing_ops: 2
  slug: particle-search-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Secrets API from Particle — 2 operation(s) for secrets.
  name: Particle Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List cloud secrets
    question: Which cloud secrets are stored in my Particle organization?
  - id: createSecret
    intent: Create a cloud secret
    question: How do I add a new secret to the Particle cloud?
  - id: getSecrets
    intent: Get a cloud secret by name
    question: What is the value of a specific cloud secret?
  - id: putSecret
    intent: Create or update a cloud secret
    question: How do I set a secret's value in the cloud?
  - id: deleteSecret
    intent: Delete a cloud secret
    question: How do I remove a secret from the cloud?
  phrasing_ops: 5
  slug: particle-secrets-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The ServiceAgreements API from Particle — 7 operation(s) for serviceagreements.
  name: Particle ServiceAgreements API
  phrasing_intents:
  - id: getServiceAgreements
    intent: List my service agreements
    question: Which service agreements apply to my account?
  - id: getServiceAgreementsForOrganization
    intent: List an organization's service agreements
    question: What service agreements cover a company I belong to?
  - id: getUserUsageReport
    intent: Get a usage report for my account
    question: How much data has my account used this billing period?
  - id: getOrgUsageReport
    intent: Get a usage report for an organization
    question: Can I see the usage report for a company account?
  - id: createUserUsageReport
    intent: Request a usage report for my account
    question: How do I get a usage report for my own service agreement?
  - id: createOrgUsageReport
    intent: Request a usage report for an organization
    question: Can I request a usage report for a company account?
  - id: GetServiceAgreementNotifications
    intent: Get notifications for a service agreement
    question: Did I reach a usage threshold on my service agreement?
  phrasing_ops: 7
  slug: particle-serviceagreements-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Team API from Particle — 1 operation(s) for team.
  name: Particle Team API
  phrasing_intents:
  - id: GetV1OrgsOrgidorslugTeamProvisionUsersUser_id
    intent: Read a SCIM user in the device team
    question: How do I look up a user provisioned in my device team?
  - id: PatchV1OrgsOrgidorslugTeamProvisionUsersUser_id
    intent: Modify a SCIM user in the device team
    question: How do I change a user's role in my device team?
  phrasing_ops: 2
  slug: particle-team-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The User API from Particle — 2 operation(s) for user.
  name: Particle User API
  phrasing_intents:
  - id: GetUser
    intent: Get the logged-in user
    question: Who am I logged in as?
  - id: deleteUser
    intent: Deactivate the logged-in user account
    question: How do I deactivate my own Particle account?
  - id: deleteV1User
    intent: Delete the current user account
    question: Can I permanently delete my own account?
  - id: UserPasswordForgot
    intent: Request a password reset email
    question: How do I reset my password if I forgot it?
  phrasing_ops: 4
  slug: particle-user-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Access Tokens API from Particle — 3 operation(s) for access tokens.
  name: Particle Access Tokens API
  phrasing_intents:
  - id: deleteV1AccessTokens
    intent: Revoke all of my active access tokens
    question: How do I sign out of every device and app at once by revoking all my access tokens?
  - id: getV1AccessTokensCurrent
    intent: Get my current access token
    question: Which access token is my app currently using?
  - id: deleteV1AccessTokensCurrent
    intent: Revoke my current access token
    question: How do I revoke the token my app is using right now?
  - id: deleteV1AccessTokensByToken
    intent: Revoke a specific access token
    question: How do I revoke one old access token without touching the others?
  phrasing_ops: 4
  slug: particle-access-tokens-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Clients API from Particle — 2 operation(s) for clients.
  name: Particle Clients API
  phrasing_intents:
  - id: getV1Clients
    intent: List OAuth clients
    question: Which OAuth clients are registered for my Particle Cloud account?
  - id: postV1Clients
    intent: Create an OAuth client
    question: How do I register a new OAuth client for my Particle Cloud account?
  - id: putV1ClientsByClientId
    intent: Update an OAuth client
    question: Can I change the redirect URI of an existing OAuth client?
  - id: deleteV1ClientsByClientId
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client I no longer use?
  phrasing_ops: 4
  slug: particle-clients-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Serial Numbers API from Particle — 1 operation(s) for serial numbers.
  name: Particle Serial Numbers API
  phrasing_intents:
  - id: getV1SerialNumbersBySerialNumber
    intent: Look up a device by serial number
    question: Which device is registered to a given serial number?
  phrasing_ops: 1
  slug: particle-serial-numbers-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The OAuth API from Particle — 3 operation(s) for oauth.
  name: Particle O Auth API
  phrasing_intents:
  - id: GetV1Clients
    intent: List OAuth clients
    question: Which OAuth clients have I registered?
  - id: CreateOAuthClient
    intent: Create an OAuth client
    question: How do I register a new app as an OAuth client?
  - id: UpdateOAuthClient
    intent: Rename or change an OAuth client's scopes
    question: Can I rename an OAuth client?
  - id: DeleteV1ClientsClientid
    intent: Delete an OAuth client
    question: How do I remove an OAuth client I no longer use?
  - id: postOauthToken
    intent: Get an access token
    question: How do I exchange a client ID and secret for an access token?
  phrasing_ops: 5
  slug: particle-oauth-api
- baseURL: https://api.particle.io
  baseurl_source: declared
  description: The Sims API from Particle — 6 operation(s) for sims.
  name: Particle Sims API
  phrasing_intents:
  - id: releaseSimFromAccount
    intent: Release a SIM from an account
    question: How do I remove a SIM from my account so someone else can claim it?
  - id: listSim
    intent: Get a SIM card's details
    question: What is the status and plan of a specific SIM card?
  - id: PutV1SimsIccid
    intent: Reactivate a deactivated SIM
    question: How do I turn a deactivated SIM back on?
  - id: listSims
    intent: List SIM cards on an account
    question: Which SIM cards are on my account?
  - id: simDataUsage
    intent: Get a SIM's data usage
    question: How much data has a particular SIM used this billing period?
  - id: simFleetDataUsage
    intent: Get a product's fleet data usage
    question: What is the total data usage of all SIMs in a product?
  - id: listProductSims
    intent: Import and activate SIMs into a product
    question: How do I bulk import SIM cards into a product?
  - id: getV1SimsByIccidStatus
    intent: Check a SIM's cellular network status
    question: Is a SIM card connected to the cellular network?
  phrasing_ops: 8
  slug: particle-sims-api
artifact_total: 67
collections:
- collection_type: open
  name: Particle Cloud Access Tokens API
  slug: open-particle-access-tokens-api
- collection_type: open
  name: Particle Cloud Authentication API
  slug: open-particle-authentication-api
- collection_type: open
  name: Particle Cloud Access Tokens Clients API
  slug: open-particle-clients-api
- collection_type: open
  name: Particle Cloud Authentication Configuration API
  slug: open-particle-configuration-api
- collection_type: open
  name: Particle Cloud Authentication Customers API
  slug: open-particle-customers-api
- collection_type: open
  name: Particle Cloud Authentication Devices API
  slug: open-particle-devices-api
- collection_type: open
  name: Particle Cloud Authentication Diagnostics API
  slug: open-particle-diagnostics-api
- collection_type: open
  name: Particle Cloud Authentication Env API
  slug: open-particle-env-api
- collection_type: open
  name: Particle Cloud Authentication Events API
  slug: open-particle-events-api
- collection_type: open
  name: Particle Cloud Authentication Firmware API
  slug: open-particle-firmware-api
- collection_type: open
  name: Particle Cloud Authentication FleetHealth API
  slug: open-particle-fleethealth-api
- collection_type: open
  name: Particle Cloud Authentication Groups API
  slug: open-particle-groups-api
- collection_type: open
  name: Particle Cloud Authentication Integrations API
  slug: open-particle-integrations-api
- collection_type: open
  name: Particle Cloud API
  slug: open-particle-io
- collection_type: open
  name: Particle Cloud Authentication Ledger API
  slug: open-particle-ledger-api
- collection_type: open
  name: Particle Cloud Authentication Location API
  slug: open-particle-location-api
- collection_type: open
  name: Particle Cloud Authentication Logic API
  slug: open-particle-logic-api
- collection_type: open
  name: Particle Cloud Authentication OAuth API
  slug: open-particle-oauth-api
- collection_type: open
  name: Particle Cloud Authentication Organizations API
  slug: open-particle-organizations-api
- collection_type: open
  name: Particle Cloud Authentication ProductFirmware API
  slug: open-particle-productfirmware-api
- collection_type: open
  name: Particle Cloud Authentication Products API
  slug: open-particle-products-api
- collection_type: open
  name: Particle Cloud Authentication Quarantine API
  slug: open-particle-quarantine-api
- collection_type: open
  name: Particle Cloud Authentication Search API
  slug: open-particle-search-api
- collection_type: open
  name: Particle Cloud Authentication Secrets API
  slug: open-particle-secrets-api
- collection_type: open
  name: Particle Cloud Access Tokens Serial Numbers API
  slug: open-particle-serial-numbers-api
- collection_type: open
  name: Particle Cloud Authentication ServiceAgreements API
  slug: open-particle-serviceagreements-api
- collection_type: open
  name: Particle Cloud Authentication Sims API
  slug: open-particle-sims-api
- collection_type: open
  name: Particle Cloud Authentication Team API
  slug: open-particle-team-api
- collection_type: open
  name: Particle Cloud Authentication User API
  slug: open-particle-user-api
common:
- group: other
  href: https://artifacts.apis.io/particle/capabilities/particle-capability-edges.yml
  title: Particle Business Capability Map
  type: CapabilityMap
  url: capabilities/particle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/particle/agentic-access/particle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/particle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/particle/security/particle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/particle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/particle/security/particle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/particle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/particle/authentication/particle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/particle-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.particle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.particle.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.particle.io/developer-tools/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/particle-iot
- group: company
  title: ''
  type: Blog
  url: https://www.particle.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.particle.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.particle.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.particle.io/pricing/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wwwparticleio
- group: other
  title: ''
  type: X
  url: https://x.com/particle
- group: operate
  title: ''
  type: Community
  url: https://community.particle.io/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/plans/particle-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/rate-limits/particle-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/finops/particle-finops.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/json-ld/particle-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/vocabulary/particle-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://raw.githubusercontent.com/api-evangelist/particle/refs/heads/main/blogs/blogs.json
- group: other
  title: ''
  type: Developer
  url: https://docs.particle.io/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/particle-iot/particle-api-js
- group: build
  title: ''
  type: CLI
  url: https://docs.particle.io/reference/developer-tools/cli/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/particle-iot
- group: operate
  title: ''
  type: Support
  url: https://support.particle.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.particle.io/legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.particle.io/legal/
- group: build
  title: ''
  type: Integrations
  url: https://docs.particle.io/reference/cloud-apis/api/#integrations-webhooks
- group: commercial
  href: https://artifacts.apis.io/particle/terms/particle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/particle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/particle/privacy/particle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/particle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/particle/eligibility/particle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/particle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/particle/data-license/particle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/particle-data-license.yml
created: '2026-06-12'
description: Particle is an integrated IoT Platform-as-a-Service that provides cellular, Wi-Fi, and Bluetooth hardware modules alongside a comprehensive cloud platform for building and managing connected devices at scale. The Particle Device Cloud exposes a REST API that enables developers to call device functions, read variables, publish and subscribe to events, manage firmware OTA updates, and administer product fleets. Authentication uses OAuth 2.0 bearer tokens, and the platform supports JavaScript, iOS, Android, and Windows SDKs as well as a command-line interface. Particle's pricing model is based on Data Operations consumed per month, with plans ranging from a free prototyping tier through paid block-based plans to enterprise contracts.
finops:
- has_sources: true
  method: derived
  name: Particle Finops
  primary_unit: block
  service_category: ''
  slug: particle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/particle.png
jsonld:
- class_count: 13
  name: Particle Context
  property_count: 21
  slug: particle-context
layout: provider
modified: '2026-08-08'
name: Particle
nav: Providers
network: true
overview: 'Particle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Authentication API, Configuration API, Customers API, and 25 more. Tagged areas include IoT, Cellular, Wi-Fi, Bluetooth, and Device Management.


  The Particle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Particle''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, CLI, GitHub presence, and 27 more developer resources.'
plans:
- name: Particle Plans Pricing
  plan_count: 5
  slug: particle-plans-pricing
- name: Particle Price Estimates
  plan_count: 0
  slug: particle-price-estimates
random_paper: 12
rate_limits:
- limit_count: 6
  name: Particle Rate Limits
  slug: particle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Particle API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 5
  slug: particle-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.5
    catalog_earned_first_party: 12.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 13.6
    contract_quality: 68.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/particle/particle-2026-06-20T191427.png
security:
- kind: authentication
  name: Particle Authentication
  slug: particle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Particle Domain Security
  slug: particle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Particle Vulnerability Disclosure
  slug: particle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: particle
tags:
- IoT
- Cellular
- Wi-Fi
- Bluetooth
- Device Management
- Firmware
- OTA Updates
- Fleet Management
- Hardware
- Embedded
website: https://www.particle.io/
---
