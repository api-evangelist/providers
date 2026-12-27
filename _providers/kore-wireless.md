---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: KORE Wireless Agentic Access
  operation_count: 117
  slug: kore-wireless-agentic-access
  summary_line: 117 operations · 46 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: Account details of customer
  name: KORE Wireless Account API
  phrasing_intents:
  - id: GetAccountsByEmail
    intent: Find accounts by admin email
    question: Which accounts are registered to a given admin email?
  - id: getCostCenterByAccountId
    intent: List cost centers for an account
    question: What cost centers are set up on my account?
  - id: postV1AccountsByAccountIdCostCenters
    intent: Create a cost center
    question: How do I add a new cost center to an account?
  - id: putV1AccountsByAccountIdCostCenters
    intent: Update an existing cost center
    question: How do I rename an existing cost center on my account?
  phrasing_ops: 4
  slug: kore-wireless-account-api
- baseURL: https://iam.api.korewireless.com
  baseurl_source: contract
  description: The Accounts API from KORE Wireless — 2 operation(s) for accounts.
  name: KORE Wireless Accounts API
  phrasing_intents:
  - id: fetchAccountMappings
    intent: Get platform mappings for an account
    question: Which platform account mappings exist for my account and its children?
  - id: createChild
    intent: Create a child account
    question: How do I create a child account under an existing account?
  - id: fetchAllAccounts
    intent: Get an account and its child accounts
    question: What information is held for an account and its child accounts?
  phrasing_ops: 3
  slug: kore-wireless-accounts-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: API to manage activation profile related activities for a given account . <br> For more details please go to our help desk article [here](https://helpdesk.korewireless.com/hc/en-us/articles/3600501444
  name: KORE Wireless Activation Profiles API
  phrasing_intents:
  - id: getActivationProfileByAccountId
    intent: List activation profiles for an account
    question: Which activation profiles are configured for my account?
  - id: getActivationProfileByActivationProfileId
    intent: Get one activation profile
    question: What are the settings of a specific activation profile?
  phrasing_ops: 2
  slug: kore-wireless-activation-profiles-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: APIs that provides alerts on subscribed events
  name: KORE Wireless Alerting API
  phrasing_intents:
  - id: getEventsByAccountId
    intent: List connectivity events
    question: What connectivity events have happened on my account?
  - id: getRulesByAccountId
    intent: List alert rules
    question: Which alert rules are configured on my account?
  - id: createRule
    intent: Create a non-usage alert rule
    question: How do I get alerted when a device stops using data for a while?
  - id: updateRuleByRuleId
    intent: Update an existing alert rule
    question: Can I change the conditions of a rule I already created?
  - id: getV1AccountsByAccountIdAlerts
    intent: List alert history for an account
    question: What alerts has my account received in the last 15 days?
  - id: getV1AccountsByAccountIdAlertsByAlertId
    intent: Get one alert by ID
    question: What happened in a specific alert I received?
  - id: getV1AccountsByAccountIdActions
    intent: List supported alert actions
    question: Which actions can I choose when setting up an alert rule?
  phrasing_ops: 7
  slug: kore-wireless-alerting-api
- baseURL: https://api.korewireless.com/api-services
  baseurl_source: contract
  description: The Auth API from KORE Wireless — 1 operation(s) for auth.
  name: KORE Wireless Auth API
  phrasing_intents:
  - id: postV1AuthToken
    intent: Request an authentication token
    question: How do I get an access token for the Kore Wireless API?
  - id: optionsV1AuthToken
    intent: Describe the auth token endpoint
    question: What does the auth token endpoint accept and return?
  phrasing_ops: 2
  slug: kore-wireless-auth-api
- baseURL: https://client.api.korewireless.com
  baseurl_source: contract
  description: These APIs enable users to perform various operations, including creating, retrieving, updating, and deleting client information. Through these APIs, users can interact with a wide range of client dat
  name: KORE Wireless Clients API
  phrasing_intents:
  - id: listClient
    intent: List active API clients
    question: Which API clients have been created in my account?
  - id: createClient
    intent: Create an API client
    question: How do I create a new API client for my account?
  - id: getClient
    intent: Get an API client's details
    question: What scopes and lock status does a specific API client have?
  phrasing_ops: 3
  slug: kore-wireless-clients-api
- baseURL: https://programmable-wireless.api.korewireless.com
  baseurl_source: contract
  description: The Commands Resource API from KORE Wireless — 2 operation(s) for commands resource.
  name: KORE Wireless Commands Resource API
  phrasing_intents:
  - id: listCommands
    intent: List commands sent to SIMs
    question: Which commands have been sent to a particular SIM?
  - id: sendCommand
    intent: Send a command to a SIM
    question: How do I send a text message to a SIM over SMS?
  - id: getCommand
    intent: Get a command sent to a SIM
    question: What is the status of a specific command I sent to a SIM?
  - id: deleteCommand
    intent: Delete a command from a SIM
    question: Can I delete a command I sent to a SIM?
  phrasing_ops: 4
  slug: kore-wireless-commands-resource-api
- baseURL: https://programmable-wireless.api.korewireless.com
  baseurl_source: contract
  description: The DataSessions Resource API from KORE Wireless — 1 operation(s) for datasessions resource.
  name: KORE Wireless DataSessions Resource API
  phrasing_intents:
  - id: getDataSession
    intent: List data usage records for a SIM
    question: How much data has a particular SIM used?
  phrasing_ops: 1
  slug: kore-wireless-datasessions-resource-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: The Diagnostics API from KORE Wireless — 2 operation(s) for diagnostics.
  name: KORE Wireless Diagnostics API
  phrasing_intents:
  - id: getDiagnosticsRequestStatusByAccountId
    intent: List diagnostic requests for an account
    question: What diagnostic requests have been made for my account?
  - id: CreateDiagnosticRequest
    intent: Start a diagnostic request for an account
    question: How do I start a network diagnostic for my account?
  - id: getRequestStatusByDiagnosticsRequestId
    intent: Get a diagnostic request's status
    question: Has my diagnostic request finished yet?
  phrasing_ops: 3
  slug: kore-wireless-diagnostics-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: Retrieve details about the eligibility of a given account
  name: KORE Wireless Eligibility API
  phrasing_intents:
  - id: getPlanByAccountId
    intent: List eligible plans for an account
    question: Which mobile plans are eligible for my account?
  - id: getPlanTypeByAccountId
    intent: List plan types for an account
    question: What plan types does my account support?
  - id: getPlanByPlanId
    intent: Get a plan by its ID
    question: How do I look up one plan by its plan ID?
  - id: getServiceTypeByAccountId
    intent: List service types for an account
    question: Which service types are eligible for my account?
  - id: getServiceTypeByServiceTypeId
    intent: Get a service type by its ID
    question: How do I look up one service type by its ID?
  - id: getFeatureByAccountId
    intent: List features for an account
    question: What features are available to my account?
  - id: getFeatureByFeatureId
    intent: Get a feature by its ID
    question: How do I look up one feature by its ID?
  phrasing_ops: 7
  slug: kore-wireless-eligibility-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: API to manage eSIM Switch related activities for a given account <br> Refer to the <a href="https://korewireless.service-now.com/csm?sys_kb_id=ec87a82f976ee110d038301e6253afa3&id=kb_article_view&syspa
  name: KORE Wireless eSIM Profile Management API
  phrasing_intents:
  - id: getV1AccountsByAccountIdEsimProfileSwitchRequestsByEsimProfileSwitchRequestId
    intent: Get an eSIM profile switch request
    question: What is the status of a specific eSIM profile switch request?
  - id: getV1AccountsByAccountIdEsimProfileSwitchRequests
    intent: List eSIM profile switch requests
    question: Which eSIM profile switch requests have I made?
  - id: postV1AccountsByAccountIdEsimProfileSwitchRequests
    intent: Switch an eSIM to a new profile
    question: How do I switch an eSIM to a new carrier profile?
  - id: postV1AccountsByAccountIdEsimProfileSwitchRequestsRetry
    intent: Retry a failed eSIM profile switch
    question: How do I retry a profile switch that failed?
  - id: postV1AccountsByAccountIdEsimProfileEnableRequests
    intent: Enable an eSIM profile
    question: How do I enable a profile on an eSIM?
  - id: postV1AccountsByAccountIdEsimProfileDownloadRequests
    intent: Download a profile to an eSIM
    question: How do I download a new profile to an eSIM?
  - id: postV1AccountsByAccountIdEsimProfileDeleteRequests
    intent: Delete an eSIM profile
    question: How do I delete a profile from an eSIM?
  - id: postV1AccountsByAccountIdEsimProfileSwitchRequestsCancel
    intent: Cancel an eSIM profile switch request
    question: How do I cancel a profile switch request?
  phrasing_ops: 9
  slug: kore-wireless-esim-profile-management-api
- baseURL: https://client.api.korewireless.com
  baseurl_source: contract
  description: ping health service
  name: KORE Wireless Health API
  phrasing_intents:
  - id: getPingStatus
    intent: Check the API gateway connection status
    question: Is the API gateway up and reachable right now?
  phrasing_ops: 1
  slug: kore-wireless-health-api
- baseURL: https://api.korewireless.com/sms
  baseurl_source: contract
  description: API to send message to the SIMs about any software upgrade/similar things.
  name: KORE Wireless Messages API
  phrasing_intents:
  - id: postV1MessagesSend
    intent: Send an SMS to a device
    question: How do I send an SMS to a device in ConnectivityPro?
  - id: getV1SmsMessages
    intent: List text messages to and from devices
    question: How do I see text messages sent to or received by my devices?
  - id: getV1Messages
    intent: Search SMS messages
    question: How do I search SMS messages by ICCID?
  phrasing_ops: 3
  slug: kore-wireless-messages-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: Status of requests made by the customer
  name: KORE Wireless Provisioning API
  phrasing_intents:
  - id: getRequestStatusByAccountId
    intent: List provisioning requests for an account
    question: What provisioning requests have I made for my account?
  - id: CreateProvisioningRequest
    intent: Use the legacy provisioning request endpoint
    question: Can I still create a provisioning request with the older endpoint that takes a SIM action?
  - id: SuspendASim
    intent: Suspend a SIM
    question: How do I suspend a SIM for an account?
  - id: ActivateASim
    intent: Activate a SIM
    question: How do I activate a SIM for an account?
  - id: DeactivateASim
    intent: Deactivate a SIM
    question: How do I deactivate a SIM for an account?
  - id: PlanChangeForASim
    intent: Change a SIM's plan
    question: How do I change the plan on a SIM?
  - id: ReactivateASim
    intent: Reactivate a SIM
    question: How do I reactivate a SIM for an account?
  - id: TerminateASim
    intent: Terminate a SIM
    question: How do I terminate a SIM for an account?
  phrasing_ops: 9
  slug: kore-wireless-provisioning-api
- baseURL: https://programmable-wireless.api.korewireless.com
  baseurl_source: contract
  description: The RatePlans Resource API from KORE Wireless — 2 operation(s) for rateplans resource.
  name: KORE Wireless RatePlans Resource API
  phrasing_intents:
  - id: listRatePlans
    intent: List data rate plans
    question: Which data rate plans are available for my SIMs?
  - id: createRatePlans
    intent: Create a data rate plan
    question: How do I cap data usage on a rate plan?
  - id: getRatePlan
    intent: Get a data rate plan
    question: What data limit and metering does a specific rate plan have?
  - id: updateRatePlan
    intent: Update a data rate plan
    question: Can I rename an existing rate plan?
  - id: deleteRatePlan
    intent: Delete a data rate plan
    question: How do I remove a rate plan I no longer use?
  phrasing_ops: 5
  slug: kore-wireless-rateplans-resource-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: Customers of KORE who pre-configure report schedules have reports automatically generated and securely stored at the scheduled times — when accessed via API, they receive data in the agreed format, wi
  name: KORE Wireless Reports API
  phrasing_intents:
  - id: getScheduledReportDownloadUrl
    intent: Get a scheduled report
    question: How do I download a scheduled report for a date?
  phrasing_ops: 1
  slug: kore-wireless-reports-api
- baseURL: https://webhook.api.korewireless.com
  baseurl_source: contract
  description: The Secrets API from KORE Wireless — 2 operation(s) for secrets.
  name: KORE Wireless Secrets API
  phrasing_intents:
  - id: createSecret
    intent: Create a webhook secret
    question: How do I store a new secret for my webhook?
  - id: getSecrets
    intent: List webhook secrets
    question: Which webhook secrets have I stored?
  - id: modifySecret
    intent: Update a webhook secret
    question: Can I rename an existing webhook secret?
  phrasing_ops: 3
  slug: kore-wireless-secrets-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: 'Customers of KORE having Radius Accounting integrated at carrier level will have session events collected at KORE. Session START and STOP events are correlated, and data is exposed as Session API for '
  name: KORE Wireless Session API
  phrasing_intents:
  - id: getV1AccountsByAccountIdSessions
    intent: List a subscription's RADIUS session details
    question: How do I see the RADIUS session history for a mobile subscription?
  - id: getV1AccountsByAccountIdInSession
    intent: Check whether a subscription is currently in session
    question: Is a mobile subscription currently connected right now?
  phrasing_ops: 2
  slug: kore-wireless-session-api
- baseURL: https://programmable-wireless.api.korewireless.com
  baseurl_source: contract
  description: The Sims Resource API from KORE Wireless — 2 operation(s) for sims resource.
  name: KORE Wireless Sims Resource API
  phrasing_intents:
  - id: listSims
    intent: List SIM cards
    question: Which SIM cards are active or suspended?
  - id: getASim
    intent: Get a SIM card
    question: What status and rate plan is a particular SIM on?
  - id: updateASim
    intent: Update a SIM card
    question: How do I change the rate plan on a SIM?
  - id: deleteASim
    intent: Delete a SIM card
    question: How do I remove a SIM card from my account?
  phrasing_ops: 4
  slug: kore-wireless-sims-resource-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: API provides subscription enquiries made by the customer.
  name: KORE Wireless Subscription API
  phrasing_intents:
  - id: getSubscriptionsByAccountId
    intent: List an account's subscriptions
    question: What subscriptions does my account have?
  - id: updateSubscriptionsBySubscriptionId
    intent: Request an update to a subscription
    question: How do I change a subscription's details?
  - id: updateConnectedHardwareBySubscriptionId
    intent: Request an update to connected hardware
    question: How do I update the hardware details attached to a subscription?
  - id: postV1AccountsByAccountIdSubscriptionRequestsSimTransfer
    intent: Transfer a stock subscription to another account
    question: How do I move a stock subscription to another account?
  - id: getSubscriptionDetailsBySubscriptionId
    intent: Get a subscription's details
    question: What are the details of one subscription?
  - id: getSubscriptionRequestDetailsByID
    intent: Get a subscription request
    question: What are the details of a SIM subscription request?
  - id: postV1AccountsByAccountIdSubscriptionRequestsCostCenter
    intent: Update a subscription's cost center
    question: How do I change the cost center on a subscription?
  - id: getProfilesByAccountId
    intent: Get a profile's details
    question: What are the details of a specific profile?
  phrasing_ops: 8
  slug: kore-wireless-subscription-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1BillingPeriod API from KORE Wireless — 1 operation(s) for supersimv1billingperiod.
  name: KORE Wireless Supersim V1 Billing Period API
  phrasing_intents:
  - id: ListBillingPeriod
    intent: List billing periods for a Super SIM
    question: What billing periods has a Super SIM run through?
  phrasing_ops: 1
  slug: kore-wireless-supersimv1billingperiod-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1EsimProfile API from KORE Wireless — 2 operation(s) for supersimv1esimprofile.
  name: KORE Wireless Supersim V1 Esim Profile API
  phrasing_intents:
  - id: CreateEsimProfile
    intent: Order an eSIM profile
    question: How do I order a new eSIM profile for a Super SIM?
  - id: ListEsimProfile
    intent: List eSIM profiles
    question: Which eSIM profiles are available for my Super SIM?
  - id: FetchEsimProfile
    intent: Get an eSIM profile
    question: What is the status of a specific eSIM profile?
  phrasing_ops: 3
  slug: kore-wireless-supersimv1esimprofile-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1Fleet API from KORE Wireless — 2 operation(s) for supersimv1fleet.
  name: KORE Wireless Supersim V1 Fleet API
  phrasing_intents:
  - id: CreateFleet
    intent: Create a Super SIM fleet
    question: How do I create a fleet of Super SIMs with a data limit?
  - id: ListFleet
    intent: List Super SIM fleets
    question: Which Super SIM fleets do I have?
  - id: FetchFleet
    intent: Get a Super SIM fleet
    question: What data limit and network profile does one fleet have?
  - id: UpdateFleet
    intent: Update a Super SIM fleet
    question: How do I change the SMS command URL on an existing fleet?
  phrasing_ops: 4
  slug: kore-wireless-supersimv1fleet-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1IpCommand API from KORE Wireless — 2 operation(s) for supersimv1ipcommand.
  name: KORE Wireless Supersim V1 Ip Command API
  phrasing_intents:
  - id: CreateIpCommand
    intent: Send an IP command to a Super SIM
    question: How do I send an IP command to a Super SIM?
  - id: ListIpCommand
    intent: List IP commands sent to Super SIMs
    question: Which IP commands have I sent to a Super SIM?
  - id: FetchIpCommand
    intent: Get an IP command
    question: Did my IP command to a Super SIM go through?
  phrasing_ops: 3
  slug: kore-wireless-supersimv1ipcommand-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1Network API from KORE Wireless — 2 operation(s) for supersimv1network.
  name: KORE Wireless Supersim V1 Network API
  phrasing_intents:
  - id: FetchNetwork
    intent: Get a network by SID
    question: How do I look up a single network by its SID?
  - id: ListNetwork
    intent: List mobile networks
    question: Which mobile networks are available in a given country?
  phrasing_ops: 2
  slug: kore-wireless-supersimv1network-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1NetworkAccessProfile API from KORE Wireless — 2 operation(s) for supersimv1networkaccessprofile.
  name: KORE Wireless Supersim V1 Network Access Profile API
  phrasing_intents:
  - id: CreateNetworkAccessProfile
    intent: Create a network access profile
    question: How do I restrict which networks a SIM can connect to?
  - id: ListNetworkAccessProfile
    intent: List network access profiles
    question: Which network access profiles exist on my account?
  - id: FetchNetworkAccessProfile
    intent: Fetch a network access profile
    question: What networks does a particular access profile allow?
  - id: UpdateNetworkAccessProfile
    intent: Update a SIM network access profile
    question: How do I rename a network access profile?
  phrasing_ops: 4
  slug: kore-wireless-supersimv1networkaccessprofile-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1NetworkAccessProfileNetwork API from KORE Wireless — 2 operation(s) for supersimv1networkaccessprofilenetwork.
  name: KORE Wireless Supersim V1 Network Access Profile Network API
  phrasing_intents:
  - id: ListNetworkAccessProfileNetwork
    intent: List networks on a network access profile
    question: Which networks are attached to a network access profile?
  - id: CreateNetworkAccessProfileNetwork
    intent: Add a network to a network access profile
    question: How do I attach a network to a network access profile?
  - id: DeleteNetworkAccessProfileNetwork
    intent: Remove a network from a network access profile
    question: How do I detach a network from a network access profile?
  - id: FetchNetworkAccessProfileNetwork
    intent: Get one network on a network access profile
    question: What are the details of a single network on an access profile?
  phrasing_ops: 4
  slug: kore-wireless-supersimv1networkaccessprofilenetwork-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1SettingsUpdate API from KORE Wireless — 1 operation(s) for supersimv1settingsupdate.
  name: KORE Wireless Supersim V1 Settings Update API
  phrasing_intents:
  - id: ListSettingsUpdate
    intent: List Super SIM settings updates
    question: Which Super SIM settings updates have been scheduled or failed?
  phrasing_ops: 1
  slug: kore-wireless-supersimv1settingsupdate-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1Sim API from KORE Wireless — 2 operation(s) for supersimv1sim.
  name: KORE Wireless Supersim V1 Sim API
  phrasing_intents:
  - id: CreateSim
    intent: Register a Super SIM
    question: How do I register a new Super SIM with its ICCID and registration code?
  - id: ListSim
    intent: List Super SIMs
    question: Which Super SIMs are active on my account?
  - id: FetchSim
    intent: Get a Super SIM
    question: What status and details does one Super SIM have?
  - id: UpdateSim
    intent: Update a Super SIM
    question: Can I deactivate a Super SIM or change its status?
  phrasing_ops: 4
  slug: kore-wireless-supersimv1sim-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1SimIpAddress API from KORE Wireless — 1 operation(s) for supersimv1simipaddress.
  name: KORE Wireless Supersim V1 Sim Ip Address API
  phrasing_intents:
  - id: ListSimIpAddress
    intent: List IP addresses on a Super SIM
    question: Which public IP addresses are assigned to my Super SIM?
  phrasing_ops: 1
  slug: kore-wireless-supersimv1simipaddress-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1SmsCommand API from KORE Wireless — 2 operation(s) for supersimv1smscommand.
  name: KORE Wireless Supersim V1 Sms Command API
  phrasing_intents:
  - id: CreateSmsCommand
    intent: Send an SMS command to a SIM
    question: How do I send an SMS command to a Super SIM?
  - id: ListSmsCommand
    intent: List SMS commands sent to or from a SIM
    question: Which SMS commands have I sent to a particular SIM?
  - id: FetchSmsCommand
    intent: Get one SMS command
    question: What is the status of a specific SMS command?
  phrasing_ops: 3
  slug: kore-wireless-supersimv1smscommand-api
- baseURL: https://supersim.api.korewireless.com
  baseurl_source: contract
  description: The SupersimV1UsageRecord API from KORE Wireless — 1 operation(s) for supersimv1usagerecord.
  name: KORE Wireless Supersim V1 Usage Record API
  phrasing_intents:
  - id: ListUsageRecord
    intent: List Super SIM usage records
    question: How much data did a Super SIM use in a country last month?
  phrasing_ops: 1
  slug: kore-wireless-supersimv1usagerecord-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: APIs that are currently under testing
  name: KORE Wireless Testing API
  slug: kore-wireless-testing-api
- baseURL: https://api.korewireless.com/connectivity
  baseurl_source: declared
  description: A user can retrieve usage records for a given subscription or plan
  name: KORE Wireless Usage API
  phrasing_intents:
  - id: getUsageRecordBySimNumberandDateRange
    intent: Get a SIM's usage over a date range
    question: How much data did a particular SIM use between two dates?
  - id: getUsageRecordByPlanId
    intent: Get usage records for a plan
    question: What usage has been recorded against a plan?
  phrasing_ops: 2
  slug: kore-wireless-usage-api
- baseURL: https://programmable-wireless.api.korewireless.com
  baseurl_source: contract
  description: The UsageRecords Resource API from KORE Wireless — 2 operation(s) for usagerecords resource.
  name: KORE Wireless UsageRecords Resource API
  phrasing_intents:
  - id: listDataUsage
    intent: List data usage across the account
    question: How much data has my account used overall?
  - id: listDataUsageForSim
    intent: List data usage for a SIM
    question: How much data has one of my SIMs used?
  phrasing_ops: 2
  slug: kore-wireless-usagerecords-resource-api
artifact_total: 96
asyncapis:
- description: ''
  name: Kore Wireless Event Streams Webhooks
  slug: kore-wireless-event-streams-webhooks
collections:
- collection_type: open
  name: Client APIs
  slug: open-kore-wireless-api-clients
- collection_type: open
  name: Connectivity APIs
  slug: open-kore-wireless-connectivity-pro
- collection_type: open
  name: IaM APIs
  slug: open-kore-wireless-iam
- collection_type: open
  name: Programmable Wireless APIs
  slug: open-kore-wireless-programmable-wireless
- collection_type: open
  name: SMS API
  slug: open-kore-wireless-sms
- collection_type: open
  name: KORE - Supersim
  slug: open-kore-wireless-supersim
- collection_type: open
  name: v1-token
  slug: open-kore-wireless-token
- collection_type: open
  name: Webhook APIs
  slug: open-kore-wireless-webhook
common:
- group: commercial
  href: https://artifacts.apis.io/kore-wireless/finops/kore-wireless-finops.yml
  title: ''
  type: FinOps
  url: finops/kore-wireless-finops.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/rules/kore-wireless-rules.yml
  title: ''
  type: Spectral
  url: rules/kore-wireless-rules.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/json-ld/kore-wireless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kore-wireless-context.jsonld
- group: design
  href: https://artifacts.apis.io/kore-wireless/vocabulary/kore-wireless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kore-wireless-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/kore-wireless/lifecycle/kore-wireless-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kore-wireless-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/kore-wireless/hosts/kore-wireless-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kore-wireless-hosts.yml
- group: other
  href: https://artifacts.apis.io/kore-wireless/vendors/kore-wireless-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kore-wireless-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/kore-wireless/plans/kore-wireless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kore-wireless-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kore-wireless/overview
- group: other
  href: https://artifacts.apis.io/kore-wireless/capabilities/kore-wireless-capability-edges.yml
  title: KORE Wireless Business Capability Map
  type: X-CapabilityMap
  url: capabilities/kore-wireless-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-connectivity-pro-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-connectivity-pro-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-supersim-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-supersim-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-programmable-wireless-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-programmable-wireless-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-webhook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-webhook-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-iam-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-iam-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-api-clients-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-api-clients-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kore-wireless/overlays/kore-wireless-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kore-wireless-token-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kore-wireless/agentic-access/kore-wireless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kore-wireless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kore-wireless/security/kore-wireless-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kore-wireless-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kore-wireless/security/kore-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kore-wireless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kore-wireless/scopes/kore-wireless-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kore-wireless-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kore-wireless/authentication/kore-wireless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kore-wireless-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.korewireless.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.korewireless.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.korewireless.com/api/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.korewireless.com/
- group: start
  title: ''
  type: Console
  url: https://console.korewireless.com/
- group: start
  title: ''
  type: SignUp
  url: https://console.korewireless.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/korewireless
- group: docs
  title: ''
  type: OpenAPIRepository
  url: https://github.com/korewireless/kore-openapi
- group: auth
  title: ''
  type: Authentication
  url: https://docs.korewireless.com/developers/api-management/auth
- group: design
  title: ''
  type: Webhooks
  url: https://docs.korewireless.com/developers/webhooks
- group: other
  title: ''
  type: EventStreams
  url: https://docs.korewireless.com/developers/event-streams
- group: operate
  title: ''
  type: StatusPage
  url: https://korewireless.service-now.com/csm?id=services_status
- group: company
  title: ''
  type: Blog
  url: https://www.korewireless.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.korewireless.com/news/
- group: docs
  title: ''
  type: TechnicalDocumentation
  url: https://www.korewireless.com/technical-documentation/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kore-wireless
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.korewireless.com/developers/get-started/apis
- group: operate
  title: ''
  type: Support
  url: https://docs.korewireless.com/troubleshooting/
- group: operate
  title: ''
  type: Contact
  url: https://www.korewireless.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.korewireless.com/programmable-wireless/help-and-support/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.korewireless.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.korewireless.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.korewireless.com/responsible-disclosure-policy/
- group: agent
  href: https://artifacts.apis.io/kore-wireless/llms/kore-wireless-llms.txt
  title: KORE documentation index (llms.txt)
  type: LLMsTxt
  url: llms/kore-wireless-llms.txt
- group: build
  href: https://artifacts.apis.io/kore-wireless/packages/kore-wireless-packages.yml
  title: KORE first-party client libraries and SDK generation
  type: Packages
  url: packages/kore-wireless-packages.yml
- group: build
  href: https://artifacts.apis.io/kore-wireless/packages/kore-wireless-packages.yml
  title: KORE SDKs
  type: SDKs
  url: packages/kore-wireless-packages.yml
- group: agent
  href: https://artifacts.apis.io/kore-wireless/mcp/kore-wireless-mcp.yml
  title: Candidate MCP tool surface derived from KORE OpenAPI
  type: X-MCPServerCandidate
  url: mcp/kore-wireless-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kore-wireless/skills/_index.yml
  title: KORE agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/conventions/kore-wireless-conventions.yml
  title: KORE cross-cutting API conventions
  type: Conventions
  url: conventions/kore-wireless-conventions.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/conventions/kore-wireless-conventions.yml
  title: KORE event delivery idempotency (kore-idempotency-token)
  type: Idempotency
  url: conventions/kore-wireless-conventions.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/errors/kore-wireless-error-codes.yml
  title: KORE error dictionary
  type: ErrorCatalog
  url: errors/kore-wireless-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/errors/kore-wireless-problem-types.yml
  title: KORE error responses derived from OpenAPI
  type: ErrorCatalog
  url: errors/kore-wireless-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/lifecycle/kore-wireless-lifecycle.yml
  title: KORE versioning, retirement and status posture
  type: Lifecycle
  url: lifecycle/kore-wireless-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kore-wireless/changelog/kore-wireless-changelog.yml
  title: KORE advisories and release notes
  type: ChangeLog
  url: changelog/kore-wireless-changelog.yml
- group: start
  href: https://artifacts.apis.io/kore-wireless/sandbox/kore-wireless-sandbox.yml
  title: KORE test facilities and test profile
  type: Sandbox
  url: sandbox/kore-wireless-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/conformance/kore-wireless-conformance.yml
  title: KORE standards conformance
  type: Conformance
  url: conformance/kore-wireless-conformance.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/asyncapi/kore-wireless-event-streams-webhooks.yml
  title: KORE Event Streams and webhook catalog
  type: Webhooks
  url: asyncapi/kore-wireless-event-streams-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kore-wireless/data-model/kore-wireless-data-model.yml
  title: KORE entity relationship graph
  type: DataModel
  url: data-model/kore-wireless-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/kore-wireless/terms/kore-wireless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kore-wireless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kore-wireless/privacy/kore-wireless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kore-wireless-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kore-wireless/data-license/kore-wireless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kore-wireless-data-license.yml
created: '2026-07-25'
description: 'KORE Wireless (KORE Group Holdings) is an Atlanta, Georgia headquartered global IoT connectivity provider operating as a mobile virtual network operator (MVNO) across more than 190 countries, with over 20 million IoT connections under management. KORE sits in the aggregator half of the telecom value chain: it does not own spectrum or radio access network, it resells and orchestrates multi-carrier cellular connectivity, eSIM/iSIM provisioning, device management, and IoT security as a service to enterprises in healthcare, fleet, logistics, utilities, and industrial automation. In 2024 KORE acquired the Twilio IoT business — Super SIM, Programmable Wireless, and Microvisor — inheriting a genuinely developer-first API surface, and it has kept that posture: KORE publishes eight OpenAPI 3.0 specifications in a public GitHub repository (github.com/korewireless/kore-openapi) with a make-based SDK generation workflow, an open GitBook documentation site at docs.korewireless.com requiring
  no login, self-serve account registration at console.korewireless.com, OAuth 2.0 client-credentials authorization, signed webhooks, and CloudEvents-formatted event streams. KORE publishes no CAMARA network APIs and is not a GSMA Open Gateway operator participant — as an MVNO it consumes carrier network capability rather than exposing it, and no CAMARA, Open Gateway, TM Forum, or NEF/SCEF reference appears anywhere in its documentation. In 2026 KORE was taken private by Searchlight Capital Partners and Abry Partners and delisted from the NYSE.'
finops:
- has_sources: true
  method: derived
  name: KORE Wireless Finops
  primary_unit: minimum monthly spend per sim
  service_category: ''
  slug: kore-wireless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: 200GetClient
  property_count: 1
  slug: kore-wireless-200-get-client
- name: 200GetClients
  property_count: 2
  slug: kore-wireless-200-get-clients
- name: 200GetToken
  property_count: 4
  slug: kore-wireless-200-get-token
- name: 201CreateClient
  property_count: 9
  slug: kore-wireless-201-create-client
- name: AccountRequest
  property_count: 2
  slug: kore-wireless-account-request
- name: Account
  property_count: 5
  slug: kore-wireless-account
- name: AllAccounts
  property_count: 1
  slug: kore-wireless-all-accounts
- name: CommandMode
  property_count: 0
  slug: kore-wireless-command-mode
- name: Command
  property_count: 12
  slug: kore-wireless-command
- name: CreateClient
  property_count: 4
  slug: kore-wireless-create-client
- name: DataSession
  property_count: 16
  slug: kore-wireless-data-session
- name: ip_command_enum_payload_type
  property_count: 0
  slug: kore-wireless-ip-command-enum-payload-type
- name: PaginatedSecretResponse
  property_count: 2
  slug: kore-wireless-paginated-secret-response
- name: Ping200
  property_count: 1
  slug: kore-wireless-ping200
- name: PlatformMapping
  property_count: 1
  slug: kore-wireless-platform-mapping
- name: RatePlan
  property_count: 19
  slug: kore-wireless-rate-plan
- name: SecretCreated
  property_count: 5
  slug: kore-wireless-secret-created
- name: SecretResponse
  property_count: 4
  slug: kore-wireless-secret-response
- name: sim_enum_status_update
  property_count: 0
  slug: kore-wireless-sim-enum-status-update
- name: SimResetStatus
  property_count: 0
  slug: kore-wireless-sim-reset-status
- name: Sim
  property_count: 24
  slug: kore-wireless-sim
- name: SimStatus
  property_count: 0
  slug: kore-wireless-sim-status
- name: SIMUsageList
  property_count: 2
  slug: kore-wireless-simusage-list
- name: supersim.v1.esim_profile
  property_count: 14
  slug: kore-wireless-supersim-v1-esim-profile
- name: supersim.v1.fleet
  property_count: 15
  slug: kore-wireless-supersim-v1-fleet
- name: supersim.v1.ip_command
  property_count: 13
  slug: kore-wireless-supersim-v1-ip-command
- name: supersim.v1.network_access_profile.network_access_profile_network
  property_count: 6
  slug: kore-wireless-supersim-v1-network-access-profile-network-access-profile-network
- name: supersim.v1.network_access_profile
  property_count: 7
  slug: kore-wireless-supersim-v1-network-access-profile
- name: supersim.v1.network
  property_count: 5
  slug: kore-wireless-supersim-v1-network
- name: supersim.v1.settings_update
  property_count: 8
  slug: kore-wireless-supersim-v1-settings-update
- name: supersim.v1.sim.billing_period
  property_count: 8
  slug: kore-wireless-supersim-v1-sim-billing-period
- name: supersim.v1.sim
  property_count: 10
  slug: kore-wireless-supersim-v1-sim
- name: supersim.v1.sim.sim_ip_address
  property_count: 2
  slug: kore-wireless-supersim-v1-sim-sim-ip-address
- name: supersim.v1.sms_command
  property_count: 9
  slug: kore-wireless-supersim-v1-sms-command
- name: supersim.v1.usage_record
  property_count: 11
  slug: kore-wireless-supersim-v1-usage-record
- name: UsageList
  property_count: 2
  slug: kore-wireless-usage-list
jsonld:
- class_count: 120
  name: Kore Wireless Context
  property_count: 134
  slug: kore-wireless-context
layout: provider
modified: '2026-07-25'
name: KORE Wireless
nav: Providers
network: true
overview: 'KORE Wireless publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Account API, Accounts API, Activation Profiles API, and 32 more. Tagged areas include Telecommunications, United States, IoT, eSIM, and Connectivity.


  The KORE Wireless catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KORE Wireless'' developer surface includes authentication, documentation, API reference, developer console, signup flow, engineering blog, product news, and 57 more developer resources.'
plans:
- name: KORE Wireless Plans Pricing
  plan_count: 7
  slug: kore-wireless-plans-pricing
- name: KORE Wireless Price Estimates
  plan_count: 0
  slug: kore-wireless-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: KORE Wireless API Rules
  rule_count: 70
  severity_counts:
    error: 41
    hint: 0
    info: 13
    warn: 16
  slug: kore-wireless-rules
scopes:
- name: KORE Wireless Scopes
  scope_count: 7
  slug: kore-wireless-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 44
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 63.4
    discoverability: 80.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kore-wireless/kore-wireless-2026-08-07T171327.png
security:
- kind: authentication
  name: KORE Wireless Authentication
  slug: kore-wireless-authentication
  summary_line: oauth2/apiKey/http · 3 schemes
- kind: domain-security
  name: KORE Wireless Domain Security
  slug: kore-wireless-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: KORE Wireless Vulnerability Disclosure
  slug: kore-wireless-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 6
skills:
- name: authorize-against-kore-and-manage-api-clients
  slug: kore-wireless-authorize-and-manage-api-clients
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-authorize-and-manage-api-clients.md
- name: exchange-machine-to-machine-messages-with-devices
  slug: kore-wireless-exchange-device-messages
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-exchange-device-messages.md
- name: register-super-sims-and-control-which-networks-they-use
  slug: kore-wireless-manage-super-sim-fleet
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-manage-super-sim-fleet.md
- name: provision-and-manage-a-kore-connectivitypro-subscription
  slug: kore-wireless-provision-connectivity-subscription
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-provision-connectivity-subscription.md
- name: receive-and-verify-kore-webhooks-and-event-streams
  slug: kore-wireless-receive-and-verify-events
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-receive-and-verify-events.md
- name: report-connectivity-usage-across-kore-products
  slug: kore-wireless-report-connectivity-usage
  url: https://artifacts.apis.io/kore-wireless/skills/kore-wireless-report-connectivity-usage.md
slug: kore-wireless
tags:
- Telecommunications
- United States
- IoT
- eSIM
- Connectivity
- MVNO
- SIM Management
- Roaming
- Messaging
- SMS
- Device Management
- Network APIs
website: https://www.korewireless.com/
---
