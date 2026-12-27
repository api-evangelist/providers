---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 311
  human_in_the_loop: 36
  name: Soracom Agentic Access
  operation_count: 484
  slug: soracom-agentic-access
  summary_line: 484 operations · 311 acting · 36 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Manage Soracom Air for Cellular SIMs (and Subscribers) — list, get, create Arc virtual SIMs, activate/deactivate/suspend/terminate, set group binding, set IMEI lock, view session events, manage SIM pr
  name: Soracom SIM Management API
  phrasing_intents:
  - id: listSims
    intent: List IoT SIMs
    question: Which IoT SIMs do I have provisioned?
  - id: createSim
    intent: Create a virtual SIM
    question: How do I provision a new virtual SIM?
  - id: getSim
    intent: Get an IoT SIM's details
    question: What is the status and details of a specific SIM?
  - id: activateSim
    intent: Activate an IoT SIM
    question: How do I turn an inactive SIM on?
  - id: removeArcSimCredentials
    intent: 'DEPRECATED: Remove Arc credentials from a SIM'
    question: Can I remove the Arc credentials from a SIM with the deprecated call?
  - id: attachArcSimCredentials
    intent: 'DEPRECATED: Attach Arc credentials to a SIM'
    question: Is the old AttachArcCredentials endpoint still supported?
  - id: renewArcSimCredentials
    intent: Renew Arc credentials for a SIM
    question: How do I re-initialize the Arc session for a SIM?
  - id: getDataFromSim
    intent: Get data Harvest Data sent from a SIM
    question: How do I pull data Harvest Data sent from a SIM?
  phrasing_ops: 45
  slug: soracom-sim-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'Manage Soracom groups and per-service configuration. Groups bind SIMs and devices to namespaced configuration for SoracomAir, SoracomBeam, SoracomFunnel, SoracomFunk, SoracomHarvest, SoracomJunction, '
  name: Soracom Group Configuration API
  phrasing_intents:
  - id: listGroups
    intent: List groups
    question: Which groups do I have in Soracom?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: getGroup
    intent: Get a group
    question: What are the details of a specific group?
  - id: deleteConfigurationNamespace
    intent: Delete a group configuration namespace
    question: How do I remove a whole configuration namespace from a group?
  - id: putConfigurationParameters
    intent: Update a group's configuration
    question: How do I change the DNS settings of a group?
  - id: deleteConfigurationParameter
    intent: Delete a group configuration parameter
    question: How do I remove one parameter from a group's configuration?
  - id: listSubscribersInGroup
    intent: List subscribers in a group
    question: Which subscribers belong to a group?
  phrasing_ops: 10
  slug: soracom-group-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Retrieve usage charges (monthly bills, daily bill items, per-SIM and per-bill-item summaries), export bills to CSV, manage payment methods, register coupons, manage orders, and configure shipping addr
  name: Soracom Billing API
  phrasing_intents:
  - id: getBillingHistory
    intent: List finalized billing history
    question: What did I get charged for in past months?
  - id: getBilling
    intent: Get a finalized bill for a month
    question: What was my finalized bill for a past month?
  - id: getBillingPerDay
    intent: Get a daily bill for a month
    question: What did I pay each day of a month?
  - id: exportBilling
    intent: Export a finalized monthly bill to storage
    question: How do I download a CSV of my finalized monthly bill?
  - id: getLatestBilling
    intent: Get the current month's preliminary bill
    question: What is my usage fee so far this month?
  - id: exportLatestBilling
    intent: Export the current month's bill to storage
    question: How do I download a CSV of this month's preliminary bill?
  - id: getBillingSummaryOfBillItems
    intent: Summarize bill items over the last 4 months
    question: What is the total cost of my bill items over the last few months?
  - id: getBillingSummaryOfSims
    intent: Summarize SIM costs over the last 4 months
    question: What are my SIMs costing me each month?
  phrasing_ops: 8
  slug: soracom-billing-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Retrieve cellular data usage statistics (per SIM/subscriber/group/account), API and Napter audit logs, operator error logs, and diagnostic features.
  name: Soracom Stats and Diagnostics API
  phrasing_intents:
  - id: getAirStatsOfGroup
    intent: Get a group's Air data usage
    question: How much Air data did all SIMs in a group use last month?
  - id: getAirStatsOfOperator
    intent: Get an operator's Air data usage
    question: What is the total Air data usage of all SIMs for an operator?
  - id: exportAirStats
    intent: Export an operator's Air usage CSV
    question: How do I download all SIMs' Air data usage for an operator as a CSV?
  - id: getAirStatsOfSim
    intent: Get one SIM's Air data usage
    question: How much Air data did a single IoT SIM use?
  - id: getAirStats
    intent: Get a subscriber's Air data usage
    question: How much Air data did a subscriber use?
  - id: exportBeamStats
    intent: Export an operator's Beam usage CSV
    question: How do I download the Beam usage report for all subscribers of an operator?
  - id: getBeamStats
    intent: Get a subscriber's Beam usage
    question: How much Beam data did a subscriber use?
  - id: exportFunkStats
    intent: Export a Funk usage report
    question: How do I get usage data for every subscriber on an operator's Funk network?
  phrasing_ops: 15
  slug: soracom-stats-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Authenticate operators (email/password or AuthKey), issue short-lived API Keys + Tokens, manage operator profile, SAM (Soracom Access Management) users and roles, MFA settings, registered email addres
  name: Soracom Auth and Access Management API
  phrasing_intents:
  - id: auth
    intent: Authenticate to the Soracom API
    question: How do I get an API key and token to call the Soracom API?
  - id: logout
    intent: Revoke my API key and token
    question: How do I revoke my API key and token so they stop working?
  - id: issuePasswordResetToken
    intent: Issue a password reset token
    question: How do I get a password reset token sent to my email?
  - id: verifyPasswordResetToken
    intent: Reset a password with a token
    question: How do I actually change my password after receiving a reset token?
  - id: switchUser
    intent: Switch to another user's API key and token
    question: How do I call the API as a different user?
  phrasing_ops: 5
  slug: soracom-auth-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Manage Soracom Lagoon (managed Grafana) subscription, plan tier, organization, dashboards, users, licenses, and data sources.
  name: Soracom Lagoon API
  phrasing_intents:
  - id: getImageLink
    intent: Get the Lagoon custom icon image link
    question: Where do I get the custom icon image for the Lagoon console?
  - id: listLagoonLicensePackStatus
    intent: List active Lagoon license pack status
    question: Which Soracom Lagoon license packs are currently active?
  - id: updateLagoonLicensePack
    intent: Change quantities of Lagoon license packs
    question: How do I increase the number of licenses in a Lagoon license pack?
  - id: updateLagoonPlan
    intent: Change the Lagoon plan
    question: How do I upgrade or downgrade the Soracom Lagoon plan?
  - id: registerLagoon
    intent: Activate Soracom Lagoon
    question: How do I activate Soracom Lagoon for my operator?
  - id: terminateLagoon
    intent: Deactivate Soracom Lagoon
    question: How do I deactivate Soracom Lagoon?
  - id: listLagoonUsers
    intent: List Lagoon users
    question: Who are the users registered in Soracom Lagoon?
  - id: createLagoonUser
    intent: Create a Lagoon user
    question: How do I add a new user to Soracom Lagoon?
  phrasing_ops: 12
  slug: soracom-lagoon-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Manage Soracom Cloud Camera Services (SoraCam) devices, livestream URLs, image exports, recording exports, motion events, atomic timestamps, and dedicated cellular pack provisioning.
  name: Soracom Cloud Camera Services API
  phrasing_intents:
  - id: listSoraCamDevices
    intent: List SoraCam-compatible cameras
    question: Which cameras are compatible with Soracom Cloud Camera Services?
  - id: handleDeleteSoraCamDevice
    intent: Delete a SoraCam device
    question: How do I remove a camera from Cloud Camera Services?
  - id: getSoraCamDevice
    intent: Get a SoraCam device
    question: What is the model and status of a specific SoraCam device?
  - id: getSoraCamDeviceAtomCamFirmwareUpdate
    intent: Check firmware updates for a camera
    question: Is there a new firmware version available for my camera?
  - id: updateSoraCamDeviceAtomCamFirmware
    intent: Update a camera's firmware
    question: How do I upgrade the firmware on a SoraCam device?
  - id: unassignSoraCamDeviceAtomCamLicense
    intent: Remove the license from a camera
    question: How do I unassign the cloud license from a camera?
  - id: assignSoraCamDeviceAtomCamLicense
    intent: Assign a cloud recording license to a camera
    question: How do I assign a 7-day cloud recording license to a camera?
  - id: getSoraCamDeviceAtomCamLiveImage
    intent: Get a live image from a camera
    question: Can I capture a live photo from my camera right now?
  phrasing_ops: 58
  slug: soracom-soracam-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Batch processing — create batch groups, define jobs that invoke API operations across many SIMs or devices, and inspect tasks for status and results.
  name: Soracom Batch API
  phrasing_intents:
  - id: listBatchGroups
    intent: List batch groups
    question: Which batch groups exist for organizing my batch jobs?
  - id: createBatchGroup
    intent: Create a batch group
    question: How do I group several batch jobs together?
  - id: deleteBatchGroup
    intent: Delete a batch group
    question: Can I delete a batch group that still has running jobs?
  - id: getBatchGroup
    intent: Get a batch group
    question: What name and description does a batch group have?
  - id: updateBatchGroup
    intent: Rename or redescribe a batch group
    question: Can I rename a batch group?
  - id: listBatchJobs
    intent: List batch jobs in a group
    question: Which batch jobs are running in a batch group?
  - id: createBatchJob
    intent: Create and run a batch job
    question: How do I run the same API action on many devices in one batch?
  - id: getBatchJob
    intent: Get a batch job
    question: What's the status of a batch job I created?
  phrasing_ops: 9
  slug: soracom-batch-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Query](/en/docs/query/)'
  name: Soracom Analysis API
  phrasing_intents:
  - id: startAnalysisQueries
    intent: Run an asynchronous SQL query over data
    question: How do I run a SQL query on my data without waiting for the results?
  - id: getAnalysisQueries
    intent: Check the status of a SQL query
    question: Has my SQL query finished running?
  - id: getAnalysisSchemas
    intent: List the database schemas available for queries
    question: What tables and columns can I query with Analysis?
  phrasing_ops: 3
  slug: soracom-analysis-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'The API Sandbox: Coupon API from Soracom — 1 operation(s) for api sandbox: coupon.'
  name: 'Soracom API Sandbox: Coupon API'
  slug: soracom-api-sandbox-coupon-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'The API Sandbox: Operator API from Soracom — 3 operation(s) for api sandbox: operator.'
  name: 'Soracom API Sandbox: Operator API'
  slug: soracom-api-sandbox-operator-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'The API Sandbox: Order API from Soracom — 1 operation(s) for api sandbox: order.'
  name: 'Soracom API Sandbox: Order API'
  slug: soracom-api-sandbox-order-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'The API Sandbox: Stats API from Soracom — 2 operation(s) for api sandbox: stats.'
  name: 'Soracom API Sandbox: Stats API'
  slug: soracom-api-sandbox-stats-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'The API Sandbox: Subscriber API from Soracom — 1 operation(s) for api sandbox: subscriber.'
  name: 'Soracom API Sandbox: Subscriber API'
  slug: soracom-api-sandbox-subscriber-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Cell tower location information](/en/docs/air/get-location-info/#get-cell-tower-location-information)'
  name: Soracom CellLocation API
  phrasing_intents:
  - id: getCellLocation
    intent: Get a cell tower's location
    question: Can I get the latitude and longitude of a 3G cell tower from its MCC, MNC, LAC and CID?
  - id: batchGetCellLocations
    intent: Look up locations for many cell towers
    question: Can I look up the locations of several cell towers in one request?
  phrasing_ops: 2
  slug: soracom-celllocation-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Credentials store](/en/docs/credentials-store/) Create, update, and delete credentials'
  name: Soracom Credential API
  phrasing_intents:
  - id: listCredentials
    intent: List credential sets
    question: Which credential sets exist in my account?
  - id: deleteCredential
    intent: Delete a credential set
    question: How do I delete a credential set?
  - id: createCredential
    intent: Create a credential set
    question: How do I create a new credential set?
  - id: updateCredential
    intent: Update a credential set
    question: How do I change the credentials or description of an existing credential set?
  phrasing_ops: 4
  slug: soracom-credential-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Harvest Data](/en/docs/harvest/)'
  name: Soracom DataEntry API
  phrasing_intents:
  - id: getDataEntries
    intent: List Harvest Data entries from a resource
    question: How do I pull data Harvest Data sent from a device?
  - id: deleteDataEntry
    intent: Delete a Harvest Data entry
    question: Can I delete a Harvest Data entry by timestamp?
  - id: getDataEntry
    intent: Get one Harvest Data entry
    question: Can I fetch a single Harvest Data entry by timestamp?
  - id: getDataEntriesByCategory
    intent: List Harvest Data entries in a category
    question: How do I list Harvest Data entries for a category?
  - id: listDataResourceMetadata
    intent: List data source resources
    question: Which IoT SIMs and LoRaWAN devices have sent data?
  - id: listDataSourceResources
    intent: List resources that have sent data
    question: Which IoT SIMs and LoRaWAN devices have sent data to Soracom?
  phrasing_ops: 6
  slug: soracom-dataentry-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Inventory devices](/en/docs/inventory/)'
  name: Soracom Device API
  phrasing_intents:
  - id: listDevices
    intent: List devices
    question: Which devices are registered in my Soracom account?
  - id: createDevice
    intent: Register a new device
    question: How do I register a new device with a firmware version and group?
  - id: deleteDevice
    intent: Delete a device
    question: How do I remove a device from my account?
  - id: getDevice
    intent: Get a device's details
    question: What firmware version and serial number does a device have?
  - id: readDeviceResources
    intent: List resources under a device object instance
    question: What resources exist under a given object instance on a device?
  - id: readDeviceResource
    intent: Read a device resource's value
    question: What is the current value of a specific resource on a device?
  - id: writeDeviceResource
    intent: Write a value to a device resource
    question: How do I set a new value on a device resource?
  - id: executeDeviceResource
    intent: Execute a device resource
    question: How do I trigger a command on a device resource?
  phrasing_ops: 17
  slug: soracom-device-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Inventory object model](/en/docs/inventory/define-custom-object/)'
  name: Soracom DeviceObjectModel API
  phrasing_intents:
  - id: listDeviceObjectModels
    intent: List device object models
    question: What device object models are defined for my operator?
  - id: createDeviceObjectModel
    intent: Create a device object model
    question: How do I define a new device object model for my operator?
  - id: deleteDeviceObjectModel
    intent: Delete a device object model
    question: How do I remove a device object model I no longer use?
  - id: getDeviceObjectModel
    intent: Get a device object model
    question: What format and scope does a particular device object model have?
  - id: updateDeviceObjectModel
    intent: Update a device object model
    question: Can I change the format of an existing device object model?
  - id: setDeviceObjectModelScope
    intent: Set the scope of a device object model
    question: Can I change which operator a device object model belongs to?
  phrasing_ops: 6
  slug: soracom-deviceobjectmodel-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Diagnostic features](/en/guides/diagnostic/)'
  name: Soracom Diagnostic API
  phrasing_intents:
  - id: sendDiagnosticRequest
    intent: Send a diagnostic request
    question: How do I start a diagnostic test on a device?
  - id: getDiagnostic
    intent: Get a diagnostic result
    question: Did my diagnostic request finish?
  phrasing_ops: 2
  slug: soracom-diagnostic-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Email addresses](/en/docs/email/)'
  name: Soracom Email API
  phrasing_intents:
  - id: listEmails
    intent: List an operator's registered emails
    question: Which email addresses are registered to my operator?
  - id: deleteEmail
    intent: Delete an operator email address
    question: How do I remove an email address from my operator?
  - id: getEmail
    intent: Get an operator email address
    question: What are the details of one registered email address?
  - id: issueAddEmailToken
    intent: Send a token to add an email address
    question: How do I get a token to add a new email address to my operator account?
  - id: verifyAddEmailToken
    intent: Verify an email add token
    question: How do I complete adding an email address once I have the token?
  phrasing_ops: 5
  slug: soracom-email-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Harvest Files](/en/docs/harvest/)'
  name: Soracom FileEntry API
  phrasing_intents:
  - id: findFiles
    intent: Find files by prefix
    question: Which files in Harvest Files start with a given prefix?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file from Harvest Files?
  - id: getFile
    intent: Download a file
    question: How do I download a file from Harvest Files?
  - id: getFileMetadata
    intent: Get a file's metadata
    question: What size and type does a file have?
  - id: putFile
    intent: Upload a file
    question: How do I upload a file to Harvest Files?
  - id: deleteDirectory
    intent: Delete a directory
    question: How do I delete a directory from Harvest Files?
  - id: listFiles
    intent: List files and directories in a folder
    question: What files and subdirectories are in a Harvest Files folder?
  phrasing_ops: 7
  slug: soracom-fileentry-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: 'Download files exported by the following APIs: - [Billing](#/Billing) - [Payment: exportPaymentStatement](#/Payment/exportPaymentStatement) - [Stats](#/Stats) - [Subscriber:exportSubscribers](#/Subscr'
  name: Soracom Files API
  phrasing_intents:
  - id: getExportedFile
    intent: Check a file export's progress
    question: Has my billing export finished yet?
  phrasing_ops: 1
  slug: soracom-files-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Gadget API compatible devices<ul><li>[SoraCam dedicated cellular pack](/en/guides/soracom-cloud-camera-services/setting-cellular-pack/)</li></ul>
  name: Soracom Gadget API
  phrasing_intents:
  - id: listGadgets
    intent: List Gadget API compatible devices
    question: Which Gadget API compatible devices are registered on my account?
  - id: getGadget
    intent: Get a Gadget API compatible device
    question: What are the details of one Gadget API compatible device?
  - id: disableTerminationOnGadget
    intent: Disable termination protection on a device
    question: How do I stop a Gadget API compatible device from being terminated?
  - id: enableTerminationOnGadget
    intent: Enable termination protection on a device
    question: Can I re-enable termination protection on a device?
  - id: registerGadget
    intent: Register a Gadget API compatible device
    question: How do I register a new Gadget API compatible device?
  - id: putGadgetTags
    intent: Set tags on a Gadget API compatible device
    question: How do I set or update tags on a device?
  - id: deleteGadgetTag
    intent: Delete a tag from a device
    question: How do I remove a tag from a Gadget API compatible device?
  - id: terminateGadget
    intent: Terminate a Gadget API compatible device
    question: How do I terminate a Gadget API compatible device?
  phrasing_ops: 8
  slug: soracom-gadget-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Error logs
  name: Soracom Log API
  phrasing_intents:
  - id: getLogs
    intent: Retrieve error logs for a device
    question: How do I see error logs for a specific IoT SIM?
  phrasing_ops: 1
  slug: soracom-log-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Air for LoRaWAN](/en/docs/air-for-lorawan/) devices'
  name: Soracom LoraDevice API
  phrasing_intents:
  - id: listLoraDevices
    intent: List LoRaWAN devices
    question: Which LoRaWAN devices are registered on my account?
  - id: getLoraDevice
    intent: Get a LoRaWAN device
    question: What is the current status of a specific LoRaWAN device?
  - id: getDataFromLoraDevice
    intent: Retrieve data sent to a LoRaWAN device
    question: How do I read the data a LoRaWAN device sent to Harvest Data?
  - id: sendDataToLoraDevice
    intent: Send data to a LoRaWAN device
    question: How do I send a message to a LoRaWAN device over the network?
  - id: disableTerminationOnLoraDevice
    intent: Disable termination of a LoRaWAN device
    question: Can I stop a LoRaWAN device from being terminated?
  - id: enableTerminationOnLoraDevice
    intent: Enable termination of a LoRaWAN device
    question: Can I re-enable termination on a LoRaWAN device?
  - id: registerLoraDevice
    intent: Register a LoRaWAN device
    question: How do I register a new LoRaWAN device?
  - id: setLoraDeviceGroup
    intent: Add a LoRaWAN device to a group
    question: How do I put a LoRaWAN device into a group?
  phrasing_ops: 12
  slug: soracom-loradevice-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Air for LoRaWAN](/en/docs/air-for-lorawan/) gateways'
  name: Soracom LoraGateway API
  phrasing_intents:
  - id: listLoraGateways
    intent: List LoRaWAN gateways
    question: Which LoRaWAN gateways are registered on my account?
  - id: getLoraGateway
    intent: Get a LoRaWAN gateway
    question: What is the current status of a LoRaWAN gateway?
  - id: disableTerminationOnLoraGateway
    intent: Disable termination on a LoRaWAN gateway
    question: Can I stop a LoRaWAN gateway from being terminated?
  - id: enableTerminationOnLoraGateway
    intent: Enable termination on a LoRaWAN gateway
    question: Can I re-enable termination on a LoRaWAN gateway?
  - id: setLoraNetworkSet
    intent: Set a LoRaWAN gateway's network set
    question: Can I assign a network set ID to a LoRaWAN gateway?
  - id: putLoraGatewayTags
    intent: Set tags on a LoRaWAN gateway
    question: Can I add or update tags on a LoRaWAN gateway?
  - id: deleteLoraGatewayTag
    intent: Delete a tag from a LoRaWAN gateway
    question: Can I remove a tag from a LoRaWAN gateway?
  - id: terminateLoraGateway
    intent: Terminate a LoRaWAN gateway
    question: Can I terminate a LoRaWAN gateway?
  phrasing_ops: 9
  slug: soracom-loragateway-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Air for LoRaWAN](/en/docs/air-for-lorawan/) network sets'
  name: Soracom LoraNetworkSet API
  phrasing_intents:
  - id: listLoraNetworkSets
    intent: List LoRaWAN network sets
    question: Which LoRaWAN network sets exist in my account?
  - id: createLoraNetworkSet
    intent: Create a LoRaWAN network set
    question: How do I create a network set that allows certain operators?
  - id: deleteLoraNetworkSet
    intent: Delete a LoRaWAN network set
    question: How do I remove a LoRaWAN network set I no longer use?
  - id: getLoraNetworkSet
    intent: Get a LoRaWAN network set
    question: What operators are allowed in a particular LoRaWAN network set?
  - id: addPermissionToLoraNetworkSet
    intent: Allow an operator on a network set
    question: How do I let another operator use a LoRaWAN network set?
  - id: listGatewaysInLoraNetworkSet
    intent: List gateways in a LoRaWAN network set
    question: Which gateways belong to a LoRaWAN network set?
  - id: revokePermissionFromLoraNetworkSet
    intent: Remove an operator from a network set
    question: How do I stop an operator from using a LoRaWAN network set?
  - id: putLoraNetworkSetTags
    intent: Set tags on a LoRaWAN network set
    question: How do I tag a LoRaWAN network set for tracking?
  phrasing_ops: 9
  slug: soracom-loranetworkset-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '- Operator management - Update registration information - Password changes - [Multi-factor authentication](/en/docs/mfa/)'
  name: Soracom Operator API
  phrasing_intents:
  - id: getOperator
    intent: Get an operator's profile
    question: What details are stored for my operator account?
  - id: listOperatorAuthKeys
    intent: List an operator's auth keys
    question: Which API keys are issued to my operator?
  - id: generateOperatorAuthKey
    intent: Generate an auth key for an operator
    question: How do I create a new API key for my operator?
  - id: deleteOperatorAuthKey
    intent: Delete an operator auth key
    question: How do I revoke an old API key from my operator?
  - id: getCompanyInformation
    intent: Get an operator's company information
    question: What company details are on file for my operator?
  - id: createCompanyInformation
    intent: Create an operator company's address
    question: How do I set the company address for an operator?
  - id: updateCompanyInformation
    intent: Update an operator's company information
    question: How do I change the company name or VAT number on an operator?
  - id: deleteOperatorConfigurationNamespace
    intent: Delete an operator's configuration namespace
    question: How do I remove a configuration namespace from an operator?
  phrasing_ops: 26
  slug: soracom-operator-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '- [Coupon codes](/en/guides/accounting/payment/register-coupon/) - [Long term discounts](/en/docs/air/volume-discount/) - Order management - Product catalog'
  name: Soracom Order API
  phrasing_intents:
  - id: createCouponQuotation
    intent: Request a coupon quotation
    question: How do I get a price quote for a coupon before placing the order?
  - id: confirmCouponOrder
    intent: Confirm a coupon order
    question: How do I confirm a coupon order once I have the quotation?
  - id: listOrders
    intent: List confirmed order history
    question: What order history have I confirmed over the last 18 months?
  - id: createQuotation
    intent: Create an order quotation
    question: How do I get a price quote for a new order before confirming it?
  - id: getOrder
    intent: Get a confirmed order
    question: What are the details of an order I already confirmed?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order I no longer want?
  - id: confirmOrder
    intent: Confirm an order
    question: How do I confirm an order after I've created the quotation?
  - id: updateOrderedResourceInitialSetting
    intent: Set initial SIM settings for an order
    question: How do I set the initial settings of SIMs on an order before they are received?
  phrasing_ops: 14
  slug: soracom-order-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '- [Coupon codes](/en/guides/accounting/payment/register-coupon/) - [Usage charges (billing details)](/en/guides/accounting/check-usage/) - [Payment methods](/en/guides/accounting/payment/) - [Long ter'
  name: Soracom Payment API
  phrasing_intents:
  - id: listCoupons
    intent: List coupons
    question: Which coupons are currently registered?
  - id: registerCoupon
    intent: Register a coupon
    question: How do I register a new coupon code?
  - id: getPaymentTransaction
    intent: Get a payment transaction result
    question: What was the result of a specific payment transaction?
  - id: getPaymentMethod
    intent: Get the current payment method
    question: Which payment method is my account set up with?
  - id: activatePaymentMethod
    intent: Activate a payment method with an error
    question: My current payment method has an error — how do I activate it?
  - id: listPaymentStatements
    intent: List payment statements
    question: Which payment statements have been issued?
  - id: exportPaymentStatement
    intent: Export a payment statement
    question: How do I download a payment statement as a file?
  - id: getPayerInformation
    intent: Export payer information
    question: What company and contact details are on file for billing?
  phrasing_ops: 11
  slug: soracom-payment-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Napter](/en/docs/napter/)'
  name: Soracom PortMapping API
  phrasing_intents:
  - id: listPortMappings
    intent: List all Napter On-Demand Remote Access entries
    question: Which Napter On-Demand Remote Access entries exist across my account?
  - id: createPortMapping
    intent: Create a Napter On-Demand Remote Access entry
    question: How do I open a port on a device for remote access?
  - id: deletePortMapping
    intent: Delete a Napter On-Demand Remote Access entry
    question: How do I close a port mapping I opened?
  - id: listPortMappingsForSim
    intent: List Napter On-Demand Remote Access entries for a SIM
    question: Which port mappings were created for a specific IoT SIM?
  - id: createPortMappingForSim
    intent: Create a Napter On-Demand Remote Access entry for a SIM
    question: How do I open a port on a device attached to a particular SIM?
  - id: listPortMappingsForSubscriber
    intent: List Napter On-Demand Remote Access entries for an IMSI
    question: Which port mappings were created for a subscriber by IMSI?
  phrasing_ops: 6
  slug: soracom-portmapping-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Search SIMs, Soracom Inventory devices, and Sigfox devices
  name: Soracom Query API
  phrasing_intents:
  - id: searchDevices
    intent: Search IoT devices in inventory
    question: How do I find an IoT device by name when I don't know its device ID?
  - id: searchSigfoxDevices
    intent: Search Sigfox devices
    question: How do I find Sigfox devices by name or status?
  - id: searchSims
    intent: Search IoT SIMs
    question: How do I find IoT SIMs by ICCID or MSISDN?
  - id: searchSubscribers
    intent: Search subscribers (deprecated)
    question: Is the old subscribers search still available for SIMs?
  - id: searchSubscriberTrafficVolumeRanking
    intent: Rank subscribers by traffic volume
    question: Which subscribers used the most data over a date range?
  phrasing_ops: 5
  slug: soracom-query-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: The ResourceSummary API from Soracom — 1 operation(s) for resourcesummary.
  name: Soracom ResourceSummary API
  phrasing_intents:
  - id: getResourceSummary
    intent: Get a resource summary
    question: How many IoT SIMs are in each status?
  phrasing_ops: 1
  slug: soracom-resourcesummary-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Access management (Soracom Access Management)](/en/docs/sam/)'
  name: Soracom Role API
  phrasing_intents:
  - id: listRoles
    intent: List operator roles
    question: Which roles are defined for my operator?
  - id: deleteRole
    intent: Delete an operator role
    question: How do I remove an operator managed role?
  - id: getRole
    intent: Get a role
    question: What permissions does a specific role grant?
  - id: createRole
    intent: Create an operator role
    question: How do I add a new operator managed role with its own permissions?
  - id: updateRole
    intent: Edit an operator role
    question: How do I change the permissions on an operator managed role?
  - id: listRoleAttachedUsers
    intent: List users attached to a role
    question: Which users have a particular role assigned?
  - id: listRoleVersions
    intent: List versions of a Soracom managed role
    question: What versions exist for a Soracom managed role?
  - id: listUserRoles
    intent: List a user's roles
    question: Which roles does a particular user have?
  phrasing_ops: 10
  slug: soracom-role-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Air for Sigfox](/en/docs/air-for-sigfox/) devices'
  name: Soracom SigfoxDevice API
  phrasing_intents:
  - id: listSigfoxDevices
    intent: List Sigfox devices
    question: Which Sigfox devices are registered on my account?
  - id: getSigfoxDevice
    intent: Get a Sigfox device
    question: What is registered on a particular Sigfox device?
  - id: getDataFromSigfoxDevice
    intent: Read data from a Sigfox device
    question: What data has a Sigfox device sent to Harvest Data?
  - id: sendDataToSigfoxDevice
    intent: Send data to a Sigfox device
    question: How do I send a downlink message to a Sigfox device?
  - id: disableTerminationOnSigfoxDevice
    intent: Disable termination on a Sigfox device
    question: Can I stop Sigfox devices from being terminated?
  - id: enableTerminationOnSigfoxDevice
    intent: Enable termination on a Sigfox device
    question: Can I allow a Sigfox device to be terminated?
  - id: registerSigfoxDevice
    intent: Register a Sigfox device
    question: How do I register a Sigfox device with a secret?
  - id: setSigfoxDeviceGroup
    intent: Add a Sigfox device to a group
    question: Can I put a Sigfox device into a group?
  phrasing_ops: 12
  slug: soracom-sigfoxdevice-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[eSIM profiles](/en/docs/air/provision-esim/)'
  name: Soracom SimProfileOrder API
  phrasing_intents:
  - id: listProfileOrders
    intent: List eSIM profile orders
    question: Which eSIM profile orders have I placed?
  - id: createProfileOrder
    intent: Place an eSIM profile order
    question: How do I order new eSIM profiles for my devices?
  - id: deleteProfileOrder
    intent: Cancel an unconfirmed eSIM profile order
    question: Can I cancel an eSIM profile order before it is confirmed?
  - id: getProfileOrder
    intent: Get an eSIM profile order
    question: What is the status of a specific eSIM profile order?
  - id: confirmProfileOrder
    intent: Confirm an eSIM profile order
    question: How do I confirm an eSIM profile order so it completes?
  - id: listOrderedProfiles
    intent: List eSIM profiles from an order
    question: Which eSIM profiles were created by a particular order?
  phrasing_ops: 6
  slug: soracom-simprofileorder-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Orbit](/en/docs/orbit/) Soralet'
  name: Soracom Soralet API
  phrasing_intents:
  - id: listSoralets
    intent: List Soralets
    question: Which Soralets have I created?
  - id: createSoralet
    intent: Create a Soralet
    question: How do I create a new Soralet?
  - id: deleteSoralet
    intent: Delete a Soralet
    question: How do I delete a Soralet I no longer use?
  - id: getSoralet
    intent: Get a Soralet
    question: How do I read the code of one Soralet?
  - id: getSoraletLogs
    intent: Get a Soralet's logs
    question: Where can I see the log messages a Soralet has produced?
  - id: testSoralet
    intent: Test a Soralet with arguments
    question: How do I run a Soralet with a payload and direction?
  - id: listSoraletVersions
    intent: List a Soralet's versions
    question: What versions of a Soralet exist?
  - id: uploadSoraletCode
    intent: Upload code and create a Soralet version
    question: How do I upload new code for a Soralet?
  phrasing_ops: 9
  slug: soracom-soralet-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Soracom Air for Cellular](/en/docs/air/) SIM information, operations, and cancellation'
  name: Soracom Subscriber API
  phrasing_intents:
  - id: listSubscribers
    intent: List IoT subscribers
    question: Which IoT subscribers are active or inactive?
  - id: getSubscriber
    intent: Get an IoT subscriber
    question: What status and speed class is a particular subscriber in?
  - id: activateSubscriber
    intent: Activate an IoT subscriber
    question: How do I turn on an inactive IoT subscriber?
  - id: putBundles
    intent: Set bundles on an IoT subscriber
    question: How do I assign data bundles to a subscriber?
  - id: getDataFromSubscriber
    intent: Get data Harvest Data entries from a subscriber
    question: What data has a subscriber sent to Harvest Data?
  - id: deactivateSubscriber
    intent: Deactivate an IoT subscriber
    question: How do I turn off an IoT subscriber?
  - id: deleteSubscriberSession
    intent: Delete a subscriber's session
    question: How do I clear the current session of an IoT subscriber?
  - id: disableTermination
    intent: Disable termination of an IoT subscriber
    question: How do I stop a subscriber from being terminated?
  phrasing_ops: 31
  slug: soracom-subscriber-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '[Email addresses](/en/docs/email/)'
  name: Soracom SystemNotification API
  phrasing_intents:
  - id: listSystemNotifications
    intent: List system notification email settings
    question: Which email addresses are set up for system notifications?
  - id: deleteSystemNotification
    intent: Remove a system notification email address
    question: How do I remove an email address from system notifications?
  - id: getSystemNotification
    intent: Get a system notification email setting
    question: What email address is set for a specific notification type?
  - id: setSystemNotification
    intent: Set a system notification email address
    question: How do I add an email address to system notifications?
  phrasing_ops: 4
  slug: soracom-systemnotification-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '- [Access management (Soracom Access Management)](/en/docs/sam/) - Password changes - [Multi-factor authentication](/en/docs/mfa/) - [Switch user](/en/docs/switch-user/) trust policy configuration'
  name: Soracom User API
  phrasing_intents:
  - id: listUsers
    intent: List SAM users
    question: Which SAM users exist in my operator account?
  - id: deleteUser
    intent: Delete a SAM user
    question: How do I remove a SAM user from my operator account?
  - id: getUser
    intent: Get a SAM user
    question: What are the details of one SAM user?
  - id: createUser
    intent: Create a SAM user
    question: How do I add a new SAM user to my operator account?
  - id: updateUser
    intent: Update a SAM user's description
    question: How do I change the description on a SAM user?
  - id: listUserAuthKeys
    intent: List a SAM user's auth keys
    question: Which auth keys does a SAM user have?
  - id: generateUserAuthKey
    intent: Generate an auth key for a SAM user
    question: How do I issue a new auth key to a SAM user?
  - id: deleteUserAuthKey
    intent: Delete an auth key from a SAM user
    question: How do I revoke an auth key from a SAM user?
  phrasing_ops: 27
  slug: soracom-user-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: '- [Virtual Private Gateway (VPG)](/en/docs/vpg/) (Canal / Direct / Door / Gate) - [Soracom Junction](/en/docs/junction/) - [Soracom Peek](/en/docs/peek/)'
  name: Soracom VirtualPrivateGateway API
  phrasing_intents:
  - id: listVirtualPrivateGateways
    intent: List virtual private gateways
    question: Which virtual private gateways do I have?
  - id: createVirtualPrivateGateway
    intent: Create a virtual private gateway
    question: How do I create a new VPG for my IoT devices?
  - id: getVirtualPrivateGateway
    intent: Get a virtual private gateway
    question: What are the details of one VPG?
  - id: createCustomerRoute
    intent: Add a customer route to a VPG
    question: How do I route traffic from my devices to a transit gateway?
  - id: deleteCustomerRoute
    intent: Delete a customer route from a VPG
    question: How do I remove a static route from a VPG?
  - id: updateCustomerRoute
    intent: Update a customer route on a VPG
    question: Can I change the target of an existing VPG route?
  - id: releaseFixedPublicIpAddresses
    intent: Disable fixed global IP addresses on a VPG
    question: How do I turn off fixed global IP addresses on a VPG?
  - id: assignFixedPublicIpAddresses
    intent: Enable fixed global IP addresses on a VPG
    question: Can I give a VPG a fixed public IP address?
  phrasing_ops: 45
  slug: soracom-virtualprivategateway-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Audit logs
  name: Soracom Audit Log API
  phrasing_intents:
  - id: getApiAuditLogs
    intent: List API audit log entries
    question: Who made API calls to Soracom and when?
  - id: getNapterAuditLogs
    intent: List Napter audit log entries
    question: Who used Napter and what did they change?
  phrasing_ops: 2
  slug: soracom-audit-log-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Event handlers
  name: Soracom Event Handler API
  phrasing_intents:
  - id: listEventHandlers
    intent: List event handlers
    question: Which event handlers are set up to react to my IoT SIM events?
  - id: createEventHandler
    intent: Create an event handler
    question: How do I get an IoT SIM event to trigger a webhook or SMS?
  - id: deleteEventHandler
    intent: Delete an event handler
    question: How do I remove an event handler I no longer use?
  - id: getEventHandler
    intent: Get an event handler
    question: What rule and actions does a specific event handler use?
  - id: updateEventHandler
    intent: Update an event handler
    question: How do I change the rule or actions of an existing event handler?
  - id: deleteIgnoreEventHandler
    intent: Stop ignoring an event handler for an IMSI
    question: How do I stop ignoring events from a handler for one device?
  - id: setIgnoreEventHandler
    intent: Ignore an event handler for a SIM
    question: How do I stop an event handler from firing for one specific SIM?
  - id: listEventHandlersBySubscriber
    intent: List event handlers for a SIM
    question: Which event handlers fire for a particular IoT SIM?
  phrasing_ops: 8
  slug: soracom-event-handler-api
- baseURL: https://api.soracom.io/v1
  baseurl_source: declared
  description: Shipping address operations for direct sales
  name: Soracom Shipping Address API
  phrasing_intents:
  - id: listShippingAddresses
    intent: List shipping addresses
    question: Which shipping addresses are set up for my operator?
  - id: createShippingAddress
    intent: Add a shipping address
    question: How do I add a new shipping address for my operator?
  - id: deleteShippingAddress
    intent: Delete a shipping address
    question: How do I remove a shipping address I no longer ship to?
  - id: getShippingAddress
    intent: Get a shipping address
    question: What are the details of one shipping address?
  - id: updateShippingAddress
    intent: Update a shipping address
    question: How do I correct the zip code on an existing shipping address?
  phrasing_ops: 5
  slug: soracom-shipping-address-api
arazzos:
- description: Confirm a SIM exists, read its current session status, and pull its session event history for an audit window.
  name: Soracom Audit SIM Session Events
  slug: soracom-audit-sim-session-events-workflow
- description: Confirm a SIM exists, pull its Harvest Data entries, and fall back to the generic Harvest endpoint when empty.
  name: Soracom Collect SIM Harvest Data
  slug: soracom-collect-sim-harvest-data-workflow
- description: Create an event handler that caps a group's monthly traffic and notifies the operator, then verify it.
  name: Soracom Create Monthly Traffic Event Handler
  slug: soracom-create-traffic-event-handler-workflow
- description: Read a SIM, deactivate it only when it is currently active, then confirm the inactive status.
  name: Soracom Deactivate IoT SIM with Guard
  slug: soracom-deactivate-sim-with-guard-workflow
- description: Read a finalized monthly bill, kick off an async detailed-billing CSV export, and poll until the download URL is ready.
  name: Soracom Export Monthly Billing CSV
  slug: soracom-export-monthly-billing-workflow
- description: Create a SIM group, apply a service configuration, attach an existing SIM, and verify the binding.
  name: Soracom Provision Group and Attach SIM
  slug: soracom-provision-group-and-attach-sim-workflow
- description: Register a physical IoT SIM to the operator, activate it, bind it to a SIM group, and confirm its state.
  name: Soracom Register and Activate IoT SIM
  slug: soracom-register-and-activate-sim-workflow
- description: List currently registered coupons, register a new coupon code, then re-list to confirm the credit applied.
  name: Soracom Register and Verify Coupon
  slug: soracom-register-and-verify-coupon-workflow
- description: Create a Soracom Inventory device, bind it to an Inventory group, and confirm the binding.
  name: Soracom Register Inventory Device to Group
  slug: soracom-register-device-to-group-workflow
- description: Register a subscriber by IMSI, activate it, bind it to a group, and confirm its state.
  name: Soracom Register Subscriber to Group
  slug: soracom-register-subscriber-to-group-workflow
- description: Look up a SIM, branch on whether it is active, and send a downlink SMS only when it can receive one.
  name: Soracom Send SMS to Active IoT SIM
  slug: soracom-send-sms-to-active-sim-workflow
artifact_total: 181
collections:
- collection_type: postman
  name: Soracom Analysis and Query API
  slug: postman-soracom-analysis-query-api
- collection_type: postman
  name: Soracom Auth and Access Management API
  slug: postman-soracom-auth-api
- collection_type: postman
  name: Soracom Batch API
  slug: postman-soracom-batch-api
- collection_type: postman
  name: Soracom Billing API
  slug: postman-soracom-billing-api
- collection_type: postman
  name: Soracom Event Handler API
  slug: postman-soracom-event-handler-api
- collection_type: postman
  name: Soracom Group Configuration API
  slug: postman-soracom-group-api
- collection_type: postman
  name: Soracom Harvest API
  slug: postman-soracom-harvest-api
- collection_type: postman
  name: Soracom Inventory API
  slug: postman-soracom-inventory-api
- collection_type: postman
  name: Soracom Lagoon API
  slug: postman-soracom-lagoon-api
- collection_type: postman
  name: Soracom Air for LoRaWAN API
  slug: postman-soracom-lorawan-api
- collection_type: postman
  name: Soracom Napter API
  slug: postman-soracom-napter-api
- collection_type: postman
  name: Soracom API
  slug: postman-soracom-platform-api
- collection_type: postman
  name: SORACOM SANDBOX API
  slug: postman-soracom-sandbox-api
- collection_type: postman
  name: Soracom Air for Sigfox API
  slug: postman-soracom-sigfox-api
- collection_type: postman
  name: Soracom SIM Management API
  slug: postman-soracom-sim-api
- collection_type: postman
  name: Soracom Cloud Camera Services API
  slug: postman-soracom-soracam-api
- collection_type: postman
  name: Soracom Stats and Diagnostics API
  slug: postman-soracom-stats-api
- collection_type: postman
  name: Soracom Virtual Private Gateway API
  slug: postman-soracom-vpg-api
- collection_type: open
  name: Soracom and Query Analysis API
  slug: open-soracom-analysis-api
- collection_type: open
  name: Soracom Analysis and Query API
  slug: open-soracom-analysis-query-api
- collection_type: open
  name: 'Soracom and Query Analysis API Sandbox: Coupon API'
  slug: open-soracom-api-sandbox-coupon-api
- collection_type: open
  name: 'Soracom and Query Analysis API Sandbox: Operator API'
  slug: open-soracom-api-sandbox-operator-api
- collection_type: open
  name: 'Soracom and Query Analysis API Sandbox: Order API'
  slug: open-soracom-api-sandbox-order-api
- collection_type: open
  name: 'Soracom and Query Analysis API Sandbox: Stats API'
  slug: open-soracom-api-sandbox-stats-api
- collection_type: open
  name: 'Soracom and Query Analysis API Sandbox: Subscriber API'
  slug: open-soracom-api-sandbox-subscriber-api
- collection_type: open
  name: Soracom and Query Analysis AuditLog API
  slug: open-soracom-auditlog-api
- collection_type: open
  name: Soracom and Query Analysis Auth API
  slug: open-soracom-auth-api
- collection_type: open
  name: Soracom and Query Analysis Batch API
  slug: open-soracom-batch-api
- collection_type: open
  name: Soracom and Query Analysis Billing API
  slug: open-soracom-billing-api
- collection_type: open
  name: Soracom and Query Analysis CellLocation API
  slug: open-soracom-celllocation-api
- collection_type: open
  name: Soracom and Query Analysis Credential API
  slug: open-soracom-credential-api
- collection_type: open
  name: Soracom and Query Analysis DataEntry API
  slug: open-soracom-dataentry-api
- collection_type: open
  name: Soracom and Query Analysis Device API
  slug: open-soracom-device-api
- collection_type: open
  name: Soracom and Query Analysis DeviceObjectModel API
  slug: open-soracom-deviceobjectmodel-api
- collection_type: open
  name: Soracom and Query Analysis Diagnostic API
  slug: open-soracom-diagnostic-api
- collection_type: open
  name: Soracom and Query Analysis Email API
  slug: open-soracom-email-api
- collection_type: open
  name: Soracom Event Handler API
  slug: open-soracom-event-handler-api
- collection_type: open
  name: Soracom and Query Analysis EventHandler API
  slug: open-soracom-eventhandler-api
- collection_type: open
  name: Soracom and Query Analysis FileEntry API
  slug: open-soracom-fileentry-api
- collection_type: open
  name: Soracom and Query Analysis Files API
  slug: open-soracom-files-api
- collection_type: open
  name: Soracom and Query Analysis Gadget API
  slug: open-soracom-gadget-api
- collection_type: open
  name: Soracom and Query Analysis Group API
  slug: open-soracom-group-api
- collection_type: open
  name: Soracom Harvest API
  slug: open-soracom-harvest-api
- collection_type: open
  name: Soracom Inventory API
  slug: open-soracom-inventory-api
- collection_type: open
  name: Soracom and Query Analysis Lagoon API
  slug: open-soracom-lagoon-api
- collection_type: open
  name: Soracom and Query Analysis Log API
  slug: open-soracom-log-api
- collection_type: open
  name: Soracom and Query Analysis LoraDevice API
  slug: open-soracom-loradevice-api
- collection_type: open
  name: Soracom and Query Analysis LoraGateway API
  slug: open-soracom-loragateway-api
- collection_type: open
  name: Soracom and Query Analysis LoraNetworkSet API
  slug: open-soracom-loranetworkset-api
- collection_type: open
  name: Soracom Air for LoRaWAN API
  slug: open-soracom-lorawan-api
- collection_type: open
  name: Soracom Napter API
  slug: open-soracom-napter-api
- collection_type: open
  name: Soracom and Query Analysis Operator API
  slug: open-soracom-operator-api
- collection_type: open
  name: Soracom and Query Analysis Order API
  slug: open-soracom-order-api
- collection_type: open
  name: Soracom and Query Analysis Payment API
  slug: open-soracom-payment-api
- collection_type: open
  name: Soracom API
  slug: open-soracom-platform-api
- collection_type: open
  name: Soracom and Query Analysis PortMapping API
  slug: open-soracom-portmapping-api
- collection_type: open
  name: Soracom and Analysis Query API
  slug: open-soracom-query-api
- collection_type: open
  name: Soracom and Query Analysis ResourceSummary API
  slug: open-soracom-resourcesummary-api
- collection_type: open
  name: Soracom and Query Analysis Role API
  slug: open-soracom-role-api
- collection_type: open
  name: SORACOM SANDBOX API
  slug: open-soracom-sandbox-api
- collection_type: open
  name: Soracom and Query Analysis ShippingAddress API
  slug: open-soracom-shippingaddress-api
- collection_type: open
  name: Soracom Air for Sigfox API
  slug: open-soracom-sigfox-api
- collection_type: open
  name: Soracom and Query Analysis SigfoxDevice API
  slug: open-soracom-sigfoxdevice-api
- collection_type: open
  name: Soracom and Query Analysis Sim API
  slug: open-soracom-sim-api
- collection_type: open
  name: Soracom and Query Analysis SimProfileOrder API
  slug: open-soracom-simprofileorder-api
- collection_type: open
  name: Soracom and Query Analysis SoraCam API
  slug: open-soracom-soracam-api
- collection_type: open
  name: Soracom and Query Analysis Soralet API
  slug: open-soracom-soralet-api
- collection_type: open
  name: Soracom and Query Analysis Stats API
  slug: open-soracom-stats-api
- collection_type: open
  name: Soracom and Query Analysis Subscriber API
  slug: open-soracom-subscriber-api
- collection_type: open
  name: Soracom and Query Analysis SystemNotification API
  slug: open-soracom-systemnotification-api
- collection_type: open
  name: Soracom and Query Analysis User API
  slug: open-soracom-user-api
- collection_type: open
  name: Soracom and Query Analysis VirtualPrivateGateway API
  slug: open-soracom-virtualprivategateway-api
- collection_type: open
  name: Soracom Virtual Private Gateway API
  slug: open-soracom-vpg-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.soracom.io/
- group: other
  href: https://artifacts.apis.io/soracom/capabilities/soracom-capability-edges.yml
  title: Soracom Business Capability Map
  type: CapabilityMap
  url: capabilities/soracom-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soracom/agentic-access/soracom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soracom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soracom/security/soracom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soracom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soracom/authentication/soracom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soracom-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/soracom/overview
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-audit-sim-session-events-workflow.yml
  title: Soracom Audit SIM Session Events
  type: Arazzo
  url: arazzo/soracom-audit-sim-session-events-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-collect-sim-harvest-data-workflow.yml
  title: Soracom Collect SIM Harvest Data
  type: Arazzo
  url: arazzo/soracom-collect-sim-harvest-data-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-create-traffic-event-handler-workflow.yml
  title: Soracom Create Monthly Traffic Event Handler
  type: Arazzo
  url: arazzo/soracom-create-traffic-event-handler-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-deactivate-sim-with-guard-workflow.yml
  title: Soracom Deactivate IoT SIM with Guard
  type: Arazzo
  url: arazzo/soracom-deactivate-sim-with-guard-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-export-monthly-billing-workflow.yml
  title: Soracom Export Monthly Billing CSV
  type: Arazzo
  url: arazzo/soracom-export-monthly-billing-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-provision-group-and-attach-sim-workflow.yml
  title: Soracom Provision Group and Attach SIM
  type: Arazzo
  url: arazzo/soracom-provision-group-and-attach-sim-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-register-and-activate-sim-workflow.yml
  title: Soracom Register and Activate IoT SIM
  type: Arazzo
  url: arazzo/soracom-register-and-activate-sim-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-register-and-verify-coupon-workflow.yml
  title: Soracom Register and Verify Coupon
  type: Arazzo
  url: arazzo/soracom-register-and-verify-coupon-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-register-device-to-group-workflow.yml
  title: Soracom Register Inventory Device to Group
  type: Arazzo
  url: arazzo/soracom-register-device-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-register-subscriber-to-group-workflow.yml
  title: Soracom Register Subscriber to Group
  type: Arazzo
  url: arazzo/soracom-register-subscriber-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/soracom/arazzo/soracom-send-sms-to-active-sim-workflow.yml
  title: Soracom Send SMS to Active IoT SIM
  type: Arazzo
  url: arazzo/soracom-send-sms-to-active-sim-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.soracom.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.soracom.io/en/
- group: docs
  title: Interactive API Reference
  type: Documentation
  url: https://users.soracom.io/ja-jp/tools/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.soracom.io/en/start/
- group: start
  title: ''
  type: Signup
  url: https://console.soracom.io/#/signup
- group: start
  title: ''
  type: Login
  url: https://console.soracom.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soracom.io/pricing/
- group: commercial
  title: Pricing & Fee Schedule
  type: Pricing
  url: https://developers.soracom.io/en/docs/reference/fees/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.soracom.io/
- group: company
  title: ''
  type: Blog
  url: https://soracom.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.soracom.io/
- group: company
  title: ''
  type: Press
  url: https://www.soracom.io/press-releases/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soracom.io/terms_of_service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soracom.io/privacy_policy/
- group: operate
  title: ''
  type: Support
  url: https://support.soracom.io
- group: operate
  title: ''
  type: Contact
  url: https://www.soracom.io/contact/
- group: operate
  title: ''
  type: Forums
  url: https://discuss.soracom.io
- group: other
  title: ''
  type: Coverage
  url: https://www.soracom.io/pricing/countries/
- group: docs
  title: IoT SIM Types and Plans
  type: Documentation
  url: https://developers.soracom.io/en/docs/air/sim-types/
- group: docs
  title: API Endpoints (Japan vs Global Coverage)
  type: Documentation
  url: https://developers.soracom.io/en/tools/api/endpoints/
- group: docs
  title: Generate API Key and Token
  type: Documentation
  url: https://developers.soracom.io/en/tools/api/key-and-token/
- group: docs
  title: How To Read the API Reference
  type: Documentation
  url: https://developers.soracom.io/en/tools/api/how-to-read-api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soracom
- group: build
  title: Soracom Labs (samples)
  type: GitHubOrganization
  url: https://github.com/soracom-labs
- group: build
  title: soracom CLI
  type: CLI
  url: https://github.com/soracom/soracom-cli
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/soracom/soracom-sdk-go
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/soracom/soracom-sdk-ruby
- group: build
  title: Swift SDK (archived)
  type: SDKs
  url: https://github.com/soracom/soracom-sdk-swift
- group: build
  title: Inventory Agent for Java
  type: SDKs
  url: https://github.com/soracom/soracom-inventory-agent-for-java
- group: build
  title: Krypton client (Go)
  type: SDKs
  url: https://github.com/soracom/krypton-client-go
- group: build
  title: Endorse client (Go)
  type: SDKs
  url: https://github.com/soracom/endorse-client-go
- group: build
  title: Krypton client (Java)
  type: SDKs
  url: https://github.com/soracom/soracom-krypton-client-for-java
- group: build
  title: Endorse client (Java)
  type: SDKs
  url: https://github.com/soracom/soracom-endorse-client-for-java
- group: build
  title: soratun (Arc client, wireguard-go)
  type: Tools
  url: https://github.com/soracom/soratun
- group: build
  title: soraql (Soracom Query CLI)
  type: Tools
  url: https://github.com/soracom/soraql
- group: build
  title: Homebrew tap for soracom-cli
  type: Tools
  url: https://github.com/soracom/homebrew-soracom-cli
- group: build
  title: Multus VPC CNI for Amazon EKS
  type: Tools
  url: https://github.com/soracom/multus-multivpc-cni
- group: build
  title: Orbit SDK (Rust)
  type: Tools
  url: https://github.com/soracom/orbit-sdk-rust
- group: build
  title: Orbit SDK (TinyGo)
  type: Tools
  url: https://github.com/soracom/orbit-sdk-tinygo
- group: build
  title: Orbit SDK (C)
  type: Tools
  url: https://github.com/soracom/orbit-sdk-c
- group: build
  title: Orbit SDK (AssemblyScript)
  type: Tools
  url: https://github.com/soracom/orbit-sdk-assemblyscript
- group: build
  title: Hands-on training materials
  type: CodeExamples
  url: https://github.com/soracom/handson
- group: build
  title: Arduino library for SORACOM LoRaWAN shield
  type: Library
  url: https://github.com/soracom/SORACOM-LoRaWAN
- group: docs
  title: ''
  type: Documentation
  url: https://developers.soracom.io/en/start/
- group: docs
  title: Soracom Air documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/air/
- group: docs
  title: Soracom Beam documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/beam/
- group: docs
  title: Soracom Funnel documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/funnel/
- group: docs
  title: Soracom Funk documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/funk/
- group: docs
  title: Soracom Harvest documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/harvest/
- group: docs
  title: Soracom Lagoon documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/lagoon-v3/
- group: docs
  title: Soracom Inventory documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/inventory/
- group: docs
  title: Soracom Napter documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/napter/
- group: docs
  title: Soracom Orbit documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/orbit/
- group: docs
  title: Virtual Private Gateway documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/vpg/
- group: docs
  title: Soracom Access Management (SAM)
  type: Documentation
  url: https://developers.soracom.io/en/docs/sam/
- group: docs
  title: Event Handler documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/event-handler/
- group: docs
  title: Soracom Query documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/query/
- group: docs
  title: Credentials Store documentation
  type: Documentation
  url: https://developers.soracom.io/en/docs/credentials-store/
- group: other
  title: SIM speed classes
  type: Coverage
  url: https://developers.soracom.io/en/docs/air/speed-class/
- group: commercial
  href: https://artifacts.apis.io/soracom/plans/soracom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soracom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soracom/rate-limits/soracom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soracom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soracom/finops/soracom-finops.yml
  title: ''
  type: FinOps
  url: finops/soracom-finops.yml
- group: design
  href: https://artifacts.apis.io/soracom/vocabulary/soracom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soracom-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soracom/rules/soracom-rules.yml
  title: ''
  type: SpectralRules
  url: rules/soracom-rules.yml
created: '2026-05-25T00:00:00.000Z'
description: Soracom is a global IoT cellular connectivity and platform provider headquartered in Tokyo, founded in 2014, with regional operations in the US (Soracom Global) and EU. The platform pairs multicarrier SIMs (physical, eSIM, iSIM) across 170+ countries with a deep platform of cloud integration services (Beam, Funnel, Funk), data services (Harvest, Lagoon, Query, Orbit), device management (Inventory, Krypton, Endorse, Napter), and network gateways (VPG / Canal / Direct / Door / Gate / Junction / Peek). Soracom exposes the entire stack through a coverage-aware REST API documented at users.soracom.io and maintained as a public OpenAPI 3.0 specification in the soracom-cli GitHub repo.
examples:
- key_count: 2
  name: Soracom Auth Example
  slug: soracom-auth-example
- key_count: 2
  name: Soracom Bill Latest Example
  slug: soracom-bill-latest-example
- key_count: 2
  name: Soracom Harvest Data Example
  slug: soracom-harvest-data-example
- key_count: 2
  name: Soracom Napter Create Example
  slug: soracom-napter-create-example
- key_count: 2
  name: Soracom Sim List Example
  slug: soracom-sim-list-example
features:
- Global multicarrier cellular IoT connectivity spanning 170+ countries on Air for Cellular (plan01s)
- Region-specific plans — plan-US, plan-D, plan-K, plan-DU (Japan), planP1 (60+ countries eSIM), planX series, plan-NL1 — for tuned coverage and price
- eSIM and iSIM (planP1/planX1/planX2) with multi-IMSI profile management
- Soracom Arc — Wireguard-based virtual SIM that joins non-cellular IP devices via soratun
- Soracom Air for LoRaWAN and Air for Sigfox — managed LPWAN connectivity
- Soracom Beam — cloud proxy for TLS termination and HTTP/MQTT/TCP/UDP/WebSocket protocol conversion
- Soracom Funnel — adapter that forwards device payloads to AWS Kinesis/IoT, Azure Event Hubs, GCP Pub/Sub, and more
- Soracom Funk — serverless invocation of AWS Lambda / Azure Functions / Google Cloud Functions from device payloads
- Soracom Harvest Data — managed time-series store; Harvest Files for binary uploads
- Soracom Orbit — inline WebAssembly Soralets that transform device payloads in flight
- Soracom Lagoon — managed Grafana-style dashboards (Free / Maker $9.80/mo / Pro $49.80/mo)
- Soracom Query — columnar SQL analytics over SIM session, location, and data history
- Soracom Napter — on-demand secure remote TCP port mapping into SIM-attached devices
- Soracom Inventory — LwM2M device registration, object models, observe/notify, and remote execution
- Soracom Endorse — hardware-rooted SIM-based device authentication
- Soracom Krypton — credential and certificate provisioning rooted in SIM identity
- Virtual Private Gateway (VPG) — Canal (AWS VPC peering), Direct (AWS Direct Connect), Door (IPSec VPN), Gate (reverse-NAT to cloud)
- Soracom Junction — Layer-3 packet rule engine (mirror/inspect/redirect) attached to VPG
- Soracom Peek — managed packet capture per SIM or per VPG
- Soracom Flux — visual workflow automation across Soracom data
- Soracom Access Management (SAM) — sub-users, roles, IAM-style policy documents, MFA
- Switch-user (cross-operator delegation) for distributors and managed-service providers
- Coverage-aware API endpoints — api.soracom.io / jp.api.soracom.io (Japan) and g.api.soracom.io (global)
- Soracom Sandbox API at api-sandbox.soracom.io for safe integration testing
- Auto-generated soracom CLI built directly from the OpenAPI spec
- Official SDKs in Go and Ruby; community SDKs and clients in Java, Swift, JavaScript
- Orbit SDKs for Rust, TinyGo, C, and AssemblyScript
- Soracom Cloud Camera Services (SoraCam) — managed cameras with livestream, image exports, motion events
- Reverse-NAT, IMEI lock, IP whitelisting, and TLS-everywhere posture for industrial IoT
- Audit logs for all API calls and all Napter sessions
- Direct billing endpoints (/v1/bills) with daily and monthly granularity and CSV export
finops:
- has_sources: true
  method: derived
  name: Soracom Finops
  primary_unit: ''
  service_category: ''
  slug: soracom-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soracom.png
json_schemas:
- name: Soracom Harvest Data Entry
  property_count: 6
  slug: soracom-data-entry
- name: Soracom Inventory Device
  property_count: 9
  slug: soracom-device
- name: Soracom Group
  property_count: 7
  slug: soracom-group
- name: Soracom Napter Port Mapping
  property_count: 9
  slug: soracom-port-mapping
- name: Soracom SIM
  property_count: 16
  slug: soracom-sim
json_structures:
- name: Soracom Device Structure
  property_count: 9
  slug: soracom-device-structure
- name: Soracom Sim Structure
  property_count: 13
  slug: soracom-sim-structure
jsonld:
- class_count: 0
  name: Soracom Context
  property_count: 7
  slug: soracom-context
layout: provider
modified: '2026-05-25'
name: Soracom
nav: Providers
network: true
overview: 'Soracom publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including SIM Management API, Group Configuration API, Billing API, and 42 more. Tagged areas include IoT, Cellular, LPWAN, SIM, and LoRaWAN.


  The Soracom catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Soracom''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 74 more developer resources.'
plans:
- name: Soracom Plans Pricing
  plan_count: 0
  slug: soracom-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Soracom Rate Limits
  slug: soracom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Soracom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: soracom-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Soracom API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: soracom-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 20.4
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 27.3
    contract_quality: 67.1
    developer_ergonomics: 75.6
    discoverability: 80.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/soracom/soracom-2026-06-20T194218.png
security:
- kind: authentication
  name: Soracom Authentication
  slug: soracom-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Soracom Domain Security
  slug: soracom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soracom
tags:
- IoT
- Cellular
- LPWAN
- SIM
- LoRaWAN
- Sigfox
- MVNO
- Connectivity
- Edge
- Japan
website: https://www.soracom.io/
---
