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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 302
  human_in_the_loop: 10
  name: KPN Agentic Access
  operation_count: 641
  slug: kpn-agentic-access
  summary_line: 641 operations · 302 acting · 10 human-in-the-loop
api_count: 34
apis:
- description: KPN Grip is a KPN identity and access management solution that acts as a central identity hub, letting developers integrate user registration, authentication and authorization (SAML 2.0, OpenID Connec
  name: KPN GRIP API
  slug: kpn-grip
- description: KPN PiM ID generates tamper-proof, company-specific encrypted QR codes from validated customer data (POST /image on https://api-prd.kpn.com/kpn/qrcodegenerator). The codes are embedded in surfaces suc
  name: KPN PIM ID API
  slug: kpn-pim-id
- description: Send and schedule bulk SMS campaigns over the KPN network. Documented on the KPN Developer portal; no public OpenAPI definition was found for this product on KPN's SwaggerHub organisation as of the ha
  name: KPN SMS Campaigns API
  slug: kpn-sms-campaigns
- description: Converts inbound email into SMS messages delivered over the KPN network. Documented on the KPN Developer portal; no public OpenAPI definition was found for this product on KPN's SwaggerHub organisatio
  name: KPN Email-to-SMS API
  slug: kpn-email-to-sms
- baseURL: https://api-prd.kpn.com/communication/nexmo/phone-numbers
  baseurl_source: contract
  description: number management from accounts
  name: KPN Account API
  phrasing_intents:
  - id: getNumbers
    intent: List inbound numbers on the account
    question: Which inbound phone numbers does my account own?
  phrasing_ops: 1
  slug: kpn-account-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: The Activation API from KPN — 1 operation(s) for activation.
  name: KPN Activation API
  phrasing_intents:
  - id: Activation
    intent: Activate a ThingPark account
    question: How do I activate a ThingPark account for LoRa device management?
  phrasing_ops: 1
  slug: kpn-activation-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: Alarm operations provide the ability to retrieve and acknowledge ThingPark device and base station alarms.
  name: KPN Alarm API
  phrasing_intents:
  - id: Devicealarmsretrieval
    intent: List device alarms
    question: Which alarms have been raised on my LoRa devices?
  - id: Devicealarmretrieval
    intent: Get a device alarm
    question: What details are recorded for one device alarm?
  - id: Devicealarmacknowledgement
    intent: Acknowledge a device alarm
    question: How do I acknowledge an alarm raised on a LoRa device?
  phrasing_ops: 3
  slug: kpn-alarm-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The appliance.configure API from KPN — 51 operation(s) for appliance.configure.
  name: KPN Appliance.configure API
  phrasing_intents:
  - id: getDeviceApplianceRadioSettings
    intent: Get an MX appliance's radio settings
    question: What radio settings are configured on my MX appliance?
  - id: updateDeviceApplianceRadioSettings
    intent: Update an MX appliance's radio settings
    question: How do I change the radio settings on an MX appliance?
  - id: getDeviceApplianceUplinksSettings
    intent: Get an MX appliance's uplink settings
    question: What uplink settings are configured on my MX appliance?
  - id: updateDeviceApplianceUplinksSettings
    intent: Update an MX appliance's uplink settings
    question: How do I change the uplink settings on an MX appliance?
  - id: createDeviceApplianceVmxAuthenticationToken
    intent: Generate a vMX authentication token
    question: How do I get a new vMX authentication token for an appliance?
  - id: getNetworkApplianceConnectivityMonitoringDestinations
    intent: List an MX network's connectivity test destinations
    question: Which destinations does my MX network test connectivity to?
  - id: updateNetworkApplianceConnectivityMonitoringDestinations
    intent: Set an MX network's connectivity test destinations
    question: How do I change which destinations an MX network tests connectivity to?
  - id: getNetworkApplianceContentFiltering
    intent: Get an MX network's content filtering settings
    question: What URL filtering rules are set on my MX network?
  phrasing_ops: 97
  slug: kpn-appliance-configure-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The appliance.monitor API from KPN — 13 operation(s) for appliance.monitor.
  name: KPN Appliance.monitor API
  phrasing_intents:
  - id: getDeviceApplianceDhcpSubnets
    intent: Get DHCP subnet info for an appliance
    question: What DHCP subnets are configured on my MX appliance?
  - id: getDeviceAppliancePerformance
    intent: Get an MX appliance's performance score
    question: How is my MX appliance performing right now?
  - id: getDeviceAppliancePrefixesDelegated
    intent: Get delegated IPv6 prefixes on an appliance
    question: Which IPv6 prefixes has my appliance been delegated?
  - id: getDeviceAppliancePrefixesDelegatedVlanAssignments
    intent: Get IPv6 prefixes per VLAN on an appliance
    question: Which VLANs on my appliance have IPv6 prefixes assigned?
  - id: getNetworkApplianceClientSecurityEvents
    intent: List security events for a client
    question: What security events have been logged for a specific client on my network?
  - id: getNetworkApplianceSecurityEvents
    intent: List security events for a network
    question: What security events have happened across my whole network?
  - id: getNetworkApplianceUplinksUsageHistory
    intent: Get uplink sent and received bytes
    question: How much sent and received traffic has each uplink on my network carried?
  - id: getOrganizationApplianceSecurityEvents
    intent: List security events for an organization
    question: What security events have happened across all networks in my organization?
  phrasing_ops: 13
  slug: kpn-appliance-monitor-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-config-management-kpn/2.0.0
  baseurl_source: contract
  description: Application-scope webhook configuration — webhook URL and field exclusions. Highest precedence — overrides both team and organization config for this specific application.
  name: KPN Application API
  phrasing_intents:
  - id: createApplicationWebhookConfig
    intent: Create a webhook config for an application
    question: How do I set up webhooks for a new application?
  - id: getApplicationWebhookConfig
    intent: Get my application's webhook settings
    question: Which webhook URL and field exclusions does my application currently use?
  - id: updateApplicationWebhookConfig
    intent: Update my application's webhook URL and privacy
    question: How do I point my application's webhooks at a new URL?
  - id: deleteApplicationWebhookConfig
    intent: Remove an application's webhook configuration
    question: Can I delete the application webhook config so deliveries fall back to team settings?
  phrasing_ops: 4
  slug: kpn-application-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-signing-key-management-kpn/4.0.0
  baseurl_source: contract
  conformant_ops: 2
  description: Signing keys at application scope. Highest precedence — overrides both team and org keys for deliveries belonging to this specific application.
  name: KPN Application Keys API
  phrasing_intents:
  - id: createApplicationSigningKey
    intent: Create an application signing key
    question: How do I add a new signing key to my application?
  - id: listApplicationSigningKeys
    intent: List application signing keys
    question: Which signing keys are configured for my application?
  - id: revealApplicationSigningKeySecret
    intent: Get the active application signing key secret
    question: Where do I find the plaintext secret of my active application signing key?
  - id: activateApplicationSigningKey
    intent: Activate a staged application signing key
    question: How do I make a staged application signing key active?
  - id: retireApplicationSigningKey
    intent: Retire an application signing key
    question: How do I retire an application signing key so it stops being used?
  - id: deleteApplicationSigningKey
    intent: Delete a retired application signing key
    question: How do I permanently delete an application signing key?
  phrasing_ops: 6
  slug: kpn-application-keys-api
- baseURL: https://api-prd.kpn.com/network/kpn/servicenow
  baseurl_source: contract
  description: The Attachment API from KPN — 1 operation(s) for attachment.
  name: KPN Attachment API
  phrasing_intents:
  - id: get-attachment
    intent: Download an attachment from a ticket
    question: How do I download an attachment that was uploaded to a ServiceNow ticket?
  phrasing_ops: 1
  slug: kpn-attachment-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Authentication endpoints for token management
  name: KPN Authentication API
  phrasing_intents:
  - id: access_token
    intent: Get an OAuth access token
    question: How do I get an access token for the FIAM service?
  phrasing_ops: 1
  slug: kpn-authentication-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Authorization policy enforcement endpoints
  name: KPN Authorization API
  phrasing_intents:
  - id: enforce_authorization
    intent: Check whether a subject is allowed to act on resources
    question: Can I check whether a user is authorized to read a set of resources?
  - id: enforce_authorization_post
    intent: Check authorization with a JSON body
    question: Can I send an authorization check in a JSON body instead of query parameters?
  phrasing_ops: 2
  slug: kpn-authorization-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedodirect
  baseurl_source: contract
  description: The Autologin API from KPN — 1 operation(s) for autologin.
  name: KPN Autologin API
  phrasing_intents:
  - id: getApiAutologin
    intent: Get a direct login link for the portal
    question: How can an agent log in to the portal without a username and password?
  phrasing_ops: 1
  slug: kpn-autologin-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/sms
  baseurl_source: contract
  description: The Callback API from KPN — 1 operation(s) for callback.
  name: KPN Callback API
  phrasing_intents:
  - id: postHttps:ExampleCom:webhooksDeliveryReceipt
    intent: Receive a delivery receipt for an SMS
    question: How do I know when a text message was delivered to the recipient?
  phrasing_ops: 1
  slug: kpn-callback-api
- baseURL: https://api-prd.kpn.com/communication/tracebuzz/social-media-webcare
  baseurl_source: contract
  description: All about case handling
  name: KPN Cases API
  phrasing_intents:
  - id: CloseCase
    intent: Close a case
    question: How do I close a case in Tracebuzz?
  - id: HandlerReleasesCaseToHandler
    intent: Hand a case over to another handler
    question: How do I hand a case over to a different handler?
  - id: HandlerReleasesFromCase
    intent: Release the handler from a case
    question: How do I release the handler from a case?
  phrasing_ops: 3
  slug: kpn-cases-api
- baseURL: https://api-prd.kpn.com/media/kpn/itv
  baseurl_source: contract
  description: Logical grouping of content
  name: KPN Catalog API
  phrasing_intents:
  - id: getByChannelKpnTRAYLIVECHANNELS
    intent: List live TV channels
    question: Which live channels are available on a platform?
  - id: getByChannelKpnTRAYSEARCHVOD
    intent: Search Video on Demand
    question: How do I find a movie or series in the on-demand catalog?
  - id: getByChannelKpnTRAYSEARCHPROGRAM
    intent: Search TV programs
    question: What is airing on TV right now?
  - id: getByChannelKpnTRAYEPG
    intent: Get a channel's TV schedule
    question: What is on TV today on a given channel?
  phrasing_ops: 4
  slug: kpn-catalog-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The cellularGateway.configure API from KPN — 15 operation(s) for cellulargateway.configure.
  name: KPN Cellular Gateway.configure API
  phrasing_intents:
  - id: getDeviceCellularGatewayLan
    intent: Get a cellular gateway's LAN settings
    question: What LAN settings does a cellular gateway have?
  - id: updateDeviceCellularGatewayLan
    intent: Update a cellular gateway's LAN settings
    question: How do I change the LAN settings of one cellular gateway?
  - id: getDeviceCellularGatewayPortForwardingRules
    intent: Get a cellular gateway's port forwarding rules
    question: Which ports are forwarded on a cellular gateway?
  - id: updateDeviceCellularGatewayPortForwardingRules
    intent: Update a cellular gateway's port forwarding rules
    question: How do I forward ports on a single cellular gateway?
  - id: getNetworkCellularGatewayConnectivityMonitoringDestinations
    intent: Get connectivity test destinations for a network
    question: Which destinations are used to test connectivity for my MG network?
  - id: updateNetworkCellularGatewayConnectivityMonitoringDestinations
    intent: Update connectivity test destinations for a network
    question: How do I change where connectivity tests ping in my MG network?
  - id: getNetworkCellularGatewayDhcp
    intent: Get common DHCP settings for a network
    question: What DHCP settings are common across all MGs in a network?
  - id: updateNetworkCellularGatewayDhcp
    intent: Update common DHCP settings for a network
    question: How do I change the DHCP lease time for all MGs in a network?
  phrasing_ops: 23
  slug: kpn-cellulargateway-configure-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The cellularGateway.monitor API from KPN — 1 operation(s) for cellulargateway.monitor.
  name: KPN Cellular Gateway.monitor API
  phrasing_intents:
  - id: getOrganizationCellularGatewayUplinkStatuses
    intent: List uplink status of Meraki MG gateways
    question: Is my Meraki MG cellular gateway up?
  phrasing_ops: 1
  slug: kpn-cellulargateway-monitor-api
- baseURL: https://api-prd.kpn.com/communication/parley/secure-messenger
  baseurl_source: contract
  description: The Config API from KPN — 1 operation(s) for config.
  name: KPN Config API
  phrasing_intents:
  - id: GetConfig
    intent: Get the account's configuration
    question: What settings and colors are configured for my account?
  phrasing_ops: 1
  slug: kpn-config-api
- baseURL: https://api-prd.kpn.com/communication/tracebuzz/social-media-webcare
  baseurl_source: contract
  description: All about configuring Tracebuzz
  name: KPN Configuration API
  phrasing_intents:
  - id: Configuration
    intent: Get the account configuration
    question: What social media connections and users does my account have?
  phrasing_ops: 1
  slug: kpn-configuration-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Contract access validation endpoints
  name: KPN Contract Validation API
  phrasing_intents:
  - id: validate_contract_access
    intent: Check whether a data consumer can access a resource
    question: Does a data consumer have permission to read a specific data owner's resource?
  phrasing_ops: 1
  slug: kpn-contract-validation-api
- baseURL: https://api-acc.enecogroup.com
  baseurl_source: contract
  description: The DataConsumer API from KPN — 2 operation(s) for dataconsumer.
  name: KPN Data Consumer API
  phrasing_intents:
  - id: GetUsagesForDataConsumers
    intent: Get data usage for a data consumer
    question: How much data has a data consumer used under a contract?
  - id: GetMetadataOfDataOwnerForDataConsumers
    intent: Get data owner metadata for a data consumer
    question: What metadata is available for a data owner under a contract?
  phrasing_ops: 2
  slug: kpn-dataconsumer-api
- baseURL: https://api-acc.enecogroup.com
  baseurl_source: contract
  description: The DataConsumerDemo API from KPN — 2 operation(s) for dataconsumerdemo.
  name: KPN Data Consumer Demo API
  phrasing_intents:
  - id: GetDemoDataConsumers
    intent: List demo data consumers for a customer
    question: Which demo data consumers exist for a customer?
  - id: SetDemoConsent
    intent: Set demo consent for a customer
    question: How do I give or withdraw demo consent for a customer?
  phrasing_ops: 2
  slug: kpn-dataconsumerdemo-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: Device operations provide the ability to manage ThingPark devices, device profiles, routing profiles, and connectivity plans.
  name: KPN Device API
  phrasing_intents:
  - id: Devicesretrieval
    intent: List LoRa devices
    question: Which LoRa devices are registered in my account?
  - id: Devicecreation
    intent: Create a LoRa device
    question: How do I register a new LoRa device?
  - id: Deviceretrieval
    intent: Get a LoRa device
    question: What are the details of one specific LoRa device?
  - id: Deviceupdate
    intent: Update a LoRa device
    question: How do I change the connectivity plan on an existing LoRa device?
  - id: Devicedeletion
    intent: Delete a LoRa device
    question: How do I remove a LoRa device from my account?
  - id: Deviceprofilesretrieval
    intent: List LoRa device profiles
    question: What device profiles are available for LoRa devices?
  phrasing_ops: 6
  slug: kpn-device-api
- baseURL: https://api-prd.kpn.com/communication/parley/secure-messenger
  baseurl_source: contract
  description: The Devices API from KPN — 1 operation(s) for devices.
  name: KPN Devices API
  phrasing_intents:
  - id: PostDevices
    intent: Subscribe a device to Parley
    question: How do I register a new device so I can send and receive messages?
  phrasing_ops: 1
  slug: kpn-devices-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: Device security operations provide the ability to manage AS keys and HSM groups for enhanced message encryption.
  name: KPN Device Security API
  phrasing_intents:
  - id: HSMgroupsretrieval
    intent: List HSM groups
    question: Which HSM groups are configured for my device security scopes?
  phrasing_ops: 1
  slug: kpn-devicesecurity-api
- baseURL: https://virtserver.swaggerhub.com/kpn/registeredemail-registeredemail/v.1.1.1
  baseurl_source: contract
  description: The Emailing API from KPN — 1 operation(s) for emailing.
  name: KPN Emailing API
  phrasing_intents:
  - id: postWebserviceMailsenderSend
    intent: Send a registered email
    question: How do I send a registered email through the registered emailing service?
  phrasing_ops: 1
  slug: kpn-emailing-api
- baseURL: https://api-prd.kpn.com/kpn/ise
  baseurl_source: contract
  description: The endpoint API from KPN — 4 operation(s) for endpoint.
  name: KPN Endpoint API
  phrasing_intents:
  - id: getEndpoint
    intent: List endpoints in an endpoint group
    question: How do I list the endpoints in a particular endpoint group?
  - id: getEndpointNameByName
    intent: Look up an endpoint by name
    question: How do I find an endpoint's details when I only know its name?
  - id: postEndpoint
    intent: Create an endpoint
    question: How do I create a new endpoint?
  - id: putEndpointById
    intent: Replace an endpoint by id
    question: How do I replace an existing endpoint's details?
  - id: deleteEndpointById
    intent: Delete an endpoint by id
    question: How do I delete an endpoint?
  phrasing_ops: 5
  slug: kpn-endpoint-api
- baseURL: https://api-prd.kpn.com/communication/parley/secure-messenger
  baseurl_source: contract
  description: The Events API from KPN — 2 operation(s) for events.
  name: KPN Events API
  phrasing_intents:
  - id: PostEventStartTyping
    intent: Send a typing indicator start event
    question: How do I tell the client the agent has started typing?
  - id: PostEventStopTyping
    intent: Send a typing indicator stop event
    question: How do I signal the agent stopped typing?
  phrasing_ops: 2
  slug: kpn-events-api
- baseURL: https://api-prd.kpn.com/kpn/ise
  baseurl_source: contract
  description: The identitygroup API from KPN — 1 operation(s) for identitygroup.
  name: KPN Identitygroup API
  phrasing_intents:
  - id: getIdentitygroup
    intent: Look up an identity group
    question: How do I find an identity group by its filter?
  phrasing_ops: 1
  slug: kpn-identitygroup-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The insight.configure API from KPN — 3 operation(s) for insight.configure.
  name: KPN Insight.configure API
  phrasing_intents:
  - id: getOrganizationInsightApplications
    intent: List Insight-tracked applications
    question: Which applications are being tracked by Meraki Insight in my organization?
  - id: getOrganizationInsightMonitoredMediaServers
    intent: List monitored media servers
    question: Which VoIP media servers are being monitored for my organization?
  - id: createOrganizationInsightMonitoredMediaServer
    intent: Add a monitored media server
    question: How do I start monitoring a VoIP media server with Insight?
  - id: getOrganizationInsightMonitoredMediaServer
    intent: Get a monitored media server
    question: What address and settings does Insight have for one monitored media server?
  - id: updateOrganizationInsightMonitoredMediaServer
    intent: Update a monitored media server
    question: Can I change the address of a media server Insight is monitoring?
  - id: deleteOrganizationInsightMonitoredMediaServer
    intent: Delete a monitored media server
    question: How do I stop monitoring a VoIP media server?
  phrasing_ops: 6
  slug: kpn-insight-configure-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The insight.monitor API from KPN — 1 operation(s) for insight.monitor.
  name: KPN Insight.monitor API
  phrasing_intents:
  - id: getNetworkInsightApplicationHealthByTime
    intent: Get application health over time
    question: How has a specific application's health trended on my network over the last week?
  phrasing_ops: 1
  slug: kpn-insight-monitor-api
- baseURL: https://api-prd.kpn.com/communication/kpn/numberverify
  baseurl_source: declared
  description: The Insights API from KPN — 1 operation(s) for insights.
  name: KPN Insights API
  phrasing_intents:
  - id: postInsightsByMsisdn
    intent: Get SIM insights for a mobile number
    question: Is this phone number really on the SIM card?
  phrasing_ops: 1
  slug: kpn-insights-api
- baseURL: https://api-prd.kpn.com/kpn/ise
  baseurl_source: contract
  description: The internaluser API from KPN — 1 operation(s) for internaluser.
  name: KPN Internaluser API
  phrasing_intents:
  - id: getInternaluser
    intent: Look up an internal user
    question: Can I find an internal user by email?
  - id: postInternaluser
    intent: Create an internal user
    question: How do I create a new internal user?
  - id: putInternaluser
    intent: Replace an internal user
    question: How do I overwrite an internal user's record?
  - id: deleteInternaluser
    intent: Delete an internal user
    question: How do I delete an internal user?
  phrasing_ops: 4
  slug: kpn-internaluser-api
- baseURL: https://api-prd.kpn.com/media/kpn/itv
  baseurl_source: contract
  description: Detailed descriptions of the content
  name: KPN Item API
  phrasing_intents:
  - id: getByChannelKpnCONTENTDETAILByContentTypeByContentId
    intent: Get a channel's content details
    question: What is the detailed description of a program on a channel?
  phrasing_ops: 1
  slug: kpn-item-api
- baseURL: https://api-prd.kpn.com/communication/nexmo
  baseurl_source: contract
  description: Call to generate JWT.
  name: KPN JWT API
  phrasing_intents:
  - id: createJWT
    intent: Get a JWT for a recording URL
    question: How do I get a JWT to access a call recording URL?
  phrasing_ops: 1
  slug: kpn-jwt-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedodirect
  baseurl_source: contract
  description: The Meetings API from KPN — 2 operation(s) for meetings.
  name: KPN Meetings API
  phrasing_intents:
  - id: postApiSms
    intent: Send an SMS with a meeting link
    question: How do I send a text message with a secure meeting link to a participant?
  - id: postApiMeeting
    intent: Create a new meeting
    question: How do I start a new video meeting and get a secure link for a participant?
  phrasing_ops: 2
  slug: kpn-meetings-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The Networks API from KPN — 1 operation(s) for networks.
  name: KPN Networks API
  phrasing_intents:
  - id: getNetworkClients
    intent: List clients in a network
    question: Which clients are connected to my SD-LAN network?
  phrasing_ops: 1
  slug: kpn-networks-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/phone-numbers
  baseurl_source: contract
  description: numbers operations
  name: KPN Number API
  phrasing_intents:
  - id: searchNumbers
    intent: Search available inbound numbers
    question: Which virtual numbers are available for purchase in a country?
  - id: buyNumber
    intent: Buy an inbound number
    question: How do I purchase a virtual number for my project?
  - id: cancelNumber
    intent: Cancel an inbound number subscription
    question: How do I stop paying for a number I no longer use?
  - id: updateNumber
    intent: Change how an inbound number behaves
    question: How do I point an inbound number at a webhook?
  phrasing_ops: 4
  slug: kpn-number-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-config-management-kpn/2.0.0
  baseurl_source: contract
  description: Organization-scope webhook configuration. Applies to all teams and applications in your organization unless a team or application config overrides it.
  name: KPN Organization API
  phrasing_intents:
  - id: getOrganizationWebhookConfig
    intent: Get the organization's webhook config
    question: Which fields are excluded from our organization's webhook payloads?
  - id: updateOrganizationWebhookConfig
    intent: Update the organization's webhook field exclusions
    question: How do I stop certain fields from going out in every webhook payload?
  phrasing_ops: 2
  slug: kpn-organization-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-signing-key-management-kpn/4.0.0
  baseurl_source: contract
  conformant_ops: 2
  description: Signing keys at organization scope. Applied to all webhook deliveries in your organization unless a team or application key overrides them. KPN auto-provisions an organization key on first delivery if
  name: KPN Organization Keys API
  phrasing_intents:
  - id: createOrgSigningKey
    intent: Create an organization signing key
    question: How do I add a new signing key to my organization?
  - id: listOrgSigningKeys
    intent: List organization signing keys
    question: Which signing keys are configured for my organization?
  - id: revealOrgSigningKeySecret
    intent: Get the active organization signing key secret
    question: What is the plaintext secret of my active organization signing key?
  - id: activateOrgSigningKey
    intent: Activate a staged organization signing key
    question: How do I make a staged signing key the active one?
  - id: retireOrgSigningKey
    intent: Retire a retiring organization signing key
    question: How do I retire a signing key that is no longer in use?
  - id: deleteOrgSigningKey
    intent: Delete a retired organization signing key
    question: How do I permanently remove a retired signing key?
  phrasing_ops: 6
  slug: kpn-organization-keys-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The Organizations API from KPN — 2 operation(s) for organizations.
  name: KPN Organizations API
  phrasing_intents:
  - id: getOrganizationNetworks
    intent: List networks in an organization
    question: Which networks are in my organization?
  - id: getOrganizationDevices
    intent: List devices in an organization
    question: Which devices are in my organization?
  phrasing_ops: 2
  slug: kpn-organizations-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedopersonal
  baseurl_source: contract
  description: The Packages API from KPN — 2 operation(s) for packages.
  name: KPN Packages API
  phrasing_intents:
  - id: getManagementPackages
    intent: List packages I have access to
    question: Which packages am I allowed to see?
  - id: getManagementPackagesById
    intent: Get a package
    question: What are the details of one package?
  phrasing_ops: 2
  slug: kpn-packages-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Party and participant management endpoints
  name: KPN Parties API
  phrasing_intents:
  - id: get_dataspaces
    intent: List data spaces
    question: Which data spaces exist for federated identity?
  - id: search_parties
    intent: Search parties
    question: Which parties are active and compliant?
  - id: create_ep
    intent: Register a new party
    question: How do I register a new party in the participant registry?
  - id: get_party
    intent: Get a party
    question: What are the details of a specific party?
  phrasing_ops: 4
  slug: kpn-parties-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedopersonal
  baseurl_source: contract
  description: The Personal API from KPN — 3 operation(s) for personal.
  name: KPN Personal API
  phrasing_intents:
  - id: postPersonalMeetings
    intent: Schedule a personal meeting
    question: How do I schedule a personal video meeting with participants?
  - id: getPersonalMeetings
    intent: List personal meetings
    question: Which personal meetings have I scheduled?
  - id: getPersonalMeetingsById
    intent: Get a personal meeting
    question: What are the details of one personal meeting?
  - id: deletePersonalMeetingsById
    intent: Delete a personal meeting
    question: How do I cancel a personal meeting?
  - id: postPersonalSms
    intent: Send an SMS to a meeting participant
    question: How do I send an SMS invite to a meeting participant?
  phrasing_ops: 5
  slug: kpn-personal-api
- baseURL: https://api-prd.kpn.com/communication/kpn/numberverify
  baseurl_source: declared
  description: The Polling API from KPN — 1 operation(s) for polling.
  name: KPN Polling API
  phrasing_intents:
  - id: getPollingByPollingId
    intent: Check a polling request
    question: Has the polling request I started returned a result?
  phrasing_ops: 1
  slug: kpn-polling-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/sms
  baseurl_source: contract
  description: The Register webhook - Demo testing ONLY API from KPN — 1 operation(s) for register webhook - demo testing only.
  name: KPN Register webhook - Demo testing ONLY API
  slug: kpn-register-webhook-demo-testing-only-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/number-insight
  baseurl_source: contract
  description: The Request API from KPN — 2 operation(s) for request.
  name: KPN Request API
  phrasing_intents:
  - id: NumberInsight
    intent: Get phone number insight synchronously
    question: How do I check whether a phone number is valid and reachable right away?
  - id: postAdvancedAsync
    intent: Get phone number insight asynchronously
    question: How do I look up a phone number's line type and country without waiting for the result?
  phrasing_ops: 2
  slug: kpn-request-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Address Controller
  name: KPN Rest Address Controller API
  phrasing_intents:
  - id: getAllAddressesUsingGET
    intent: List all addresses
    question: Which addresses are stored in my account?
  - id: getGeneralAddressesUsingGET
    intent: List general addresses
    question: What general addresses are on file?
  - id: newGeneralAddressUsingPOST
    intent: Add a general address
    question: How do I add a general address for orders?
  - id: getPersonalAddressesUsingGET
    intent: List personal addresses
    question: Which personal addresses do I have?
  - id: newPersonalAddressUsingPOST
    intent: Add a personal address
    question: How do I add a personal address for myself?
  - id: deleteAddressUsingPOST
    intent: Delete an address
    question: How do I remove an address from my account?
  - id: updateAddressUsingPOST
    intent: Update an address
    question: How do I change an existing address?
  phrasing_ops: 7
  slug: kpn-rest-address-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Block Sim Controller
  name: KPN Rest Block Sim Controller API
  phrasing_intents:
  - id: blockSimUsingPOST
    intent: Block a SIM for a contract
    question: How do I block a SIM card for a contract?
  - id: unblockSimUsingPOST
    intent: Unblock a SIM for a contract
    question: How do I restore service to a blocked SIM for a customer?
  phrasing_ops: 2
  slug: kpn-rest-block-sim-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Business Voice Mail Controller
  name: KPN Rest Business Voice Mail Controller API
  phrasing_intents:
  - id: getAvailabilityUsingGET
    intent: Check business voicemail availability
    question: Is the business voicemail service available for my account?
  - id: orderUsingPOST
    intent: Order business voicemail
    question: How do I order business voicemail for my company?
  phrasing_ops: 2
  slug: kpn-rest-business-voice-mail-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Contract Controller
  name: KPN Rest Contract Controller API
  phrasing_intents:
  - id: getContractsUsingGET
    intent: List all contracts
    question: Which mobile and fixed contracts exist in the VAMO system?
  - id: getContractUsingGET
    intent: Get a contract's details
    question: What are the details of a specific contract?
  - id: getContractItemsUsingGET
    intent: Get a contract's items as a tree
    question: How are the items of a contract structured in a tree?
  - id: getFixedNumbersForMergingUsingGET
    intent: List fixed numbers for combining
    question: Which fixed numbers can be combined into a contract?
  - id: getMobileNumbersForMergingUsingGET
    intent: List mobile numbers for combining
    question: Which mobile numbers can be combined into a contract?
  - id: getContractOverview
    intent: Summarize contracts by type
    question: How many contracts are of each type?
  phrasing_ops: 6
  slug: kpn-rest-contract-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Contract Terminate Controller
  name: KPN Rest Contract Terminate Controller API
  phrasing_intents:
  - id: terminateUsingPOST
    intent: Terminate a mobile contract
    question: How do I end a mobile contract early?
  - id: getTerminationFeeUsingGET
    intent: Get the fee to end a contract
    question: How much does it cost to terminate a contract early?
  - id: getMinFreeTerminationDateUsingGET
    intent: Find the earliest free termination date
    question: When is the first day I can end my contract without a fee?
  phrasing_ops: 3
  slug: kpn-rest-contract-terminate-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Contracting Controller
  name: KPN Rest Contracting Controller API
  phrasing_intents:
  - id: getBasketUsingGET
    intent: View the current order basket
    question: What products and prices are in my current order basket?
  - id: modifyBasketUsingPOST
    intent: Add or change products in the basket
    question: How do I add a new mobile product to the basket?
  - id: getCharacteristicsUsingGET
    intent: List characteristics available for basket products
    question: What characteristics like service type or combine type can I choose for a product?
  - id: getMainProductsUsingGET
    intent: List main products available to order
    question: Which main products can I order, like mobile or fixed?
  - id: modifyTemplateUsingPOST
    intent: Modify a quoting template
    question: How do I change the hardware or prices in a quoting template?
  - id: orderUsingPOST_1
    intent: Place the order from the basket
    question: How do I place an order from the products in my basket?
  - id: getProductsTreeUsingGET
    intent: Get the full products tree in the basket
    question: What is the complete products tree in my basket?
  - id: resetBasketUsingPOST
    intent: Reset the order basket
    question: How do I clear the basket and start over?
  phrasing_ops: 13
  slug: kpn-rest-contracting-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Hardware Enrollment Controller
  name: KPN Rest Hardware Enrollment Controller API
  phrasing_intents:
  - id: registerAppleDepUsingPOST
    intent: Register Apple DEP enrollment
    question: How do I enroll a device in Apple DEP through an order?
  - id: registerSamsungKnoxUsingPOST
    intent: Register Samsung Knox enrollment
    question: How do I enroll a Samsung device in Knox through an order?
  phrasing_ops: 2
  slug: kpn-rest-hardware-enrollment-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Hierarchy Controller
  name: KPN Rest Hierarchy Controller API
  phrasing_intents:
  - id: getChildrenUsingGET
    intent: List child items of a hierarchy node
    question: Which cost centers and groups sit under a given parent in the organization hierarchy?
  - id: createCostCenterUsingPOST
    intent: Create a cost center
    question: How do I create a new cost center under a group?
  - id: moveHierarchyItemsUsingPOST
    intent: Move hierarchy items to another group
    question: How do I move several employees or business locations to a different debtor?
  - id: getHierarchyOperationsUsingGET
    intent: List operations available to the logged-in user
    question: What actions can I perform on the organization hierarchy?
  - id: createVirtualGroupUsingPOST
    intent: Create a virtual group
    question: How do I create a virtual group under a parent?
  - id: getDetailsUsingGET
    intent: Get details of a hierarchy entity
    question: What details are returned for a cost center or business location?
  - id: updateChildUsingPOST
    intent: Edit a cost center or custom group
    question: How do I rename a cost center?
  - id: getItemOperationsUsingGET
    intent: List operations available on a hierarchy item
    question: What can I do with a single organization item?
  phrasing_ops: 9
  slug: kpn-rest-hierarchy-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Invoice Controller
  name: KPN Rest Invoice Controller API
  phrasing_intents:
  - id: changeBillingPeriodUsingPOST
    intent: Change the billing period
    question: How do I change the billing period for my account?
  - id: getBillingPeriodChangingAvailabilityUsingGET
    intent: Check if billing period can be changed
    question: Is it possible to change my billing period right now?
  - id: getInvoicesUsingGET
    intent: List invoices for a debtor
    question: What invoices does a particular customer have?
  - id: downloadInvoiceUsingGET
    intent: Download an invoice as PDF
    question: How do I download an invoice as a PDF?
  phrasing_ops: 4
  slug: kpn-rest-invoice-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Order Controller
  name: KPN Rest Order Controller API
  phrasing_intents:
  - id: authorizeUsingPOST
    intent: Authorize an order
    question: How do I authorize an order to move it to the next step?
  - id: moveContractUsingPOST
    intent: Move a contract to another group
    question: How do I move a contract to a different group?
  - id: getAvailableOperationsUsingGET
    intent: List operations available for a contract
    question: What operations can I perform on a contract?
  - id: portingOutUsingPOST
    intent: Port a contract out
    question: How do I port a contract out to another provider?
  - id: replaceSimUsingPOST
    intent: Replace a SIM card
    question: How do I replace a SIM card for a contract?
  - id: validateUiccidUsingPOST
    intent: Validate a SIM card number for replacement
    question: Can I check whether a SIM card number is valid before replacing it?
  - id: returnHardwareUsingPOST
    intent: Return hardware
    question: How do I return a device I no longer need?
  phrasing_ops: 7
  slug: kpn-rest-order-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Separate Fixed Mobile Controller
  name: KPN Rest Separate Fixed Mobile Controller API
  phrasing_intents:
  - id: separateFixedMobileUsingPOST
    intent: Separate fixed and mobile subscriptions
    question: How do I split a customer's bundled fixed and mobile contract?
  phrasing_ops: 1
  slug: kpn-rest-separate-fixed-mobile-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Subscriber Controller
  name: KPN Rest Subscriber Controller API
  phrasing_intents:
  - id: findSubscribersUsingGET
    intent: List subscribers I manage
    question: Which mobile subscribers do I have access to manage?
  - id: createSubscriberUsingPOST
    intent: Create a subscriber
    question: How do I add a new subscriber to my hierarchy?
  - id: getSubscriberDetailsUsingGET
    intent: Get a subscriber's details
    question: What details are stored for a subscriber?
  - id: updateSubscriberUsingPUT
    intent: Update a subscriber
    question: How do I change a subscriber's reference number?
  - id: deleteSubscriberUsingPOST
    intent: Delete a subscriber
    question: How do I remove a subscriber from my hierarchy?
  - id: moveSubscriberUsingPOST
    intent: Move a subscriber in the hierarchy
    question: How do I move a subscriber to another group?
  - id: getSubscriberOperationsUsingGET
    intent: Check what I can do with a subscriber
    question: Which operations are available for a subscriber?
  - id: findSubscriberContractsUsingGET
    intent: List a subscriber's contracts
    question: Which contracts belong to a subscriber?
  phrasing_ops: 9
  slug: kpn-rest-subscriber-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Template Controller
  name: KPN Rest Template Controller API
  phrasing_intents:
  - id: getContractingTemplates
    intent: List contracting templates
    question: Which contracting templates exist for a group?
  - id: getContractingTemplatesById
    intent: Get a contracting template
    question: What does a specific contracting template contain?
  - id: deleteTemplateUsingPOST
    intent: Remove a contracting template
    question: How do I delete a contracting template?
  phrasing_ops: 3
  slug: kpn-rest-template-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Threshold Controller
  name: KPN Rest Threshold Controller API
  phrasing_intents:
  - id: getThresholdsUsingGET
    intent: List thresholds for the current user
    question: Which thresholds have I set up for my contracts?
  - id: createNewThresholdUsingPOST
    intent: Create a new threshold
    question: How do I add a new threshold for my contracts?
  - id: getThresholdsAvailabilityUsingGET
    intent: Check whether thresholds are available to me
    question: Do I have access to create or edit thresholds?
  - id: removeThresholdUsingPOST
    intent: Remove thresholds
    question: How do I delete thresholds I no longer need?
  - id: getThresholdUsingGET
    intent: Get a threshold with operation availability
    question: Can I see whether I can modify or delete a specific threshold?
  - id: updateThresholdUsingPOST
    intent: Modify an existing threshold
    question: Can I change the daily value of an existing threshold?
  - id: assignContractsUsingPOST
    intent: Assign contracts to a threshold
    question: How do I attach contracts to a threshold?
  - id: unassignContractsUsingPOST
    intent: Unassign contracts from a threshold
    question: How do I detach contracts from a threshold?
  phrasing_ops: 10
  slug: kpn-rest-threshold-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest Track And Trace Controller
  name: KPN Rest Track And Trace Controller API
  phrasing_intents:
  - id: getOrdersUsingGET
    intent: List track-and-trace orders
    question: Which mobile orders are still in progress?
  - id: getOrderDetailsUsingGET
    intent: Get track-and-trace order details
    question: What are the details of a specific track-and-trace order?
  - id: cancelOrderUsingPOST
    intent: Cancel a track-and-trace order
    question: How do I cancel a track-and-trace order?
  - id: getHardwareForOrderUsingGET
    intent: List hardware in a track-and-trace order
    question: Which hardware items were ordered in a track-and-trace order?
  - id: changePortingDataUsingPOST
    intent: Change port-in date or customer number
    question: Can I change the port-in date on a track-and-trace order?
  - id: getPrettyOrderDetailsUsingGET
    intent: Get formatted track-and-trace order details
    question: Can I get a nicely formatted version of a track-and-trace order?
  - id: getOverviewUsingGET
    intent: Summarize track-and-trace orders by type
    question: How many track-and-trace orders are there of each type?
  - id: getReturnedHardwareServiceRequestUsingGET
    intent: List returned-hardware service requests
    question: Which hardware return service requests are outstanding?
  phrasing_ops: 12
  slug: kpn-rest-track-and-trace-controller-api
- baseURL: https://api-prd.kpn.com/mobile/kpn/mobileservices
  baseurl_source: contract
  description: Rest User Controller
  name: KPN Rest User Controller API
  phrasing_intents:
  - id: getGripEntitiesUsingGET
    intent: List grip entities not linked to a subscriber
    question: Which grip entities are still unlinked to a subscriber?
  - id: linkSubscriberToGripIdentityUsingPOST
    intent: Link a subscriber to a grip identity
    question: How do I link a subscriber to a grip identity?
  - id: getAllRolesUsingGET
    intent: List all hierarchy roles
    question: What roles exist in the subscriber hierarchy?
  - id: getRolePrivilegesUsingGET
    intent: List the privileges of a role
    question: Which privileges does a particular role have in the subscriber hierarchy?
  - id: assignEntitiesUsingPOST
    intent: Assign managed entities to an employee
    question: How do I assign hierarchy entities to an employee?
  - id: getManagedGroupsUsingGET
    intent: List entities managed by a user
    question: Which subscriber entities does a given employee manage?
  - id: unassignEntitiesUsingPOST
    intent: Remove managed entities from an employee
    question: How do I take managed entities away from an employee?
  - id: getSubscriberUserRolesUsingGET
    intent: List roles assigned to a subscriber
    question: What roles does a given subscriber have?
  phrasing_ops: 9
  slug: kpn-rest-user-controller-api
- baseURL: https://api-prd.kpn.com/communication/tracebuzz/social-media-webcare
  baseurl_source: contract
  description: All about managing results
  name: KPN Results API
  phrasing_intents:
  - id: Result
    intent: Get social media results for a profile
    question: How do I pull social media results for a profile on a specific media?
  - id: ResultWithoutContext
    intent: Get a social media result without context
    question: Can I fetch a social media result without its surrounding context?
  - id: Reply
    intent: Reply to a social media message
    question: How do I reply to a social media message from the dashboard?
  - id: Event
    intent: Send a message event
    question: How do I mark a message as opened or closed?
  phrasing_ops: 4
  slug: kpn-results-api
- baseURL: https://api-prd.kpn.com/network/kpn/ftth-engineering
  baseurl_source: contract
  description: The Retrieve job result API from KPN — 3 operation(s) for retrieve job result.
  name: KPN Retrieve job result API
  phrasing_intents:
  - id: getJobStatusByJobId
    intent: Check the status of an FTTx job
    question: Has my fiber engineering job finished yet?
  - id: getJobResultS3ByJobId
    intent: Get a signed URL for FTTx job results
    question: Where are the results of my finished FTTx job stored?
  - id: getOutputByJsonFileNameAndExtension
    intent: Download FTTx job results
    question: How do I download the JSON results of an FTTx job?
  phrasing_ops: 3
  slug: kpn-retrieve-job-result-api
- baseURL: https://virtserver.swaggerhub.com/kpn/SimSwap-KPN/1.0.2
  baseurl_source: contract
  description: The Retrieve SIM swap date API from KPN — 1 operation(s) for retrieve sim swap date.
  name: KPN Retrieve SIM swap date API
  phrasing_intents:
  - id: retrieveSimSwapDate
    intent: Get the last SIM swap date for a line
    question: When was the SIM last swapped on a mobile line?
  phrasing_ops: 1
  slug: kpn-retrieve-sim-swap-date-api
- baseURL: https://api-prd.kpn.com/data/kpn/voiceanalytics
  baseurl_source: contract
  description: To retrieve transcritions, check the processing status with your unique **job_id**. Please do not use intervals that are shorter than 10 seconds to check status to avoid a throttle penalty.
  name: KPN Retrieve transcription API
  phrasing_intents:
  - id: getJobByJobId
    intent: Get the transcript of a finished job
    question: Where can I get the transcript of an audio file I already sent for transcription?
  phrasing_ops: 1
  slug: kpn-retrieve-transcription-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: The Routing API from KPN — 2 operation(s) for routing.
  name: KPN Routing API
  phrasing_intents:
  - id: Routingprofilesretrieval
    intent: List routing profiles
    question: Which routing profiles exist for my LoRa devices?
  - id: Routingprofilescreation
    intent: Create a routing profile
    question: How do I create a routing profile for my LoRa devices?
  - id: Routingprofileretrieval
    intent: Get a routing profile
    question: What routes does a specific routing profile contain?
  - id: Routingprofileupdate
    intent: Update a routing profile
    question: How do I change the routes on an existing routing profile?
  - id: Routingprofiledeletion
    intent: Delete a routing profile
    question: How do I remove a routing profile I no longer use?
  phrasing_ops: 5
  slug: kpn-routing-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/sms
  baseurl_source: contract
  description: The Send SMS API from KPN — 1 operation(s) for send sms.
  name: KPN Send SMS API
  phrasing_intents:
  - id: postSend
    intent: Send an SMS message
    question: How do I send a text message to a phone number with Vonage?
  phrasing_ops: 1
  slug: kpn-send-sms-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Contract access for service consumers (read-only operations)
  name: KPN Service Consumer Contracts API
  phrasing_intents:
  - id: get_contracts_sc
    intent: List service consumer contracts
    question: Which service consumer contracts exist in FIAM?
  - id: get_contract_sc
    intent: Get a service consumer contract
    question: How do I look up one service consumer contract by ID?
  phrasing_ops: 2
  slug: kpn-service-consumer-contracts-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Contract management for service providers (full CRUD operations)
  name: KPN Service Provider Contracts API
  phrasing_intents:
  - id: list_contracts_sp
    intent: List service provider contracts
    question: Which contracts has my service provider issued?
  - id: create_contract_sp
    intent: Create a service provider contract
    question: How do I grant a service consumer access to a resource?
  - id: get_contract_sp
    intent: Get a service provider contract
    question: What are the terms of a specific contract?
  - id: update_contract_sp
    intent: Update a service provider contract
    question: Can I extend the end date of an existing contract?
  - id: delete_contract_sp
    intent: Delete a service provider contract
    question: How do I revoke a contract?
  phrasing_ops: 5
  slug: kpn-service-provider-contracts-api
- baseURL: https://api-prd.kpn.com/fiam
  baseurl_source: contract
  description: Service provider view of consumer parties and their contracts
  name: KPN Service Provider Parties API
  phrasing_intents:
  - id: get_service_provider_parties
    intent: List service provider parties
    question: Which service provider parties exist in the federation?
  phrasing_ops: 1
  slug: kpn-service-provider-parties-api
- baseURL: https://api-prd.kpn.com/communication/kpn/numberverify
  baseurl_source: declared
  description: The Session API from KPN — 1 operation(s) for session.
  name: KPN Session API
  phrasing_intents:
  - id: getSessionBySessionId
    intent: Follow a device match session
    question: What does the session ID from a device match point to?
  phrasing_ops: 1
  slug: kpn-session-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedopersonal
  baseurl_source: contract
  description: The Sites API from KPN — 1 operation(s) for sites.
  name: KPN Sites API
  phrasing_intents:
  - id: postManagementSites
    intent: Create a site
    question: How do I create a new site?
  - id: getManagementSites
    intent: List my sites
    question: Which sites do I have access to?
  phrasing_ops: 2
  slug: kpn-sites-api
- baseURL: https://api-prd.kpn.com/network/kpn/ftth-engineering
  baseurl_source: contract
  description: The Start engineering job API from KPN — 2 operation(s) for start engineering job.
  name: KPN Start engineering job API
  phrasing_intents:
  - id: postStartJobS3
    intent: Request a signed URL to start an FTTx job
    question: How do I get a signed URL to upload FTTx engineering job data?
  - id: putS3urlUploadsByJsonFileNameAndExtension
    intent: Upload FTTx job input data
    question: How do I upload the input data for an FTTx engineering job?
  phrasing_ops: 2
  slug: kpn-start-engineering-job-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: The Statistics API from KPN — 2 operation(s) for statistics.
  name: KPN Statistics API
  phrasing_intents:
  - id: Framestatisticsretrieval
    intent: Get frame statistics for devices
    question: How many frames did my devices send over a period?
  - id: Healthstatisticsretrieval
    intent: Get health statistics for LoRa devices
    question: How healthy are my LoRa devices right now?
  phrasing_ops: 2
  slug: kpn-statistics-api
- baseURL: https://api-prd.kpn.com/data/lora/thingpark
  baseurl_source: contract
  description: The Subscription API from KPN — 1 operation(s) for subscription.
  name: KPN Subscription API
  phrasing_intents:
  - id: Connectivityplansretrieval
    intent: List LoRa connectivity plans
    question: What connectivity plans are available for my LoRa devices?
  phrasing_ops: 1
  slug: kpn-subscription-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The switch.configure API from KPN — 47 operation(s) for switch.configure.
  name: KPN Switch.configure API
  phrasing_intents:
  - id: getDeviceSwitchPorts
    intent: List a switch's ports
    question: Which ports are on my switch?
  - id: getDeviceSwitchPort
    intent: Get one switch port
    question: What type and VLAN is a specific switch port?
  - id: updateDeviceSwitchPort
    intent: Configure a switch port
    question: How do I set PoE on a switch port?
  - id: getDeviceSwitchRoutingInterfaces
    intent: List a switch's layer 3 interfaces
    question: What VLAN interfaces are configured on my switch?
  - id: createDeviceSwitchRoutingInterface
    intent: Create a switch VLAN interface
    question: How do I add a routed VLAN interface to a switch?
  - id: getDeviceSwitchRoutingInterface
    intent: Get a switch VLAN interface
    question: What IP and subnet does a specific switch interface have?
  - id: updateDeviceSwitchRoutingInterface
    intent: Update a switch VLAN interface
    question: How do I change the IP address of a switch VLAN interface?
  - id: deleteDeviceSwitchRoutingInterface
    intent: Delete a switch VLAN interface
    question: How do I remove a routed VLAN interface from a switch?
  phrasing_ops: 92
  slug: kpn-switch-configure-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The switch.monitor API from KPN — 9 operation(s) for switch.monitor.
  name: KPN Switch.monitor API
  phrasing_intents:
  - id: cycleDeviceSwitchPorts
    intent: Cycle ports on a switch
    question: How do I reboot a few ports on a switch?
  - id: getDeviceSwitchPortsStatuses
    intent: Get switch port status
    question: Are all the ports on my switch up?
  - id: getDeviceSwitchPortsStatusesPackets
    intent: Get switch port packet counters
    question: How many packets are each switch port sending and receiving?
  - id: getOrganizationSummarySwitchPowerHistory
    intent: Get PoE power draw history
    question: How much PoE power are all the switches in my organization drawing?
  - id: getOrganizationSwitchPortsClientsOverviewByDevice
    intent: Count clients per switch port
    question: How many devices are connected to each switch port in my organization?
  - id: getOrganizationSwitchPortsOverview
    intent: Count active switch ports by speed
    question: How many switch ports in my organization are active at each speed?
  - id: getOrganizationSwitchPortsStatusesBySwitch
    intent: List switch port status per switch
    question: What is the status of every switch port across my organization?
  - id: getOrganizationSwitchPortsTopologyDiscoveryByDevice
    intent: List switch port topology discovery
    question: Which devices are connected to each switch port in my organization?
  phrasing_ops: 9
  slug: kpn-switch-monitor-api
- baseURL: https://api-prd.kpn.com/network/kpn/servicenow
  baseurl_source: contract
  description: The Task API from KPN — 1 operation(s) for task.
  name: KPN Task API
  phrasing_intents:
  - id: task-patch
    intent: Update a ServiceNow task
    question: How do I update an existing ServiceNow task?
  phrasing_ops: 1
  slug: kpn-task-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-config-management-kpn/2.0.0
  baseurl_source: contract
  description: Team-scope webhook configuration — webhook URL and field exclusions. Overrides the organization config for all applications in your team unless an application config is set.
  name: KPN Team API
  phrasing_intents:
  - id: createTeamWebhookConfig
    intent: Create the team webhook configuration
    question: How do I set up a webhook URL for my team?
  - id: getTeamWebhookConfig
    intent: Get the team webhook URL and privacy settings
    question: Which HTTPS URL is my team's webhook pointing at?
  - id: updateTeamWebhookConfig
    intent: Update the team webhook URL and privacy settings
    question: How do I change the HTTPS URL my team's webhook posts to?
  - id: deleteTeamWebhookConfig
    intent: Delete the team webhook configuration
    question: How do I remove my team's webhook configuration?
  phrasing_ops: 4
  slug: kpn-team-api
- baseURL: https://virtserver.swaggerhub.com/kpn/webhook-signing-key-management-kpn/4.0.0
  baseurl_source: contract
  description: Signing keys at team scope. Override the organization key for all deliveries in your team unless an application key is configured.
  name: KPN Team Keys API
  phrasing_intents:
  - id: createTeamSigningKey
    intent: Create a team signing key
    question: How do I add a new signing key for my team?
  - id: listTeamSigningKeys
    intent: List team signing keys
    question: Which signing keys are active for my team?
  - id: revealTeamSigningKeySecret
    intent: Reveal the active team signing key secret
    question: What is the current team signing key secret?
  - id: activateTeamSigningKey
    intent: Activate a staged team signing key
    question: How do I activate a key I created in staged mode?
  - id: retireTeamSigningKey
    intent: Retire a team signing key
    question: How do I retire a team key so it stops being used?
  - id: deleteTeamSigningKey
    intent: Delete a retired team signing key
    question: How do I permanently delete a retired team key?
  phrasing_ops: 6
  slug: kpn-team-keys-api
- baseURL: https://api-prd.kpn.com/network/kpn/servicenow
  baseurl_source: contract
  description: The Ticket API from KPN — 3 operation(s) for ticket.
  name: KPN Ticket API
  phrasing_intents:
  - id: ticket-post
    intent: Create a new ticket
    question: How do I raise a new ticket in KPN ServiceNow Green?
  - id: ticket-patch
    intent: Update an existing ticket
    question: How do I change the status of a ticket I already raised?
  - id: ticket-get
    intent: Get an open ticket's details
    question: What does an open ticket in KPN ServiceNow Green look like?
  - id: ticket-list
    intent: List open tickets
    question: Which tickets are still open?
  - id: ticketupdates-get
    intent: List updates on tickets
    question: What updates have been recorded on my tickets?
  phrasing_ops: 5
  slug: kpn-ticket-api
- baseURL: https://api-prd.kpn.com/data/kpn/voiceanalytics
  baseurl_source: contract
  description: Uploads an audio file and start a new analytics job.
  name: KPN Upload audio API
  phrasing_intents:
  - id: postJob
    intent: Submit an audio file for transcription
    question: How do I send a voice recording so it gets transcribed into text?
  phrasing_ops: 1
  slug: kpn-upload-audio-api
- baseURL: https://virtserver.swaggerhub.com/kpn/registeredemail-registeredemail/v.1.1.1
  baseurl_source: contract
  description: The User Management API from KPN — 1 operation(s) for user management.
  name: KPN User Management API
  phrasing_intents:
  - id: postApiUser
    intent: Create an API user
    question: How do I add a new user to the API?
  phrasing_ops: 1
  slug: kpn-user-management-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/verify
  baseurl_source: contract
  description: The Verify API from KPN — 4 operation(s) for verify.
  name: KPN Verify API
  phrasing_intents:
  - id: postRoot
    intent: Send a PIN to a phone number
    question: How do I send a one-time PIN to a user's phone number?
  - id: postCheck
    intent: Check the PIN a user sent back
    question: How do I confirm the user typed the right PIN?
  - id: postSearch
    intent: Look up the status of a PIN request
    question: Has the PIN request been completed yet?
  - id: postControl
    intent: Cancel or skip a PIN request
    question: Can I cancel a PIN request that's still pending?
  phrasing_ops: 4
  slug: kpn-verify-api
- baseURL: https://api-prd.kpn.com/communication/nexmo
  baseurl_source: contract
  description: Call related resource management
  name: KPN Voice API
  phrasing_intents:
  - id: createCall
    intent: Make an outbound call
    question: How do I dial a phone number from my application?
  - id: getCalls
    intent: List my outbound calls
    question: Which outbound calls have I made?
  - id: getCall
    intent: Get details of one call
    question: What is the status of a specific call?
  - id: updateCall
    intent: Control an in-progress call
    question: Can I hang up or mute an ongoing call?
  - id: startStream
    intent: Play an audio file into a call
    question: How do I play a recorded message into a call?
  - id: stopStream
    intent: Stop playing audio into a call
    question: How do I stop a waiting music file from playing?
  - id: startTalk
    intent: Play text to speech into a call
    question: How do I speak a message to a caller over the phone?
  - id: stopTalk
    intent: Stop text to speech in a call
    question: How do I stop text to speech mid-call?
  phrasing_ops: 9
  slug: kpn-voice-api
- baseURL: https://api-prd.kpn.com/communication/apidaze/cpaas
  baseurl_source: contract
  description: The VoIP SIP API API from KPN — 3 operation(s) for voip sip api.
  name: KPN VoIP SIP API
  phrasing_intents:
  - id: getSipaccounts
    intent: List SIP accounts
    question: Which SIP accounts exist on my APIdaze account?
  - id: postSipaccounts
    intent: Create a SIP account
    question: How do I add a new VoIP user account?
  - id: getSipaccountsById
    intent: Get a SIP account
    question: What are the details of one SIP account?
  - id: putSipaccountsById
    intent: Update a SIP account
    question: How do I change the caller ID on an existing SIP account?
  - id: deleteSipaccountsById
    intent: Delete a SIP account
    question: How do I remove a SIP account?
  - id: getSipaccountsByIdStatus
    intent: Check a SIP account's status
    question: Is a SIP account registered and ready to make calls?
  phrasing_ops: 6
  slug: kpn-voip-sip-api-api
- baseURL: https://api-prd.kpn.com/communication/nexmo/sms
  baseurl_source: contract
  description: The Webhook API from KPN — 1 operation(s) for webhook.
  name: KPN Webhook API
  phrasing_intents:
  - id: postHttps:ExampleCom:webhooksInboundSms
    intent: Receive inbound SMS webhooks
    question: How does Vonage send inbound text messages to my webhook URL?
  phrasing_ops: 1
  slug: kpn-webhook-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The wireless.configure API from KPN — 37 operation(s) for wireless.configure.
  name: KPN Wireless.configure API
  phrasing_intents:
  - id: updateDeviceWirelessAlternateManagementInterfaceIpv6
    intent: Set the alternate IPv6 management address on a device
    question: How do I assign an alternate IPv6 address to a wireless access point's management interface?
  - id: getDeviceWirelessBluetoothSettings
    intent: Get a device's Bluetooth beacon settings
    question: What UUID and major/minor values are set on a device's Bluetooth beacon?
  - id: updateDeviceWirelessBluetoothSettings
    intent: Update a device's Bluetooth beacon settings
    question: How do I change the UUID a device advertises in its Bluetooth beacon?
  - id: getDeviceWirelessElectronicShelfLabel
    intent: Get a device's electronic shelf label settings
    question: What channel and enabled state does a device's electronic shelf label use?
  - id: updateDeviceWirelessElectronicShelfLabel
    intent: Update a device's electronic shelf label settings
    question: How do I turn on electronic shelf label scanning on a single access point?
  - id: getDeviceWirelessRadioSettings
    intent: Get a device's radio settings
    question: What RF profile and radio settings are configured on a device?
  - id: updateDeviceWirelessRadioSettings
    intent: Update a device's radio settings
    question: How do I set a custom 5 GHz radio profile on a single access point?
  - id: createNetworkWirelessAirMarshalRule
    intent: Create an Air Marshal rogue network rule
    question: How do I block rogue Wi-Fi networks that Air Marshal detects?
  phrasing_ops: 66
  slug: kpn-wireless-configure-api
- baseURL: https://api-prd.kpn.com/kpn/meraki
  baseurl_source: contract
  description: The wireless.monitor API from KPN — 33 operation(s) for wireless.monitor.
  name: KPN Wireless.monitor API
  phrasing_intents:
  - id: getDeviceWirelessConnectionStats
    intent: Get wireless connectivity stats for an access point
    question: How many clients are connected to a specific access point?
  - id: getDeviceWirelessLatencyStats
    intent: Get wireless latency stats for an access point
    question: What is the latency on a particular access point?
  - id: getDeviceWirelessStatus
    intent: Check the SSID status of an access point
    question: Which SSIDs are active on a given access point?
  - id: getNetworkWirelessAirMarshal
    intent: List Air Marshal scan results for a network
    question: Which rogue access points were detected on my network?
  - id: getNetworkWirelessChannelUtilizationHistory
    intent: Get AP channel utilization over time
    question: Which wireless channels are most congested on my network?
  - id: getNetworkWirelessClientCountHistory
    intent: Get wireless client counts over time
    question: How many wireless clients are on my network over time?
  - id: getNetworkWirelessClientsConnectionStats
    intent: Get client wireless connectivity stats
    question: How are my wireless clients connected across the network?
  - id: getNetworkWirelessClientsLatencyStats
    intent: Get client wireless latency stats
    question: What is the latency for each of my wireless clients?
  phrasing_ops: 33
  slug: kpn-wireless-monitor-api
- baseURL: https://api-prd.kpn.com/communication/apidaze/cpaas
  baseurl_source: contract
  description: The XML Scripting API API from KPN — 3 operation(s) for xml scripting api.
  name: KPN XML Scripting API
  phrasing_intents:
  - id: getExternalscripts
    intent: List external scripts
    question: Which external script is attached to my domain?
  - id: postExternalscripts
    intent: Attach an external script
    question: How do I point a number at my own XML script?
  - id: getExternalscriptsById
    intent: Get an external script
    question: What URL does a particular external script use?
  - id: putExternalscriptsById
    intent: Update an external script
    question: How do I change the URL of an existing external script?
  - id: deleteExternalscriptsById
    intent: Delete an external script
    question: How do I detach the external script from my domain?
  - id: getExternalscriptsTest
    intent: Test an external script
    question: Can I test my external script with a real call?
  phrasing_ops: 6
  slug: kpn-xml-scripting-api-api
- baseURL: https://virtserver.swaggerhub.com/kpn/SMS-Inbound/1.0.0
  baseurl_source: contract
  description: The Your Active Webhook API from KPN — 1 operation(s) for your active webhook.
  name: KPN Your Active Webhook API
  phrasing_intents:
  - id: postYourActiveWebhook
    intent: Receive inbound SMS on your webhook
    question: What does my webhook receive when a user texts my virtual number?
  phrasing_ops: 1
  slug: kpn-your-active-webhook-api
- baseURL: https://api-prd.kpn.com/communication/nexmo
  baseurl_source: declared
  description: Application related resource management
  name: KPN Applications API
  phrasing_intents:
  - id: createApplication
    intent: Create a messaging application
    question: How do I set up a new Vonage Messages application?
  - id: getApplications
    intent: List applications (v2)
    question: Which applications do I have in the v2 applications list?
  - id: getApplication
    intent: Get a v2 application
    question: What are the details of one application from the v2 list?
  - id: deleteApplication
    intent: Delete a v2 application
    question: How do I delete an application through the v2 endpoint?
  - id: createApplication
    intent: Create a voice application
    question: How do I create a new voice application?
  - id: getApplications
    intent: List my applications
    question: Which messaging applications have I created?
  - id: getApplication
    intent: Get a specific application
    question: How do I see the details of one application?
  - id: updateApplication
    intent: Update a legacy application
    question: How do I change an existing application's answer URL?
  phrasing_ops: 9
  slug: kpn-applications-api
- baseURL: https://api-prd.kpn.com/network/kpn/disturbance-check
  baseurl_source: declared
  description: The Default API from KPN, for default.
  name: KPN Default API
  phrasing_intents:
  - id: getAddress
    intent: Check internet technology for an address
    question: What internet technology and speeds are available at a postal code and house number?
  - id: postOffer
    intent: Get an internet offer for an address
    question: How do I get an internet offer for a postal code and house number?
  - id: getFunctionalProducts
    intent: Get wholesale access details for an address
    question: What wholesale access products are available at an address?
  - id: getCarriers
    intent: Look up carrier info per address
    question: What does the carrier information product return for a physical address?
  - id: getFpiAddresses
    intent: Get wholesale access availability for an address
    question: Which wholesale access technologies are available at a postal code and house number?
  - id: getCipAddresses
    intent: Get wholesale carrier infrastructure for an address
    question: What copper and fiber infrastructure is available at a postal code and house number?
  phrasing_ops: 6
  slug: kpn-default-api
- baseURL: https://api-prd.kpn.com/kpn/ise
  baseurl_source: declared
  description: The Endpoint Group API from KPN, for endpoint group.
  name: KPN Endpoint Group API
  phrasing_intents:
  - id: getEndpointgroup
    intent: List endpoint groups
    question: Which endpoint groups are configured in my account?
  phrasing_ops: 1
  slug: kpn-endpoint-group-api
- baseURL: https://api-prd.kpn.com/data/pollyhelp/knowledgemanagement
  baseurl_source: declared
  description: The Graph QL API from KPN, for graph ql.
  name: KPN Graph QL API
  phrasing_intents:
  - id: postGraphql
    intent: Query articles, publications and analytics
    question: How do I search articles and publications with a GraphQL query?
  phrasing_ops: 1
  slug: kpn-graph-ql-api
- baseURL: https://api-prd.kpn.com/communication/parley/secure-messenger
  baseurl_source: declared
  description: The Messages API from KPN, for messages.
  name: KPN Messages API
  phrasing_intents:
  - id: GetMessagesById
    intent: Get one message by ID
    question: How do I fetch a single message by its ID?
  - id: GetMessages
    intent: List my latest messages
    question: What are the newest 50 messages I've sent and received?
  - id: PostMessages
    intent: Send a text or image message
    question: How do I send a text message to a user?
  - id: GetMessagesByPaging
    intent: Get messages before or after a message
    question: How do I load older messages after a given message?
  phrasing_ops: 4
  slug: kpn-messages-api
- baseURL: https://api-prd.kpn.com/data/pollyhelp/knowledgemanagement
  baseurl_source: declared
  description: The Token API from KPN, for token.
  name: KPN Token API
  phrasing_intents:
  - id: getToken
    intent: Get the Polly.help token
    question: What scopes does my Polly.help token have?
  - id: postToken
    intent: Request a Polly.help token
    question: How do I get an access token for the Polly.help service?
  phrasing_ops: 2
  slug: kpn-token-api
- baseURL: https://api-prd.kpn.com/communication/weseedo/weseedodirect
  baseurl_source: declared
  description: The Users API from KPN, for users.
  name: KPN Users API
  phrasing_intents:
  - id: getApiUsers
    intent: List public users
    question: Which users are available to me?
  - id: postApiUsers
    intent: Create a user in the API
    question: How do I create a new user in the API with an email and role?
  - id: getApiUsersById
    intent: Get a user from the API
    question: What details are returned for one API user?
  - id: putApiUsersById
    intent: Replace an API user
    question: How do I overwrite an existing API user's details?
  - id: deleteApiUsersById
    intent: Delete an API user
    question: How do I delete a user from the API?
  - id: postManagementUsers
    intent: Create a user in the management API
    question: How do I create a user in the management API with a company ID?
  - id: getManagementUsers
    intent: List users in the management API
    question: Which users appear in the management users list?
  - id: getManagementUsersById
    intent: Get a user from the management API
    question: What details are returned for one management user?
  phrasing_ops: 11
  slug: kpn-users-api
artifact_total: 293
asyncapis:
- description: ''
  name: Kpn Webhooks
  slug: kpn-webhooks
collections:
- collection_type: open
  name: Apidaze Voice - VoIP Innovations
  slug: open-apidaze-voice
- collection_type: open
  name: Disturbance Check - KPN
  slug: open-kpn-disturbance-check
- collection_type: open
  name: FIAM – Eneco Data Products
  slug: open-kpn-fiam-eneco-data-products
- collection_type: open
  name: FIAM-KPN
  slug: open-kpn-fiam
- collection_type: open
  name: High-Level Design FTTx
  slug: open-kpn-high-level-design-ftth
- collection_type: open
  name: Internet Speed Check - KPN
  slug: open-kpn-internet-speed-check
- collection_type: open
  name: ISE - KPN
  slug: open-kpn-ise
- collection_type: open
  name: LoRa Device Management - KPN
  slug: open-kpn-lora-device-management
- collection_type: open
  name: Match - KPN
  slug: open-kpn-match
- collection_type: open
  name: MobileServicesManagement-KPN
  slug: open-kpn-mobile-services-management
- collection_type: open
  name: Number Verify - KPN
  slug: open-kpn-number-verify
- collection_type: open
  name: KPN SD-LAN SD-WAN Network View API
  slug: open-kpn-sd-lan-sd-wan-network-view
- collection_type: open
  name: ServiceNow Customer Connect
  slug: open-kpn-servicenow-connect
- collection_type: open
  name: SIM Swap
  slug: open-kpn-sim-swap
- collection_type: open
  name: Inbound SMS - KPN
  slug: open-kpn-sms-inbound
- collection_type: open
  name: TV Guide - KPN
  slug: open-kpn-tv-guide
- collection_type: open
  name: Webhook Privacy Configuration - KPN
  slug: open-kpn-webhook-privacy-config-manager
- collection_type: open
  name: Webhook Signing Keys - KPN
  slug: open-kpn-webhook-signing-keys
- collection_type: open
  name: Wholesale Broadband Access
  slug: open-kpn-wholesale-broadband-access-fpi-cip
- collection_type: open
  name: WBA APIs
  slug: open-kpn-wholesale-wba
- collection_type: open
  name: Chat and Messaging - Parley
  slug: open-parley-secure-messenger
- collection_type: open
  name: Knowledge Management – Polly.help
  slug: open-pollyhelp-knowledge-management
- collection_type: open
  name: Registered E-mail - Registered E-mail
  slug: open-registered-email
- collection_type: open
  name: SocialMediaWebcare - Tracebuzz
  slug: open-tracebuzz-social-media-webcare
- collection_type: open
  name: Messages - Vonage
  slug: open-vonage-messages
- collection_type: open
  name: Number Insight - Vonage
  slug: open-vonage-number-insight
- collection_type: open
  name: Phone Numbers - Vonage
  slug: open-vonage-phone-numbers
- collection_type: open
  name: SMS-Vonage
  slug: open-vonage-sms
- collection_type: open
  name: Verify-Vonage
  slug: open-vonage-verify
- collection_type: open
  name: Voice-Vonage
  slug: open-vonage-voice
- collection_type: open
  name: WeSeeDo Direct - WeSeeDo
  slug: open-weseedo-direct
- collection_type: open
  name: WeSeeDo Personal - WeSeeDo
  slug: open-weseedo-personal
- collection_type: open
  name: Speech To Text - Xdroid
  slug: open-xdroid-speech-to-text
common:
- group: agent
  href: https://artifacts.apis.io/kpn/agentic-access/kpn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kpn-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kpn/finops/kpn-finops.yml
  title: ''
  type: FinOps
  url: finops/kpn-finops.yml
- group: design
  href: https://artifacts.apis.io/kpn/rules/kpn-rules.yml
  title: ''
  type: Spectral
  url: rules/kpn-rules.yml
- group: design
  href: https://artifacts.apis.io/kpn/json-ld/kpn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kpn-context.jsonld
- group: design
  href: https://artifacts.apis.io/kpn/vocabulary/kpn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kpn-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/kpn/hosts/kpn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kpn-hosts.yml
- group: build
  href: https://artifacts.apis.io/kpn/integrations/kpn-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kpn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kpn/vendors/kpn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kpn-vendors.yml
- group: build
  href: https://artifacts.apis.io/kpn/packages/kpn-packages.yml
  title: ''
  type: SDKs
  url: packages/kpn-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.kpn.com/products/kpn-sms-api
- group: commercial
  href: https://artifacts.apis.io/kpn/plans/kpn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kpn-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kpn/capabilities/kpn-capability-edges.yml
  title: KPN Business Capability Map
  type: CapabilityMap
  url: capabilities/kpn-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-number-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-number-verify-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-sim-swap-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-sim-swap-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-sim-swap-check.md
  title: ''
  type: AgentSkill
  url: skills/kpn-sim-swap-check.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-match-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-match-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-sms-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-send-sms.md
  title: ''
  type: AgentSkill
  url: skills/kpn-send-sms.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-sms-inbound-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-sms-inbound-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-mobile-services-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-mobile-services-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-fiam-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-fiam-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-fiam-eneco-data-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-fiam-eneco-data-products-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-disturbance-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-disturbance-check-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-address-service-check.md
  title: ''
  type: AgentSkill
  url: skills/kpn-address-service-check.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-internet-speed-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-internet-speed-check-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-high-level-design-ftth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-high-level-design-ftth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-lora-device-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-lora-device-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-lora-device-onboarding.md
  title: ''
  type: AgentSkill
  url: skills/kpn-lora-device-onboarding.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-sd-lan-sd-wan-network-view-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-sd-lan-sd-wan-network-view-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-servicenow-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-servicenow-connect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-servicenow-ticket.md
  title: ''
  type: AgentSkill
  url: skills/kpn-servicenow-ticket.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-ise-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-ise-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-tv-guide-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-tv-guide-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-webhook-signing-keys-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-webhook-signing-keys-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-rotate-webhook-signing-key.md
  title: ''
  type: AgentSkill
  url: skills/kpn-rotate-webhook-signing-key.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-webhook-privacy-config-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-webhook-privacy-config-manager-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kpn/skills/kpn-configure-webhook-privacy.md
  title: ''
  type: AgentSkill
  url: skills/kpn-configure-webhook-privacy.md
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-wholesale-wba-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-wholesale-wba-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-wholesale-broadband-access-fpi-cip-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-wholesale-broadband-access-fpi-cip-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-pollyhelp-knowledge-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-pollyhelp-knowledge-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-xdroid-speech-to-text-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-xdroid-speech-to-text-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-parley-secure-messenger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-parley-secure-messenger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-tracebuzz-social-media-webcare-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-tracebuzz-social-media-webcare-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-weseedo-direct-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-weseedo-direct-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-weseedo-personal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-weseedo-personal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-messages-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-messages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-voice-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-phone-numbers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-phone-numbers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-number-insight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-number-insight-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-vonage-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-vonage-verify-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-apidaze-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-apidaze-voice-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kpn/overlays/kpn-registered-email-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kpn-registered-email-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kpn/security/kpn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kpn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kpn/security/kpn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kpn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kpn/authentication/kpn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kpn-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kpn.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kpn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kpn.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.kpn.com/page/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.kpn.com/dashboard/register
- group: start
  title: ''
  type: Login
  url: https://developer.kpn.com/dashboard/login
- group: other
  title: ''
  type: Products
  url: https://developer.kpn.com/products
- group: learn
  title: ''
  type: Tutorials
  url: https://developer.kpn.com/tutorials
- group: company
  title: ''
  type: Blog
  url: https://developer.kpn.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.kpn.com/status
- group: operate
  title: ''
  type: Support
  url: https://developer.kpn.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.kpn.com/page/legal
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://developer.kpn.com/page/responsible-disclosure
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kpndeveloper
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kpn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kpn
- group: other
  title: ''
  type: Wholesale
  url: https://www.kpn-wholesale.com/
- group: other
  title: ''
  type: Standard
  url: https://github.com/camaraproject/
- group: other
  title: ''
  type: Standard
  url: https://coin.nl/camara
- group: build
  href: https://artifacts.apis.io/kpn/packages/kpn-packages.yml
  title: ''
  type: Packages
  url: packages/kpn-packages.yml
- group: agent
  href: https://artifacts.apis.io/kpn/well-known/kpn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kpn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kpn/well-known/kpn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kpn-security.txt
- group: auth
  title: ''
  type: Security
  url: https://developer.kpn.com/page/responsible-disclosure
- group: agent
  href: https://artifacts.apis.io/kpn/mcp/kpn-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kpn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kpn/llms/kpn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kpn-llms.txt
- group: design
  href: https://artifacts.apis.io/kpn/conformance/kpn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kpn-conformance.yml
- group: design
  href: https://artifacts.apis.io/kpn/errors/kpn-problem-types.yml
  title: KPN HTTP error catalog
  type: ErrorCatalog
  url: errors/kpn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kpn/errors/kpn-sms-error-codes.yml
  title: KPN SMS delivery failure codes
  type: ErrorCatalog
  url: errors/kpn-sms-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kpn/lifecycle/kpn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kpn-lifecycle.yml
- group: operate
  title: Sunset response header (RFC 8594)
  type: Deprecation
  url: https://developer.kpn.com/documentation-response-headers
- group: design
  href: https://artifacts.apis.io/kpn/conventions/kpn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kpn-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kpn/rate-limits/kpn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kpn-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/kpn/changelog/kpn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kpn-changelog.yml
- group: start
  href: https://artifacts.apis.io/kpn/sandbox/kpn-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kpn-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kpn/data-model/kpn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kpn-data-model.yml
- group: design
  href: https://artifacts.apis.io/kpn/asyncapi/kpn-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kpn-webhooks.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kpn.com/algemeen/missie-en-privacy-statement/privacy-statement.htm
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.kpn.com/algemeen/cookies.htm
- group: commercial
  href: https://artifacts.apis.io/kpn/terms/kpn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kpn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kpn/privacy/kpn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kpn-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/kpn/deprecation/kpn-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/kpn-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/kpn/eligibility/kpn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kpn-eligibility.yml
coverage:
  checked: '2026-12-09'
  detail: Developer portal at https://developer.kpn.com loads via JavaScript and provides no downloadable spec.
  evidence:
  - status: 200
    url: https://developer.kpn.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-25'
description: 'Koninklijke KPN N.V. is the incumbent telecommunications and IT provider of the Netherlands, operating the country''s national fixed (copper and fibre) and mobile networks and selling telephony, broadband, television, IoT connectivity and managed IT services to consumers, businesses and — through KPN Wholesale — to other operators. In the telecom API value chain KPN sits on the network-operator side, but it is a conspicuous exception to the carrier norm: rather than routing developers exclusively through aggregators, KPN runs a genuine self-serve developer portal at developer.kpn.com where anyone can register a free account, get a client ID and secret, test in a sandbox at no cost, and see per-transaction pricing, then upgrade to production via a KRN company number or an iDIN identity check. Thirty-four OpenAPI/Swagger definitions are published anonymously downloadable under KPN''s public SwaggerHub organisation, all fronted by an Apigee-style gateway at api-prd.kpn.com with
  OAuth 2.0 client-credentials. KPN is listed in the official CAMARA landscape as an operator and, with Odido and Vodafone under the COIN association and GSMA Open Gateway, launched CAMARA-standard fraud-prevention APIs for the Dutch market in October 2025; its SIM Swap definition points explicitly at github.com/camaraproject as its product documentation. KPN is not an Aduna shareholder and does not reach developers through that JV. Notably, KPN also resells Vonage and Apidaze CPaaS products through its own portal — the aggregator layer appearing inside the carrier''s own catalogue rather than the other way round.'
finops:
- has_sources: true
  method: derived
  name: KPN Finops
  primary_unit: sms
  service_category: ''
  slug: kpn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessTokenParams
  property_count: 5
  slug: kpn-access-token-params
- name: AccessToken
  property_count: 3
  slug: kpn-access-token
- name: ActivationResponse
  property_count: 2
  slug: kpn-activation-req
- name: ActivationRequest
  property_count: 1
  slug: kpn-activation-resp
- name: AppWebhookConfigRequest
  property_count: 2
  slug: kpn-app-webhook-config-request
- name: AuthorizationRequest
  property_count: 8
  slug: kpn-authorization-request
- name: AuthorizationResponse
  property_count: 6
  slug: kpn-authorization-response
- name: BasketChange
  property_count: 10
  slug: kpn-basket-change
- name: BasketSnapshot
  property_count: 4
  slug: kpn-basket-snapshot
- name: BlockSimRequest
  property_count: 2
  slug: kpn-block-sim-request
- name: carriervendor-cip-schema
  property_count: 0
  slug: kpn-carriervendor-cip-schema
- name: carriervendor-fpi-schema
  property_count: 0
  slug: kpn-carriervendor-fpi-schema
- name: ChangeBillingPeriodRequestParams
  property_count: 2
  slug: kpn-change-billing-period-request-params
- name: commentcode-schema_2
  property_count: 0
  slug: kpn-commentcode-schema-2
- name: ConnectivityPlan
  property_count: 6
  slug: kpn-connectivity-plan
- name: ContractDetails
  property_count: 30
  slug: kpn-contract-details
- name: ContractItem
  property_count: 7
  slug: kpn-contract-item
- name: Contract
  property_count: 10
  slug: kpn-contract
- name: ContractValidationRequest
  property_count: 6
  slug: kpn-contract-validation-request
- name: ContractValidationResponse
  property_count: 1
  slug: kpn-contract-validation-response
- name: copperinfo-schema_2
  property_count: 4
  slug: kpn-copperinfo-schema-2
- name: copperinfo-schema
  property_count: 4
  slug: kpn-copperinfo-schema
- name: CreateCostCenterRequestParams
  property_count: 3
  slug: kpn-create-cost-center-request-params
- name: CreateSimSwapDate
  property_count: 1
  slug: kpn-create-sim-swap-date
- name: CreateSubscriberRequestParams
  property_count: 4
  slug: kpn-create-subscriber-request-params
- name: DataspaceInfo
  property_count: 4
  slug: kpn-dataspace-info
- name: DeliveryAddressRequest
  property_count: 11
  slug: kpn-delivery-address-request
- name: DeliveryAddressRequest
  property_count: 11
  slug: kpn-delivery-address-request1
- name: DeliveryAddress
  property_count: 12
  slug: kpn-delivery-address
- name: DeliveryReceipt
  property_count: 9
  slug: kpn-delivery-receipt
- name: DemoResponseDtoOfDemoConsumersResponse
  property_count: 1
  slug: kpn-demo-response-dto-of-demo-consumers-response
- name: DeviceAlarm
  property_count: 16
  slug: kpn-device-alarm
- name: DeviceHealthStatistics
  property_count: 4
  slug: kpn-device-health-statistics
- name: DeviceProfile
  property_count: 3
  slug: kpn-device-profile
- name: Device
  property_count: 28
  slug: kpn-device
- name: EditRolesRequest
  property_count: 2
  slug: kpn-edit-roles-request
- name: fiberinfo-schema
  property_count: 3
  slug: kpn-fiberinfo-schema
- name: fields_digits
  property_count: 0
  slug: kpn-fields-digits
- name: The UUID of the call leg that the event relates to
  property_count: 0
  slug: kpn-fields-uuid
- name: FrameStatistics
  property_count: 15
  slug: kpn-frame-statistics
- name: GetAttachment200Response
  property_count: 3
  slug: kpn-get-attachment200-response
- name: GetTicketUpdates200Response
  property_count: 0
  slug: kpn-get-ticket-updates200-response
- name: GetTicket200Response
  property_count: 1
  slug: kpn-get-ticket200-response
- name: graphql
  property_count: 2
  slug: kpn-graphql-payload
- name: GripEntity
  property_count: 10
  slug: kpn-grip-entity
- name: HardwareEnrollmentRequest
  property_count: 2
  slug: kpn-hardware-enrollment-request
- name: HierarchyItemDetails
  property_count: 6
  slug: kpn-hierarchy-item-details
- name: HierarchyItemOperationsAvailability
  property_count: 6
  slug: kpn-hierarchy-item-operations-availability
- name: HierarchyOperationsAvailability
  property_count: 5
  slug: kpn-hierarchy-operations-availability
- name: HSMGroup
  property_count: 2
  slug: kpn-hsmgroup
- name: InboundMessage
  property_count: 15
  slug: kpn-inbound-message
- name: InboundSms
  property_count: 6
  slug: kpn-inbound-sms
- name: InsightsResponseNotify
  property_count: 2
  slug: kpn-insights-response-notify
- name: InsightsResponse
  property_count: 2
  slug: kpn-insights-response
- name: jobResult
  property_count: 26
  slug: kpn-job-result
- name: Job
  property_count: 30
  slug: kpn-job
- name: jobStatus
  property_count: 1
  slug: kpn-job-status
- name: LinkSubscriberToGripRequestParams
  property_count: 8
  slug: kpn-link-subscriber-to-grip-request-params
- name: MeetingResponse
  property_count: 2
  slug: kpn-meeting-response
- name: MoveContractRequest
  property_count: 5
  slug: kpn-move-contract-request
- name: MoveGroupsParams
  property_count: 4
  slug: kpn-move-groups-params
- name: Application creation request
  property_count: 3
  slug: kpn-new-application
- name: NewContract
  property_count: 8
  slug: kpn-new-contract
- name: NewTicket
  property_count: 11
  slug: kpn-new-ticket
- name: NewTicket200Response
  property_count: 5
  slug: kpn-new-ticket200-response
- name: niResponseAsync
  property_count: 5
  slug: kpn-ni-response-async
- name: niResponseBasic
  property_count: 9
  slug: kpn-ni-response-basic
- name: OperationAvailability
  property_count: 3
  slug: kpn-operation-availability
- name: OperationAvailability
  property_count: 3
  slug: kpn-operation-availability1
- name: OperationsAvailability
  property_count: 10
  slug: kpn-operations-availability
- name: OrderConfirmation
  property_count: 1
  slug: kpn-order-confirmation
- name: OrderDetails1
  property_count: 40
  slug: kpn-order-details1
- name: OrderSummary
  property_count: 6
  slug: kpn-order-summary
- name: OrgWebhookConfigResponse
  property_count: 6
  slug: kpn-org-webhook-config-response
- name: OrgWebhookConfigUpdate
  property_count: 1
  slug: kpn-org-webhook-config-update
- name: Paged_Contract
  property_count: 5
  slug: kpn-paged-contract
- name: Paged_Party
  property_count: 5
  slug: kpn-paged-party
- name: PagedResult_ContractForOperation_
  property_count: 2
  slug: kpn-paged-result-contract-for-operation
- name: PagedResult_Contract_
  property_count: 2
  slug: kpn-paged-result-contract
- name: PagedResult_Invoice_
  property_count: 2
  slug: kpn-paged-result-invoice
- name: PagedResult_Order_
  property_count: 2
  slug: kpn-paged-result-order
- name: PagedResult_Product_1
  property_count: 2
  slug: kpn-paged-result-product-1
- name: PagedResult_ReturnedHardwareServiceRequests_
  property_count: 2
  slug: kpn-paged-result-returned-hardware-service-requests
- name: PagedResult_Role_
  property_count: 2
  slug: kpn-paged-result-role
- name: PagedResult_ServiceRequest_
  property_count: 2
  slug: kpn-paged-result-service-request
- name: PagedResult_Subscriber_
  property_count: 2
  slug: kpn-paged-result-subscriber
- name: PagedResult_Template_
  property_count: 2
  slug: kpn-paged-result-template
- name: PagedResult_VirtualHierarchyItem_
  property_count: 2
  slug: kpn-paged-result-virtual-hierarchy-item
- name: Paged_ServiceConsumerParty
  property_count: 5
  slug: kpn-paged-service-consumer-party
- name: Party
  property_count: 11
  slug: kpn-party
- name: PollingResponse
  property_count: 5
  slug: kpn-polling-response
- name: PortingOutRequest
  property_count: 3
  slug: kpn-porting-out-request
- name: PrettyOrderDetails
  property_count: 35
  slug: kpn-pretty-order-details
- name: ProductTreeItem
  property_count: 12
  slug: kpn-product-tree-item
- name: RegisterWebhookResponse
  property_count: 1
  slug: kpn-register-webhook-response
- name: ReplaceSimRequest
  property_count: 7
  slug: kpn-replace-sim-request
- name: ReturnHardwareRequest
  property_count: 6
  slug: kpn-return-hardware-request
- name: RoutingProfile
  property_count: 8
  slug: kpn-routing-profile
- name: SendSMSResponse
  property_count: 2
  slug: kpn-send-smsresponse
- name: SeparateFixedMobileRequest
  property_count: 2
  slug: kpn-separate-fixed-mobile-request
- name: ServiceRequestDetails
  property_count: 23
  slug: kpn-service-request-details
- name: SetDemoConsentRequest
  property_count: 2
  slug: kpn-set-demo-consent-request
- name: signedInputUrl
  property_count: 1
  slug: kpn-signed-input-url
- name: signedOutputUrl
  property_count: 1
  slug: kpn-signed-output-url
- name: SigningKeyCreateRequest
  property_count: 3
  slug: kpn-signing-key-create-request
- name: SigningKeyResponse
  property_count: 4
  slug: kpn-signing-key-response
- name: SigningKeyRevealResponse
  property_count: 5
  slug: kpn-signing-key-reveal-response
- name: SimSwapInfo
  property_count: 1
  slug: kpn-sim-swap-info
- name: SIPAccountResponse
  property_count: 0
  slug: kpn-sipaccount-response
- name: SubscriberDetails
  property_count: 16
  slug: kpn-subscriber-details
- name: SubscriberOperationsAvailability
  property_count: 4
  slug: kpn-subscriber-operations-availability
- name: TeamWebhookConfigRequest
  property_count: 2
  slug: kpn-team-webhook-config-request
- name: TemplateDetailsWithLocations
  property_count: 6
  slug: kpn-template-details-with-locations
- name: TemplateOverview
  property_count: 4
  slug: kpn-template-overview
- name: TerminateContractRequest
  property_count: 3
  slug: kpn-terminate-contract-request
- name: TerminationFee
  property_count: 1
  slug: kpn-termination-fee
- name: ThresholdDetails
  property_count: 3
  slug: kpn-threshold-details
- name: ThresholdRequestParams
  property_count: 3
  slug: kpn-threshold-request-params
- name: Threshold
  property_count: 4
  slug: kpn-threshold
- name: TokenResponse
  property_count: 3
  slug: kpn-token-response
- name: UnassignContractsFromThresholdRequestParams
  property_count: 1
  slug: kpn-unassign-contracts-from-threshold-request-params
- name: UnblockSimRequest
  property_count: 2
  slug: kpn-unblock-sim-request
- name: UpdateContract
  property_count: 8
  slug: kpn-update-contract
- name: UpdateTask
  property_count: 10
  slug: kpn-update-task
- name: UpdateTicket
  property_count: 7
  slug: kpn-update-ticket
- name: UpdateTicket200Response
  property_count: 5
  slug: kpn-update-ticket200-response
- name: UsagesResponse
  property_count: 3
  slug: kpn-usages-response
- name: Users_GetResponse
  property_count: 2
  slug: kpn-users-get-response
- name: Users_GetUserByIdResponse
  property_count: 2
  slug: kpn-users-get-user-by-id-response
- name: Users_POSTPUTResponse
  property_count: 2
  slug: kpn-users-postputresponse
- name: VerifyCheckResponse
  property_count: 3
  slug: kpn-verify-check-response
- name: VerifyControlResponse
  property_count: 4
  slug: kpn-verify-control-response
- name: VerifyRequestResponse
  property_count: 3
  slug: kpn-verify-request-response
- name: VerifySearchResponse
  property_count: 11
  slug: kpn-verify-search-response
- name: VirtualHierarchyItem
  property_count: 11
  slug: kpn-virtual-hierarchy-item
- name: voiceNames
  property_count: 0
  slug: kpn-voice-names
- name: WebhookConfigResponse
  property_count: 6
  slug: kpn-webhook-config-response
- name: XMLScriptingResponse
  property_count: 0
  slug: kpn-xmlscripting-response
jsonld:
- class_count: 120
  name: Kpn Context
  property_count: 283
  slug: kpn-context
layout: provider
modified: '2026-07-25'
name: KPN
nav: Providers
network: true
overview: 'KPN publishes 34 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Account API, Activation API, Alarm API, and 100 more. Tagged areas include Telecommunications, Netherlands, Mobile Network Operator, Broadband, and Network APIs.


  The KPN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KPN''s developer surface includes pricing, authentication, documentation, getting-started guide, signup flow, engineering blog, support, and 91 more developer resources.'
plans:
- name: KPN Plans Pricing
  plan_count: 2
  slug: kpn-plans-pricing
- name: KPN Price Estimates
  plan_count: 0
  slug: kpn-price-estimates
random_paper: 9
rate_limits:
- limit_count: 3
  name: KPN Rate Limits
  slug: kpn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: KPN API Rules
  rule_count: 67
  severity_counts:
    error: 40
    hint: 0
    info: 8
    warn: 19
  slug: kpn-rules
scopes:
- name: KPN Scopes
  scope_count: 0
  slug: kpn-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.02
      facet: regulatory
      mean: 20.4
      score: 47.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.16
  coverage:
    artifact_dirs: 45
    catalog_earned: 83.8
    catalog_earned_first_party: 20.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 80.7
    discoverability: 62.5
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 99
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kpn/kpn-2026-08-07T171335.png
security:
- kind: authentication
  name: KPN Authentication
  slug: kpn-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: KPN Domain Security
  slug: kpn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: KPN Vulnerability Disclosure
  slug: kpn-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: check-broadband-service-and-disturbances-at-a-dutch-address
  slug: kpn-address-service-check
  url: https://artifacts.apis.io/kpn/skills/kpn-address-service-check.md
- name: configure-webhook-delivery-url-and-payload-privacy-per-applicati
  slug: kpn-configure-webhook-privacy
  url: https://artifacts.apis.io/kpn/skills/kpn-configure-webhook-privacy.md
- name: onboard-and-monitor-a-lorawan-device-on-the-kpn-lora-network
  slug: kpn-lora-device-onboarding
  url: https://artifacts.apis.io/kpn/skills/kpn-lora-device-onboarding.md
- name: rotate-a-kpn-webhook-signing-key-without-missing-a-delivery
  slug: kpn-rotate-webhook-signing-key
  url: https://artifacts.apis.io/kpn/skills/kpn-rotate-webhook-signing-key.md
- name: send-an-sms-over-the-kpn-network-and-handle-the-delivery-report
  slug: kpn-send-sms
  url: https://artifacts.apis.io/kpn/skills/kpn-send-sms.md
- name: raise-and-track-a-kpn-service-ticket-from-your-own-itsm
  slug: kpn-servicenow-ticket
  url: https://artifacts.apis.io/kpn/skills/kpn-servicenow-ticket.md
- name: check-for-a-recent-sim-swap-before-a-high-risk-action-camara
  slug: kpn-sim-swap-check
  url: https://artifacts.apis.io/kpn/skills/kpn-sim-swap-check.md
slug: kpn
tags:
- Telecommunications
- Netherlands
- Mobile Network Operator
- Broadband
- Network APIs
- CAMARA
- Open Gateway
- SIM Swap
- Identity Verification
- Messaging
- SMS
- Voice
- IoT
- LoRaWAN
- Fiber
- Wholesale
- 5G
- Europe
website: https://www.kpn.com/
---
