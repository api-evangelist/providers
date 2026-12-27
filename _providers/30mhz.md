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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 319
  human_in_the_loop: 2
  name: 30MHz Agentic Access
  operation_count: 596
  slug: 30mhz-agentic-access
  summary_line: 596 operations · 319 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The admin API from 30MHz — 6 operation(s) for admin.
  name: 30MHz Admin API
  phrasing_intents:
  - id: getApiBuildVersion
    intent: Get the API build version
    question: Which version of the 30mhz API is deployed right now?
  - id: getAuth0Health
    intent: Check Auth0 health
    question: Is the Auth0 tenant healthy?
  - id: getDynamoDbHealth
    intent: Check DynamoDB health
    question: Is the DynamoDB table healthy?
  - id: getElasticsearchHealth
    intent: Check Elasticsearch health
    question: Is the Elasticsearch cluster healthy?
  - id: getSchedulerHealth
    intent: Check the scheduler health
    question: Is the background scheduler working?
  - id: deleteAllNotificationFollowsOfUser
    intent: Delete all notification follows of a user
    question: How do I clear every notification follow a user has set up?
  phrasing_ops: 6
  slug: 30mhz-admin-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The agent API from 30MHz — 2 operation(s) for agent.
  name: 30MHz Agent API
  phrasing_intents:
  - id: getConversationMessages
    intent: List messages in a conversation
    question: How do I read all the messages from an AI agent conversation?
  - id: sendMessageStream
    intent: Send a message to a conversation and start a run
    question: How do I send a message to an AI agent conversation and kick off a run?
  phrasing_ops: 2
  slug: 30mhz-agent-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app API from 30MHz — 7 operation(s) for app.
  name: 30MHz App API
  phrasing_intents:
  - id: getAppById
    intent: Get an application
    question: How do I look up one application by its ID?
  - id: deleteApp
    intent: Delete an application
    question: How do I delete an application?
  - id: getPublishedExtensions
    intent: List published applications
    question: Which applications are published and available to install?
  - id: createApp
    intent: Create an application
    question: How do I create a new application from a file?
  - id: getAllApps
    intent: List all applications
    question: Can I see every application in the system?
  - id: getInstallableExtensions
    intent: List installable applications
    question: Which applications can I install?
  - id: publishApp
    intent: Publish an application
    question: How do I publish an application so it's available to install?
  - id: submitApp
    intent: Submit an application for review
    question: How do I submit an application for review?
  phrasing_ops: 9
  slug: 30mhz-app-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app-cultiwatch API from 30MHz — 2 operation(s) for app-cultiwatch.
  name: 30MHz App Cultiwatch API
  phrasing_intents:
  - id: getDrop
    intent: Get the drop calculation for a sensor
    question: How do I get the soil moisture drop calculation for my sensors?
  - id: getDropByInterval
    intent: Get drop calculations for an interval
    question: Can I get the drop calculation for a specific time interval?
  phrasing_ops: 2
  slug: 30mhz-app-cultiwatch-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app-installation-update API from 30MHz — 1 operation(s) for app-installation-update.
  name: 30MHz App Installation Update API
  phrasing_intents:
  - id: updateAppInstallation
    intent: Update an application installation
    question: How do I rename an installed app?
  phrasing_ops: 1
  slug: 30mhz-app-installation-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app-irrigation API from 30MHz — 1 operation(s) for app-irrigation.
  name: 30MHz App Irrigation API
  phrasing_intents:
  - id: triggerSensorAggregation
    intent: Trigger an aggregation of irrigation sensors
    question: How do I kick off a fresh aggregation of my irrigation sensors?
  phrasing_ops: 1
  slug: 30mhz-app-irrigation-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app-update API from 30MHz — 3 operation(s) for app-update.
  name: 30MHz App Update API
  phrasing_intents:
  - id: updateLogoForExtension
    intent: Update an extension's logo
    question: How do I change the logo shown for an installable?
  - id: updateAppProperties
    intent: Patch an application's properties
    question: How do I change an app's name, description or primary color?
  - id: updateInstallable
    intent: Replace an installable's package
    question: How do I push a new package for an installable?
  phrasing_ops: 3
  slug: 30mhz-app-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The assembly API from 30MHz — 5 operation(s) for assembly.
  name: 30MHz Assembly API
  phrasing_intents:
  - id: createAssembly
    intent: Create an assembly
    question: How do I record a new assembly with its batteries and PCBs?
  - id: getAssembly
    intent: Get an assembly by serial number
    question: What PCBs and batteries are in a given assembly?
  - id: deleteAssembly
    intent: Delete an assembly
    question: How do I remove an assembly from the record?
  - id: getAssemblyByXbee
    intent: Get an assembly by its XBee
    question: Which assembly is attached to a particular XBee?
  - id: getAssemblyHistory
    intent: Get an assembly's update history
    question: Who changed an assembly and when?
  - id: getAssemblyHistoryByXbee
    intent: Get an assembly's update history by XBee
    question: What changes were made to the assembly behind a given XBee?
  phrasing_ops: 6
  slug: 30mhz-assembly-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The assembly-update API from 30MHz — 1 operation(s) for assembly-update.
  name: 30MHz Assembly Update API
  phrasing_intents:
  - id: updateAssembly
    intent: Update an assembly's components
    question: How do I record a new battery or PCB in an assembly?
  phrasing_ops: 1
  slug: 30mhz-assembly-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The authorization API from 30MHz — 15 operation(s) for authorization.
  name: 30MHz Authorization API
  phrasing_intents:
  - id: getDevicePublicKey
    intent: Get a device's public key for token validation
    question: How do I validate device access tokens against a JWKS key?
  - id: getAccessToken
    intent: Get an access token for a license service
    question: How do I get an access token for a license service?
  - id: assignRoleOnLicense
    intent: Assign a role to a user on a license
    question: How do I give a user a role on a license?
  - id: unassignRoleOnLicense
    intent: Remove a role from a user on a license
    question: How do I revoke a user's role on a license?
  - id: assignRoleOnOrganization
    intent: Assign a role to a user on an organization
    question: How do I give a user a role on an organization?
  - id: unassignRoleOnOrganization
    intent: Remove a role from a user on an organization
    question: How do I revoke a user's role on an organization?
  - id: assignRoleOnDevice
    intent: Assign a role to a user on a device
    question: How do I give a user a role on a device?
  - id: unassignRoleOnDevice
    intent: Remove a role from a user on a device
    question: How do I revoke a user's role on a device?
  phrasing_ops: 19
  slug: 30mhz-authorization-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The billing-history API from 30MHz — 6 operation(s) for billing-history.
  name: 30MHz Billing History API
  phrasing_intents:
  - id: getBillingHistoryByOrganizationIdAndMonth
    intent: Get one month's billing history for an organization
    question: How much did a single organization pay last month?
  - id: deleteBillingHistoryByOrganizationAndMonth
    intent: Delete one month's billing history for an organization
    question: Can an admin remove a month's billing history for one organization?
  - id: getBillingHistoryByOrganizationId
    intent: Get billing history for an organization
    question: What has an organization been billed over time?
  - id: getBillingHistoryForecastForCurrentMonth
    intent: Forecast an organization's current month bill
    question: What will an organization's bill be this month?
  - id: getBillingHistoryOrganisationsByMonth
    intent: Get billing history for all organizations for a month
    question: How much did every organization pay last month?
  - id: getBillingHistoryOrganisationsCurrentMonth
    intent: Get billing history for all organizations this month
    question: What are all organizations billed this month?
  - id: createSqsBillingHistoryRequest
    intent: Generate billing history for all organizations
    question: Can I generate billing history for every organization for the past month?
  - id: createSqsBillingHistoryRequestForOrganization
    intent: Create a billing history entry for an organization
    question: Can I add a billing history entry for one organization?
  phrasing_ops: 8
  slug: 30mhz-billing-history-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The billing-history-details API from 30MHz — 4 operation(s) for billing-history-details.
  name: 30MHz Billing History Details API
  phrasing_intents:
  - id: getBillingHistoryDetailsById
    intent: Get one billing history detail
    question: Can I fetch a single billing history detail by its ID?
  - id: getBillingHistoryDetailsByOrganizationIdAndMonth
    intent: List billing history details for an organization
    question: What did an organization bill for a given month?
  - id: getBillingHistoryDetailsChecksJson
    intent: Get a billing checks summary as JSON
    question: Can I get the billing checks summary for a month as JSON?
  - id: getBillingHistoryDetailsMothersByOrgIdAndMonth
    intent: Get mother billing summaries for a month
    question: Can I get mother billing summaries for an organization's month?
  phrasing_ops: 4
  slug: 30mhz-billing-history-details-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The billing-history-details-update API from 30MHz — 2 operation(s) for billing-history-details-update.
  name: 30MHz Billing History Details Update API
  phrasing_intents:
  - id: updateBillingHistoryByMother
    intent: Update an organization's billing record per month
    question: How does an admin mark an organization's mother billing record as inactive for a month?
  - id: updateBillingHistoryDetails
    intent: Update a billing history details record
    question: How do I make a stored billing history record active again?
  phrasing_ops: 2
  slug: 30mhz-billing-history-details-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The billing-history-update API from 30MHz — 1 operation(s) for billing-history-update.
  name: 30MHz Billing History Update API
  phrasing_intents:
  - id: updateBillingHistory
    intent: Update a billing history record for a month
    question: How do I record the number of checks and mothers for a month's billing history?
  phrasing_ops: 1
  slug: 30mhz-billing-history-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The calculation API from 30MHz — 2 operation(s) for calculation.
  name: 30MHz Calculation API
  phrasing_intents:
  - id: getCalculation
    intent: Get a calculation
    question: How do I fetch the results of a calculation by its ID?
  - id: calculate
    intent: Perform a calculation
    question: How do I run a calculation with input parameters?
  - id: deleteCalculation
    intent: Delete a calculation
    question: How do I remove a calculation?
  - id: createCalculation
    intent: Create a calculation
    question: How do I create a new calculation?
  phrasing_ops: 4
  slug: 30mhz-calculation-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The calculation-update API from 30MHz — 1 operation(s) for calculation-update.
  name: 30MHz Calculation Update API
  phrasing_intents:
  - id: updateAppConfiguration
    intent: Update a calculation
    question: How do I change the input parameters of a calculation?
  phrasing_ops: 1
  slug: 30mhz-calculation-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The chart API from 30MHz — 2 operation(s) for chart.
  name: 30MHz Chart API
  phrasing_intents:
  - id: getScatterplot
    intent: Plot two series as a scatter chart
    question: How do I chart two time series against each other?
  - id: getCultivationTargetSeriesById
    intent: Get a cultivation target's setpoints
    question: What setpoint values did a cultivation target follow over a date range?
  phrasing_ops: 2
  slug: 30mhz-chart-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The check API from 30MHz — 8 operation(s) for check.
  name: 30MHz Check API
  phrasing_intents:
  - id: getCheck
    intent: Get a check by id
    question: How do I look up one check by its id?
  - id: removeCheck
    intent: Delete a check
    question: How do I delete a check I no longer need?
  - id: getDefaultSensorCheck
    intent: Get a sensor check with defaults
    question: What default values does a sensor check start with?
  - id: cloneCheck
    intent: Clone a check in an organization
    question: How do I copy an existing check into my organization?
  - id: getOrganizationChecks
    intent: List checks in an organization
    question: Which checks exist in my organization?
  - id: createWebcheck
    intent: Create a web check
    question: How do I add a new web check to monitor a URL?
  - id: getGatewayClusterSensors
    intent: List sensors in a gateway cluster
    question: Which sensors belong to a gateway cluster?
  - id: getGatewaySensors
    intent: List sensors on a gateway
    question: What sensors are attached to a specific gateway?
  phrasing_ops: 10
  slug: 30mhz-check-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The check-update API from 30MHz — 5 operation(s) for check-update.
  name: 30MHz Check Update API
  phrasing_intents:
  - id: transferCheckOrganization
    intent: Transfer a check to another organization
    question: How do I move a check to a different organization?
  - id: transferCheckOwnership
    intent: Transfer a check to another user
    question: How do I hand over a check to a colleague?
  - id: transferChecks
    intent: Transfer checks to a gateway
    question: Can I move several checks to a target gateway at once?
  - id: updateCheck
    intent: Update a check
    question: How do I change the URL or frequency of a check?
  - id: updateChecks
    intent: Update several checks at once
    question: Can I update a batch of checks in one request?
  phrasing_ops: 5
  slug: 30mhz-check-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The comment API from 30MHz — 12 operation(s) for comment.
  name: 30MHz Comment API
  phrasing_intents:
  - id: getComment
    intent: Get a comment
    question: How do I read a single comment by its ID?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment I no longer need?
  - id: createComment
    intent: Comment on a check or date entry
    question: How do I leave a comment on a check or date entry?
  - id: createReply
    intent: Reply to a comment
    question: How do I reply to an existing comment?
  - id: getCommentsByInterval
    intent: List comments in a time interval
    question: How do I see all comments made in a given time interval?
  - id: getCommentsByTimeInterval
    intent: List comments between two dates
    question: How do I get comments posted between two specific dates?
  - id: getCommentsFeedForGroup
    intent: Get the comment feed for a group (deprecated)
    question: Is the old comment feed for a group still available?
  - id: getCommentsFeedForOrganization
    intent: Get the comment feed for an organization (deprecated)
    question: Is the old organization comment feed still supported?
  phrasing_ops: 13
  slug: 30mhz-comment-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The comment-update API from 30MHz — 2 operation(s) for comment-update.
  name: 30MHz Comment Update API
  phrasing_intents:
  - id: updateComment
    intent: Update a comment on a check
    question: How do I edit the text of a comment on a check?
  - id: commentReplyUpdate
    intent: Update a comment reply
    question: Can I edit a reply to a comment?
  phrasing_ops: 2
  slug: 30mhz-comment-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The company-details API from 30MHz — 2 operation(s) for company-details.
  name: 30MHz Company Details API
  phrasing_intents:
  - id: deleteCompanyDetails
    intent: Delete a company's details
    question: How do I remove a company's details from an organization?
  - id: getCompanyDetailsByOrganizationId
    intent: List a company's details
    question: Which company details are linked to an organization?
  - id: createCompanyDetails
    intent: Create company details
    question: How do I add a company's billing details to an organization?
  phrasing_ops: 3
  slug: 30mhz-company-details-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The company-details-update API from 30MHz — 1 operation(s) for company-details-update.
  name: 30MHz Company Details Update API
  phrasing_intents:
  - id: updateCompanyDetails
    intent: Update a company's details
    question: How do I change the address or VAT number on a company's record?
  phrasing_ops: 1
  slug: 30mhz-company-details-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The crop API from 30MHz — 3 operation(s) for crop.
  name: 30MHz Crop API
  phrasing_intents:
  - id: getPublicCrops
    intent: List all crops
    question: What crops are available to all organizations?
  - id: createCrop
    intent: Create a crop
    question: How do I add a new crop with its maximum allowable depletion?
  - id: getCropById
    intent: Get a crop
    question: What category and MAD does a specific crop have?
  - id: putCrop
    intent: Replace a crop
    question: How do I overwrite a crop's category and MAD?
  - id: deleteCrop
    intent: Delete a crop
    question: How do I delete a crop?
  - id: patchCrop
    intent: Update a crop
    question: Can I change just a crop's category or MAD?
  - id: getCropsForOrganization
    intent: List crops available to an organization
    question: Which crops can my organization use?
  phrasing_ops: 7
  slug: 30mhz-crop-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The cultivation API from 30MHz — 4 operation(s) for cultivation.
  name: 30MHz Cultivation API
  phrasing_intents:
  - id: getAllCultivations
    intent: List all cultivations
    question: What cultivations exist across my organization?
  - id: createCultivation
    intent: Create a cultivation
    question: How do I start a new cultivation at a site?
  - id: getCultivationById
    intent: Get a cultivation
    question: What are the dates and zones of one cultivation?
  - id: putCultivation
    intent: Replace a cultivation (PUT)
    question: Does a full PUT replace a cultivation's zones and phases?
  - id: deleteCultivation
    intent: Delete a cultivation
    question: How do I delete a cultivation?
  - id: patchCultivation
    intent: Update a cultivation (PATCH)
    question: Can I change just the end date of a cultivation?
  - id: getCultivationsByOrganization
    intent: List an organization's cultivations
    question: Which cultivations belong to my organization?
  - id: uploadCultivationFile
    intent: Upload a passport image for a cultivation
    question: How do I attach a passport image to a cultivation?
  phrasing_ops: 8
  slug: 30mhz-cultivation-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The cultivation-target API from 30MHz — 3 operation(s) for cultivation-target.
  name: 30MHz Cultivation Target API
  phrasing_intents:
  - id: getTargetsForCultivation
    intent: List targets for a cultivation
    question: What target values are set for a cultivation?
  - id: getCultivationTargetById
    intent: Get one cultivation target
    question: Can I fetch a single target value by its ID?
  - id: putCultivationTarget
    intent: Replace a cultivation target
    question: How do I overwrite a cultivation target with a full set of setpoints?
  - id: deleteCultivationTarget
    intent: Delete a cultivation target
    question: Can I delete a single target value from a cultivation?
  - id: patchCultivationTarget
    intent: Update a cultivation target
    question: Can I change just the name of a cultivation target?
  - id: getAllCultivationTargets
    intent: List all cultivation targets
    question: What cultivation targets are set up in my environment?
  - id: createCultivationTarget
    intent: Create a cultivation target
    question: How do I add a new target value to a cultivation?
  phrasing_ops: 7
  slug: 30mhz-cultivation-target-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The currency API from 30MHz — 2 operation(s) for currency.
  name: 30MHz Currency API
  phrasing_intents:
  - id: getCurrencies
    intent: Get a currency by ID
    question: How do I look up a currency by its ID?
  - id: createCurrency
    intent: Create a new currency
    question: How do I add a new currency to the system?
  - id: deleteCurrency
    intent: Remove a currency
    question: How do I delete a currency?
  phrasing_ops: 3
  slug: 30mhz-currency-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The currency-rates API from 30MHz — 1 operation(s) for currency-rates.
  name: 30MHz Currency Rates API
  phrasing_intents:
  - id: addCurrencyRates
    intent: Add currency rates
    question: How do I add a new exchange rate for a currency?
  phrasing_ops: 1
  slug: 30mhz-currency-rates-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The customer-request API from 30MHz — 3 operation(s) for customer-request.
  name: 30MHz Customer Request API
  phrasing_intents:
  - id: addCustomerRequest
    intent: Submit a customer request
    question: How do I submit a new customer request for an organization?
  - id: getCustomerRequestById
    intent: Get a customer request
    question: What are the details of one customer request?
  - id: removeCustomerRequest
    intent: Delete a customer request
    question: How do I delete a customer request?
  - id: getCustomerRequestsByOrganizationId
    intent: List customer requests for an organization
    question: Which customer requests belong to an organization?
  phrasing_ops: 4
  slug: 30mhz-customer-request-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The customer-request-item API from 30MHz — 2 operation(s) for customer-request-item.
  name: 30MHz Customer Request Item API
  phrasing_intents:
  - id: getCustomerRequestItemById
    intent: Get a customer request item
    question: How do I look up one customer request item by id?
  - id: removeQuote
    intent: Remove a customer request item
    question: How do I delete a customer request item?
  - id: addCustomerRequestItem
    intent: Add a customer request item
    question: How do I add a new customer request item?
  phrasing_ops: 3
  slug: 30mhz-customer-request-item-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The customer-request-item-update API from 30MHz — 1 operation(s) for customer-request-item-update.
  name: 30MHz Customer Request Item Update API
  phrasing_intents:
  - id: updateCustomerRequestItem
    intent: Update customer request items
    question: How do I update the items on a customer request?
  phrasing_ops: 1
  slug: 30mhz-customer-request-item-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The customer-request-update API from 30MHz — 1 operation(s) for customer-request-update.
  name: 30MHz Customer Request Update API
  phrasing_intents:
  - id: updateCustomerRequest
    intent: Update a customer request
    question: Can I change the contact person on a customer request?
  phrasing_ops: 1
  slug: 30mhz-customer-request-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dashboard API from 30MHz — 5 operation(s) for dashboard.
  name: 30MHz Dashboard API
  phrasing_intents:
  - id: getDashboards
    intent: List dashboards in an organization
    question: What dashboards exist in my organization?
  - id: createDashboard
    intent: Create a dashboard in an organization
    question: How do I create a new dashboard for an application in my organization?
  - id: cloneDashboardToGroup
    intent: Copy an organization dashboard to a group
    question: Can I copy a dashboard from my organization into a group?
  - id: createDiagnosticsDashboard
    intent: Create a diagnostics dashboard
    question: How do I create a diagnostics dashboard for an organization?
  - id: getDashboardsInGroup
    intent: List dashboards in a group
    question: Which dashboards are in a group?
  - id: createGroupDashboard
    intent: Create a dashboard in a group
    question: How do I create a dashboard that lives in a group?
  - id: getDashboardById
    intent: Get a dashboard by id
    question: How do I fetch one dashboard by its id?
  - id: removeDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  phrasing_ops: 8
  slug: 30mhz-dashboard-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dashboard-theme API from 30MHz — 5 operation(s) for dashboard-theme.
  name: 30MHz Dashboard Theme API
  phrasing_intents:
  - id: assignDashboardThemeToGroup
    intent: Assign a dashboard theme to a group
    question: How do I apply a custom dashboard theme to a group of users?
  - id: removeDashboardThemeFromGroup
    intent: Remove a dashboard theme from a group
    question: How do I take a theme away from a group?
  - id: assignDashboardThemeToOrganization
    intent: Assign a dashboard theme to an organization
    question: How do I set a theme for the whole organization?
  - id: removeDashboardThemeFromOrganization
    intent: Remove a dashboard theme from an organization
    question: How do I stop an organization-wide theme?
  - id: createDashboardTheme
    intent: Create a dashboard theme
    question: How do I create a custom dashboard theme with my own CSS?
  - id: getDashboardTheme
    intent: Get a dashboard theme
    question: What CSS does a particular dashboard theme use?
  - id: deleteDashboardTheme
    intent: Delete a dashboard theme
    question: How do I delete a dashboard theme I no longer use?
  - id: getDashboardThemesForUser
    intent: List dashboard themes a user owns
    question: Which dashboard themes does a given user have?
  phrasing_ops: 8
  slug: 30mhz-dashboard-theme-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dashboard-theme-update API from 30MHz — 1 operation(s) for dashboard-theme-update.
  name: 30MHz Dashboard Theme Update API
  phrasing_intents:
  - id: updateDashboardTheme
    intent: Update a dashboard theme
    question: How do I change the CSS of a dashboard theme?
  phrasing_ops: 1
  slug: 30mhz-dashboard-theme-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dashboard-update API from 30MHz — 4 operation(s) for dashboard-update.
  name: 30MHz Dashboard Update API
  phrasing_intents:
  - id: updateDashboard
    intent: Rename or edit an organization dashboard
    question: How do I rename an organization dashboard?
  - id: reorderWidgetsInDashboard
    intent: Reorder widgets in an organization dashboard
    question: How do I change the order of widgets in an organization dashboard?
  - id: reorderWidgetsInGroupDashboard
    intent: Reorder widgets in a group dashboard
    question: How do I reorder widgets in a group dashboard?
  - id: updateGroupDashboard
    intent: Rename or edit a group dashboard
    question: How do I rename a dashboard owned by a group?
  phrasing_ops: 4
  slug: 30mhz-dashboard-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The data API from 30MHz — 1 operation(s) for data.
  name: 30MHz Data API
  phrasing_intents:
  - id: getDataForSensors
    intent: Get sensor data for a time range
    question: How do I pull sensor readings for a specific time range?
  phrasing_ops: 1
  slug: 30mhz-data-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The data-export API from 30MHz — 4 operation(s) for data-export.
  name: 30MHz Data Export API
  phrasing_intents:
  - id: createDataExport
    intent: Export aggregated metering data
    question: How do I export my energy usage data for a set of checks?
  - id: getDataExport
    intent: Get a data export
    question: Has my data export finished?
  - id: deleteDataExport
    intent: Delete a data export
    question: How do I cancel a data export I scheduled?
  - id: getDataExportForOrganization
    intent: List an organization's data exports
    question: Which data exports exist for my organization?
  - id: getDataExportRowsCount
    intent: Count rows a data export would return
    question: How many rows would a data export contain before I request it?
  phrasing_ops: 5
  slug: 30mhz-data-export-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The data-source API from 30MHz — 1 operation(s) for data-source.
  name: 30MHz Data Source API
  phrasing_intents:
  - id: bulkEditDataSources
    intent: Edit many data sources at once
    question: How do I change the settings of several data sources in one request?
  phrasing_ops: 1
  slug: 30mhz-data-source-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The data-source-coordinates API from 30MHz — 3 operation(s) for data-source-coordinates.
  name: 30MHz Data Source Coordinates API
  phrasing_intents:
  - id: createDataSourceCoordinates
    intent: Record a data source's coordinates
    question: How do I record the X and Y coordinates of a data source at a given time?
  - id: getCoordinatesForDataSourceIdAtDate
    intent: Get a data source's coordinates at a timestamp
    question: What were a data source's coordinates at a specific UTC time?
  - id: putDataSourceCoordinates
    intent: Overwrite a data source's coordinates at a timestamp
    question: How do I overwrite a data source's coordinates for a specific timestamp?
  - id: deleteDataSourceCoordinates
    intent: Delete a data source's coordinates at a timestamp
    question: How do I remove a data source's coordinates for one timestamp?
  - id: patchDataSourceCoordinates
    intent: Update a data source's coordinates at a timestamp
    question: How do I change just the X or Y value of a data source's coordinates?
  - id: getCoordinatesByDataSourceId
    intent: List all coordinates for a data source
    question: What coordinates have been recorded for a data source over time?
  phrasing_ops: 6
  slug: 30mhz-data-source-coordinates-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The data-upload API from 30MHz — 3 operation(s) for data-upload.
  name: 30MHz Data Upload API
  phrasing_intents:
  - id: getDataUploadById
    intent: Get a data upload
    question: How do I check the status of a data upload?
  - id: deleteData
    intent: Delete a data upload
    question: How do I delete a data upload?
  - id: uploadData
    intent: Upload data to an organization
    question: How do I upload data to an organization?
  - id: uploadDataToGroup
    intent: Upload data to a group
    question: How do I upload data to a group?
  phrasing_ops: 4
  slug: 30mhz-data-upload-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dealer API from 30MHz — 2 operation(s) for dealer.
  name: 30MHz Dealer API
  phrasing_intents:
  - id: getDealers
    intent: List dealers
    question: Which dealers are set up in ZENSIE?
  - id: addDealer
    intent: Add a dealer
    question: How do I add a new dealer?
  - id: getDealer
    intent: Get a dealer
    question: How do I look up a dealer by email?
  - id: deleteDealer
    intent: Delete a dealer
    question: How do I remove a dealer?
  phrasing_ops: 4
  slug: 30mhz-dealer-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The dealer-update API from 30MHz — 1 operation(s) for dealer-update.
  name: 30MHz Dealer Update API
  phrasing_intents:
  - id: updateDealer
    intent: Update a dealer's profile
    question: How do I change a dealer's discount or subscription margin?
  phrasing_ops: 1
  slug: 30mhz-dealer-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The device API from 30MHz — 5 operation(s) for device.
  name: 30MHz Device API
  phrasing_intents:
  - id: getDeviceById
    intent: Get a device by id
    question: How do I look up one device when I know its id?
  - id: putDevice
    intent: Replace a device record
    question: How do I overwrite a device's model and serial number in one call?
  - id: deleteDevice
    intent: Delete a device
    question: How do I remove a device from my organization?
  - id: patchDevice
    intent: Update fields of a device
    question: How do I change just a device's name or serial number?
  - id: getAllDevices
    intent: List all devices
    question: Which devices do I have registered across all organizations?
  - id: createDevice
    intent: Create a device
    question: How do I register a new device with its model and serial number?
  - id: getDevicesByOrganizationId
    intent: List devices in an organization
    question: Which devices belong to one organization?
  - id: getDevicesBySiteId
    intent: List devices at a site
    question: Which devices are installed at a particular site?
  phrasing_ops: 9
  slug: 30mhz-device-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The downtime API from 30MHz — 3 operation(s) for downtime.
  name: 30MHz Downtime API
  phrasing_intents:
  - id: getCheckCurrentDowntime
    intent: Get downtime histogram for a check
    question: How much downtime has a check had over a given period?
  - id: getCheckCurrentDowntimeInfo
    intent: Get downtime for a check over a period
    question: What was the downtime for a check over the last hour, day or month?
  - id: getDowntimeInfoByPeriod
    intent: Get downtime for a check between dates
    question: How much downtime did a check have between two dates?
  phrasing_ops: 3
  slug: 30mhz-downtime-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The export-partner API from 30MHz — 2 operation(s) for export-partner.
  name: 30MHz Export Partner API
  phrasing_intents:
  - id: getExportPartners
    intent: List export partners for an organization
    question: Which export partners are configured for my organization?
  - id: createExportPartner
    intent: Add an export partner to an organization
    question: How do I add a new export partner to my organization?
  - id: getExportPartner
    intent: Get one export partner
    question: What URL is set on a specific export partner?
  - id: removeExportPartner
    intent: Remove an export partner
    question: How do I remove an export partner from my organization?
  phrasing_ops: 4
  slug: 30mhz-export-partner-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The export-partner-job API from 30MHz — 3 operation(s) for export-partner-job.
  name: 30MHz Export Partner Job API
  phrasing_intents:
  - id: createExportPartnerJob
    intent: Create an export partner job
    question: How do I set up a recurring export to a partner organization?
  - id: getExportPartnerJob
    intent: Get an export partner job
    question: What frequency and partner does a specific export partner job use?
  - id: removeExportPartnerJob
    intent: Remove an export partner job
    question: How do I stop an export partner job from running?
  - id: getExportPartnerJobsForOrganization
    intent: List export partner jobs for an organization
    question: Which export partner jobs are set up for my organization?
  - id: getJobsForOrganizationIdExportPartnerIdFrequencyAndActive
    intent: Find an export partner job by partner, frequency and active
    question: Is there already an active export partner job to a given partner at a frequency?
  phrasing_ops: 5
  slug: 30mhz-export-partner-job-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The export-partner-job-update API from 30MHz — 1 operation(s) for export-partner-job-update.
  name: 30MHz Export Partner Job Update API
  phrasing_intents:
  - id: updateExportPartnerJob
    intent: Update an export partner job
    question: Can I change the frequency of an export partner job?
  phrasing_ops: 1
  slug: 30mhz-export-partner-job-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The export-partner-update API from 30MHz — 1 operation(s) for export-partner-update.
  name: 30MHz Export Partner Update API
  phrasing_intents:
  - id: updateExportPartner
    intent: Update an export partner record
    question: How do I change the details of an export partner?
  phrasing_ops: 1
  slug: 30mhz-export-partner-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The gateway API from 30MHz — 3 operation(s) for gateway.
  name: 30MHz Gateway API
  phrasing_intents:
  - id: createGateway
    intent: Create a new gateway
    question: How do I register a new gateway at a site?
  - id: getGatewayById
    intent: Get a gateway
    question: What state is a particular gateway in?
  - id: removeGateway
    intent: Remove a gateway
    question: How do I decommission a gateway?
  - id: getStatusForGateways
    intent: Check the status of several gateways
    question: How do I check the status of several gateways at once?
  phrasing_ops: 4
  slug: 30mhz-gateway-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The gateway-cluster API from 30MHz — 5 operation(s) for gateway-cluster.
  name: 30MHz Gateway Cluster API
  phrasing_intents:
  - id: assignSensorsOfClusterToGateway
    intent: Move all sensors of a cluster to a gateway
    question: How do I move every sensor in a gateway cluster onto one gateway?
  - id: createGatewayCluster
    intent: Create a gateway cluster
    question: How do I create a new gateway cluster for my site?
  - id: getGatewayClusterById
    intent: Get a gateway cluster
    question: What is the PAN ID and security key of a gateway cluster?
  - id: removeGatewayCluster
    intent: Remove a gateway cluster
    question: How do I delete a gateway cluster?
  - id: getGatewayClusterByOrganization
    intent: List gateway clusters for an organization
    question: Which gateway clusters belong to my organization?
  - id: getGatewayClusterWithSecretsById
    intent: Get a gateway cluster with its secrets
    question: How do I see the security key of a gateway cluster?
  phrasing_ops: 6
  slug: 30mhz-gateway-cluster-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The gateway-update API from 30MHz — 1 operation(s) for gateway-update.
  name: 30MHz Gateway Update API
  phrasing_intents:
  - id: updateGateway
    intent: Update a gateway's settings
    question: How do I change the name or state of a gateway?
  phrasing_ops: 1
  slug: 30mhz-gateway-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The group API from 30MHz — 6 operation(s) for group.
  name: 30MHz Group API
  phrasing_intents:
  - id: listUsersInGroup
    intent: List the members of a group
    question: Who are the members of a group?
  - id: addUserToGroup
    intent: Add a user to a group
    question: How do I add a new member to a group?
  - id: removeUserFromGroup
    intent: Remove a user from a group
    question: How do I take a member out of a group?
  - id: updateUserInAGroup
    intent: Change a user's role in a group
    question: Can I change an existing member's role in a group?
  - id: createGroup
    intent: Create a new group
    question: How do I create a new group?
  - id: getGroup
    intent: Get a group
    question: What are the details of a group?
  - id: deleteGroup
    intent: Remove a group
    question: How do I delete a group?
  - id: viewUsersGroups
    intent: List the groups a user belongs to
    question: Which groups does a user belong to?
  phrasing_ops: 8
  slug: 30mhz-group-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The group-update API from 30MHz — 1 operation(s) for group-update.
  name: 30MHz Group Update API
  phrasing_intents:
  - id: updateGroup
    intent: Edit a group's title or settings
    question: Can I rename a group?
  phrasing_ops: 1
  slug: 30mhz-group-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The health API from 30MHz — 1 operation(s) for health.
  name: 30MHz Health API
  phrasing_intents:
  - id: health
    intent: Check the health of backing services
    question: Are all the backing services up and ready?
  phrasing_ops: 1
  slug: 30mhz-health-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The highlight API from 30MHz — 3 operation(s) for highlight.
  name: 30MHz Highlight API
  phrasing_intents:
  - id: getAllHighlights
    intent: List all highlights
    question: What highlights have been published across all languages?
  - id: createHighlight
    intent: Publish a highlight
    question: How do I publish a highlight with a message and title?
  - id: getHighlightByPublishedAt
    intent: Get a highlight by its publish date
    question: What highlight was published at a given date?
  - id: putHighlight
    intent: Replace a highlight (PUT)
    question: Is there a PUT endpoint that overwrites a highlight in full?
  - id: deleteHighlight
    intent: Delete a highlight
    question: How do I delete a highlight by its publish date?
  - id: patchHighlight
    intent: Edit a highlight
    question: Can I change just the title of a highlight?
  - id: getLastHighlight
    intent: Get the most recent highlight
    question: What is the latest highlight published in a language?
  phrasing_ops: 7
  slug: 30mhz-highlight-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The import-check API from 30MHz — 12 operation(s) for import-check.
  name: 30MHz Import Check API
  phrasing_intents:
  - id: deleteCheckDateEntry
    intent: Delete a date entry from an import check
    question: How do I remove a date entry from an import check?
  - id: getImportCheck
    intent: Get an import check
    question: What are the settings of one import check?
  - id: deleteImportCheck
    intent: Delete an import check
    question: How do I delete an entire import check?
  - id: deleteImportCheckCollection
    intent: Delete a collection from an import check
    question: How do I remove one collection from an import check?
  - id: deleteManualInputRowById
    intent: Delete a manual input row
    question: How do I delete a row of manually entered data?
  - id: getAllByOrganizationId
    intent: List import checks in an organization
    question: Which import checks exist in my organization?
  - id: createImportCheck
    intent: Create an import check
    question: How do I create a new import check for a sensor?
  - id: getDateEntriesForImportCheck
    intent: List date entries of an import check
    question: What date entries belong to an import check?
  phrasing_ops: 15
  slug: 30mhz-import-check-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The import-check-update API from 30MHz — 4 operation(s) for import-check-update.
  name: 30MHz Import Check Update API
  phrasing_intents:
  - id: updateCollection
    intent: Rename a collection in an import check
    question: How do I rename one collection inside an import check?
  - id: updateCollectionOrder
    intent: Reorder the collections in an import check
    question: How do I change the order of collections in an import check?
  - id: updateDateEntry
    intent: Rename a date entry in an import check
    question: How do I rename a date entry inside an import check?
  - id: updateImportCheck
    intent: Update an import check
    question: How do I change the settings of an import check?
  phrasing_ops: 4
  slug: 30mhz-import-check-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The ingest API from 30MHz — 5 operation(s) for ingest.
  name: 30MHz Ingest API
  phrasing_intents:
  - id: deleteDataManualImportChecks
    intent: Delete manual import check data
    question: How do I remove a batch of manual sensor checks by their JSON keys?
  - id: getIngestImportCheckTemplate
    intent: Get an import check example call
    question: What does an example event look like for an import check?
  - id: ingestImportChecks
    intent: Ingest sensor data from external sources
    question: How do I send external sensor data to an import check?
  - id: updateManualImportChecks
    intent: Update manual sensor data
    question: How do I correct a mistake in manually entered sensor data?
  - id: updateManualImportChecksWithId
    intent: Update a manual import
    question: How do I correct a manually entered data row?
  phrasing_ops: 5
  slug: 30mhz-ingest-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The ingest-update API from 30MHz — 1 operation(s) for ingest-update.
  name: 30MHz Ingest Update API
  phrasing_intents:
  - id: updateImportCheckEvent
    intent: Update an import check event
    question: How do I mark an external sensor import check as failed?
  phrasing_ops: 1
  slug: 30mhz-ingest-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The integrate API from 30MHz — 13 operation(s) for integrate.
  name: 30MHz Integrate API
  phrasing_intents:
  - id: getConversationMessages
    intent: List messages in an agent conversation
    question: How do I read all the messages in an AI agent conversation?
  - id: sendMessageStream
    intent: Send a message to an agent conversation
    question: How do I send a message to an AI agent and start a run?
  - id: getDataForSensors
    intent: Get sensor data for a time
    question: How do I pull sensor data for a given time?
  - id: getImportCheck
    intent: Get an import check
    question: How do I look up one import check by its ID?
  - id: deleteImportCheck
    intent: Delete an import check
    question: How do I delete an import check?
  - id: getAllByOrganizationId
    intent: List import checks for an organization
    question: Which import checks exist in my organization?
  - id: createImportCheck
    intent: Create an import check
    question: How do I set up a new import check for a sensor?
  - id: updateImportCheck
    intent: Update an import check
    question: How do I change the settings of an existing import check?
  phrasing_ops: 19
  slug: 30mhz-integrate-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The integration API from 30MHz — 2 operation(s) for integration.
  name: 30MHz Integration API
  phrasing_intents:
  - id: activateIntegration
    intent: Activate an integration
    question: How do I turn on an integration for my installation?
  - id: deactivateIntegration
    intent: Deactivate an integration
    question: How do I turn off an integration for one installation?
  phrasing_ops: 2
  slug: 30mhz-integration-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The integrity-check API from 30MHz — 3 operation(s) for integrity-check.
  name: 30MHz Integrity Check API
  phrasing_intents:
  - id: uniqueMother
    intent: Check mother references are unique
    question: Are the mothers in the mothers table referenced exactly once?
  - id: motherIdsInLocationsExist
    intent: Check mother ids in locations exist
    question: Do all mother ids referenced in the locations table actually exist in the mothers table?
  - id: sensorLocationHasMother
    intent: Find sensor locations missing a mother
    question: Which locations have sensor checks but no mother assigned?
  phrasing_ops: 3
  slug: 30mhz-integrity-check-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The invoice API from 30MHz — 3 operation(s) for invoice.
  name: 30MHz Invoice API
  phrasing_intents:
  - id: getAllInvoices
    intent: List all invoices
    question: What invoices have been issued in Zensie?
  - id: addInvoice
    intent: Create an invoice
    question: How do I add a new invoice for a customer?
  - id: getInvoiceById
    intent: Get an invoice by id
    question: How do I look up one invoice by its id?
  - id: deleteInvoiceById
    intent: Delete an invoice
    question: How do I delete an invoice?
  - id: getInvoiceByCustomerRequestId
    intent: Find an invoice by customer request id
    question: How do I find the invoice for a customer request?
  phrasing_ops: 5
  slug: 30mhz-invoice-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The invoice-update API from 30MHz — 1 operation(s) for invoice-update.
  name: 30MHz Invoice Update API
  phrasing_intents:
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the due date of an invoice?
  phrasing_ops: 1
  slug: 30mhz-invoice-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The license API from 30MHz — 4 operation(s) for license.
  name: 30MHz License API
  phrasing_intents:
  - id: createOrganizationLicense
    intent: Assign a license to an organization
    question: How do I give an existing organization a license?
  - id: deleteOrganizationLicense
    intent: Remove a license from an organization
    question: How do I take a license away from an organization?
  - id: getLicenseById
    intent: Get a license by its ID
    question: What are the details of a license with a given ID?
  - id: putLicense
    intent: Replace a license's details
    question: How do I overwrite a license's name and service credentials?
  - id: deleteLicense
    intent: Delete a license
    question: How do I delete a license entirely?
  - id: patchLicense
    intent: Update a license's details
    question: How do I change just the name of a license?
  - id: getAllLicenses
    intent: List all licenses
    question: Which licenses exist in my account?
  - id: createLicense
    intent: Create a new license
    question: How do I create a new license for my service?
  phrasing_ops: 9
  slug: 30mhz-license-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The location API from 30MHz — 5 operation(s) for location.
  name: 30MHz Location API
  phrasing_intents:
  - id: getLocation
    intent: Look up a location by name
    question: How do I find the latitude and longitude of a location?
  - id: deleteLocation
    intent: Delete a location and its queue
    question: How do I remove a location along with its queue and IAM user?
  - id: createLocation
    intent: Create a new location
    question: How do I add a new location with a gateway cluster and timezone?
  - id: getAllPrivateLocations
    intent: List all private locations
    question: Which private locations exist across the whole system?
  - id: getPrivateLocationsForOrganization
    intent: List private locations for one organization
    question: What private locations belong to my organization?
  - id: getPublicLocations
    intent: List all public locations
    question: Which public locations are available?
  phrasing_ops: 6
  slug: 30mhz-location-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The location-update API from 30MHz — 2 operation(s) for location-update.
  name: 30MHz Location Update API
  phrasing_intents:
  - id: updateSite
    intent: Update a site's details
    question: How do I change the address or timezone of a site?
  - id: updateLocation
    intent: Update a location by name
    question: How do I rename a location or change its gateway cluster?
  phrasing_ops: 2
  slug: 30mhz-location-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The map API from 30MHz — 1 operation(s) for map.
  name: 30MHz Map API
  phrasing_intents:
  - id: putMap
    intent: Replace zones and data source coordinates on a map
    question: How do I overwrite all zones and data source coordinates on a site's map?
  - id: patchMap
    intent: Edit zones and data source coordinates on a map
    question: How do I move a data source marker on a site's map?
  phrasing_ops: 2
  slug: 30mhz-map-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The metric API from 30MHz — 3 operation(s) for metric.
  name: 30MHz Metric API
  phrasing_intents:
  - id: getMetric
    intent: Get a metric by type id
    question: How do I look up a metric by its type id?
  - id: deleteMetric
    intent: Remove a metric
    question: How do I delete a metric type?
  - id: getAllMetrics
    intent: List all metrics
    question: Which metric types are defined in my account?
  - id: createMetric
    intent: Create a metric
    question: How do I add a new metric type?
  - id: getConversions
    intent: List metrics with conversion options
    question: Which metrics can be converted into other units?
  phrasing_ops: 5
  slug: 30mhz-metric-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The metric-update API from 30MHz — 1 operation(s) for metric-update.
  name: 30MHz Metric Update API
  phrasing_intents:
  - id: updateMetric
    intent: Update a metric
    question: How do I rename a metric?
  phrasing_ops: 1
  slug: 30mhz-metric-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The mother API from 30MHz — 7 operation(s) for mother.
  name: 30MHz Mother API
  phrasing_intents:
  - id: getAllMothers
    intent: List all mothers
    question: Which mothers are registered in the system?
  - id: addMother
    intent: Add a mother
    question: How do I register a new mother with a MAC address?
  - id: getMotherAdminById
    intent: Get a mother with admin details
    question: What extra admin details come back for a mother?
  - id: getMotherById
    intent: Get a mother
    question: What are the basic details of a mother?
  - id: getMotherJsonVariable
    intent: Get a mother's JSON variable
    question: What JSON variable is stored for a mother?
  - id: getMotherStatusById
    intent: Get a mother's status
    question: Is a mother online or offline?
  - id: getMothersByOrganizationId
    intent: List a mother's mothers
    question: Which mothers belong to an organization?
  - id: removeMother
    intent: Remove a mother
    question: How do I remove a mother from the system?
  phrasing_ops: 8
  slug: 30mhz-mother-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The mother-template API from 30MHz — 2 operation(s) for mother-template.
  name: 30MHz Mother Template API
  phrasing_intents:
  - id: getAllMotherTemplates
    intent: List mother templates
    question: What mother templates are available for my ZENSIE account?
  - id: addMotherTemplate
    intent: Create a mother template
    question: How do I create a new mother template from a configuration?
  - id: getMotherTemplateById
    intent: Get a mother template
    question: How do I fetch one mother template by its id?
  - id: removeMotherTemplate
    intent: Delete a mother template
    question: Can I delete a mother template I no longer use?
  phrasing_ops: 4
  slug: 30mhz-mother-template-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The mother-template-update API from 30MHz — 1 operation(s) for mother-template-update.
  name: 30MHz Mother Template Update API
  phrasing_intents:
  - id: updateMotherTemplate
    intent: Update a mother template
    question: How do I rename a mother template?
  phrasing_ops: 1
  slug: 30mhz-mother-template-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The mother-update API from 30MHz — 1 operation(s) for mother-update.
  name: 30MHz Mother Update API
  phrasing_intents:
  - id: updateMother
    intent: Update a mother probe
    question: Can I change the location or remarks on a mother probe?
  phrasing_ops: 1
  slug: 30mhz-mother-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The news API from 30MHz — 1 operation(s) for news.
  name: 30MHz News API
  phrasing_intents:
  - id: getLastNewsArticles
    intent: Get the latest news articles
    question: What are the most recent news articles?
  phrasing_ops: 1
  slug: 30mhz-news-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notes API from 30MHz — 3 operation(s) for notes.
  name: 30MHz Notes API
  phrasing_intents:
  - id: createNote
    intent: Add a field note to a cultivation
    question: How do I record a field observation on a plant in a cultivation?
  - id: getNoteById
    intent: Get one field note
    question: What does a specific field note say?
  - id: putNote
    intent: Replace a field note
    question: Can I overwrite an entire note's category and description?
  - id: deleteNote
    intent: Delete a field note
    question: How do I remove a field note?
  - id: patchNote
    intent: Edit part of a field note
    question: Can I change just the description of a note?
  - id: getNotesByCultivationId
    intent: List notes for a cultivation
    question: What notes have been recorded for a cultivation?
  phrasing_ops: 6
  slug: 30mhz-notes-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification API from 30MHz — 4 operation(s) for notification.
  name: 30MHz Notification API
  phrasing_intents:
  - id: createNotification
    intent: Create a notification for a check
    question: How do I get a notification sent when a check crosses a condition?
  - id: getNotification
    intent: Get a notification
    question: What condition and check does a specific notification use?
  - id: putNotification
    intent: Replace a notification's condition
    question: How do I change the condition on an existing notification?
  - id: deleteNotification
    intent: Delete a notification
    question: How do I remove a notification I no longer need?
  - id: patchNotification
    intent: Change a notification's throttle or action
    question: Can I change how often a notification fires without replacing it?
  - id: getNotificationsInOrganization
    intent: List an organization's notifications
    question: Which notifications exist across my organization?
  - id: createNotificationInOrganization
    intent: Create a notification in an organization
    question: How do I create a notification scoped to a specific organization?
  - id: getCheckNotifications
    intent: List notifications for a check
    question: Which notifications fire when a particular check crosses its condition?
  phrasing_ops: 8
  slug: 30mhz-notification-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-follow API from 30MHz — 4 operation(s) for notification-follow.
  name: 30MHz Notification Follow API
  phrasing_intents:
  - id: createNotificationFollow
    intent: Follow a notification
    question: How do I follow a notification so I get updates?
  - id: deleteNotificationOfUser
    intent: Unfollow a notification
    question: How do I stop following a notification?
  - id: getNotificationFollow
    intent: List a user's notification follows
    question: Which notifications is a given user following in my organization?
  - id: getNotificationFollowCount
    intent: Count followers of notifications
    question: How many followers does each notification in an organization have?
  - id: getNotificationFollowers
    intent: List followers of a notification
    question: Who is following a particular notification?
  phrasing_ops: 5
  slug: 30mhz-notification-follow-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-follow-update API from 30MHz — 1 operation(s) for notification-follow-update.
  name: 30MHz Notification Follow Update API
  phrasing_intents:
  - id: updateNotificationFollow
    intent: Update a notification follow
    question: How do I change the follow status of a notification for a user?
  phrasing_ops: 1
  slug: 30mhz-notification-follow-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-settings API from 30MHz — 3 operation(s) for notification-settings.
  name: 30MHz Notification Settings API
  phrasing_intents:
  - id: addNotificationSetting
    intent: Add a user to a check's notifications
    question: How do I get a specific user notified when a check fails?
  - id: deleteNotificationSetting
    intent: Remove a user from a check's notifications
    question: Can I stop a user from getting notified about a check?
  - id: obtainAllNotificationSettingsForACheck
    intent: List notification settings for a check
    question: Which users are notified about a particular check?
  - id: obtainAllNotificationSettingsForOrganizationAndUser
    intent: List notification settings across an organization
    question: Which checks in my organization send notifications to a user?
  phrasing_ops: 4
  slug: 30mhz-notification-settings-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-settings-update API from 30MHz — 1 operation(s) for notification-settings-update.
  name: 30MHz Notification Settings Update API
  phrasing_intents:
  - id: updateNotificationSetting
    intent: Update a notification setting
    question: How do I change the notification settings for a user on a check?
  phrasing_ops: 1
  slug: 30mhz-notification-settings-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-topic API from 30MHz — 2 operation(s) for notification-topic.
  name: 30MHz Notification Topic API
  phrasing_intents:
  - id: getNotificationTopics
    intent: List notification topics
    question: Which notification topics are available to subscribe to?
  - id: createNotificationTopic
    intent: Create a notification topic
    question: How do I create a new notification topic for my app?
  - id: getNotificationTopic
    intent: Get a notification topic
    question: What condition does a specific notification topic use?
  - id: deleteNotificationTopic
    intent: Delete a notification topic
    question: How do I delete a notification topic I no longer need?
  phrasing_ops: 4
  slug: 30mhz-notification-topic-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-topic-follow API from 30MHz — 4 operation(s) for notification-topic-follow.
  name: 30MHz Notification Topic Follow API
  phrasing_intents:
  - id: createNotificationTopicFollow
    intent: Follow a notification topic
    question: How do I subscribe a user to a notification topic?
  - id: deleteNotificationTopicFollow
    intent: Unfollow a notification topic
    question: How do I stop a user from following a notification topic?
  - id: getNotificationTopicFollow
    intent: List a user's notification topic follows
    question: Which notification topics is a user following?
  - id: getNotificationTopicFollowCount
    intent: Count followers of notification topics
    question: How many people follow each notification topic?
  - id: getNotificationTopicFollowers
    intent: List followers of a notification topic
    question: Who is following a particular notification topic?
  phrasing_ops: 5
  slug: 30mhz-notification-topic-follow-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-topic-follow-update API from 30MHz — 1 operation(s) for notification-topic-follow-update.
  name: 30MHz Notification Topic Follow Update API
  phrasing_intents:
  - id: updateNotificationTopicFollow
    intent: Update a user's follow on a notification topic
    question: How do I change the notification methods a user is following on a topic?
  phrasing_ops: 1
  slug: 30mhz-notification-topic-follow-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-topic-update API from 30MHz — 1 operation(s) for notification-topic-update.
  name: 30MHz Notification Topic Update API
  phrasing_intents:
  - id: updateNotificationTopic
    intent: Update a notification topic
    question: How do I change the condition on an existing notification topic?
  phrasing_ops: 1
  slug: 30mhz-notification-topic-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The notification-update API from 30MHz — 1 operation(s) for notification-update.
  name: 30MHz Notification Update API
  phrasing_intents:
  - id: updateNotification
    intent: Update a notification
    question: Can I change the condition that triggers an existing notification?
  phrasing_ops: 1
  slug: 30mhz-notification-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The offer API from 30MHz — 2 operation(s) for offer.
  name: 30MHz Offer API
  phrasing_intents:
  - id: putOffer
    intent: Replace an offer
    question: How do I overwrite an offer with a new duration and extensions?
  - id: deleteOffer
    intent: Delete an offer
    question: How do I delete an offer I no longer need?
  - id: patchOffer
    intent: Change part of an offer
    question: Can I shorten an offer's duration without replacing it?
  - id: postOffer
    intent: Create an offer
    question: How do I create a new offer for a partner?
  phrasing_ops: 4
  slug: 30mhz-offer-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The order API from 30MHz — 4 operation(s) for order.
  name: 30MHz Order API
  phrasing_intents:
  - id: createInvoiceFromOrder
    intent: Create an invoice from an order
    question: How do I turn a completed order into an invoice?
  - id: getAllOrders
    intent: List all orders
    question: What orders exist in the system?
  - id: addOrder
    intent: Add a new order
    question: How do I place a new order?
  - id: getOrderById
    intent: Get an order
    question: How do I look up an order by its id?
  - id: deleteOrderById
    intent: Delete an order
    question: How do I delete an order?
  - id: getOrderByCustomerRequestId
    intent: Find an order by customer request id
    question: How do I find an order using the customer's request id?
  phrasing_ops: 6
  slug: 30mhz-order-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The order-update API from 30MHz — 1 operation(s) for order-update.
  name: 30MHz Order Update API
  phrasing_intents:
  - id: updateOrder
    intent: Update an order
    question: Can I change an order's status or priority?
  phrasing_ops: 1
  slug: 30mhz-order-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The organization API from 30MHz — 15 operation(s) for organization.
  name: 30MHz Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization
    question: How do I look up one organization by ID?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: obtainAllOrganizations
    intent: List all organizations
    question: Which organizations exist in the system?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getSite
    intent: Get a site
    question: How do I look up one site within an organization?
  - id: updateSite_1
    intent: Update a site
    question: How do I change a site's name or timezone?
  - id: activateLocation
    intent: Activate a location
    question: How do I activate a location?
  - id: activateSite
    intent: Activate a site
    question: How do I activate a site?
  phrasing_ops: 20
  slug: 30mhz-organization-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The organization-update API from 30MHz — 2 operation(s) for organization-update.
  name: 30MHz Organization Update API
  phrasing_intents:
  - id: updateOrganization
    intent: Update an organization's details
    question: Can I change the name or country of an organization?
  - id: updateOrganizationMembership
    intent: Change a user's role in an organization
    question: How do I promote a user to admin in an organization?
  phrasing_ops: 2
  slug: 30mhz-organization-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The partner API from 30MHz — 2 operation(s) for partner.
  name: 30MHz Partner API
  phrasing_intents:
  - id: createPartner
    intent: Create a partner
    question: How do I add a new partner to the platform?
  - id: updatePartner
    intent: Update a partner
    question: How do I rename an existing partner?
  - id: removePartner
    intent: Remove a partner
    question: How do I delete a partner from the platform?
  phrasing_ops: 3
  slug: 30mhz-partner-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The pricing API from 30MHz — 4 operation(s) for pricing.
  name: 30MHz Pricing API
  phrasing_intents:
  - id: addDefaultPricingForCurrency
    intent: Set default pricing for a currency
    question: How do I set the default price for a currency across my organization?
  - id: addPricingToOrganization
    intent: Add pricing for an organization
    question: How do I set pricing for a specific organization?
  - id: getPricingByOrganizationId
    intent: Get an organization's pricing
    question: What pricing is set for an organization?
  - id: getPricingByOrganizationIdByYearAndMonth
    intent: Get an organization's pricing for a month
    question: What did an organization pay for its hits in a given month?
  phrasing_ops: 4
  slug: 30mhz-pricing-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The pricing-update API from 30MHz — 1 operation(s) for pricing-update.
  name: 30MHz Pricing Update API
  phrasing_intents:
  - id: updatePricing
    intent: Update an organization's pricing record
    question: How do I change the pricing record for an organization?
  phrasing_ops: 1
  slug: 30mhz-pricing-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The product API from 30MHz — 2 operation(s) for product.
  name: 30MHz Product API
  phrasing_intents:
  - id: getAllProducts
    intent: List all products
    question: What products are available in the 30mhz catalog?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with its prices and stock?
  - id: getProduct
    intent: Get a product
    question: What are the details of one product?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from the catalog?
  phrasing_ops: 4
  slug: 30mhz-product-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The product-update API from 30MHz — 1 operation(s) for product-update.
  name: 30MHz Product Update API
  phrasing_intents:
  - id: updateProduct
    intent: Update a product's details
    question: How do I change the availability date of a product?
  phrasing_ops: 1
  slug: 30mhz-product-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The quote API from 30MHz — 3 operation(s) for quote.
  name: 30MHz Quote API
  phrasing_intents:
  - id: getAllQuotes
    intent: List all quotes
    question: What quotes have been created in ZENSIE?
  - id: addQuote
    intent: Create a quote
    question: How do I add a new quote for a customer request?
  - id: createOrderFromQuote
    intent: Convert a quote to an order
    question: How do I turn a quote into an order?
  - id: getQuoteById
    intent: Get a quote
    question: What are the details of a specific quote?
  - id: deleteQuoteById
    intent: Delete a quote
    question: How do I delete a quote?
  phrasing_ops: 5
  slug: 30mhz-quote-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The quote-update API from 30MHz — 1 operation(s) for quote-update.
  name: 30MHz Quote Update API
  phrasing_intents:
  - id: updateQuote
    intent: Update a quote's status or details
    question: Can I change the status of a quote after it has been sent?
  phrasing_ops: 1
  slug: 30mhz-quote-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The robocrops API from 30MHz — 13 operation(s) for robocrops.
  name: 30MHz Robocrops API
  phrasing_intents:
  - id: getConversationMessages
    intent: List messages in an AI agent conversation
    question: How do I see every message in an AI agent conversation?
  - id: sendMessageStream
    intent: Send a message to an AI agent conversation
    question: How do I send a message to an AI agent and start a run?
  - id: getDataForSensors
    intent: Get sensor data for a field
    question: How do I pull sensor data for a specific field?
  - id: getImportCheck
    intent: Get an import check
    question: How do I look up one import check by its ID?
  - id: deleteImportCheck
    intent: Delete an import check
    question: How do I delete an import check?
  - id: getAllByOrganizationId
    intent: List import checks for an organization
    question: Which import checks exist for my organization?
  - id: createImportCheck
    intent: Create an import check
    question: How do I set up a new import check for a sensor?
  - id: updateImportCheck
    intent: Update an import check
    question: How do I change the settings of an existing import check?
  phrasing_ops: 19
  slug: 30mhz-robocrops-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The sensor API from 30MHz — 3 operation(s) for sensor.
  name: 30MHz Sensor API
  phrasing_intents:
  - id: createSensor
    intent: Create a sensor check
    question: How do I add a new sensor check to an existing sensor?
  - id: createSensorForOrganization
    intent: Create a sensor check in an organization location
    question: How do I create a sensor check under an organization and location?
  - id: getVoltage
    intent: Get a sensor's current voltage level
    question: What is the current voltage reading of a sensor?
  phrasing_ops: 3
  slug: 30mhz-sensor-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The sensor-type API from 30MHz — 8 operation(s) for sensor-type.
  name: 30MHz Sensor Type API
  phrasing_intents:
  - id: getSensorType
    intent: Get a sensor type by id
    question: How do I look up one sensor type by its type id?
  - id: createSensorType
    intent: Create a sensor type (legacy endpoint)
    question: Can I define a new sensor type with a battery voltage warning level?
  - id: deleteSensorType
    intent: Delete a sensor type
    question: How do I remove a sensor type I no longer use?
  - id: getAllExternalSensorTypesByOrganization
    intent: List an organization's external sensor types
    question: Which external sensor types does an organization have?
  - id: getAllInternalSensorTypesByOrganizationAndLocation
    intent: List an organization's sensor types at a location
    question: What sensor types are used at a specific location of my organization?
  - id: getAllPrivateSensorTypes
    intent: List an organization's private sensor types
    question: Which sensor types are private to my organization?
  - id: createPrivateSensorType
    intent: Create a private sensor type for an organization
    question: How do I create a sensor type that only my organization can use?
  - id: getAllPublicSensorTypes
    intent: List all public sensor types
    question: What sensor types are available to everyone?
  phrasing_ops: 11
  slug: 30mhz-sensor-type-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The sensor-type-update API from 30MHz — 1 operation(s) for sensor-type-update.
  name: 30MHz Sensor Type Update API
  phrasing_intents:
  - id: updateSensorType
    intent: Update a sensor type
    question: How do I change the battery voltage thresholds for a sensor type?
  phrasing_ops: 1
  slug: 30mhz-sensor-type-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The share-sensor-type API from 30MHz — 9 operation(s) for share-sensor-type.
  name: 30MHz Share Sensor Type API
  phrasing_intents:
  - id: getSharedByOrganization
    intent: List sensor types shared by an organization
    question: Which sensor types has my organization shared with others?
  - id: getSharedSensorTypeSharedWith
    intent: Get who a sensor type was shared with
    question: Who has a particular sensor type been shared with?
  - id: shareSensorTypeWithGroup
    intent: Share a sensor type with a group
    question: How do I share a sensor type with a group of users?
  - id: shareSensorTypeWithOrganization
    intent: Share a sensor type with an organization
    question: Can I share a sensor type with another organization?
  - id: shareSensorTypeWithUser
    intent: Share a sensor type with a user
    question: How do I share a sensor type with a specific user?
  - id: sharedSensorTypesWithGroup
    intent: List sensor types shared with a group
    question: Which sensor types has a group been given access to?
  - id: sharedSensorTypesWithOrganization
    intent: List sensor types shared with an organization
    question: What sensor types has an organization been given access to?
  - id: sharedSensorTypesWithUser
    intent: List sensor types shared with a user
    question: Which sensor types has a user been given access to?
  phrasing_ops: 9
  slug: 30mhz-share-sensor-type-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The shared-check API from 30MHz — 7 operation(s) for shared-check.
  name: 30MHz Shared Check API
  phrasing_intents:
  - id: createSharedCheck
    intent: Share checks with users or groups
    question: How do I share a check with a colleague?
  - id: getSharedCheck
    intent: Get a shared check
    question: Who shared a particular check and when?
  - id: deleteSharedCheck
    intent: Delete a shared check
    question: How do I revoke a shared check?
  - id: getChecksFromOrganizationThatHaveBeenShared
    intent: List checks shared in an organization
    question: Which checks in my organization have been shared?
  - id: getChecksSharedByUser
    intent: List checks a user shared
    question: What checks has a colleague shared with others?
  - id: getChecksSharedWithUser
    intent: List checks shared with me
    question: Which checks have been shared with me?
  - id: listSharedCheckDetails
    intent: Get who shared a check
    question: Who shared a given check and with whom?
  - id: turnSharingOff
    intent: Stop sharing a check
    question: How do I stop sharing a check with others?
  phrasing_ops: 9
  slug: 30mhz-shared-check-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The shared-dashboard API from 30MHz — 6 operation(s) for shared-dashboard.
  name: 30MHz Shared Dashboard API
  phrasing_intents:
  - id: createSharedDashboard
    intent: Share dashboards with users
    question: How do I share a dashboard with a colleague?
  - id: getSharedDashboard
    intent: Get a shared dashboard
    question: How do I open a dashboard someone shared with me?
  - id: deleteSharedDashboard
    intent: Delete a shared dashboard
    question: How do I stop sharing a dashboard with someone?
  - id: getDashboardsFromOrganizationThatHaveBeenShared
    intent: List dashboards shared from an org
    question: Which dashboards in my organization have been shared?
  - id: getDashboardsSharedByUser
    intent: List dashboards shared by a user
    question: What dashboards has a particular user shared?
  - id: getDashboardsSharedWithUser
    intent: List dashboards shared with a user
    question: Which dashboards have been shared with me?
  - id: listSharedDashboardDetails
    intent: Get sharing details of a dashboard
    question: Who shared a dashboard and with whom?
  - id: turnSharingOffForDashboard
    intent: Stop sharing a dashboard
    question: How do I stop sharing a dashboard with everyone?
  phrasing_ops: 8
  slug: 30mhz-shared-dashboard-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The shared-dashboard-update API from 30MHz — 1 operation(s) for shared-dashboard-update.
  name: 30MHz Shared Dashboard Update API
  phrasing_intents:
  - id: updateSharedDashboard
    intent: Update a shared dashboard
    question: How do I rename a shared dashboard?
  phrasing_ops: 1
  slug: 30mhz-shared-dashboard-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The site API from 30MHz — 3 operation(s) for site.
  name: 30MHz Site API
  phrasing_intents:
  - id: getAllPermittedSites
    intent: List sites I am allowed to access
    question: Which sites can I see in Zensie?
  - id: getDataSourcesBySite
    intent: List data sources in a site
    question: What data sources are in a site?
  - id: getSiteByUuid
    intent: Get a site by UUID
    question: How do I look up a site using its UUID?
  phrasing_ops: 3
  slug: 30mhz-site-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The soil API from 30MHz — 3 operation(s) for soil.
  name: 30MHz Soil API
  phrasing_intents:
  - id: getPublicSoils
    intent: List all soil types
    question: What soil types are available to me?
  - id: createSoil
    intent: Create a soil type
    question: How do I add a new soil type with its permanent wilting point and total available water?
  - id: getSoilById
    intent: Get a soil type
    question: What are the details of a specific soil type?
  - id: putSoil
    intent: Replace a soil type
    question: How do I overwrite a soil type's category and field capacity?
  - id: deleteSoil
    intent: Delete a soil type
    question: How do I delete a soil type I no longer use?
  - id: patchSoil
    intent: Update a soil type
    question: Can I change just the category of a soil type?
  - id: getSoilsForOrganization
    intent: List soils for an organization
    question: Which soil types belong to my organization?
  phrasing_ops: 7
  slug: 30mhz-soil-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The stats API from 30MHz — 11 operation(s) for stats.
  name: 30MHz Stats API
  phrasing_intents:
  - id: aggregate
    intent: Aggregate sensor or web check data over time
    question: How do I get average, max and min values for my sensors over a time interval?
  - id: getCheckCondition
    intent: Check whether a sensor's last value meets its condition
    question: Is my sensor's last recorded value still within its condition?
  - id: getCheckEventsCountForTimeInterval
    intent: Count events for a sensor over a time interval
    question: How many events did a sensor record over the last day?
  - id: getCheckEventsForTimeRange
    intent: Count events for a sensor between two dates
    question: How many events did a sensor record between two dates?
  - id: getCheckLastRecordedState
    intent: Get the last recorded value of a sensor
    question: What was the most recent value recorded by my sensor?
  - id: getCheckStatsByInterval
    intent: Get sensor historical data over a time interval
    question: How has a sensor's value changed over the last day?
  - id: getCheckStatsByTimeInterval
    intent: Get sensor historical data between two dates
    question: How has a sensor's value changed between two dates?
  - id: getChecksLastRecordedStatInfo
    intent: Get the latest value of sensors
    question: What is the most recent reading of a sensor?
  phrasing_ops: 11
  slug: 30mhz-stats-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The status API from 30MHz — 12 operation(s) for status.
  name: 30MHz Status API
  phrasing_intents:
  - id: backupHealthCheck
    intent: Check whether S3 backups are being made
    question: Are backups being made to S3 right now?
  - id: IngestStatus
    intent: Check ingest check status for an organization
    question: Are ingest checks passing for my organization?
  - id: checksReadOperations
    intent: Compare database read check operations
    question: Did the database read checks drop during a period?
  - id: checksWriteOperations
    intent: Compare database write check operations
    question: Did the database write checks drop during a period?
  - id: cloudWatchAlarm
    intent: Get a specific CloudWatch alarm
    question: What is the status of a particular CloudWatch alarm?
  - id: cloudWatchAlarms
    intent: List CloudWatch alarms in the ALARM state
    question: Which CloudWatch alarms are currently in the ALARM state?
  - id: compareThroughput
    intent: Compare system throughput across locations
    question: Is throughput dropping at a particular location compared to global?
  - id: createLocationThroughputAlarms
    intent: Create throughput alarms for a location
    question: How do I set up throughput alarms for one location?
  phrasing_ops: 12
  slug: 30mhz-status-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The subscription API from 30MHz — 3 operation(s) for subscription.
  name: 30MHz Subscription API
  phrasing_intents:
  - id: getAllSubscriptions
    intent: List all license subscriptions
    question: Which license subscriptions exist across my organization?
  - id: createSubscription
    intent: Create a license subscription
    question: How do I create a subscription for a license?
  - id: getSubscriptionById
    intent: Get a subscription for a license
    question: What actions does a particular subscription allow?
  - id: putSubscription
    intent: Replace a subscription for a license
    question: How do I overwrite a subscription's actions?
  - id: deleteSubscription
    intent: Delete a subscription for a license
    question: How do I remove a subscription from a license?
  - id: patchSubscription
    intent: Update a subscription for a license
    question: Can I change just the actions on a subscription?
  - id: getSubscriptionsByLicenseId
    intent: List subscriptions for a license
    question: Which subscriptions use a given license?
  phrasing_ops: 7
  slug: 30mhz-subscription-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The subscription-assignment API from 30MHz — 3 operation(s) for subscription-assignment.
  name: 30MHz Subscription Assignment API
  phrasing_intents:
  - id: getAllSubscriptionAssignments
    intent: List all subscription assignments
    question: Which licenses are assigned to which subscriptions across my organizations?
  - id: createSubscriptionAssignment
    intent: Assign a license to a subscription
    question: How do I assign a license to a subscription for an organization?
  - id: deleteSubscriptionAssignment
    intent: Remove a license from a subscription
    question: How do I revoke a license assignment from a subscription?
  - id: getSubscriptionAssignmentForOrganization
    intent: Get a subscription assignment for an organization
    question: Which subscription is assigned to an organization?
  phrasing_ops: 4
  slug: 30mhz-subscription-assignment-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The swagger API from 30MHz — 4 operation(s) for swagger.
  name: 30MHz Swagger API
  phrasing_intents:
  - id: getCropSpaceFilteredJson
    intent: Get the integrate JSON definition
    question: Where is the integrate.json file for CropSpace?
  - id: getCropSpaceFilteredSwagger
    intent: Get the integrate Swagger definition
    question: Can I download the integrate Swagger file?
  - id: getRobocropsAPIDefinition
    intent: Get the robocrops Swagger definition
    question: Where is the robocrops Swagger definition?
  - id: getRobocropsAPIJson
    intent: Get the robocrops JSON definition
    question: Where is the robocrops.json file?
  phrasing_ops: 4
  slug: 30mhz-swagger-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The timezone API from 30MHz — 1 operation(s) for timezone.
  name: 30MHz Timezone API
  phrasing_intents:
  - id: getTimezones
    intent: List supported timezones
    question: Which timezones does ZENSIE support?
  phrasing_ops: 1
  slug: 30mhz-timezone-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The uptime API from 30MHz — 3 operation(s) for uptime.
  name: 30MHz Uptime API
  phrasing_intents:
  - id: getCheckUptimeBetweenDates
    intent: Get sensor uptime for a date range
    question: How much uptime did my sensors have between two dates?
  - id: getCheckUptimeByInterval
    intent: Get uptime for one sensor over an interval
    question: What was the uptime of one check over a given interval?
  - id: getChecksUptimeByInterval
    intent: Get uptime for sensors over an interval
    question: How do I get uptime for several checks over a time interval?
  phrasing_ops: 3
  slug: 30mhz-uptime-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The user API from 30MHz — 18 operation(s) for user.
  name: 30MHz User API
  phrasing_intents:
  - id: getUser
    intent: Get my own user profile
    question: What information is stored about the user who is signed in?
  - id: signUp
    intent: Sign up a new user with an invitation
    question: How do I sign up a new user using an invitation token?
  - id: changePassword
    intent: Confirm a password change with an authorization code
    question: How do I confirm a password change using the code emailed to me?
  - id: getAllUsers
    intent: List all users in the system
    question: Which users exist in the Zensie system?
  - id: registerUser
    intent: Register a guest user not in an organization
    question: How do I register a new guest user who isn't part of any organization?
  - id: activateUser
    intent: Activate a new user added to an organization
    question: How do I activate a new user who was added as an organization member?
  - id: getAllAccountManagers
    intent: List all account managers
    question: Who are the account managers in Zensie?
  - id: getOrganizationMemberships
    intent: List my memberships in one organization
    question: Which organizations am I a member of?
  phrasing_ops: 19
  slug: 30mhz-user-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The user-update API from 30MHz — 2 operation(s) for user-update.
  name: 30MHz User Update API
  phrasing_intents:
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's timezone or language settings?
  - id: addFavoritePage
    intent: Add a favorite page for a user
    question: How do I add a web page to a user's favorites?
  - id: removeFavoritePage
    intent: Remove a favorite page for a user
    question: How do I remove a web page from a user's favorites?
  phrasing_ops: 3
  slug: 30mhz-user-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The userconfig API from 30MHz — 2 operation(s) for userconfig.
  name: 30MHz Userconfig API
  phrasing_intents:
  - id: getAllConfigsForUser
    intent: List all user configs
    question: What config values are stored for a user?
  - id: createUserConfig
    intent: Create a config for a user
    question: How do I add a new config key and value for a user?
  - id: getUserConfigForUser
    intent: Get one user config
    question: What value is stored for a specific config key of a user?
  - id: putUserConfig
    intent: Replace a user config
    question: How do I overwrite a user config value entirely?
  - id: deleteUserConfig
    intent: Delete a user config
    question: How do I remove a config key from a user?
  - id: patchUserConfig
    intent: Patch a user config
    question: Can I change just the value of a user config without resending the key?
  phrasing_ops: 6
  slug: 30mhz-userconfig-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The util API from 30MHz — 3 operation(s) for util.
  name: 30MHz Util API
  phrasing_intents:
  - id: sendContactMessage
    intent: Contact ZENSIE support
    question: How do I send a message to the ZENSIE support team?
  - id: obtainCountries
    intent: List countries ZENSIE supports
    question: Which countries does ZENSIE support?
  - id: obtainWhiteListAWSIPs
    intent: Get the IP ranges ZENSIE needs whitelisted
    question: Which AWS IP ranges must I allow for ZENSIE?
  phrasing_ops: 3
  slug: 30mhz-util-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The widget API from 30MHz — 4 operation(s) for widget.
  name: 30MHz Widget API
  phrasing_intents:
  - id: listWidgets
    intent: List the widgets on a dashboard
    question: Which widgets are on a particular dashboard?
  - id: createWidgets
    intent: Add widgets to a dashboard
    question: How do I add a new widget to a dashboard?
  - id: getWidget
    intent: Get a widget
    question: What type and configuration does a widget have?
  - id: deleteWidget
    intent: Delete a widget
    question: How do I remove a widget from its dashboard?
  - id: cloneWidgetInDashboard
    intent: Clone a widget to another dashboard
    question: Can I copy a widget into a different dashboard?
  - id: createOrganizationWidgets
    intent: Add widgets to an organization
    question: How do I add widgets to an organization?
  phrasing_ops: 6
  slug: 30mhz-widget-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The widget-update API from 30MHz — 1 operation(s) for widget-update.
  name: 30MHz Widget Update API
  phrasing_intents:
  - id: updateWidget
    intent: Update a widget's configuration
    question: How do I change the chart title or subtitle of a widget?
  phrasing_ops: 1
  slug: 30mhz-widget-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The xbee-factory API from 30MHz — 3 operation(s) for xbee-factory.
  name: 30MHz Xbee Factory API
  phrasing_intents:
  - id: getFactory
    intent: Read an XBee's factory configuration
    question: What factory settings does a particular XBee module have?
  - id: saveFactory
    intent: Save an XBee factory configuration
    question: How do I store factory configurations for an XBee module?
  - id: removeFactory
    intent: Remove an XBee factory configuration
    question: Can I delete the factory configuration for an XBee module?
  - id: getFactoryHistory
    intent: List an XBee's factory configuration history
    question: Which factory configurations has an XBee module had over time?
  - id: getTestResultHistory
    intent: List an XBee's factory test result history
    question: What factory test results have been recorded for an XBee?
  phrasing_ops: 5
  slug: 30mhz-xbee-factory-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The xbee-factory-update API from 30MHz — 1 operation(s) for xbee-factory-update.
  name: 30MHz Xbee Factory Update API
  phrasing_intents:
  - id: updateFactoryConfiguration
    intent: Update an XBee's factory configuration
    question: How do I push a new factory configuration to an XBee?
  phrasing_ops: 1
  slug: 30mhz-xbee-factory-update-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The zone API from 30MHz — 2 operation(s) for zone.
  name: 30MHz Zone API
  phrasing_intents:
  - id: putZone
    intent: Replace a zone's definition
    question: How do I overwrite a zone's polygon and soil type in one call?
  - id: deleteZone
    intent: Delete a zone
    question: How do I remove a zone from a site?
  - id: patchZone
    intent: Update a zone
    question: How do I change just the name or color of a zone?
  - id: createZone
    intent: Create a zone
    question: How do I add a new zone to a site?
  phrasing_ops: 4
  slug: 30mhz-zone-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The app-installation API from 30MHz — 10 operation(s) for app-installation.
  name: 30MHz App Installation API
  phrasing_intents:
  - id: activateAppInstallation
    intent: Activate an app installation
    question: How do I turn on an app installation that is inactive?
  - id: deactivateAppInstallation
    intent: Deactivate an app installation
    question: How do I turn off an app installation?
  - id: putDynamicConfiguration
    intent: Set a dynamic configuration value
    question: How do I overwrite a dynamic configuration value for an app installation?
  - id: deleteAppConfiguration
    intent: Delete a dynamic configuration
    question: How do I remove a configuration key from an app installation?
  - id: patchDynamicConfiguration
    intent: Patch a dynamic configuration
    question: How do I change one configuration value on an app installation without touching the others?
  - id: getAppInstallation
    intent: Get an app installation
    question: What are the details of a particular app installation?
  - id: uninstallApp
    intent: Uninstall an app installation
    question: How do I uninstall an app from an organization?
  - id: getAppInstallationConfiguration
    intent: Get an app installation's active configuration
    question: What configuration values are currently active for an app installation?
  phrasing_ops: 13
  slug: 30mhz-app-installation-api
- baseURL: https://api.30mhz.com/api
  baseurl_source: declared
  description: The customer-registration API from 30MHz — 3 operation(s) for customer-registration.
  name: 30MHz Customer Registration API
  phrasing_intents:
  - id: activateRegistration
    intent: Activate a pending customer registration
    question: How do I activate a new customer registration that is still pending?
  - id: removeRegistration
    intent: Remove a customer registration
    question: How do I delete a customer registration?
  - id: createRegistration
    intent: Create a pending customer registration
    question: How do I register a new customer for an offer?
  phrasing_ops: 3
  slug: 30mhz-customer-registration-api
artifact_total: 140
asyncapis:
- description: ''
  name: 30Mhz Event Surface
  slug: 30mhz-event-surface
common:
- group: company
  title: ''
  type: Blog
  url: https://30mhz.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://30mhz.com/news/feed/
- group: other
  href: https://artifacts.apis.io/30mhz/capabilities/30mhz-capability-edges.yml
  title: 30MHz Business Capability Map
  type: CapabilityMap
  url: capabilities/30mhz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/30mhz/agentic-access/30mhz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/30mhz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/30mhz/security/30mhz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/30mhz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/30mhz/authentication/30mhz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/30mhz-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://30mhz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.30mhz.com/developer-docs
- group: docs
  title: ''
  type: Documentation
  url: https://support.30mhz.com/developer-docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.30mhz.com/api/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://support.30mhz.com/create-an-api-key
- group: operate
  title: ''
  type: Support
  url: https://support.30mhz.com/get-help
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.30mhz.com/
- group: company
  title: ''
  type: Blog
  url: https://www.30mhz.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/30mhz
- group: commercial
  title: ''
  type: Pricing
  url: https://www.30mhz.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.30mhz.com/book-demo/
- group: start
  title: ''
  type: Login
  url: https://zensie.30mhz.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://30mhz.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://30mhz.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.30mhz.com/whats-new
- group: operate
  href: https://artifacts.apis.io/30mhz/changelog/30mhz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/30mhz-changelog.yml
- group: design
  href: https://artifacts.apis.io/30mhz/conventions/30mhz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/30mhz-conventions.yml
- group: design
  href: https://artifacts.apis.io/30mhz/errors/30mhz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/30mhz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/30mhz/lifecycle/30mhz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/30mhz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/30mhz/conformance/30mhz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/30mhz-conformance.yml
- group: design
  href: https://artifacts.apis.io/30mhz/data-model/30mhz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/30mhz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/30mhz/rate-limits/30mhz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/30mhz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/30mhz/plans/30mhz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/30mhz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/30mhz/llms/30mhz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/30mhz-llms.txt
- group: other
  href: https://artifacts.apis.io/30mhz/overlays/30mhz-zensie-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/30mhz-zensie-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/30mhz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/30mhz/mcp/30mhz-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/30mhz-mcp.yml
- group: other
  href: https://artifacts.apis.io/30mhz/privacy/30mhz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/30mhz-privacy-policy.yml
created: '2026-09-05'
description: 30MHz is a Rotterdam-based horticulture technology company that builds a wireless sensor network and the ZENSIE data platform for greenhouse and controlled-environment growers. Battery-powered sensors capture temperature, humidity, PAR/light, CO2, substrate moisture and EC in the crop, stream it to ZENSIE over LoRa gateways, and surface it as dashboards, maps, alerts, cultivation strategies and AI-generated growing advice. The platform integrates with climate computers (Priva, Hoogendoorn, Ridder) and third-party data services such as Meteomatics weather, and exposes a public REST API — the ZENSIE API at api.30mhz.com — covering sensors, checks (data sources), data query and ingest, dashboards, widgets, organizations, notifications, locations, zones, cultivations, licensing and billing, so growers, advisors and technology partners can push data into the platform and pull it back out into their own systems.
finops:
- has_sources: true
  method: derived
  name: 30MHz Finops
  primary_unit: location
  service_category: ''
  slug: 30mhz-finops
  template: false
image: https://www.30mhz.com/wp-content/uploads/2026/04/Infographic-for-greenbg-1536x571.png
layout: provider
modified: '2026-10-06'
name: 30MHz
nav: Providers
network: true
overview: '30MHz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 127 APIs, including Admin API, Agent API, App API, and 124 more. Tagged areas include Horticulture, Agriculture, AgTech, Sensors, and IoT.


  The 30MHz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  30MHz''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 27 more developer resources.'
plans:
- name: 30MHz Plans Pricing
  plan_count: 5
  slug: 30mhz-plans-pricing
- name: 30MHz Price Estimates
  plan_count: 0
  slug: 30mhz-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: 30MHz Rate Limits
  slug: 30mhz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: 30MHz API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 18
  slug: 30mhz-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.09
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 59.6
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 127
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/30mhz/30mhz-2026-10-11T092036.png
security:
- kind: authentication
  name: 30MHz Authentication
  slug: 30mhz-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 30MHz Domain Security
  slug: 30mhz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Export 30MHz data in bulk
  slug: 30mhz-export-data
  url: https://artifacts.apis.io/30mhz/skills/30mhz-export-data.md
- name: Monitor a 30MHz sensor network
  slug: 30mhz-monitor-network-health
  url: https://artifacts.apis.io/30mhz/skills/30mhz-monitor-network-health.md
- name: Push external data into 30MHz
  slug: 30mhz-push-data-into-zensie
  url: https://artifacts.apis.io/30mhz/skills/30mhz-push-data-into-zensie.md
- name: Query 30MHz sensor data
  slug: 30mhz-query-sensor-data
  url: https://artifacts.apis.io/30mhz/skills/30mhz-query-sensor-data.md
slug: 30mhz
tags:
- Horticulture
- Agriculture
- AgTech
- Sensors
- IoT
- Greenhouse
- Climate Monitoring
- Time Series Data
- Data Platform
- Netherlands
website: https://30mhz.com/
---
