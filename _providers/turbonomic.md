---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 2
  name: IBM Turbonomic Agentic Access
  operation_count: 450
  slug: turbonomic-agentic-access
  summary_line: 450 operations · 168 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Retrieve, accept, and reject optimization actions
  name: IBM Turbonomic Actions API
  phrasing_intents:
  - id: getEntityActions
    intent: List pending optimization actions for an entity
    question: What optimization actions are pending for a specific VM or container?
  - id: getMarketActions
    intent: List pending optimization actions for a market
    question: Which optimization actions are pending across my whole market?
  - id: getActionByUuid
    intent: Get a pending optimization action
    question: What does a specific pending optimization action propose?
  - id: getActions
    intent: List all pending optimization actions
    question: What optimization actions are pending across the whole platform?
  - id: getActionsByUuidsQuery
    intent: Filter pending actions by scope
    question: Can I filter pending actions to only those affecting certain entities?
  - id: getAvailActionModes
    intent: List available optimization action modes
    question: Which optimization action modes are available?
  - id: getActionDetailsByUuids
    intent: Get details for several actions
    question: Can I fetch the details of multiple pending actions at once?
  - id: getActionStatsByUuidsQuery
    intent: Get action statistics for action UUIDs
    question: Can I get action statistics for several action UUIDs at once?
  phrasing_ops: 12
  slug: turbonomic-actions-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Authenticate and manage sessions
  name: IBM Turbonomic Authentication API
  phrasing_intents:
  - id: loginUser
    intent: Log in to Turbonomic
    question: How do I get a session token to call the Turbonomic API?
  - id: logoutUser
    intent: Log out of Turbonomic
    question: How do I end my Turbonomic session and invalidate the token?
  phrasing_ops: 2
  slug: turbonomic-authentication-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Query and manage entities (VMs, containers, applications, storage)
  name: IBM Turbonomic Entities API
  phrasing_intents:
  - id: getEntities
    intent: List all entities in the environment
    question: Which VMs, containers and applications are in my Turbonomic environment?
  - id: getEntityByUuid
    intent: Get a single entity by ID
    question: How do I look up one entity by its unique ID?
  - id: getEntityActions
    intent: List pending optimization actions for an entity
    question: What optimization actions are pending for a specific VM?
  - id: getEntityStats
    intent: Get utilization statistics for an entity
    question: What has a VM's CPU and memory utilization looked like over the last month?
  - id: getEntityByUuid
    intent: Get an entity by its UUID
    question: Can I retrieve an entity when I know its UUID?
  - id: getCurrentActionsByEntityUuid
    intent: List current actions on an entity (cursor-based)
    question: What actions are currently recommended for an infrastructure entity?
  - id: getActionsByEntityUuid
    intent: Filter an entity's actions via POST body
    question: How do I filter an entity's recommendations by cost savings range?
  - id: getActionCountStatsByEntityUuid
    intent: Count an entity's filtered actions
    question: How many actions on an entity fall in a savings range?
  phrasing_ops: 24
  slug: turbonomic-entities-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Create and manage logical groups of entities
  name: IBM Turbonomic Groups API
  phrasing_intents:
  - id: getGroups
    intent: List entity groups
    question: Which entity groups are defined in my Turbonomic environment?
  - id: createGroup
    intent: Create an entity group
    question: How do I create a group of virtual machines for policy application?
  - id: getGroupByUuid
    intent: Get an entity group by UUID
    question: What are the details of one entity group?
  - id: updateGroup
    intent: Update an entity group
    question: Can I rename an existing entity group?
  - id: deleteGroup
    intent: Delete an entity group
    question: How do I delete an entity group?
  - id: getGroupByUuid
    intent: Get a group by UUID
    question: How do I look up a Turbonomic group by its UUID?
  - id: editGroup
    intent: Edit a group by UUID
    question: How do I rename a group I already have?
  - id: deleteGroup
    intent: Delete a group by UUID
    question: How do I delete a Turbonomic group?
  phrasing_ops: 24
  slug: turbonomic-groups-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Access Turbonomic markets and projected states
  name: IBM Turbonomic Markets API
  phrasing_intents:
  - id: getMarkets
    intent: List all optimization markets
    question: What simulation markets exist for testing optimization actions?
  - id: getMarketActions
    intent: List pending actions in a market
    question: Which optimization actions are still pending in a market?
  - id: getMarketActionStats
    intent: Summarize actions in a market
    question: What are the aggregate statistics for actions in a market?
  - id: getMarketByUuid
    intent: Get a money market by UUID
    question: Can I fetch a Turbonomic money market's details using its UUID?
  - id: executeOperation
    intent: Run an action on a money market
    question: Can I execute a sell or buy operation on a money market?
  - id: deleteMarketByUuid
    intent: Delete a money market
    question: Can I delete a money market by its UUID?
  - id: getCurrentActionsByMarketUuid
    intent: List current actions for a money market
    question: What actions are currently in progress for a money market?
  - id: getActionsByMarketUuid
    intent: Search a money market's actions
    question: Can I search a money market's actions by description or risk level?
  phrasing_ops: 25
  slug: turbonomic-markets-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage automation and placement policies
  name: IBM Turbonomic Policies API
  phrasing_intents:
  - id: getPolicies
    intent: List automation and placement policies
    question: Which automation and placement policies are defined in Turbonomic?
  - id: createPolicy
    intent: Create an automation or placement policy
    question: How do I create a new automation policy?
  - id: getPolicyByUuid
    intent: Get a policy by UUID
    question: How do I fetch one policy by its UUID?
  - id: updatePolicy
    intent: Update an existing policy
    question: How do I rename an existing policy?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I delete a policy?
  - id: getPolicyByUuid
    intent: Get a policy by policyUuid
    question: Can I fetch a policy using the policyUuid path parameter?
  phrasing_ops: 6
  slug: turbonomic-policies-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Retrieve historical and projected resource statistics
  name: IBM Turbonomic Statistics API
  phrasing_intents:
  - id: getEntityStats
    intent: Get utilization statistics for an entity
    question: How much CPU and memory has a VM used over the last month?
  - id: getMarketActionStats
    intent: Get action statistics for a market
    question: What actions have been taken in a market, by action mode?
  - id: getStats
    intent: Get aggregated statistics for entities
    question: Can I get aggregated utilization statistics for a set of entities?
  phrasing_ops: 3
  slug: turbonomic-statistics-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage discovery targets and integrations
  name: IBM Turbonomic Targets API
  phrasing_intents:
  - id: getTargets
    intent: List discovery targets
    question: Which cloud accounts, hypervisors and container platforms are configured as discovery targets?
  - id: addTarget
    intent: Add a discovery target
    question: How do I add an AWS or Azure cloud account as a discovery target?
  - id: getTargetByUuid
    intent: Get a discovery target by UUID
    question: What are the details of one discovery target when I know its UUID?
  - id: getTargetsHealth
    intent: List targets by health state
    question: Which discovery targets are in a failed health state?
  - id: getRegisteredTargetProperties
    intent: List target properties
    question: What properties can I set on a discovery target?
  - id: getProbes
    intent: List probe types
    question: What probe types does Turbonomic support?
  - id: getTargetStats
    intent: Get target statistics
    question: How many targets of each type are configured?
  - id: getTarget
    intent: Get a discovered target
    question: How do I look up a discovered datacenter or cloud account by its UUID?
  phrasing_ops: 15
  slug: turbonomic-targets-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Manage resource and hardware templates
  name: IBM Turbonomic Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List resource and hardware templates
    question: What resource and hardware templates are defined in Turbonomic?
  - id: createTemplate
    intent: Create a resource or hardware template
    question: How do I define a new hardware template for VMs?
  - id: getTemplateByUuid
    intent: Get a template by UUID
    question: How do I look up one template by its UUID?
  - id: deleteTemplate
    intent: Delete a template by UUID
    question: How do I delete a template I no longer need?
  - id: getCpuList
    intent: List CPU models for host templates
    question: Which CPU models can I choose when creating a host template?
  - id: getTemplatesByTypeOrUuid
    intent: Get templates by type or UUID
    question: How do I fetch a template when I only know its type name?
  - id: editTemplate
    intent: Edit a template's properties
    question: How do I change the CPU model or price of an existing template?
  - id: deleteTemplateByUuid
    intent: Permanently delete a Turbonomic template
    question: What happens when I get rid of a Turbonomic template I no longer use?
  phrasing_ops: 8
  slug: turbonomic-templates-api
- baseURL: https://{turbonomic_host}/api/v3
  baseurl_source: declared
  description: Explore infrastructure topology and supply chains
  name: IBM Turbonomic Topology API
  phrasing_intents:
  - id: getTopologyDefinitions
    intent: Get topology definitions
    question: What infrastructure relationships and supply chains does Turbonomic model?
  phrasing_ops: 1
  slug: turbonomic-topology-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Admin API from IBM Turbonomic — 9 operation(s) for admin.
  name: IBM Turbonomic Admin API
  phrasing_intents:
  - id: getAuditLogs
    intent: Get the audit log
    question: How do I see who changed what in Turbonomic?
  - id: getDeploymentInfo
    intent: Get the deployment info
    question: What version and build is my Turbonomic deployment on?
  - id: getDiagnostics
    intent: Download the diagnostics file
    question: Can I download the diagnostics file for troubleshooting?
  - id: generateDiagnostics
    intent: Generate diagnostics
    question: How do I generate a fresh diagnostics bundle?
  - id: exportDevDiagData
    intent: Export diagnostics to S3
    question: Can I export local diagnostics to S3 for a UAT case?
  - id: exportDiagDataToIBM
    intent: Export diagnostics to IBM
    question: How do I send diagnostics to IBM for a support case?
  - id: getHealth
    intent: Check the health of components
    question: Is my Turbonomic deployment healthy?
  - id: getProxyInfo
    intent: Get the HTTP proxy settings
    question: What HTTP proxy is configured for this deployment?
  phrasing_ops: 12
  slug: turbonomic-admin-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Authorization API from IBM Turbonomic — 2 operation(s) for authorization.
  name: IBM Turbonomic Authorization API
  phrasing_intents:
  - id: listClients
    intent: List OAuth2 clients
    question: Which OAuth2 clients are registered in Turbonomic?
  - id: createClient
    intent: Register an OAuth2 client
    question: How do I register a new OAuth2 client for my app?
  - id: deleteClient
    intent: Delete an OAuth2 client
    question: How do I revoke an OAuth2 client I no longer use?
  phrasing_ops: 3
  slug: turbonomic-authorization-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Business Units API from IBM Turbonomic — 8 operation(s) for business units.
  name: IBM Turbonomic Business Units API
  phrasing_intents:
  - id: getBusinessUnits
    intent: List business units
    question: Which business units exist in my account?
  - id: createBusinessUnit
    intent: Create a business unit
    question: How do I create a new business unit for a cloud account?
  - id: getBusinessUnitByUuid
    intent: Get a business unit
    question: What are the details of one business unit?
  - id: editBusinessUnit
    intent: Edit a business unit
    question: How do I change the name or budget of an existing business unit?
  - id: deleteBusinessUnit
    intent: Delete a business unit
    question: How do I delete a business unit I no longer need?
  - id: getCurrentActions
    intent: List current actions for a business unit
    question: What actions is Turbonomic currently taking on a business unit?
  - id: getBusinessUnitActions
    intent: Search actions for a business unit
    question: Which actions have been taken on a business unit over a time period?
  - id: getActionCountStatsByUuid
    intent: Count filtered actions for a business unit
    question: How many actions were taken on a business unit in a time window?
  phrasing_ops: 13
  slug: turbonomic-business-units-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Clients API from IBM Turbonomic — 4 operation(s) for clients.
  name: IBM Turbonomic Clients API
  phrasing_intents:
  - id: getClientConfiguration
    intent: Get client network configuration
    question: What configuration is set for the client network?
  - id: getClientNetworkSites
    intent: List client network sites
    question: Which network sites are registered for my client?
  - id: revokeClientNetworkSites
    intent: Revoke network access for all client sites
    question: How do I revoke network access for all client network sites at once?
  - id: getSiteInformation
    intent: Get information about a client network site
    question: What details are available for one client network site?
  - id: getClientNetworkTokens
    intent: List client network tokens
    question: Which network tokens have been issued for my client?
  - id: createClientNetwork
    intent: Create a client network token
    question: How do I issue a new network token for a client?
  - id: deleteClientNetwork
    intent: Delete a client network token
    question: How do I delete a client network token by its ID?
  phrasing_ops: 7
  slug: turbonomic-clients-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The [IN DEVELOPMENT] API from IBM Turbonomic — 106 operation(s) for [in development].
  name: IBM Turbonomic [IN DEVELOPMENT] API
  slug: turbonomic-in-development-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The [INTERNAL USE - NOT SUPPORTED] API from IBM Turbonomic — 36 operation(s) for [internal use - not supported].
  name: IBM Turbonomic [INTERNAL USE - NOT SUPPORTED] API
  phrasing_intents:
  - id: exportDiagData
    intent: Export diagnostics to support
    question: How do I export Turbonomic diagnostics to send to support?
  - id: getProductCapabilities
    intent: List product capabilities and configurations
    question: What product capabilities and configurations does Turbonomic report?
  - id: getTelemetry
    intent: Check telemetry status
    question: Is telemetry enabled on my Turbonomic instance?
  - id: setTelemetry
    intent: Enable or disable telemetry
    question: How do I turn telemetry on or off?
  - id: getTelemetryData
    intent: Get the telemetry dataset
    question: What telemetry data is currently collected?
  - id: askAiQuestion
    intent: Ask the AI service a question
    question: How do I ask the Turbonomic AI assistant a question?
  - id: cancelAiRequest
    intent: Cancel an AI request
    question: How do I cancel an AI request that is still running?
  - id: feedbackAiQuestion
    intent: Submit feedback on an AI response
    question: How do I tell the AI whether a response was helpful?
  phrasing_ops: 47
  slug: turbonomic-internal-use-not-supported-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Licenses API from IBM Turbonomic — 3 operation(s) for licenses.
  name: IBM Turbonomic Licenses API
  phrasing_intents:
  - id: indexLicenses
    intent: List licenses
    question: Which licenses are installed in Turbonomic?
  - id: createLicensesFromMultipartFiles
    intent: Add licenses from files
    question: How do I upload license files to Turbonomic?
  - id: getLicenseSummary
    intent: Get the license summary
    question: What does my current license summary show?
  - id: deleteLicense
    intent: Delete a license
    question: How do I remove a license?
  phrasing_ops: 4
  slug: turbonomic-licenses-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Notifications API from IBM Turbonomic — 3 operation(s) for notifications.
  name: IBM Turbonomic Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List system notifications
    question: What system-level notifications have been raised in Turbonomic?
  - id: getNotificationStats
    intent: Get notification statistics for a period
    question: How many notifications were raised in a given time window?
  - id: getNotificationByUuid
    intent: Get a system notification
    question: What does a specific system notification say?
  phrasing_ops: 3
  slug: turbonomic-notifications-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Parking API from IBM Turbonomic — 5 operation(s) for parking.
  name: IBM Turbonomic Parking API
  phrasing_intents:
  - id: bulkAction
    intent: Park or unpark entities in bulk
    question: How do I park a batch of entities in one request?
  - id: addEnforcementPauses
    intent: Pause enforcement on parkable entities
    question: How do I temporarily stop enforcement on parked entities?
  - id: deleteEnforcementPauses
    intent: Remove enforcement pauses on parkable entities
    question: How do I lift enforcement pauses on parked entities?
  - id: getParkableEntities
    intent: List parkable entities
    question: Which entities can be parked?
  - id: getParkingPolicies
    intent: List parking policies
    question: What parking policies are configured?
  - id: addPolicy
    intent: Create a parking policy
    question: How do I create a policy that parks entities when they meet a condition?
  - id: getParkingPolicyByUuid
    intent: Get a parking policy
    question: What are the criteria and impacts of one parking policy?
  - id: updatePolicy
    intent: Update a parking policy
    question: How do I change the impacts of an existing parking policy?
  phrasing_ops: 9
  slug: turbonomic-parking-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Plan Destinations API from IBM Turbonomic — 2 operation(s) for plan destinations.
  name: IBM Turbonomic Plan Destinations API
  phrasing_intents:
  - id: getPlanDestinations
    intent: List plan destinations
    question: Which plan destinations are configured for a business unit?
  - id: uploadToPlanDestination
    intent: Upload plan results to a destination
    question: How do I upload plan results to a plan destination?
  - id: getPlanDestinationById
    intent: Get a plan destination
    question: What are the details of one plan destination?
  phrasing_ops: 3
  slug: turbonomic-plan-destinations-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reporting API from IBM Turbonomic — 1 operation(s) for reporting.
  name: IBM Turbonomic Reporting API
  phrasing_intents:
  - id: getSaaSReportingConfiguration
    intent: Get the SaaS reporting configuration
    question: What SaaS reporting configuration is currently set?
  - id: setSaaSReportingConfiguration
    intent: Configure SaaS reporting
    question: How do I turn on SaaS reporting?
  - id: deleteSaaSReportingConfiguration
    intent: Delete the SaaS reporting configuration
    question: How do I remove the SaaS reporting configuration?
  phrasing_ops: 3
  slug: turbonomic-reporting-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reservations API from IBM Turbonomic — 3 operation(s) for reservations.
  name: IBM Turbonomic Reservations API
  phrasing_intents:
  - id: getAllReservations
    intent: List resource reservations
    question: Which workloads have reservations on my clusters?
  - id: createReservationForDemand
    intent: Reserve resources for a workload
    question: How do I reserve resources for a workload that isn't deployed yet?
  - id: getReservationAwareStats
    intent: Get reservation-aware stats for an entity
    question: How much of a cluster's capacity is already reserved?
  - id: getReservationByID
    intent: Get a reservation's details
    question: What are the details of a specific reservation?
  - id: deleteReservationByID
    intent: Delete a reservation
    question: How do I remove a reservation I no longer need?
  phrasing_ops: 5
  slug: turbonomic-reservations-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Reserved Instances API from IBM Turbonomic — 3 operation(s) for reserved instances.
  name: IBM Turbonomic Reserved Instances API
  slug: turbonomic-reserved-instances-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Savings Investments API from IBM Turbonomic — 1 operation(s) for savings investments.
  name: IBM Turbonomic Savings Investments API
  phrasing_intents:
  - id: getSavingsInvestmentsByUuidsQuery
    intent: Get savings and investments for UUIDs
    question: How much savings and investments did my cloud spend generate for a set of resource UUIDs?
  phrasing_ops: 1
  slug: turbonomic-savings-investments-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Scenarios API from IBM Turbonomic — 2 operation(s) for scenarios.
  name: IBM Turbonomic Scenarios API
  phrasing_intents:
  - id: getScenarios
    intent: List scenarios
    question: What scenarios have been created in Turbonomic?
  - id: createScenario
    intent: Create a scenario
    question: How do I create a scenario that models topology changes?
  - id: getScenarioByName
    intent: Get a scenario
    question: What scope and topology changes does a scenario have?
  - id: deleteScenario
    intent: Delete a scenario
    question: How do I delete a scenario?
  phrasing_ops: 4
  slug: turbonomic-scenarios-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Schedule API from IBM Turbonomic — 6 operation(s) for schedule.
  name: IBM Turbonomic Schedule API
  phrasing_intents:
  - id: getSchedules
    intent: List all schedules on the instance
    question: What schedules are defined on my Turbonomic instance?
  - id: addSchedule
    intent: Create a schedule with start and end times
    question: How do I create a schedule that runs every day between two times?
  - id: listTimespanSchedules
    intent: List time spans-based schedules
    question: Which schedules are based on time spans?
  - id: addTimeSpanSchedule
    intent: Create a time spans-based schedule
    question: How do I create a schedule that defines time spans in a timezone?
  - id: getTimeSpanSchedule
    intent: Get a time spans-based schedule
    question: What time spans and timezone does a time spans-based schedule use?
  - id: editTimeSpanSchedule
    intent: Replace a time spans-based schedule
    question: How do I change the time spans or timezone of a time spans-based schedule?
  - id: deleteTimeSpanSchedule
    intent: Delete a time spans-based schedule
    question: How do I delete a time spans-based schedule?
  - id: fetchTimespanEntities
    intent: List parkable entities on a time spans-based schedule
    question: Which parkable entities are attached to a time spans-based schedule?
  phrasing_ops: 15
  slug: turbonomic-schedule-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Search API from IBM Turbonomic — 4 operation(s) for search.
  name: IBM Turbonomic Search API
  phrasing_intents:
  - id: getSearchResults
    intent: Search entities, groups and business units
    question: How do I find business units by name across all scopes?
  - id: getMembersBasedOnCriteria
    intent: Find dynamic groups matching criteria
    question: Can I group entities by a filter and get the matching dynamic groups?
  - id: getGroupBuilderUsecases
    intent: List group builder use cases
    question: What use cases does the group builder support for filtering groups?
  - id: getCriteriaOptions
    intent: Get filter options for a search criterion
    question: What values can I pick for a given search criterion?
  - id: getObjectByUuid
    intent: Get an object by UUID
    question: How do I fetch a single entity, group or business unit by its UUID?
  phrasing_ops: 5
  slug: turbonomic-search-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Settings API from IBM Turbonomic — 3 operation(s) for settings.
  name: IBM Turbonomic Settings API
  phrasing_intents:
  - id: getSettingsSpecs
    intent: Get the definition of a setting
    question: What does a particular setting look like in Turbonomic?
  - id: getSettingByUuid
    intent: Get a setting by its manager UUID
    question: How do I read a setting when I only have its manager UUID?
  - id: putSettingByUuidAndName
    intent: Set a setting's value by UUID
    question: How do I change a setting's value when I know both UUIDs?
  phrasing_ops: 3
  slug: turbonomic-settings-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Settings Policies API from IBM Turbonomic — 2 operation(s) for settings policies.
  name: IBM Turbonomic Settings Policies API
  phrasing_intents:
  - id: getSettingsPolicies
    intent: List settings policies
    question: Which settings policies are configured in Turbonomic?
  - id: createSettingsPolicyByUuid
    intent: Create a settings policy
    question: How do I create a new settings policy for a specific entity type?
  - id: getSettingsPolicyByUuid
    intent: Get a settings policy
    question: What settings does a particular policy contain?
  - id: editSettingsPolicyByUuid
    intent: Edit a settings policy
    question: How do I change the settings managers on an existing policy?
  - id: deleteSettingsPolicyByUuid
    intent: Delete a settings policy
    question: How do I remove a settings policy?
  phrasing_ops: 5
  slug: turbonomic-settings-policies-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Stats API from IBM Turbonomic — 2 operation(s) for stats.
  name: IBM Turbonomic Stats API
  phrasing_intents:
  - id: getStats
    intent: List statistics for a scope
    question: How do I get the statistics for a scope of entities?
  - id: getStatsByUuidsQuery
    intent: Get statistics for a scope
    question: How do I get usage statistics for a list of resources by UUID?
  - id: getStatsByEntityUuid
    intent: Get stats for one entity by UUID
    question: How do I read the statistics for a single entity by its UUID?
  - id: getStatsByEntityQuery
    intent: Get stats for an entity over a time range
    question: How do I get an entity's statistics for a specific time range?
  phrasing_ops: 4
  slug: turbonomic-stats-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Supply Chains API from IBM Turbonomic — 3 operation(s) for supply chains.
  name: IBM Turbonomic Supply Chains API
  phrasing_intents:
  - id: getSupplyChainByUuids
    intent: Get a supply chain by UUID
    question: Can I fetch a supply chain by its UUID?
  - id: getSupplyChainLeafEntities
    intent: Get leaf entities in a supply chain
    question: Which leaf entities sit at the end of a supply chain?
  - id: getEntitiesCountStatsByUuid
    intent: Get entity counts for a supply chain
    question: How many entities of each type are in a supply chain?
  phrasing_ops: 3
  slug: turbonomic-supply-chains-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Sustainability API from IBM Turbonomic — 3 operation(s) for sustainability.
  name: IBM Turbonomic Sustainability API
  phrasing_intents:
  - id: getCloudSustainabilityMetrics
    intent: Get sustainability metrics for the cloud
    question: How much energy and carbon does my cloud use?
  - id: getCloudSustainabilityEntityMetrics
    intent: Get sustainability metrics for one entity
    question: How sustainable is a specific cloud entity?
  - id: getCloudSustainabilityGroupMetrics
    intent: Get sustainability metrics for a group
    question: What is the sustainability of a group of entities?
  phrasing_ops: 3
  slug: turbonomic-sustainability-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Tags API from IBM Turbonomic — 4 operation(s) for tags.
  name: IBM Turbonomic Tags API
  phrasing_intents:
  - id: getTags
    intent: List tag keys available in the topology
    question: What tag keys exist across the topology?
  - id: getEntitiesByTagKey
    intent: List entities tagged with a given key
    question: Which entities carry a particular tag key?
  - id: getTagKeysByType
    intent: List tag keys of a given type
    question: Which tag keys exist for a given tag type?
  - id: getActionStatsByTagTypeAndKey
    intent: Get action savings stats grouped by tag value
    question: How much cost savings do actions grouped by tag value deliver?
  phrasing_ops: 4
  slug: turbonomic-tags-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Topology Definitions API from IBM Turbonomic — 2 operation(s) for topology definitions.
  name: IBM Turbonomic Topology Definitions API
  phrasing_intents:
  - id: getAllTopologyDefinitions
    intent: List topology definitions
    question: What topology definitions are defined in Turbonomic?
  - id: createTopologyDefinition
    intent: Create a topology definition
    question: How do I define a new topology definition?
  - id: getTopologyDefinition
    intent: Get a topology definition
    question: What does a specific topology definition contain?
  - id: editTopologyDefinition
    intent: Edit a topology definition
    question: How do I rename an existing topology definition?
  - id: deleteTopologyDefinition
    intent: Delete a topology definition
    question: How do I delete a topology definition?
  phrasing_ops: 5
  slug: turbonomic-topology-definitions-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Users API from IBM Turbonomic — 10 operation(s) for users.
  name: IBM Turbonomic Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Who are the users in the system?
  - id: createUser
    intent: Create a user
    question: How do I add a new user with roles and scopes?
  - id: getFrontdoorIdp
    intent: Get frontdoor IDP information
    question: What does the frontdoor identity provider return?
  - id: isAuthenticated
    intent: Check if a user is authenticated
    question: Is the current user authenticated?
  - id: getActiveDirectories
    intent: List Active Directory settings
    question: Which Active Directory servers are configured?
  - id: createActiveDirectory
    intent: Add an Active Directory server
    question: How do I add a new Active Directory server?
  - id: updateActiveDirectory
    intent: Update the Active Directory
    question: How do I change the domain name of the configured Active Directory?
  - id: deleteActiveDirectory
    intent: Delete the Active Directory server
    question: How do I remove the configured Active Directory server?
  phrasing_ops: 19
  slug: turbonomic-users-api
- baseURL: https://try.turbonomic.io/api/v3
  baseurl_source: declared
  description: The Workflows API from IBM Turbonomic — 4 operation(s) for workflows.
  name: IBM Turbonomic Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List discovered workflows
    question: Which workflows have been discovered in Turbonomic?
  - id: addWorkflow
    intent: Create a workflow
    question: How do I create a new workflow to run on discovered components?
  - id: getWorkflowsStats
    intent: Summarize workflows
    question: How many workflows are of each type?
  - id: getWorkflowByUuid
    intent: Get a workflow
    question: How do I see the details of one workflow?
  - id: performOperation
    intent: Run an operation on a workflow
    question: How do I trigger a workflow to run on a specific action?
  - id: editWorkflow
    intent: Edit a workflow
    question: How do I change the description of an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer need?
  - id: getWorkflowsPolicies
    intent: List policies used by a workflow
    question: Which policies apply to a given workflow?
  phrasing_ops: 8
  slug: turbonomic-workflows-api
artifact_total: 98
collections:
- collection_type: postman
  name: Turbonomic REST Actions API
  slug: postman-turbonomic-actions-api
- collection_type: postman
  name: Turbonomic REST Actions Authentication API
  slug: postman-turbonomic-authentication-api
- collection_type: postman
  name: Turbonomic REST Actions Entities API
  slug: postman-turbonomic-entities-api
- collection_type: postman
  name: Turbonomic REST Actions Groups API
  slug: postman-turbonomic-groups-api
- collection_type: postman
  name: Turbonomic REST Actions Markets API
  slug: postman-turbonomic-markets-api
- collection_type: postman
  name: Turbonomic REST Actions Policies API
  slug: postman-turbonomic-policies-api
- collection_type: postman
  name: Turbonomic REST Actions Statistics API
  slug: postman-turbonomic-statistics-api
- collection_type: postman
  name: Turbonomic REST Actions Targets API
  slug: postman-turbonomic-targets-api
- collection_type: postman
  name: Turbonomic REST Actions Templates API
  slug: postman-turbonomic-templates-api
- collection_type: postman
  name: Turbonomic REST Actions Topology API
  slug: postman-turbonomic-topology-api
- collection_type: open
  name: Turbonomic REST Actions API
  slug: open-turbonomic-actions-api
- collection_type: open
  name: Turbonomic REST Actions Authentication API
  slug: open-turbonomic-authentication-api
- collection_type: open
  name: Turbonomic REST Actions Entities API
  slug: open-turbonomic-entities-api
- collection_type: open
  name: Turbonomic REST Actions Groups API
  slug: open-turbonomic-groups-api
- collection_type: open
  name: Turbonomic REST Actions Markets API
  slug: open-turbonomic-markets-api
- collection_type: open
  name: Turbonomic REST Actions Policies API
  slug: open-turbonomic-policies-api
- collection_type: open
  name: Turbonomic REST API
  slug: open-turbonomic-rest-api
- collection_type: open
  name: Turbonomic REST Actions Statistics API
  slug: open-turbonomic-statistics-api
- collection_type: open
  name: Turbonomic REST Actions Targets API
  slug: open-turbonomic-targets-api
- collection_type: open
  name: Turbonomic REST Actions Templates API
  slug: open-turbonomic-templates-api
- collection_type: open
  name: Turbonomic REST Actions Topology API
  slug: open-turbonomic-topology-api
common:
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-rules.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-rest-api-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-rest-api-rules.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/rules/turbonomic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/turbonomic-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/turbonomic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/data-model/turbonomic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turbonomic-data-model.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/conventions/turbonomic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/turbonomic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/turbonomic-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/errors/turbonomic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turbonomic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/conformance/turbonomic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turbonomic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turbonomic/llms/turbonomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turbonomic-llms.txt
- group: auth
  href: https://artifacts.apis.io/turbonomic/well-known/turbonomic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/turbonomic-security.txt
- group: agent
  href: https://artifacts.apis.io/turbonomic/well-known/turbonomic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turbonomic-well-known.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/hosts/turbonomic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turbonomic-hosts.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/integrations/turbonomic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/turbonomic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/vendors/turbonomic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turbonomic-vendors.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/packages/turbonomic-packages.yml
  title: ''
  type: SDKs
  url: packages/turbonomic-packages.yml
- group: build
  href: https://artifacts.apis.io/turbonomic/packages/turbonomic-packages.yml
  title: ''
  type: Packages
  url: packages/turbonomic-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.ibm.com/products/turbonomic/integrations/webhooks
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/signup?formid=urx-53965
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/
- group: commercial
  href: https://artifacts.apis.io/turbonomic/plans/turbonomic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turbonomic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turbonomic/rate-limits/turbonomic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turbonomic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turbonomic/finops/turbonomic-finops.yml
  title: ''
  type: FinOps
  url: finops/turbonomic-finops.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/capabilities/turbonomic-capability-edges.yml
  title: IBM Turbonomic Business Capability Map
  type: CapabilityMap
  url: capabilities/turbonomic-capability-edges.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ibm-turbonomic/overview
- group: agent
  href: https://artifacts.apis.io/turbonomic/agentic-access/turbonomic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turbonomic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turbonomic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/security/turbonomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbonomic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turbonomic/authentication/turbonomic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turbonomic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turbonomic
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/turbonomic
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/tarm/8.19.3
- group: docs
  title: ''
  type: SwaggerUI
  url: https://try.turbonomic.io/apidoc/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/tarm/8.13.0?topic=reference-getting-started-turbonomic-rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turbonomic
- group: company
  title: ''
  type: Blog
  url: https://www.ibm.com/blog/turbonomic/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/turbonomic/pricing
- group: other
  title: ''
  type: Marketplace
  url: https://aws.amazon.com/marketplace/pp/prodview-5r3k3snu4ttnm
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport/s/topic/0TO0z000000ZnCCGA0/turbonomic-application-resource-management
- group: operate
  title: ''
  type: Community
  url: https://developer.ibm.com/components/turbonomic/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
- group: docs
  href: https://artifacts.apis.io/turbonomic/openapi/_original/turbonomic-rest-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/turbonomic-rest-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/turbonomic/crd/charts.helm.k8s.io_xls.yaml
  title: ''
  type: KubernetesCRD
  url: crd/charts.helm.k8s.io_xls.yaml
- group: design
  href: https://artifacts.apis.io/turbonomic/vocabulary/turbonomic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turbonomic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turbonomic/json-ld/turbonomic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turbonomic-context.jsonld
- group: docs
  href: https://artifacts.apis.io/turbonomic/json-schema/turbonomic-entity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/turbonomic-entity-schema.json
- group: docs
  href: https://artifacts.apis.io/turbonomic/json-schema/turbonomic-action-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/turbonomic-action-schema.json
crds:
- name: charts.helm.k8s.io xls
  url: https://artifacts.apis.io/turbonomic/crd/charts.helm.k8s.io_xls.yaml
created: '2026-03-16'
description: IBM Turbonomic is an Application Resource Management (ARM) platform that uses AI-powered automation to continuously analyze and optimize application performance and cloud costs across hybrid and multi-cloud environments. Turbonomic provides a comprehensive REST API enabling programmatic access to resource management data, workload actions, markets, policies, groups, templates, and topology information. The platform integrates with AWS, Azure, GCP, Kubernetes, VMware, and dozens of APM and ITSM tools.
examples:
- key_count: 2
  name: IBM Turbonomic Creategroup Example
  slug: turbonomic-createGroup-example
- key_count: 2
  name: IBM Turbonomic Getentities Example
  slug: turbonomic-getEntities-example
- key_count: 2
  name: IBM Turbonomic Getentitystats Example
  slug: turbonomic-getEntityStats-example
- key_count: 2
  name: IBM Turbonomic Getmarketactions Example
  slug: turbonomic-getMarketActions-example
- key_count: 2
  name: IBM Turbonomic Loginuser Example
  slug: turbonomic-loginUser-example
finops:
- has_sources: true
  method: derived
  name: IBM Turbonomic Finops
  primary_unit: ''
  service_category: ''
  slug: turbonomic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turbonomic.png
json_schemas:
- name: ActionApiDTO
  property_count: 47
  slug: turbonomic-action-api-dto
- name: ActionApiInputDTO
  property_count: 40
  slug: turbonomic-action-api-input-dto
- name: ActionFilter
  property_count: 2
  slug: turbonomic-action-filter
- name: Turbonomic Action
  property_count: 14
  slug: turbonomic-action
- name: AuthToken
  property_count: 4
  slug: turbonomic-auth-token
- name: Turbonomic Entity
  property_count: 10
  slug: turbonomic-entity
- name: GroupApiDTO
  property_count: 34
  slug: turbonomic-group-api-dto
- name: GroupInput
  property_count: 5
  slug: turbonomic-group-input
- name: Group
  property_count: 5
  slug: turbonomic-group
- name: Market
  property_count: 4
  slug: turbonomic-market
- name: ParkableEntityApiDTO
  property_count: 34
  slug: turbonomic-parkable-entity-api-dto
- name: ParkableEntityDetailsApiDTO
  property_count: 34
  slug: turbonomic-parkable-entity-details-api-dto
- name: PolicyApiDTO
  property_count: 20
  slug: turbonomic-policy-api-dto
- name: PolicyInput
  property_count: 3
  slug: turbonomic-policy-input
- name: Policy
  property_count: 4
  slug: turbonomic-policy
- name: StatFilter
  property_count: 2
  slug: turbonomic-stat-filter
- name: StatSnapshot
  property_count: 2
  slug: turbonomic-stat-snapshot
- name: Target
  property_count: 5
  slug: turbonomic-target
- name: TemplateInput
  property_count: 2
  slug: turbonomic-template-input
- name: Template
  property_count: 4
  slug: turbonomic-template
- name: TopologyDefinition
  property_count: 3
  slug: turbonomic-topology-definition
json_structures:
- name: IBM Turbonomic Action Structure
  property_count: 0
  slug: turbonomic-action-structure
- name: IBM Turbonomic Entity Structure
  property_count: 0
  slug: turbonomic-entity-structure
jsonld:
- class_count: 0
  name: Turbonomic Context
  property_count: 7
  slug: turbonomic-context
layout: provider
modified: '2026-08-21'
name: IBM Turbonomic
nav: Providers
network: true
overview: 'IBM Turbonomic publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Actions API, Authentication API, Entities API, and 33 more. Tagged areas include Application Resource Management, Cloud Cost Optimization, Cloud Management, Hybrid Cloud, and IBM.


  The IBM Turbonomic catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  IBM Turbonomic''s developer surface includes signup flow, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 42 more developer resources.'
plans:
- name: IBM Turbonomic Plans Pricing
  plan_count: 4
  slug: turbonomic-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: IBM Turbonomic Rate Limits
  slug: turbonomic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IBM Turbonomic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: turbonomic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: IBM Turbonomic — rest api rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 7
  slug: turbonomic-rest-api-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: IBM Turbonomic API Rules
  rule_count: 64
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 13
  slug: turbonomic-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.47
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 28.6
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turbonomic/turbonomic-2026-06-20T195852.png
security:
- kind: authentication
  name: IBM Turbonomic Authentication
  slug: turbonomic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IBM Turbonomic Domain Security
  slug: turbonomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM Turbonomic Vulnerability Disclosure
  slug: turbonomic-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: turbonomic-inspect-entity
  slug: turbonomic-inspect-entity
  url: https://artifacts.apis.io/turbonomic/skills/turbonomic-inspect-entity.md
- name: turbonomic-review-and-execute-actions
  slug: turbonomic-review-and-execute-actions
  url: https://artifacts.apis.io/turbonomic/skills/turbonomic-review-and-execute-actions.md
slug: turbonomic
tags:
- Application Resource Management
- Cloud Cost Optimization
- Cloud Management
- Hybrid Cloud
- IBM
- Kubernetes
- Multi-Cloud
- Workload Optimization
website: https://www.ibm.com/products/turbonomic
---
