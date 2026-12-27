---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 142
  human_in_the_loop: 5
  name: Orange Business Agentic Access
  operation_count: 278
  slug: orange-business-agentic-access
  summary_line: 278 operations · 142 acting · 5 human-in-the-loop
api_count: 12
apis:
- description: Manage Orange Business cellular IoT SIM fleets worldwide — activation, suspension, usage, location, diagnostics — across 200+ countries via a single REST surface. Backs the Orange Business Mobile Conn
  name: Orange Business IoT Managed Global Connectivity API
  slug: orange-business-iot-managed-global-connectivity-api
- description: Accept Orange Money mobile-wallet payments on web and mobile checkouts across Mali, Cameroon, Cote d'Ivoire, Senegal, Madagascar, Botswana, Guinea Conakry, Guinea Bissau, Sierra Leone, DR Congo, and C
  name: Orange Business Orange Money WebPay API
  slug: orange-business-orange-money-webpay-api
- description: Direct-carrier-billing API that lets merchants charge purchases to a customer's Orange mobile invoice. Aimed at digital goods, content, and microtransactions for Orange subscribers.
  name: Orange Business Pay With Orange Bill API
  slug: orange-business-pay-with-orange-bill-api
- description: A2P SMS delivery API for Orange Middle East and Africa footprint. Supports transactional, OTP, and marketing messages across Orange's African operating companies.
  name: Orange Business SMS Middle East and Africa API
  slug: orange-business-sms-mea-api
- description: Programmable voice / VoIP API for integrating outbound calls, IVR, and click-to-call into business applications on Orange's voice platform.
  name: Orange Business Voice as a Service API
  slug: orange-business-voice-as-a-service-api
- description: Multichannel contact and notification API — SMS, voice, email, and fax broadcast — used for crisis communications, mass notifications, and customer outreach campaigns by Orange Business enterprise cus
  name: Orange Business Contact Everyone API
  slug: orange-business-contact-everyone-api
- description: Programmable management for Business Talk, Orange Business's enterprise SIP trunking and IP voice service. Provision lines, manage sites, and integrate voice with UCaaS platforms.
  name: Orange Business Talk API
  slug: orange-business-business-talk-api
- description: REST API for Cloud Avenue, Orange Business's France-sovereign VMware-based managed IaaS — provision virtual datacenters, networks, storage, and compute resources programmatically.
  name: Orange Business Cloud Avenue API
  slug: orange-business-cloud-avenue-api
- description: Sandbox IaaS environment for testing applications on Orange Business's Evolution Platform with full REST API access to VMs, networks, and storage.
  name: Orange Business Evolution Platform IaaS API
  slug: orange-business-evolution-platform-iaas-api
- description: Order, manage, and monitor Ethernet Virtual Private Line connectivity services across Orange Business's global Ethernet backbone via REST.
  name: Orange Business EVPL Online API
  slug: orange-business-evpl-online-api
- description: Real-time monitoring API for EVPL and adjacent Orange Business network services — fetch link health, throughput, and incident state for managed enterprise connectivity.
  name: Orange Business EVPL Monitoring API
  slug: orange-business-evpl-monitoring-api
- description: Manage CDN edge caching, purge, and acceleration policies for content delivered over Orange's networks — primarily targeted at media and large enterprise customers.
  name: Orange Business Content Delivery Boost API
  slug: orange-business-content-delivery-boost-api
- description: Customer-facing inventory API for Orange Business Services — list contracts, sites, services, and product instances under a B2B account.
  name: Orange Business Core Information API
  slug: orange-business-core-information-api
- description: Place, modify, and cancel orders against the Orange Business Services product catalogue. Aligned with TM Forum Open APIs (TMF622-style product ordering).
  name: Orange Business Ordering API
  slug: orange-business-ordering-api
- description: Track the lifecycle and milestones of an Orange Business Services order — status, expected delivery, blocking issues, and milestone history.
  name: Orange Business Order Tracking API
  slug: orange-business-order-tracking-api
- description: Programmatic access to Orange Business Services M2M invoices, charges, and itemised usage records for enterprise finance and FinOps integration.
  name: Orange Business Billing API
  slug: orange-business-billing-api
- description: Open, update, and track Orange Business Services support tickets via REST. Aligned with TM Forum TMF621 Trouble Ticket conventions to plug into enterprise ITSM workflows.
  name: Orange Business Incident API
  slug: orange-business-incident-api
- description: Marketplace surface for discovering Orange Business APIs — programmatic catalogue access for the Orange Business API portfolio.
  name: Orange Business API Place
  slug: orange-business-api-place-api
- description: Check broadband and fibre eligibility at a French address for operator partners — feeds B2B onboarding flows.
  name: Orange Business Operator Eligibility (France) API
  slug: orange-business-operator-eligibility-fr-api
- description: Public-initiative network (RIP) fibre eligibility check for French regional fibre rollouts, used by alternative operators to qualify customer addresses.
  name: Orange Business RIP Operator Eligibility (France) API
  slug: orange-business-rip-operator-eligibility-fr-api
- description: Real-time identity verification combining ID-document capture, liveness detection, and biometric match against the document. Targets remote onboarding for regulated industries.
  name: Orange Business Live Identity Verify API
  slug: orange-business-live-identity-verify-api
- description: Behavioural and challenge-based human-verification (captcha) API used inside Orange's Live Identity suite to gate sensitive flows against automated abuse.
  name: Orange Business Live Identity Captcha API
  slug: orange-business-live-identity-captcha-api
- description: Cameroon-specific A2P messaging platform for enterprise SMS, USSD, and rich messaging deliveries to Orange Cameroon subscribers.
  name: Orange Business Messaging Pro Cameroon API
  slug: orange-business-messagingpro-cameroon-api
- baseURL: https://api.orange.com/camara/playground/api/device-swap/v0.2
  baseurl_source: declared
  description: Validate if the SIM of the end-user has been installed in a different device during a past period
  name: Orange Business Check Device Swap API
  phrasing_intents:
  - id: checkDeviceSwap
    intent: Check when a phone number was last swapped to another device
    question: Has the SIM card of a phone number been moved to a different device recently?
  phrasing_ops: 1
  slug: orange-business-check-device-swap-api
- baseURL: https://api.orange.com/camara/playground/api/geofencing-subscriptions/v0.3
  baseurl_source: declared
  description: Operations to manage event subscriptions on geofencing events for leaving and entering an area.
  name: Orange Business Geofencing subscriptions API
  phrasing_intents:
  - id: createGeofencingSubscription
    intent: Subscribe a device to geofencing events
    question: How do I get notified when my device enters or leaves a geofenced area?
  - id: retrieveGeofencingSubscriptionList
    intent: List geofencing event subscriptions
    question: Which geofencing event subscriptions exist for my device?
  - id: retrieveGeofencingSubscription
    intent: Get one geofencing subscription
    question: What are the details of a specific geofencing subscription?
  - id: deleteGeofencingSubscription
    intent: Delete a geofencing subscription
    question: How do I stop receiving geofencing notifications for a device?
  phrasing_ops: 4
  slug: orange-business-geofencing-subscriptions-api
- baseURL: https://api.orange.com/camara/playground/api/location-retrieval/v0.3
  baseurl_source: declared
  description: Retrieve the location of a device
  name: Orange Business Location retrieval API
  phrasing_intents:
  - id: retrieveLocation
    intent: Retrieve a user device's location
    question: How do I find out where a user's smartphone is right now?
  phrasing_ops: 1
  slug: orange-business-location-retrieval-api
- baseURL: https://api.orange.com/camara/playground/api/kyc-match/v0.2
  baseurl_source: declared
  description: Operations to match a customer identity against the account data bound to their phone number.
  name: Orange Business Match API
  phrasing_intents:
  - id: KYC_Match
    intent: Match a customer's identity against their phone number
    question: Can I verify a customer's name and birthdate against their phone number?
  phrasing_ops: 1
  slug: orange-business-match-api
- baseURL: https://api.orange.com/camara/playground/api/number-verification/v1
  baseurl_source: declared
  description: API operation to return the phone number associated to the access token.
  name: Orange Business Phone number share API
  phrasing_intents:
  - id: phoneNumberShare
    intent: Get the device's phone number
    question: Which mobile number is my device currently using?
  phrasing_ops: 1
  slug: orange-business-phone-number-share-api
- baseURL: https://api.orange.com/camara/playground/api/number-verification/v1
  baseurl_source: declared
  description: API operation to verify a phone number received as input. It can be received either in plain text or hashed format.
  name: Orange Business Phone number verify API
  phrasing_intents:
  - id: phoneNumberVerify
    intent: Verify a phone number matches the user's device
    question: Does the phone number I send match the one the user is actually using?
  phrasing_ops: 1
  slug: orange-business-phone-number-verify-api
- baseURL: https://api.orange.com/camara/playground/api/quality-on-demand/v0.11
  baseurl_source: declared
  description: Manage QoS sessions
  name: Orange Business QoS Sessions API
  phrasing_intents:
  - id: createSession
    intent: Request a QoS session for low latency or throughput
    question: How do I get guaranteed low latency for a device-to-server connection?
  - id: getSession
    intent: Get a QoS session's status and details
    question: Has my QoS session been created yet?
  - id: deleteSession
    intent: Delete an on-demand QoS session
    question: How do I release the resources tied to an on-demand QoS session?
  - id: extendQosSessionDuration
    intent: Extend an active QoS session
    question: Can I keep a QoS session going longer after it's almost up?
  - id: retrieveSessionsByDevice
    intent: List QoS sessions for a device
    question: Which QoS sessions are running on a particular device?
  phrasing_ops: 5
  slug: orange-business-qos-sessions-api
- baseURL: https://api.orange.com/camara/playground/api/device-swap/v0.2
  baseurl_source: declared
  description: Receive the last date in which the device of the end-user was swapped
  name: Orange Business Retrieve Device Swap Date API
  phrasing_intents:
  - id: retrieveDeviceSwapDate
    intent: Get the last device swap date for a number
    question: When was the SIM last moved to a different phone for a number?
  phrasing_ops: 1
  slug: orange-business-retrieve-device-swap-date-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: get your accounting metrics
  name: Orange Business Accounting - V1 API
  phrasing_intents:
  - id: getMonthlyStatistics
    intent: Get monthly accounting metrics
    question: How much did my LoRa and MQTT usage cost each month over the last 18 months?
  - id: getDailyStatistics
    intent: Get daily accounting metrics (Beta)
    question: Can I see daily accounting metrics for a single day?
  phrasing_ops: 2
  slug: orange-business-accounting-v1-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage your alarm rules
  name: Orange Business Alarm rules API
  phrasing_intents:
  - id: getAlarmRule
    intent: Get one alarm rule
    question: How do I read the trigger and notifications of a single alarm rule?
  - id: updateAlarmRule
    intent: Update an alarm rule
    question: How do I change the trigger or notifications of an existing alarm rule?
  - id: deleteAlarmRule
    intent: Delete an alarm rule
    question: How do I remove an alarm rule I no longer need?
  - id: listAlarmRules
    intent: List my alarm rules
    question: Which alarm rules have I set up?
  - id: createAlarmRule
    intent: Create an alarm rule
    question: How do I create a new alarm rule that notifies me when a device goes offline?
  - id: getDefaultAlarmRules
    intent: Get default alarm rules for a type
    question: What are the default alarm rules for a given type?
  - id: listAlarmRulesSupportedValues
    intent: List supported alarm rule values
    question: Which alarm rule types and notification targets are supported?
  phrasing_ops: 7
  slug: orange-business-alarm-rules-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: API key management
  name: Orange Business Api keys API
  phrasing_intents:
  - id: setApiKeyDebugMode
    intent: Turn debug mode on or off for an API key
    question: How do I turn on debug mode for a Live Objects API key?
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist in my Live Objects account?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key for a parent key?
  - id: getApiKey
    intent: Get an API key's information
    question: What roles does a specific API key have?
  - id: updateApiKey
    intent: Update an API key
    question: How do I rotate the value of an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 6
  slug: orange-business-api-keys-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: API self key management
  name: Orange Business Api self keys API
  phrasing_intents:
  - id: getApiKeyFromAuthentication
    intent: Get information about the API key I'm using
    question: Which roles does the API key I'm currently authenticated with have?
  phrasing_ops: 1
  slug: orange-business-api-self-keys-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Search through your AuditLog messages
  name: Orange Business Audit Log API
  phrasing_intents:
  - id: searchAuditLog
    intent: Query the audit log
    question: Who changed my device settings and when?
  phrasing_ops: 1
  slug: orange-business-audit-log-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Cellular subscriptions and providers management
  name: Orange Business Beta - Cellular networks management API
  phrasing_intents:
  - id: searchSubscriptions
    intent: Find a cellular subscription by MSISDN, IMEI or device ID
    question: How do I find a cellular subscription by its MSISDN?
  - id: getSubscription
    intent: Get a cellular subscription
    question: What device and provider is a given cellular subscription attached to?
  - id: getTrafficHistory
    intent: Get aggregated traffic history for a cellular subscription
    question: How much data has a cellular subscription used over time?
  - id: getLocation
    intent: Get the last known location of a cellular subscription
    question: Where is a cellular subscription's device located right now?
  - id: listCellularProviders
    intent: List cellular network providers
    question: Which cellular network providers does the service support?
  phrasing_ops: 5
  slug: orange-business-beta-cellular-networks-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Search network metrics
  name: Orange Business Beta - Network metrics API
  phrasing_intents:
  - id: getNetworkMetrics
    intent: Get network exchange statistics
    question: How do I see how many messages devices sent to Live Objects each day?
  - id: getLostMessagesRatio
    intent: Get the lost messages ratio
    question: What percentage of messages are being lost between devices and Live Objects?
  phrasing_ops: 2
  slug: orange-business-beta-network-metrics-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage lwm2m bootstrap config
  name: Orange Business Bootstrap Config API
  phrasing_intents:
  - id: getLwm2mBootstrapConfig
    intent: Get an LwM2M bootstrap config
    question: How do I fetch an LwM2M bootstrap configuration by its ID?
  - id: updateLwm2mBootstrapConfig
    intent: Update an LwM2M bootstrap config
    question: How do I change the run servers in an existing LwM2M bootstrap config?
  - id: deleteLwm2mBootstrapConfig
    intent: Delete an LwM2M bootstrap config
    question: How do I remove an LwM2M bootstrap configuration?
  - id: listLwm2mBootstrapConfigs
    intent: List LwM2M bootstrap configs
    question: Which LwM2M bootstrap configurations exist?
  - id: createLwm2mBootstrapConfig
    intent: Create an LwM2M bootstrap config
    question: How do I create a new LwM2M bootstrap configuration?
  phrasing_ops: 5
  slug: orange-business-bootstrap-config-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage LwM2M bootstrap entries
  name: Orange Business Bootstrap Entry API
  phrasing_intents:
  - id: updateBootstrapSecurityInfo
    intent: Set the security mode for a bootstrap entry
    question: How do I change the security mode used to authenticate a device to the LwM2M bootstrap server?
  - id: updateRunServer
    intent: Update a run server of a bootstrap entry
    question: How do I change the run server configuration of a device's bootstrap entry?
  - id: deleteRunServer
    intent: Delete a run server from a bootstrap entry
    question: How do I remove a run server from a device's bootstrap configuration?
  - id: setBootstrapConfigId
    intent: Set the bootstrap config ID of an entry
    question: How do I attach a bootstrap configuration to an entry?
  - id: listBootstrapEntry
    intent: List LwM2M bootstrap entries
    question: Which LwM2M bootstrap entries exist in my account?
  - id: createBootstrapEntry
    intent: Create an LwM2M bootstrap entry
    question: How do I register a new device for LwM2M bootstrap?
  - id: renewRunServersSecrets
    intent: Generate new PSK secrets for run servers
    question: How do I rotate the pre-shared key secrets of a device's run servers?
  - id: searchBootstrapEntry
    intent: Search LwM2M bootstrap entries
    question: Which devices have a particular bootstrap configuration ID?
  phrasing_ops: 11
  slug: orange-business-bootstrap-entry-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage LwM2M bootstrap master entries
  name: Orange Business Bootstrap Master Entry API
  phrasing_intents:
  - id: setMasterEntryName
    intent: Give a master entry a name
    question: How do I set or rename a bootstrap master entry?
  - id: setMasterEntryBootstrapConfigId
    intent: Point a master entry at a bootstrap config
    question: How do I attach a bootstrap configuration to a master entry?
  - id: listBootstrapMasterEntries
    intent: List LwM2M bootstrap master entries
    question: Which LwM2M bootstrap master entries exist?
  - id: createBootstrapMasterEntry
    intent: Create a LwM2M bootstrap master entry
    question: How do I add a new LwM2M bootstrap master entry?
  - id: getBootstrapMasterEntry
    intent: Get a LwM2M bootstrap master entry
    question: How do I view one LwM2M bootstrap master entry?
  - id: deleteBootstrapMasterEntry
    intent: Delete a LwM2M bootstrap master entry
    question: How do I remove a LwM2M bootstrap master entry?
  phrasing_ops: 6
  slug: orange-business-bootstrap-master-entry-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Management of actions on a fleet of devices
  name: Orange Business Campaign management API
  phrasing_intents:
  - id: cancelCampaign
    intent: Cancel a device campaign
    question: How do I stop a device campaign that is still in progress?
  - id: listCampaigns
    intent: List device campaigns
    question: Which device campaigns are running on my account?
  - id: createCampaign
    intent: Create a device campaign
    question: How do I schedule a campaign to send commands to my devices?
  - id: getCampaign
    intent: Get a device campaign
    question: What are the details of one device campaign?
  - id: deleteCampaign
    intent: Delete a device campaign
    question: How do I permanently delete a device campaign?
  - id: updateCampaign
    intent: Update a device campaign
    question: Can I change the operations of a campaign that is already running?
  - id: getCampaignDetails
    intent: Get per-device campaign status
    question: Which devices are in a campaign and what status do they show?
  phrasing_ops: 7
  slug: orange-business-campaign-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: APIs to inject a bulk of data
  name: Orange Business Data bulk injection API
  phrasing_intents:
  - id: addDataBulk
    intent: Insert a bulk of new data
    question: How do I push a batch of new data records into Live Objects?
  phrasing_ops: 1
  slug: orange-business-data-bulk-injection-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: APIs to manage dataMessage custom pipelines
  name: Orange Business Data management custom pipelines API
  phrasing_intents:
  - id: getPipeline
    intent: Get a DataMessage pipeline
    question: How do I see the filter and steps of one DataMessage pipeline?
  - id: updatePipeline
    intent: Update a DataMessage pipeline
    question: How do I change the filter or steps of an existing DataMessage pipeline?
  - id: deletePipeline
    intent: Delete a DataMessage pipeline
    question: How do I remove a DataMessage pipeline I no longer use?
  - id: listPipelines
    intent: List DataMessage pipelines
    question: Which DataMessage pipelines are configured and in what order?
  - id: postPipeline
    intent: Create a DataMessage pipeline
    question: How do I create a new pipeline that transforms my data messages?
  phrasing_ops: 5
  slug: orange-business-data-management-custom-pipelines-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: APIs to search through injected data
  name: Orange Business Data management data search API
  phrasing_intents:
  - id: dslQueryV1
    intent: Run a full Elasticsearch DSL search
    question: How do I run a raw Elasticsearch DSL query and get the full search response?
  - id: dslQueryHitsOnlyV1
    intent: Count the hits of a data search
    question: How many documents match my Elasticsearch query?
  phrasing_ops: 2
  slug: orange-business-data-management-data-search-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: APIs to store and retrieve data
  name: Orange Business Data management data store API
  phrasing_intents:
  - id: retrieveData
    intent: Read stored data from a stream
    question: How do I read the stored data messages from a device's stream?
  - id: addDataMessage
    intent: Insert a data message into a stream
    question: How do I send new data into a stream for decoding and pipelines?
  phrasing_ops: 2
  slug: orange-business-data-management-data-store-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: list all decoders for a tenant
  name: Orange Business Decoders API
  phrasing_intents:
  - id: listAllDecodersV0
    intent: List my private decoders
    question: Which binary, CSV or JavaScript decoders have I defined for my devices?
  phrasing_ops: 1
  slug: orange-business-decoders-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: binary decoder provisioning
  name: Orange Business Decoders - binary API
  phrasing_intents:
  - id: getBinaryDecoder
    intent: Get a binary decoder
    question: How do I read the format and settings of one binary decoder?
  - id: updateBinaryDecoder
    intent: Update a binary decoder
    question: How do I change the format of a binary decoder?
  - id: deleteBinaryDecoder
    intent: Delete a binary decoder
    question: How do I permanently remove a binary decoder?
  - id: activateBinaryDecoder
    intent: Enable or disable a binary decoder
    question: How do I stop a binary decoder from decoding messages without deleting it?
  - id: listBinaryDecoders
    intent: List binary decoders
    question: Which binary decoders are registered?
  - id: registerBinaryDecoder
    intent: Create a binary decoder
    question: How do I decode binary data from my devices into JSON?
  - id: testBinaryDecoder
    intent: Test a binary decoder format
    question: How do I test a binary decoder against a sample payload before using it?
  phrasing_ops: 7
  slug: orange-business-decoders-binary-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: CSV decoder provisioning
  name: Orange Business Decoders - CSV API
  phrasing_intents:
  - id: getCsvDecoder
    intent: Get a CSV decoder
    question: How do I see the column mapping of a CSV decoder?
  - id: updateCsvDecoder
    intent: Update a CSV decoder
    question: How do I change the column mapping of an existing CSV decoder?
  - id: deleteCsvDecoder
    intent: Delete a CSV decoder
    question: How do I permanently remove a CSV decoder?
  - id: activateCsvDecoder
    intent: Enable or disable a CSV decoder
    question: How do I turn a CSV decoder on or off?
  - id: listCsvDecoders
    intent: List CSV decoders
    question: Which CSV decoders do I have defined?
  - id: registerCsvDecoder
    intent: Create a CSV decoder
    question: How do I decode CSV payloads from my devices?
  - id: test
    intent: Test a CSV decoder against a sample payload
    question: How do I check that a CSV decoder works on a sample payload before using it?
  phrasing_ops: 7
  slug: orange-business-decoders-csv-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: public decoder management
  name: Orange Business Decoders - public API
  phrasing_intents:
  - id: listAllPublicDecoders
    intent: List public decoders
    question: Which public decoders can I use to decode binary or CSV data messages?
  phrasing_ops: 1
  slug: orange-business-decoders-public-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: FIFO are now automatically managed with FifoPublish Action in Trigger & Actions
  name: Orange Business Deprecated - Bus management API
  phrasing_intents:
  - id: listFifoV0
    intent: List FIFO topics (deprecated)
    question: How do I list the FIFO topics in the deprecated bus API?
  - id: createFifoV0
    intent: Create a FIFO topic (deprecated)
    question: How do I create a FIFO topic with the deprecated v0 API?
  - id: getFifoV0
    intent: Get a FIFO topic (deprecated)
    question: How do I look up one FIFO topic by name with the deprecated v0 API?
  - id: deleteFifoV0
    intent: Delete a FIFO topic (deprecated)
    question: How do I delete a FIFO topic with the deprecated v0 API?
  phrasing_ops: 4
  slug: orange-business-deprecated-bus-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: use data search V1 instead
  name: Orange Business Deprecated - Data management data search - V0 API
  phrasing_intents:
  - id: dslQueryV0
    intent: Run a raw Elasticsearch DSL search
    question: How do I run a raw Elasticsearch query against my data?
  - id: dslQueryHitsOnlyV0
    intent: Get only the matching data records
    question: Can I get just the matching data records without the search metadata?
  phrasing_ops: 2
  slug: orange-business-deprecated-data-management-data-search-v0-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage your device analytics rules
  name: Orange Business Device Analytics API
  phrasing_intents:
  - id: getAnalyticsRule
    intent: Get a device analytics rule
    question: What does a device analytics rule include, like fleet and report settings?
  - id: updateAnalyticsRule
    intent: Update a device analytics rule
    question: How do I rename an existing device analytics rule?
  - id: deleteAnalyticsRule
    intent: Delete a device analytics rule
    question: How do I stop device analytics for a fleet by deleting its rule?
  - id: listAnalyticsRules
    intent: List device analytics rules
    question: Which device analytics rules have I set up?
  - id: createAnalyticsRule
    intent: Create a device analytics rule
    question: How do I start device analytics for a new fleet?
  - id: getDevicesAnalysisStats
    intent: Get device analysis stats for a day
    question: What is the communication rate and connectivity quality of each device in my fleet for a given day?
  - id: getDeviceAnalysisStats
    intent: Get daily device analytics statistics
    question: What communication rate and connectivity quality did one device have on a given day?
  - id: getFlattenedDevicesAnalysisResult
    intent: Get flattened device analysis results
    question: What does the latest human-readable device analysis result look like for my fleet?
  phrasing_ops: 12
  slug: orange-business-device-analytics-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Devices commands
  name: Orange Business Device management - Commands API
  phrasing_intents:
  - id: getCommandStatusV1
    intent: Check the status of a device command
    question: Has the command I sent to a device been processed yet?
  - id: setCommandStatusV1
    intent: Update a device command's status
    question: Can I mark a device command as completed or failed?
  - id: getDeviceCommandsV1
    intent: List commands sent to a device
    question: What commands have been sent to a particular device?
  - id: addDeviceCommandV1
    intent: Send a command to a device
    question: How do I send a command to a device?
  - id: getCommandV1
    intent: Get a device command
    question: What does a specific device command contain?
  - id: deleteCommandV1
    intent: Delete a device command
    question: Can I delete a command that was sent to a device?
  phrasing_ops: 6
  slug: orange-business-device-management-commands-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Devices configuration
  name: Orange Business Device management - Configuration API
  phrasing_intents:
  - id: setDeviceParamUpdateStatusV1
    intent: Set the status of a device parameter
    question: How do I set the status of a single parameter on a device?
  - id: getDeviceConfigurationV1
    intent: Get a device's configuration description
    question: What does the configuration of a device look like?
  - id: setMultipleDeviceConfigParamsV1
    intent: Set several device configuration parameters at once
    question: How do I set multiple configuration values on a device in one call?
  - id: getDeviceConfigParametersV1
    intent: List a device's configuration parameters
    question: Which configuration parameters does a device support?
  - id: getDeviceConfigParameterV1
    intent: Get one device configuration parameter's state
    question: What is the current state of a specific parameter on a device?
  phrasing_ops: 5
  slug: orange-business-device-management-configuration-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: LoRa connector specificity
  name: Orange Business Device management - Connector nodes - LoRa specific API
  phrasing_intents:
  - id: listLoRaDeviceProfileIds
    intent: List deprecated LoRa device profile IDs
    question: Which LoRa device profile IDs were deprecated in favour of the new device profiles API?
  - id: listLoRaDeviceManufacturers
    intent: List LoRa device manufacturers
    question: Which vendors produce LoRa devices in my fleet?
  - id: listLoRaDeviceProfiles
    intent: List LoRa device profiles
    question: What LoRa device profiles are available for my fleet?
  - id: listLoRaConnectivityPlans
    intent: List LoRa connectivity plans
    question: Which LoRa connectivity plans are available for my fleet?
  phrasing_ops: 4
  slug: orange-business-device-management-connector-nodes-lora-specific-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Connector nodes management
  name: Orange Business Device management - Connector nodes - V1 API
  phrasing_intents:
  - id: getNode
    intent: Get a connector node
    question: What is the definition of a specific node on a device connector?
  - id: deleteNode
    intent: Delete a connector node
    question: How do I remove a node from a device connector?
  - id: updateNode
    intent: Update a connector node
    question: Can I change the definition of a node on a device connector?
  - id: listNodes
    intent: List nodes on a device connector
    question: Which nodes are defined on a device connector?
  phrasing_ops: 4
  slug: orange-business-device-management-connector-nodes-v1-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Group management
  name: Orange Business Device management - Groups - V1 API
  phrasing_intents:
  - id: getGroup
    intent: Get a device group
    question: What devices are in a particular group?
  - id: updateGroup
    intent: Move or rename a device group
    question: Can I move a device group under a different parent group?
  - id: deleteGroup
    intent: Delete a device group
    question: Can I delete a device group?
  - id: listGroups
    intent: List device groups
    question: Which device groups exist?
  - id: createGroup
    intent: Create a device group
    question: How do I create a new group of devices?
  phrasing_ops: 5
  slug: orange-business-device-management-groups-v1-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Devices' interfaces management
  name: Orange Business Device management - Interfaces API
  phrasing_intents:
  - id: listInterfacesForADevice
    intent: List a device's interfaces
    question: Which LoRa, MQTT, LwM2M, SMS or X-Connector nodes does a device have?
  - id: addInterfaceToDevice
    intent: Add an interface to a device
    question: How do I add a new LoRa or MQTT interface to a registered device?
  - id: getDebugModeInfo
    intent: Get debug mode info for a device interface
    question: Is debug mode currently active on a device interface?
  - id: startDebugMode
    intent: Activate debug mode on a device interface
    question: How do I turn on debug mode for a device interface?
  - id: stopDebugMode
    intent: Deactivate debug mode on a device interface
    question: How do I turn off debug mode on a device interface?
  - id: getInterfaceForADevice
    intent: Get one interface on a device
    question: What are the settings of a specific interface on a device?
  - id: deleteInterface
    intent: Delete a device interface
    question: How do I remove an interface from a device?
  - id: updateInterface
    intent: Update a device interface
    question: How do I change the definition of an interface on a device?
  phrasing_ops: 8
  slug: orange-business-device-management-interfaces-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Devices inventory
  name: Orange Business Device management - Inventory - V1 API
  phrasing_intents:
  - id: listDevicesV1
    intent: List registered devices
    question: Which devices are registered in my fleet inventory?
  - id: createDeviceV1
    intent: Register a new device
    question: How do I register a new device in the fleet inventory?
  - id: getDeviceV1
    intent: Get a registered device
    question: What are the details of one registered device?
  - id: deleteDeviceV1
    intent: Delete a registered device
    question: How do I remove a device from the fleet inventory?
  - id: updateDeviceV1
    intent: Rename or move a registered device
    question: How do I rename a device already in the inventory?
  - id: getDeviceStreamsV1
    intent: List a device's data stream IDs
    question: Which data streams belong to a given device?
  phrasing_ops: 6
  slug: orange-business-device-management-inventory-v1-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Devices resources and firmware
  name: Orange Business Device management - Resources API
  phrasing_intents:
  - id: getDeviceResourceV1
    intent: Get a device resource
    question: What version and metadata does a device resource currently have?
  - id: setDeviceResourceVersionV1
    intent: Set a device resource's version
    question: How do I set a device resource to a specific version?
  - id: postDeviceResourceUpdateV1
    intent: Request an update to a device resource
    question: How do I ask a device to update a resource to a new version?
  - id: cancelResourceUpdateV1
    intent: Cancel a pending device resource update
    question: How do I cancel a resource update that is still pending?
  - id: listDeviceResourcesV1
    intent: List all resources on a device
    question: Which resources are available on a device?
  - id: getDeviceResourceUpdatesV1
    intent: List pending device resource updates
    question: What resource updates are pending on a device?
  - id: resetRequestedDeviceResourceVersionV1
    intent: Reset a device resource's requested version
    question: How do I clear the version a device was asked to request?
  phrasing_ops: 7
  slug: orange-business-device-management-resources-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Resources management and firmware
  name: Orange Business Device management - Resources management API
  phrasing_intents:
  - id: getResourceVersion
    intent: Get a resource's version
    question: How do I see the details of one specific version of a device resource?
  - id: updateResourceVersion
    intent: Update a resource's version
    question: How do I change the description of an existing resource version?
  - id: deleteResourceVersion
    intent: Delete a resource's version
    question: How do I remove an old version of a device resource?
  - id: getResource
    intent: Get a device resource
    question: How do I look up a device resource by its ID?
  - id: updateResource
    intent: Update a device resource
    question: How do I rename a device resource or change its connector?
  - id: deleteResource
    intent: Delete a device resource
    question: How do I delete a device resource I no longer manage?
  - id: getResources
    intent: List device resources
    question: Which device resources do I have in Resource Manager?
  - id: addResource
    intent: Add a device resource
    question: How do I register a new device resource?
  phrasing_ops: 13
  slug: orange-business-device-management-resources-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: ActivityRule management
  name: Orange Business Event processing - Activity API
  phrasing_intents:
  - id: muteActivityRule
    intent: Mute or reset the next alarm of activity states
    question: How do I silence the next alarm for devices that match an activity rule?
  - id: getActivityRule
    intent: Get an activity rule
    question: What targets and silent policy does a given activity rule use?
  - id: updateActivityRule
    intent: Update an activity rule
    question: How do I change the silent policy of an existing activity rule?
  - id: deleteActivityRule
    intent: Delete an activity rule
    question: How do I remove an activity rule I no longer monitor?
  - id: listActivityRules
    intent: List activity rules
    question: Which activity rules are monitoring device activity?
  - id: createActivityRule
    intent: Create an activity rule
    question: How do I monitor devices for silent periods and trigger alarms?
  - id: getDeviceActivityStates
    intent: Get device activity states
    question: When did each monitored device last send data?
  phrasing_ops: 7
  slug: orange-business-event-processing-activity-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Context management
  name: Orange Business Event processing - Context API
  phrasing_intents:
  - id: getEventProcessingContext
    intent: Get event processing context data
    question: How do I read a context entry used in matching and state rules?
  - id: saveEventProcessingContext
    intent: Store event processing context data
    question: How do I store a threshold or geographical zone for matching rules?
  - id: deleteEventProcessingContext
    intent: Delete event processing context data
    question: How do I remove one context entry?
  - id: listEventProcessingContexts
    intent: List event processing contexts
    question: Which context keys are stored for my matching rules?
  - id: clearEventProcessingContext
    intent: Clear all event processing contexts
    question: How do I wipe every context entry at once?
  phrasing_ops: 5
  slug: orange-business-event-processing-context-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: FiringRules and FiringGuards management
  name: Orange Business Event processing - Firing API
  phrasing_intents:
  - id: getFiringRule
    intent: Get a firing rule
    question: How do I see the settings of one event firing rule?
  - id: updateFiringRule
    intent: Update a firing rule
    question: Can I change which matching rules a firing rule applies to?
  - id: deleteFiringRule
    intent: Delete a firing rule
    question: How do I remove a firing rule I no longer need?
  - id: listFiringRules
    intent: List firing rules
    question: What firing rules are configured in my event processing?
  - id: createFiringRule
    intent: Create a firing rule
    question: How do I create a firing rule that fires once per aggregation key?
  - id: getFiringGuards
    intent: Search firing guards for a rule
    question: Which firing guards are linked to a firing rule?
  - id: getFiringGuard
    intent: Get one firing guard
    question: How do I inspect a single firing guard?
  - id: removeFiringGuard
    intent: Remove one firing guard
    question: How do I clear a single firing guard so a rule fires again?
  phrasing_ops: 9
  slug: orange-business-event-processing-firing-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Geozone management
  name: Orange Business Event processing - Geozone API
  phrasing_intents:
  - id: getEventProcessingGeozone
    intent: Get a geographic zone
    question: How do I look up a geozone by its ID?
  - id: saveEventProcessingGeozone
    intent: Store a geographic zone
    question: How do I save a polygon zone for event processing?
  - id: deleteEventProcessingGeozone
    intent: Delete a geographic zone
    question: How do I remove a geozone?
  - id: listEventProcessingGeozones
    intent: List geographic zones
    question: Which geozones exist for event processing?
  phrasing_ops: 4
  slug: orange-business-event-processing-geozone-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: MatchingRules management
  name: Orange Business Event processing - Matching API
  phrasing_intents:
  - id: getMatchingRule
    intent: Get a matching rule
    question: How do I see the condition of a matching rule?
  - id: updateMatchingRule
    intent: Update a matching rule
    question: How do I change the condition of an existing matching rule?
  - id: deleteMatchingRule
    intent: Delete a matching rule
    question: How do I remove a matching rule I no longer use?
  - id: listMatchingRules
    intent: List matching rules
    question: Which matching rules are configured for my data?
  - id: createMatchingRule
    intent: Create a matching rule
    question: How do I create a new matching rule to trigger on data?
  - id: testMatchingRule
    intent: Test a matching rule predicate
    question: How do I check whether a JSON logic condition matches some sample data?
  phrasing_ops: 6
  slug: orange-business-event-processing-matching-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: State processing Rules management
  name: Orange Business Event processing - State processing API
  phrasing_intents:
  - id: getStateProcessingRule
    intent: Get a state processing rule
    question: How do I see the state function and filter of one state processing rule?
  - id: updateStateProcessingRule
    intent: Update a state processing rule
    question: How do I change the state function of an existing state processing rule?
  - id: deleteStateProcessingRule
    intent: Delete a state processing rule
    question: How do I remove a state processing rule I no longer use?
  - id: listStateProcessingRules
    intent: List state processing rules
    question: What state processing rules are configured on my account?
  - id: createStateProcessingRule
    intent: Create a state processing rule
    question: How do I create a new state processing rule to detect device state changes?
  - id: testStateProcessingRule
    intent: Test a state processing function
    question: Can I test a state processing function against a sample data message before saving it?
  phrasing_ops: 6
  slug: orange-business-event-processing-state-processing-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Gateway management
  name: Orange Business Gateway management for LoRa API
  phrasing_intents:
  - id: getLoRaGateway
    intent: Get a LoRa gateway
    question: How do I look up one LoRa gateway by ID?
  - id: updateLoRaGateway
    intent: Update a LoRa gateway
    question: How do I rename or re-describe a LoRa gateway?
  - id: listLoRaGateways
    intent: List LoRa gateways
    question: Which LoRa gateways do I have?
  phrasing_ops: 3
  slug: orange-business-gateway-management-for-lora-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Inventory explorer management
  name: Orange Business Inventory Explorer API
  phrasing_intents:
  - id: createStats
    intent: Count and aggregate devices across the fleet
    question: How many devices are in my fleet, grouped by tag or group?
  - id: createSearch
    intent: Search devices in the fleet inventory
    question: Can I search my fleet inventory by device name or tag?
  phrasing_ops: 2
  slug: orange-business-inventory-explorer-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: sending email or sms notifications
  name: Orange Business Notification API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message to a contact
    question: How do I send a text message to a customer contact?
  phrasing_ops: 1
  slug: orange-business-notification-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage notification channels
  name: Orange Business Notification channels API
  phrasing_intents:
  - id: getNotificationChannel
    intent: Get a notification channel
    question: How do I look up one notification channel by its ID?
  - id: updateNotificationChannel
    intent: Update a notification channel
    question: How do I change the email recipients on an existing notification channel?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  - id: listNotificationChannels
    intent: List notification channels
    question: Which notification channels are set up for my account?
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I set up a new email notification channel?
  phrasing_ops: 5
  slug: orange-business-notification-channels-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Self tenant account management
  name: Orange Business Self tenant account API
  phrasing_intents:
  - id: getMyTenant
    intent: Get my tenant account details
    question: Which offers is my tenant account subscribed to?
  phrasing_ops: 1
  slug: orange-business-self-tenant-account-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: manage self user
  name: Orange Business Self User management API
  phrasing_intents:
  - id: getUserPortalData
    intent: Get my portal data
    question: What portal data is available for my account?
  - id: updateUserPortalData
    intent: Update my portal data
    question: How do I update the portal data on my account?
  - id: updateUserPassword
    intent: Change a user's password
    question: How do I update a user's password through the API?
  - id: updateUserPasswordWithTokenWithoutCaptcha
    intent: Activate a trial account
    question: How do I activate a trial account with a token?
  - id: getCurrentUser
    intent: Get my user data
    question: What is my user data in the tenant?
  phrasing_ops: 5
  slug: orange-business-self-user-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Action policies on event and messages
  name: Orange Business Triggers and Actions API
  phrasing_intents:
  - id: updateActionSuspension
    intent: Resume a suspended action
    question: How do I re-enable an action that got suspended because of too many failures?
  - id: getActionPolicyV1
    intent: Get an action policy
    question: What triggers and actions does a given action policy contain?
  - id: updateActionPolicyV1
    intent: Create or update an action policy
    question: How do I create a new action policy that sends a webhook when a device event arrives?
  - id: deleteActionPolicyV1
    intent: Delete an action policy
    question: How do I delete an action policy I no longer need?
  - id: setEnabledField
    intent: Enable or disable an action policy
    question: How do I reactivate a routing action policy that was suspended?
  - id: listActionPoliciesV1
    intent: List action policies
    question: Which action policies exist in my tenant?
  - id: createActionPolicyV1
    intent: Create an action policy
    question: How do I route incoming events to webhooks or SMS automatically when a trigger fires?
  - id: getMetricsByActionId
    intent: Get action metrics for an action policy
    question: How many messages did a specific action on an action policy send or fail?
  phrasing_ops: 13
  slug: orange-business-triggers-and-actions-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Test api for actions
  name: Orange Business Triggers and Actions - Test API
  phrasing_intents:
  - id: testHttpPushV1
    intent: Send a test webhook to a URL
    question: How do I test that my webhook receives events from Live Objects?
  - id: testFifoMessage
    intent: Publish a test message to a FIFO queue
    question: How do I publish a test message directly into a FIFO without decoders?
  phrasing_ops: 2
  slug: orange-business-triggers-and-actions-test-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage twin data rules
  name: Orange Business Twin data rules management API
  phrasing_intents:
  - id: listTwinDataRules
    intent: List twin data rules
    question: Which twin data rules are configured for my device twins?
  - id: createTwinDataRule
    intent: Create a twin data rule
    question: How do I filter incoming twin data for a device?
  - id: getTwinDataRule
    intent: Get a twin data rule
    question: What paths does a specific twin data rule cover?
  - id: deleteTwinDataRule
    intent: Delete a twin data rule
    question: How do I remove a twin data rule?
  phrasing_ops: 4
  slug: orange-business-twin-data-rules-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage twin device
  name: Orange Business Twin devices management API
  phrasing_intents:
  - id: readDeviceSupportedObjects
    intent: List the objects a device twin supports
    question: Which objects can a device twin report?
  - id: readDeviceObjects
    intent: List a device twin's object instances
    question: What object instances does a device twin expose?
  - id: readDeviceDetailedObjectFromObjectId
    intent: Get one object instance of a device twin
    question: How do I read a single object instance on a device twin?
  - id: readDeviceDetailedObjectInstanceFromObjectIdAndInstanceId
    intent: Get a device twin object instance
    question: How do I read a specific instance of an object on a device twin?
  phrasing_ops: 4
  slug: orange-business-twin-devices-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage twin model
  name: Orange Business Twin models management API
  phrasing_intents:
  - id: createCustomModel
    intent: Add a custom LwM2M twin model
    question: How do I import a custom LwM2M object definition into Live Objects?
  - id: readPublicModel
    intent: Read a twin model definition
    question: What does a given LwM2M object definition contain?
  - id: deleteCustomModel
    intent: Delete a custom twin model
    question: How do I remove a custom LwM2M object definition?
  phrasing_ops: 3
  slug: orange-business-twin-models-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage twin observations
  name: Orange Business Twin observations API
  phrasing_intents:
  - id: listTwinObservations
    intent: List a device's twin observations
    question: What twin observations are configured for a device?
  - id: createTwinObservation
    intent: Observe attributes on a device twin
    question: How do I start observing a device attribute through its twin?
  - id: deleteTwinObservations
    intent: Delete all twin observations on a device
    question: Can I remove every twin observation from a device at once?
  - id: getTwinObservation
    intent: Get one twin observation
    question: What paths does a specific twin observation cover?
  - id: deleteTwinObservation
    intent: Delete one twin observation
    question: How do I stop observing a single attribute path on a device twin?
  phrasing_ops: 5
  slug: orange-business-twin-observations-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: Manage twin device operations
  name: Orange Business Twin operations management API
  phrasing_intents:
  - id: setTwinOperationStatus
    intent: Set a twin operation's status
    question: How do I mark a device twin operation as completed?
  - id: listTwinOperations
    intent: List twin operations on a device
    question: What twin operations have been sent to a device?
  - id: createTwinOperation
    intent: Create a twin operation on a device
    question: How do I send a twin operation to a device?
  - id: getTwinOperation
    intent: Get a twin operation on a device
    question: What is the status of a specific twin operation on a device?
  phrasing_ops: 4
  slug: orange-business-twin-operations-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: authentication
  name: Orange Business User authentication API
  phrasing_intents:
  - id: updateUserPasswordWithToken
    intent: Set a new password with a reset token
    question: How do I set a new password after receiving a reset token?
  - id: resetUserPassword
    intent: Request a password reset or connection reminder
    question: How do I get a password reset link sent to my email?
  - id: authenticateUser
    intent: Authenticate a user
    question: How do I log in with my email and password?
  phrasing_ops: 3
  slug: orange-business-user-authentication-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: authentication management
  name: Orange Business User authentication management API
  phrasing_intents:
  - id: updateUserEmailWithToken
    intent: Change a user's email address
    question: How do I change a user's email address after verifying the captcha?
  - id: logout
    intent: Log out of the current session
    question: How do I log out of the current session?
  - id: getTenantId
    intent: Get my tenant ID
    question: Which tenant ID do I belong to?
  phrasing_ops: 3
  slug: orange-business-user-authentication-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: manage user profile and get access list
  name: Orange Business User Profile and Access Management API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my user profile
    question: What email and language are stored on my user profile?
  - id: patchUserProfile
    intent: Update my user profile email or language
    question: How do I change the email on my user profile?
  - id: getUserAccesses
    intent: List my access history
    question: What devices have I accessed recently?
  - id: getCurrentUserAccess
    intent: Get my current access
    question: Which device is my current access tied to?
  phrasing_ops: 4
  slug: orange-business-user-profile-and-access-management-api
- baseURL: https://liveobjects.orange-business.com/api/v1
  baseurl_source: declared
  description: manage users
  name: Orange Business Users management API
  phrasing_intents:
  - id: listUsers
    intent: List users in the tenant account
    question: Which users are in my Live Objects tenant account?
  - id: createUserAccount
    intent: Create a user account
    question: How do I add a new user to my tenant account?
  - id: getUser
    intent: Get a user's details
    question: What roles and state does a particular user have?
  - id: updateUser
    intent: Update a user's roles, state or language
    question: How do I disable a user or suspend them?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my tenant account?
  phrasing_ops: 5
  slug: orange-business-users-management-api
- baseURL: https://api.orange.com/orange-money-webpay/dev/v1
  baseurl_source: declared
  description: CA certificates for MQTT client cert. authentication
  name: Orange Business Cacertificates API
  phrasing_intents:
  - id: listCertificates
    intent: List CA certificates
    question: Which CA certificates are uploaded to my account?
  - id: createCertificate
    intent: Upload a CA certificate
    question: How do I upload a new certificate authority certificate?
  - id: getCertificate
    intent: Retrieve a CA certificate
    question: What does a specific CA certificate contain?
  - id: deleteCertificate
    intent: Delete a CA certificate
    question: How do I remove a CA certificate I no longer trust?
  phrasing_ops: 4
  slug: orange-business-cacertificates-api
artifact_total: 127
asyncapis:
- description: ''
  name: Orange Business Webhooks
  slug: orange-business-webhooks
collections:
- collection_type: open
  name: Device Location Retrieval Check Device Swap API
  slug: open-orange-business-check-device-swap-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Check SIM swap API
  slug: open-orange-business-check-sim-swap-api
- collection_type: open
  name: Device Location Retrieval
  slug: open-orange-business-device-location-retrieval
- collection_type: open
  name: Device Location Verification
  slug: open-orange-business-device-location-verification
- collection_type: open
  name: Device Location Retrieval Check Device Swap Device reachability status API
  slug: open-orange-business-device-reachability-status-api
- collection_type: open
  name: Device Reachability Status
  slug: open-orange-business-device-reachability-status
- collection_type: open
  name: Device Roaming Status
  slug: open-orange-business-device-roaming-status
- collection_type: open
  name: Device Swap
  slug: open-orange-business-device-swap
- collection_type: open
  name: Device Location Retrieval Check Device Swap Geofencing subscriptions API
  slug: open-orange-business-geofencing-subscriptions-api
- collection_type: open
  name: Device Geofencing Subscriptions
  slug: open-orange-business-geofencing
- collection_type: open
  name: Know Your Customer Match
  slug: open-orange-business-kyc-match
- collection_type: open
  name: Device Check Device Swap Location retrieval API
  slug: open-orange-business-location-retrieval-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Location verification API
  slug: open-orange-business-location-verification-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Match API
  slug: open-orange-business-match-api
- collection_type: open
  name: Number Verification
  slug: open-orange-business-number-verification
- collection_type: open
  name: Device Location Retrieval Check Device Swap Phone number share API
  slug: open-orange-business-phone-number-share-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Phone number verify API
  slug: open-orange-business-phone-number-verify-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Population Density Data API
  slug: open-orange-business-population-density-data-api
- collection_type: open
  name: Population Density Data
  slug: open-orange-business-population-density-data
- collection_type: open
  name: Device Location Retrieval Check Device Swap QoS Sessions API
  slug: open-orange-business-qos-sessions-api
- collection_type: open
  name: Quality-On-Demand
  slug: open-orange-business-quality-on-demand
- collection_type: open
  name: Device Location Retrieval Check Device Swap Retrieve Device Swap Date API
  slug: open-orange-business-retrieve-device-swap-date-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Retrieve SIM swap date API
  slug: open-orange-business-retrieve-sim-swap-date-api
- collection_type: open
  name: Device Location Retrieval Check Device Swap Roaming status retrieval API
  slug: open-orange-business-roaming-status-retrieval-api
- collection_type: open
  name: SIM Swap
  slug: open-orange-business-sim-swap
common:
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-check-sim-swap-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-check-sim-swap-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-device-reachability-status-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-device-reachability-status-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-location-verification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-location-verification-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-population-density-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-population-density-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-retrieve-sim-swap-date-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-retrieve-sim-swap-date-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-roaming-status-retrieval-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-roaming-status-retrieval-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.orange.com/
- group: other
  href: https://artifacts.apis.io/orange-business/capabilities/orange-business-capability-edges.yml
  title: Orange Business Business Capability Map
  type: CapabilityMap
  url: capabilities/orange-business-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/camaraproject/NumberVerification/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/camaraproject/NumberVerification/releases
- group: other
  href: https://artifacts.apis.io/orange-business/overlays/orange-business-live-objects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-business-live-objects-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/orange-business/scopes/orange-business-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orange-business-scopes.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/camaraproject/NumberVerification/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/orange-business/agentic-access/orange-business-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orange-business-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orange-business/security/orange-business-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orange-business-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orange-business/security/orange-business-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orange-business-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orange-business/authentication/orange-business-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orange-business-authentication.yml
- group: start
  title: Orange Developer Portal
  type: Portal
  url: https://developer.orange.com/
- group: start
  title: Orange Business
  type: Portal
  url: https://www.orange-business.com/en
- group: docs
  title: Orange Developer Docs
  type: Documentation
  url: https://docs.developer.orange.com/
- group: docs
  title: Network APIs (Orange Open Gateway)
  type: Documentation
  url: https://developer.orange.com/products/network-apis/
- group: docs
  title: Orange Open Gateway Announcement
  type: Documentation
  url: https://developer.orange.com/blog/orange-open-gateway-the-new-era-of-digital-services/
- group: docs
  title: Orange LiveNet — Network APIs Business Unit
  type: Documentation
  url: https://developer.orange.com/blog/orange-livenet-a-new-business-unit-to-market-network-apis/
- group: docs
  title: GSMA Open Gateway — Orange
  type: Documentation
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/gsma_orgs/orange-2/
- group: build
  title: CAMARA Project (Linux Foundation)
  type: SourceCode
  url: https://github.com/camaraproject
- group: build
  title: Orange-OpenSource GitHub
  type: GitHubOrganization
  url: https://github.com/Orange-OpenSource
- group: build
  title: Hurl — HTTP request runner (Rust)
  type: Tools
  url: https://github.com/Orange-OpenSource/hurl
- group: build
  title: Orange Boosted Bootstrap
  type: Tools
  url: https://github.com/Orange-OpenSource/Orange-Boosted-Bootstrap
- group: build
  title: OUDS iOS — Orange Unified Design System
  type: SDKs
  url: https://github.com/Orange-OpenSource/ouds-ios
- group: build
  title: OUDS Android — Orange Unified Design System
  type: SDKs
  url: https://github.com/Orange-OpenSource/ouds-android
- group: build
  title: OUDS Flutter — Orange Unified Design System
  type: SDKs
  url: https://github.com/Orange-OpenSource/ouds-flutter
- group: build
  title: towards5gs-helm — 5G core Helm charts
  type: Tools
  url: https://github.com/Orange-OpenSource/towards5gs-helm
- group: company
  title: Orange Developer Blog
  type: Blog
  url: https://developer.orange.com/blog/
- group: company
  title: Orange Business Blog
  type: Blog
  url: https://www.orange-business.com/en/blogs
- group: docs
  title: Orange 5G Lab
  type: Documentation
  url: https://5glab.orange.com/en/
- group: company
  title: Orange Group News
  type: Blog
  url: https://www.orange.com/en/news
- group: company
  title: Orange Business LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/orange-business/
- group: company
  title: Orange LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/orange/
- group: company
  title: Orange Business on X
  type: Twitter
  url: https://twitter.com/orangebusiness
- group: commercial
  title: Legal Notice
  type: TermsOfService
  url: https://www.orange-business.com/en/legal-information
- group: commercial
  title: Personal Data Protection
  type: PrivacyPolicy
  url: https://www.orange-business.com/en/privacy-policy
- group: operate
  title: Contact Orange Developer
  type: Support
  url: https://developer.orange.com/contact
- group: operate
  title: Talk to Sales
  type: Support
  url: https://developer.orange.com/talk-to-sales/
- group: start
  title: Register
  type: Signup
  url: https://developer.orange.com/signup
- group: docs
  title: Live Intelligence — Generative AI
  type: Documentation
  url: https://www.orange-business.com/en/products/live-intelligence
- group: start
  title: Live Objects (IoT)
  type: Portal
  url: https://liveobjects.orange-business.com/
- group: start
  title: Cloud Avenue Portal
  type: Portal
  url: https://cloud.orange-business.com/
- group: build
  href: https://artifacts.apis.io/orange-business/packages/orange-business-packages.yml
  title: Orange Business client libraries
  type: Packages
  url: packages/orange-business-packages.yml
- group: build
  href: https://artifacts.apis.io/orange-business/packages/orange-business-packages.yml
  title: Orange Business first-party SDKs
  type: SDKs
  url: packages/orange-business-packages.yml
- group: agent
  href: https://artifacts.apis.io/orange-business/well-known/orange-business-well-known.yml
  title: .well-known probe index
  type: WellKnown
  url: well-known/orange-business-well-known.yml
- group: auth
  href: https://artifacts.apis.io/orange-business/well-known/orange-business-security.txt
  title: RFC 9116 security.txt (served by developer.orange.com)
  type: SecurityTxt
  url: well-known/orange-business-security.txt
- group: agent
  href: https://artifacts.apis.io/orange-business/mcp/orange-business-mcp.yml
  title: Orange CAMARA MCP Enablement PI1 server
  type: MCPServer
  url: mcp/orange-business-mcp.yml
- group: build
  href: https://artifacts.apis.io/orange-business/mcp/orange-business-tool-crosswalk.yml
  title: MCP tools bound to OpenAPI operations
  type: ToolCrosswalk
  url: mcp/orange-business-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orange-business/llms/orange-business-llms.txt
  title: Published llms.txt (www.orange-business.com)
  type: LLMsTxt
  url: llms/orange-business-llms.txt
- group: design
  href: https://artifacts.apis.io/orange-business/conformance/orange-business-conformance.yml
  title: Standards conformance — CAMARA, TMF931, GSMA Open Gateway, CIBA
  type: Conformance
  url: conformance/orange-business-conformance.yml
- group: design
  href: https://artifacts.apis.io/orange-business/errors/orange-business-problem-types.yml
  title: Error catalog — gateway + CAMARA + Live Objects envelopes
  type: ErrorCatalog
  url: errors/orange-business-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orange-business/lifecycle/orange-business-lifecycle.yml
  title: Versioning, deprecation and support posture
  type: Lifecycle
  url: lifecycle/orange-business-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/orange-business/lifecycle/orange-business-lifecycle.yml
  title: Deprecated operations (no published sunset policy)
  type: Deprecation
  url: lifecycle/orange-business-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orange-business/conventions/orange-business-conventions.yml
  title: Cross-cutting runtime semantics + reversibility
  type: Conventions
  url: conventions/orange-business-conventions.yml
- group: start
  href: https://artifacts.apis.io/orange-business/sandbox/orange-business-sandbox.yml
  title: Network APIs Playground — 15 published test numbers
  type: Sandbox
  url: sandbox/orange-business-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/orange-business/changelog/orange-business-changelog.yml
  title: Release communication (Live Objects news feed)
  type: ChangeLog
  url: changelog/orange-business-changelog.yml
- group: design
  href: https://artifacts.apis.io/orange-business/data-model/orange-business-data-model.yml
  title: Entity graph across Live Objects and CAMARA
  type: DataModel
  url: data-model/orange-business-data-model.yml
- group: design
  href: https://artifacts.apis.io/orange-business/asyncapi/orange-business-webhooks.yml
  title: CloudEvents subscriptions + Live Objects action policies
  type: Webhooks
  url: asyncapi/orange-business-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/orange-business/skills/_index.yml
  title: Packaged agent skills grounded in real operationIds
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/orange-business/plans/orange-business-plans-pricing.yml
  title: Plans and pricing posture
  type: Plans
  url: plans/orange-business-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orange-business/rate-limits/orange-business-rate-limits.yml
  title: Published rate limits — 25 rps, code 53
  type: RateLimits
  url: rate-limits/orange-business-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/orange-business/security/orange-business-vulnerability-disclosure.yml
  title: Vulnerability disclosure via security.txt
  type: Security
  url: security/orange-business-vulnerability-disclosure.yml
- group: start
  title: Orange Developer
  type: DeveloperPortal
  url: https://developer.orange.com/
- group: docs
  title: Network API reference
  type: APIReference
  url: https://docs.developer.orange.com/network-apis/api-catalog/number-verification/playground/1.0/api-reference
- group: start
  title: Getting started with the Playground APIs
  type: GettingStarted
  url: https://docs.developer.orange.com/network-apis/practical-guides/try-it-for-free/getting-started
- group: operate
  title: Orange Developer support
  type: HelpCenter
  url: https://developer.orange.com/support/
- group: commercial
  title: Production access runs through sales; no public rate card
  type: Pricing
  url: https://developer.orange.com/talk-to-sales/
- group: commercial
  title: Orange Developer Terms of Use
  type: TermsOfService
  url: https://developer.orange.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/orange-business/terms/orange-business-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orange-business-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orange-business/privacy/orange-business-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orange-business-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orange-business/eligibility/orange-business-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orange-business-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orange-business/ai-preferences/orange-business-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orange-business-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/orange-business/data-license/orange-business-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orange-business-data-license.yml
created: '2026-05-25'
description: Orange Business is the B2B, telco-cloud, and developer arm of Orange S.A. — France's leading telecommunications group operating across Europe, the Middle East, and Africa. The company markets itself as "an operator, integrator, and platform player" and serves 30,000+ enterprise customers across 65 countries with cloud, cybersecurity, SD-WAN/SASE, 5G, IoT, data, AI, and digital-workplace services. Orange's developer surface is split across two tracks. The Orange Developer portal (developer.orange.com) publishes the Orange Open Gateway — Orange's implementation of GSMA Open Gateway / CAMARA standardised network APIs (Number Verification, SIM Swap, Device Swap, KYC Match, Device Location, Geofencing, Device Status, Quality on Demand, Population Density Data) — alongside Orange-specific APIs for IoT (Live Objects, IoT Global Connectivity), payments (Orange Money WebPay, Pay With Orange Bill, carrier billing across Orange Africa), communications (Voice, SMS MEA, Business Talk, Contact
  Everyone), cloud (Cloud Avenue sovereign IaaS, Evolution Platform), and identity (Live Identity Verify, Live Identity Captcha). The Orange Business Services portfolio adds a B2B TM Forum–aligned API track for ordering, billing, incident management, eligibility, and order tracking. The Orange-OpenSource GitHub org backs the developer ecosystem with 427+ repos including Hurl (the popular Rust HTTP testing CLI with 18K+ stars), the Boosted accessible Bootstrap framework, the OUDS Orange Unified Design System for iOS / Android / Flutter, and 5G Kubernetes Helm charts. Orange has also stood up Orange LiveNet, a business unit dedicated to commercialising programmable network capabilities, and is one of the founding operators of the GSMA Open Gateway initiative with the CAMARA Linux Foundation project.
finops:
- has_sources: true
  method: derived
  name: Orange Business Finops
  primary_unit: ''
  service_category: ''
  slug: orange-business-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orange-business.png
layout: provider
mcp_servers:
- description: 'A Model Context Protocol server exposing Orange''s CAMARA Network APIs — SIM swap, device location, reachability, roaming, KYC match, population density and quality-on-demand — plus the Orange Network '
  name: Orange CAMARA MCP Enablement PI1 server
  slug: orange-camara-mcp-enablement-pi1-server
modified: '2026-09-16'
name: Orange Business
nav: Providers
network: true
overview: 'Orange Business publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 86 APIs, including Check Device Swap API, Geofencing subscriptions API, Location retrieval API, and 83 more. Tagged areas include 5G, Artificial Intelligence, B2B, CAMARA, and Cloud.


  The Orange Business catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Orange Business'' developer surface includes authentication, developer portal, documentation, tooling, engineering blog, support, signup flow, and 71 more developer resources.'
plans:
- name: Orange Business Plans Pricing
  plan_count: 0
  slug: orange-business-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Orange Business Rate Limits
  slug: orange-business-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Orange Business API Rules
  rule_count: 74
  severity_counts:
    error: 46
    hint: 0
    info: 7
    warn: 21
  slug: orange-business-rules
scopes:
- name: Orange Business Scopes
  scope_count: 23
  slug: orange-business-scopes
  summary_line: 23 scopes · authorizationCode
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.26
      facet: regulatory
      mean: 20.4
      score: 42.1
      weight: 0.15
    - against: base
      contribution: -3.64
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.54
  coverage:
    artifact_dirs: 43
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 63.2
    developer_ergonomics: 80.8
    discoverability: 78.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  open_source:
    applies: true
    score: 25.0
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/orange-business/orange-business-2026-06-20T191153.png
security:
- kind: authentication
  name: Orange Business Authentication
  slug: orange-business-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Orange Business Domain Security
  slug: orange-business-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Orange Business Vulnerability Disclosure
  slug: orange-business-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: orange-business-kyc-match-identity
  slug: orange-business-kyc-match-identity
  url: https://artifacts.apis.io/orange-business/skills/orange-business-kyc-match-identity.md
- name: orange-business-live-objects-onboard-device
  slug: orange-business-live-objects-onboard-device
  url: https://artifacts.apis.io/orange-business/skills/orange-business-live-objects-onboard-device.md
- name: orange-business-qos-session
  slug: orange-business-qos-session
  url: https://artifacts.apis.io/orange-business/skills/orange-business-qos-session.md
- name: orange-business-sim-swap-takeover-check
  slug: orange-business-sim-swap-takeover-check
  url: https://artifacts.apis.io/orange-business/skills/orange-business-sim-swap-takeover-check.md
- name: orange-business-verify-device-location
  slug: orange-business-verify-device-location
  url: https://artifacts.apis.io/orange-business/skills/orange-business-verify-device-location.md
slug: orange-business
tags:
- 5G
- Artificial Intelligence
- B2B
- CAMARA
- Cloud
- Communications
- Cybersecurity
- Developer Platform
- Digital Workplace
- Enterprise
- France
- IoT
- Identity
- Mobile Money
- Network APIs
- Open Gateway
- Orange
- Payments
- SD-WAN
- SMS
- SASE
- Telecommunications
- Voice
website: https://www.orange.com/
---
