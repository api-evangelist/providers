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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: SolarWinds Agentic Access
  operation_count: 46
  slug: solarwinds-agentic-access
  summary_line: 46 operations · 16 acting
api_count: 5
apis:
- description: API for database monitoring and performance analysis.
  name: SolarWinds Database Performance Analyzer API
  slug: solarwinds-dpa-api
- description: Network Performance Monitor REST API for network device monitoring.
  name: SolarWinds NPM REST API
  slug: solarwinds-npm-rest-api
- description: REST API for creating, reading, updating, and deleting data in Web Help Desk including tickets, clients, assets, and locations.
  name: SolarWinds Web Help Desk API
  slug: solarwinds-whd-api
- description: API for IP address management providing CRUD operations for subnets, IP addresses, and DNS entries through the SolarWinds Information Service.
  name: SolarWinds IPAM API
  slug: solarwinds-ipam-api
- description: API for network configuration management providing automation of configuration backups, change management, and compliance through the SolarWinds Information Service.
  name: SolarWinds NCM API
  slug: solarwinds-ncm-api
- description: Server and Application Monitor API for monitoring application health and performance using the API Poller feature and SolarWinds Information Service.
  name: SolarWinds SAM API
  slug: solarwinds-sam-api
- description: REST API for application performance monitoring providing CRUD access to metrics, dashboards, alerts, and traces. Supports custom metrics submission and distributed tracing for cloud-native applicatio
  name: SolarWinds AppOptics API
  slug: solarwinds-appoptics-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Account information and management
  name: SolarWinds Account API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get my Loggly account information
    question: Which customer token and active users does my Loggly account have?
  phrasing_ops: 1
  slug: solarwinds-account-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage hardware and software assets
  name: SolarWinds Assets API
  phrasing_intents:
  - id: listAssets
    intent: List hardware assets in the CMDB
    question: Which hardware devices are tracked in our CMDB?
  phrasing_ops: 1
  slug: solarwinds-assets-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage categories for incidents and requests
  name: SolarWinds Categories API
  phrasing_intents:
  - id: listCategories
    intent: List incident and request categories
    question: What categories are available for incidents and service requests?
  phrasing_ops: 1
  slug: solarwinds-categories-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage change requests
  name: SolarWinds Changes API
  phrasing_intents:
  - id: listChanges
    intent: List change requests
    question: What change requests have been logged in Service Desk?
  phrasing_ops: 1
  slug: solarwinds-changes-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage uptime and transaction checks
  name: SolarWinds Checks API
  phrasing_intents:
  - id: listChecks
    intent: List uptime and performance checks
    question: Which uptime and performance checks are configured in my Pingdom account?
  - id: createCheck
    intent: Create a new uptime or performance check
    question: How do I set up a new uptime check for a website?
  - id: getCheck
    intent: Get a check's configuration and status
    question: What host and resolution does a specific check use?
  - id: updateCheck
    intent: Update an existing check
    question: How do I change the host a check monitors?
  - id: deleteCheck
    intent: Delete a check and its data
    question: How do I permanently remove a check I no longer monitor?
  phrasing_ops: 5
  slug: solarwinds-checks-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage alert contacts
  name: SolarWinds Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List alert contacts
    question: Which alert contacts are configured in my Pingdom account?
  phrasing_ops: 1
  slug: solarwinds-contacts-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Create, read, update, and delete operations on SWIS entities
  name: SolarWinds CRUD API
  phrasing_intents:
  - id: createEntity
    intent: Create a new entity in SWIS
    question: How do I add a new device or application to Orion through SWIS?
  - id: readEntity
    intent: Read a SWIS entity
    question: How do I get the properties of a monitored entity by its SWIS URI?
  - id: updateEntity
    intent: Update a SWIS entity
    question: How do I change the properties of an existing Orion entity?
  - id: deleteEntity
    intent: Delete a SWIS entity
    question: How do I remove a device or application from Orion?
  phrasing_ops: 4
  slug: solarwinds-crud-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Search and retrieve log events
  name: SolarWinds Events API
  phrasing_intents:
  - id: searchEvents
    intent: Search log events
    question: How do I search Papertrail logs for a keyword?
  phrasing_ops: 1
  slug: solarwinds-events-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage system groups
  name: SolarWinds Groups API
  phrasing_intents:
  - id: listGroups
    intent: List log groups
    question: Which log groups are configured in my Papertrail account?
  - id: getGroup
    intent: Get a log group
    question: How do I see which systems are in a particular log group?
  phrasing_ops: 2
  slug: solarwinds-groups-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage IT incidents
  name: SolarWinds Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List incidents
    question: What incidents are open in our service desk?
  - id: createIncident
    intent: Create an incident
    question: How do I log a new incident in Service Desk?
  - id: getIncident
    intent: Get an incident
    question: What details are recorded on a specific incident?
  - id: updateIncident
    intent: Update an incident
    question: Can I change the status or assignee of an existing incident?
  - id: deleteIncident
    intent: Delete an incident
    question: How do I permanently remove an incident?
  phrasing_ops: 5
  slug: solarwinds-incidents-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Invoke verbs (methods) on SWIS entities
  name: SolarWinds Invoke API
  phrasing_intents:
  - id: invokeVerb
    intent: Invoke a verb on an Orion entity type
    question: How do I unmanage a node with a SWQL verb?
  phrasing_ops: 1
  slug: solarwinds-invoke-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage maintenance windows
  name: SolarWinds Maintenance API
  phrasing_intents:
  - id: listMaintenanceWindows
    intent: List maintenance windows
    question: Which maintenance windows are configured in my account?
  phrasing_ops: 1
  slug: solarwinds-maintenance-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: List available probe servers
  name: SolarWinds ProbeServers API
  phrasing_intents:
  - id: listProbes
    intent: List Pingdom probe servers
    question: Which locations do Pingdom probes cover?
  phrasing_ops: 1
  slug: solarwinds-probeservers-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage problem records
  name: SolarWinds Problems API
  phrasing_intents:
  - id: listProblems
    intent: List problems
    question: What problems are recorded in Service Desk?
  phrasing_ops: 1
  slug: solarwinds-problems-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Execute SWQL queries against the SolarWinds Information Service
  name: SolarWinds Query API
  phrasing_intents:
  - id: querySwis
    intent: Run a SWQL query via GET
    question: How do I run a SWQL query against Orion through a GET request?
  - id: querySwisPost
    intent: Run a SWQL query via POST
    question: How do I run a long SWQL query that exceeds URL length limits?
  phrasing_ops: 2
  slug: solarwinds-query-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Retrieve check results and performance data
  name: SolarWinds Results API
  phrasing_intents:
  - id: getResults
    intent: Get raw results for a check
    question: Can I pull the raw test results for a check over a time range?
  phrasing_ops: 1
  slug: solarwinds-results-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Search and retrieve log events
  name: SolarWinds Search API
  phrasing_intents:
  - id: searchEvents
    intent: Start a log search
    question: How do I search log events for a keyword?
  - id: getEvents
    intent: Retrieve events for a saved search
    question: How do I fetch the events from a search I saved earlier?
  - id: iterateEvents
    intent: Page through a large search result set
    question: How do I fetch the next page of a big log search?
  phrasing_ops: 3
  slug: solarwinds-search-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Retrieve performance and outage summaries
  name: SolarWinds Summary API
  phrasing_intents:
  - id: getSummaryAverage
    intent: Get a check's average response time
    question: What is the average response time for a check over a period?
  - id: getSummaryOutage
    intent: List outage periods for a check
    question: When did a check go down over a period?
  phrasing_ops: 2
  slug: solarwinds-summary-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage log-sending systems
  name: SolarWinds Systems API
  phrasing_intents:
  - id: listSystems
    intent: List log sender systems
    question: Which systems are sending logs to Papertrail in my account?
  - id: registerSystem
    intent: Register a new log sender system
    question: How do I add a new server as a log sender?
  - id: getSystem
    intent: Get a log sender system's details
    question: What are the details of one log sender system?
  - id: updateSystem
    intent: Update a log sender system's configuration
    question: How do I change the configuration of an existing log sender?
  - id: deleteSystem
    intent: Remove a log sender system
    question: How do I stop a system from sending logs by removing it?
  phrasing_ops: 5
  slug: solarwinds-systems-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage alert teams
  name: SolarWinds Teams API
  phrasing_intents:
  - id: listTeams
    intent: List alert teams
    question: Which alert teams are set up in my account?
  phrasing_ops: 1
  slug: solarwinds-teams-api
- baseURL: https://{orion-server}:17778/SolarWinds/InformationService/v3
  baseurl_source: declared
  description: Manage user accounts
  name: SolarWinds Users API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the account
    question: Who are all the users in my account?
  phrasing_ops: 1
  slug: solarwinds-users-api
- baseURL: https://{dpa-server}:8124/iwc/api
  baseurl_source: declared
  description: Perform bulk create, update, and delete operations
  name: SolarWinds Bulk Operations API
  phrasing_intents:
  - id: bulkDelete
    intent: Delete several monitored entities at once
    question: Can I remove several Orion entities in one call?
  - id: bulkUpdate
    intent: Update properties on many entities at once
    question: Can I change the same property on many Orion entities in one request?
  phrasing_ops: 2
  slug: solarwinds-bulk-operations-api
- baseURL: https://{dpa-server}:8124/iwc/api
  baseurl_source: declared
  description: Manage saved searches
  name: SolarWinds Saved Searches API
  phrasing_intents:
  - id: listSavedSearches
    intent: List saved log searches
    question: Which saved searches are configured in my Papertrail account?
  phrasing_ops: 1
  slug: solarwinds-saved-searches-api
- baseURL: https://{dpa-server}:8124/iwc/api
  baseurl_source: declared
  description: Manage service requests
  name: SolarWinds Service Requests API
  phrasing_intents:
  - id: listServiceRequests
    intent: List service requests
    question: What service requests have been logged in Service Desk?
  - id: createServiceRequest
    intent: Create a service request
    question: How do I log a new service request?
  phrasing_ops: 2
  slug: solarwinds-service-requests-api
artifact_total: 363
collections:
- collection_type: postman
  name: SolarWinds Loggly Account API
  slug: postman-solarwinds-account-api
- collection_type: postman
  name: SolarWinds Loggly Account Assets API
  slug: postman-solarwinds-assets-api
- collection_type: postman
  name: SolarWinds Loggly Account BulkOperations API
  slug: postman-solarwinds-bulkoperations-api
- collection_type: postman
  name: SolarWinds Loggly Account Categories API
  slug: postman-solarwinds-categories-api
- collection_type: postman
  name: SolarWinds Loggly Account Changes API
  slug: postman-solarwinds-changes-api
- collection_type: postman
  name: SolarWinds Loggly Account Checks API
  slug: postman-solarwinds-checks-api
- collection_type: postman
  name: SolarWinds Loggly Account Contacts API
  slug: postman-solarwinds-contacts-api
- collection_type: postman
  name: SolarWinds Loggly Account CRUD API
  slug: postman-solarwinds-crud-api
- collection_type: postman
  name: SolarWinds Loggly Account Events API
  slug: postman-solarwinds-events-api
- collection_type: postman
  name: SolarWinds Loggly Account Groups API
  slug: postman-solarwinds-groups-api
- collection_type: postman
  name: SolarWinds Loggly Account Incidents API
  slug: postman-solarwinds-incidents-api
- collection_type: postman
  name: SolarWinds Loggly Account Invoke API
  slug: postman-solarwinds-invoke-api
- collection_type: postman
  name: SolarWinds Loggly Account Maintenance API
  slug: postman-solarwinds-maintenance-api
- collection_type: postman
  name: SolarWinds Loggly Account ProbeServers API
  slug: postman-solarwinds-probeservers-api
- collection_type: postman
  name: SolarWinds Loggly Account Problems API
  slug: postman-solarwinds-problems-api
- collection_type: postman
  name: SolarWinds Loggly Account Query API
  slug: postman-solarwinds-query-api
- collection_type: postman
  name: SolarWinds Loggly Account Results API
  slug: postman-solarwinds-results-api
- collection_type: postman
  name: SolarWinds Loggly Account SavedSearches API
  slug: postman-solarwinds-savedsearches-api
- collection_type: postman
  name: SolarWinds Loggly Account Search API
  slug: postman-solarwinds-search-api
- collection_type: postman
  name: SolarWinds Loggly Account ServiceRequests API
  slug: postman-solarwinds-servicerequests-api
- collection_type: postman
  name: SolarWinds Loggly Account Summary API
  slug: postman-solarwinds-summary-api
- collection_type: postman
  name: SolarWinds Loggly Account Systems API
  slug: postman-solarwinds-systems-api
- collection_type: postman
  name: SolarWinds Loggly Account Teams API
  slug: postman-solarwinds-teams-api
- collection_type: postman
  name: SolarWinds Loggly Account Users API
  slug: postman-solarwinds-users-api
- collection_type: open
  name: SolarWinds Loggly Account API
  slug: open-solarwinds-account-api
- collection_type: open
  name: SolarWinds Loggly Account Assets API
  slug: open-solarwinds-assets-api
- collection_type: open
  name: SolarWinds Loggly Account BulkOperations API
  slug: open-solarwinds-bulkoperations-api
- collection_type: open
  name: SolarWinds Loggly Account Categories API
  slug: open-solarwinds-categories-api
- collection_type: open
  name: SolarWinds Loggly Account Changes API
  slug: open-solarwinds-changes-api
- collection_type: open
  name: SolarWinds Loggly Account Checks API
  slug: open-solarwinds-checks-api
- collection_type: open
  name: SolarWinds Loggly Account Contacts API
  slug: open-solarwinds-contacts-api
- collection_type: open
  name: SolarWinds Loggly Account CRUD API
  slug: open-solarwinds-crud-api
- collection_type: open
  name: SolarWinds Loggly Account Events API
  slug: open-solarwinds-events-api
- collection_type: open
  name: SolarWinds Loggly Account Groups API
  slug: open-solarwinds-groups-api
- collection_type: open
  name: SolarWinds Loggly Account Incidents API
  slug: open-solarwinds-incidents-api
- collection_type: open
  name: SolarWinds Loggly Account Invoke API
  slug: open-solarwinds-invoke-api
- collection_type: open
  name: SolarWinds Loggly API
  slug: open-solarwinds-loggly
- collection_type: open
  name: SolarWinds Loggly Account Maintenance API
  slug: open-solarwinds-maintenance-api
- collection_type: open
  name: SolarWinds Orion Platform API
  slug: open-solarwinds-orion
- collection_type: open
  name: SolarWinds Papertrail API
  slug: open-solarwinds-papertrail
- collection_type: open
  name: SolarWinds Pingdom API
  slug: open-solarwinds-pingdom
- collection_type: open
  name: SolarWinds Loggly Account ProbeServers API
  slug: open-solarwinds-probeservers-api
- collection_type: open
  name: SolarWinds Loggly Account Problems API
  slug: open-solarwinds-problems-api
- collection_type: open
  name: SolarWinds Loggly Account Query API
  slug: open-solarwinds-query-api
- collection_type: open
  name: SolarWinds Loggly Account Results API
  slug: open-solarwinds-results-api
- collection_type: open
  name: SolarWinds Loggly Account SavedSearches API
  slug: open-solarwinds-savedsearches-api
- collection_type: open
  name: SolarWinds Loggly Account Search API
  slug: open-solarwinds-search-api
- collection_type: open
  name: SolarWinds Service Desk API
  slug: open-solarwinds-service-desk
- collection_type: open
  name: SolarWinds Loggly Account ServiceRequests API
  slug: open-solarwinds-servicerequests-api
- collection_type: open
  name: SolarWinds Loggly Account Summary API
  slug: open-solarwinds-summary-api
- collection_type: open
  name: SolarWinds Loggly Account Systems API
  slug: open-solarwinds-systems-api
- collection_type: open
  name: SolarWinds Loggly Account Teams API
  slug: open-solarwinds-teams-api
- collection_type: open
  name: SolarWinds Loggly Account Users API
  slug: open-solarwinds-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/solarwinds/finops/solarwinds-finops.yml
  title: ''
  type: FinOps
  url: finops/solarwinds-finops.yml
- group: operate
  href: https://artifacts.apis.io/solarwinds/rate-limits/solarwinds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solarwinds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solarwinds/plans/solarwinds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solarwinds-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/rules/solarwinds-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/solarwinds-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/rules/solarwinds-rules.yml
  title: ''
  type: Spectral
  url: rules/solarwinds-rules.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/rules/solarwinds-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/solarwinds-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-service-desk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-service-desk-context.jsonld
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-pingdom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-pingdom-context.jsonld
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-papertrail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-papertrail-context.jsonld
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-orion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-orion-context.jsonld
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-loggly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-loggly-context.jsonld
- group: design
  href: https://artifacts.apis.io/solarwinds/vocabulary/solarwinds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solarwinds-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solarwinds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/data-model/solarwinds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solarwinds-data-model.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/errors/solarwinds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solarwinds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solarwinds/conformance/solarwinds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solarwinds-conformance.yml
- group: other
  href: https://artifacts.apis.io/solarwinds/hosts/solarwinds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solarwinds-hosts.yml
- group: other
  href: https://artifacts.apis.io/solarwinds/vendors/solarwinds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/solarwinds-vendors.yml
- group: build
  href: https://artifacts.apis.io/solarwinds/packages/solarwinds-packages.yml
  title: ''
  type: Packages
  url: packages/solarwinds-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.solarwinds.com/trust-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solarwinds.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.solarwinds.com/company/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.solarwinds.com/legal/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.solarwinds.com/resources/video/getting-started-with-network-topology-mapper
- group: company
  title: ''
  type: Website
  url: https://www.solarwinds.com/
- group: other
  href: https://artifacts.apis.io/solarwinds/capabilities/solarwinds-capability-edges.yml
  title: SolarWinds Business Capability Map
  type: CapabilityMap
  url: capabilities/solarwinds-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/solarwinds/overview
- group: agent
  href: https://artifacts.apis.io/solarwinds/agentic-access/solarwinds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solarwinds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solarwinds/security/solarwinds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solarwinds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solarwinds/authentication/solarwinds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solarwinds-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.solarwinds.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.solarwinds.com
- group: operate
  title: ''
  type: Support
  url: https://support.solarwinds.com
- group: company
  title: ''
  type: Blog
  url: https://www.solarwinds.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solarwinds
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solarwinds.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarwinds.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarwinds.com/legal/terms
- group: start
  title: ''
  type: Login
  url: https://customerportal.solarwinds.com
- group: auth
  title: ''
  type: Security
  url: https://www.solarwinds.com/information-security
- group: other
  title: ''
  type: X
  url: https://twitter.com/solarwinds
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solarwinds
- group: build
  title: ''
  type: SDKs
  url: https://github.com/solarwinds/OrionSDK
- group: build
  title: ''
  type: CLI
  url: https://github.com/solarwinds/OrionSDK/tree/master/Samples/PowerShell
- group: design
  href: https://artifacts.apis.io/solarwinds/json-ld/solarwinds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solarwinds-context.jsonld
- group: docs
  href: https://artifacts.apis.io/solarwinds/json-schema/solarwinds-node-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/solarwinds-node-schema.json
- group: docs
  href: https://artifacts.apis.io/solarwinds/json-schema/solarwinds-alert-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/solarwinds-alert-schema.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solarwinds/gns3-skills
- group: commercial
  href: https://artifacts.apis.io/solarwinds/terms/solarwinds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solarwinds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solarwinds/privacy/solarwinds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solarwinds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solarwinds/compliance/solarwinds-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solarwinds-compliance.yml
- group: other
  href: https://artifacts.apis.io/solarwinds/eligibility/solarwinds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solarwinds-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/solarwinds/data-license/solarwinds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solarwinds-data-license.yml
created: '2024-01-15'
description: SolarWinds provides a comprehensive suite of APIs enabling programmatic access to its IT infrastructure management, monitoring, and observability solutions. These APIs cover database performance analysis, network performance monitoring, web help desk, IP address management, network configuration management, server and application monitoring, and more, allowing customers to integrate SolarWinds capabilities into their own tools and workflows.
examples:
- key_count: 6
  name: SolarWinds Bulkdelete Example
  slug: solarwinds-bulkdelete-example
- key_count: 6
  name: SolarWinds Bulkupdate Example
  slug: solarwinds-bulkupdate-example
- key_count: 6
  name: SolarWinds Createcheck Example
  slug: solarwinds-createcheck-example
- key_count: 6
  name: SolarWinds Createentity Example
  slug: solarwinds-createentity-example
- key_count: 6
  name: SolarWinds Createincident Example
  slug: solarwinds-createincident-example
- key_count: 6
  name: SolarWinds Createservicerequest Example
  slug: solarwinds-createservicerequest-example
- key_count: 6
  name: SolarWinds Getaccountinfo Example
  slug: solarwinds-getaccountinfo-example
- key_count: 6
  name: SolarWinds Getcheck Example
  slug: solarwinds-getcheck-example
- key_count: 6
  name: SolarWinds Getevents Example
  slug: solarwinds-getevents-example
- key_count: 6
  name: SolarWinds Getgroup Example
  slug: solarwinds-getgroup-example
- key_count: 6
  name: SolarWinds Getincident Example
  slug: solarwinds-getincident-example
- key_count: 6
  name: SolarWinds Getresults Example
  slug: solarwinds-getresults-example
- key_count: 6
  name: SolarWinds Getsummaryaverage Example
  slug: solarwinds-getsummaryaverage-example
- key_count: 6
  name: SolarWinds Getsummaryoutage Example
  slug: solarwinds-getsummaryoutage-example
- key_count: 6
  name: SolarWinds Getsystem Example
  slug: solarwinds-getsystem-example
- key_count: 6
  name: SolarWinds Invokeverb Example
  slug: solarwinds-invokeverb-example
- key_count: 6
  name: SolarWinds Iterateevents Example
  slug: solarwinds-iterateevents-example
- key_count: 6
  name: SolarWinds Listassets Example
  slug: solarwinds-listassets-example
- key_count: 6
  name: SolarWinds Listcategories Example
  slug: solarwinds-listcategories-example
- key_count: 6
  name: SolarWinds Listchanges Example
  slug: solarwinds-listchanges-example
- key_count: 6
  name: SolarWinds Listchecks Example
  slug: solarwinds-listchecks-example
- key_count: 6
  name: SolarWinds Listcontacts Example
  slug: solarwinds-listcontacts-example
- key_count: 6
  name: SolarWinds Listgroups Example
  slug: solarwinds-listgroups-example
- key_count: 6
  name: SolarWinds Listincidents Example
  slug: solarwinds-listincidents-example
- key_count: 6
  name: SolarWinds Listmaintenancewindows Example
  slug: solarwinds-listmaintenancewindows-example
- key_count: 6
  name: SolarWinds Listprobes Example
  slug: solarwinds-listprobes-example
- key_count: 6
  name: SolarWinds Listproblems Example
  slug: solarwinds-listproblems-example
- key_count: 6
  name: SolarWinds Listsavedsearches Example
  slug: solarwinds-listsavedsearches-example
- key_count: 6
  name: SolarWinds Listservicerequests Example
  slug: solarwinds-listservicerequests-example
- key_count: 6
  name: SolarWinds Listsystems Example
  slug: solarwinds-listsystems-example
- key_count: 6
  name: SolarWinds Listteams Example
  slug: solarwinds-listteams-example
- key_count: 6
  name: SolarWinds Listusers Example
  slug: solarwinds-listusers-example
- key_count: 5
  name: SolarWinds Loggly Account Info Example
  slug: solarwinds-loggly-account-info-example
- key_count: 3
  name: SolarWinds Loggly Events Response Example
  slug: solarwinds-loggly-events-response-example
- key_count: 2
  name: SolarWinds Loggly Iterate Response Example
  slug: solarwinds-loggly-iterate-response-example
- key_count: 6
  name: SolarWinds Loggly Log Event Example
  slug: solarwinds-loggly-log-event-example
- key_count: 1
  name: SolarWinds Loggly Search Response Example
  slug: solarwinds-loggly-search-response-example
- key_count: 1
  name: SolarWinds Orion Bulk Delete Request Example
  slug: solarwinds-orion-bulk-delete-request-example
- key_count: 2
  name: SolarWinds Orion Bulk Update Request Example
  slug: solarwinds-orion-bulk-update-request-example
- key_count: 2
  name: SolarWinds Orion Query Request Example
  slug: solarwinds-orion-query-request-example
- key_count: 1
  name: SolarWinds Orion Query Result Example
  slug: solarwinds-orion-query-result-example
- key_count: 12
  name: SolarWinds Papertrail Event Example
  slug: solarwinds-papertrail-event-example
- key_count: 5
  name: SolarWinds Papertrail Event Search Result Example
  slug: solarwinds-papertrail-event-search-result-example
- key_count: 4
  name: SolarWinds Papertrail Group Example
  slug: solarwinds-papertrail-group-example
- key_count: 3
  name: SolarWinds Papertrail Saved Search Example
  slug: solarwinds-papertrail-saved-search-example
- key_count: 1
  name: SolarWinds Papertrail System Create Example
  slug: solarwinds-papertrail-system-create-example
- key_count: 7
  name: SolarWinds Papertrail System Example
  slug: solarwinds-papertrail-system-example
- key_count: 1
  name: SolarWinds Papertrail System Update Example
  slug: solarwinds-papertrail-system-update-example
- key_count: 3
  name: SolarWinds Papertrail User Example
  slug: solarwinds-papertrail-user-example
- key_count: 6
  name: SolarWinds Pingdom Check Create Example
  slug: solarwinds-pingdom-check-create-example
- key_count: 1
  name: SolarWinds Pingdom Check Detail Example
  slug: solarwinds-pingdom-check-detail-example
- key_count: 10
  name: SolarWinds Pingdom Check Example
  slug: solarwinds-pingdom-check-example
- key_count: 2
  name: SolarWinds Pingdom Check List Example
  slug: solarwinds-pingdom-check-list-example
- key_count: 4
  name: SolarWinds Pingdom Check Update Example
  slug: solarwinds-pingdom-check-update-example
- key_count: 1
  name: SolarWinds Pingdom Contact List Example
  slug: solarwinds-pingdom-contact-list-example
- key_count: 1
  name: SolarWinds Pingdom Maintenance List Example
  slug: solarwinds-pingdom-maintenance-list-example
- key_count: 1
  name: SolarWinds Pingdom Probe List Example
  slug: solarwinds-pingdom-probe-list-example
- key_count: 6
  name: SolarWinds Pingdom Result Example
  slug: solarwinds-pingdom-result-example
- key_count: 1
  name: SolarWinds Pingdom Result List Example
  slug: solarwinds-pingdom-result-list-example
- key_count: 1
  name: SolarWinds Pingdom Summary Average Example
  slug: solarwinds-pingdom-summary-average-example
- key_count: 1
  name: SolarWinds Pingdom Summary Outage Example
  slug: solarwinds-pingdom-summary-outage-example
- key_count: 1
  name: SolarWinds Pingdom Team List Example
  slug: solarwinds-pingdom-team-list-example
- key_count: 6
  name: SolarWinds Queryswis Example
  slug: solarwinds-queryswis-example
- key_count: 6
  name: SolarWinds Queryswispost Example
  slug: solarwinds-queryswispost-example
- key_count: 6
  name: SolarWinds Readentity Example
  slug: solarwinds-readentity-example
- key_count: 6
  name: SolarWinds Registersystem Example
  slug: solarwinds-registersystem-example
- key_count: 6
  name: SolarWinds Searchevents Example
  slug: solarwinds-searchevents-example
- key_count: 6
  name: SolarWinds Service Desk Asset Example
  slug: solarwinds-service-desk-asset-example
- key_count: 3
  name: SolarWinds Service Desk Category Example
  slug: solarwinds-service-desk-category-example
- key_count: 2
  name: SolarWinds Service Desk Category Ref Example
  slug: solarwinds-service-desk-category-ref-example
- key_count: 8
  name: SolarWinds Service Desk Change Example
  slug: solarwinds-service-desk-change-example
- key_count: 1
  name: SolarWinds Service Desk Incident Create Example
  slug: solarwinds-service-desk-incident-create-example
- key_count: 8
  name: SolarWinds Service Desk Incident Example
  slug: solarwinds-service-desk-incident-example
- key_count: 1
  name: SolarWinds Service Desk Incident Update Example
  slug: solarwinds-service-desk-incident-update-example
- key_count: 7
  name: SolarWinds Service Desk Problem Example
  slug: solarwinds-service-desk-problem-example
- key_count: 1
  name: SolarWinds Service Desk Service Request Create Example
  slug: solarwinds-service-desk-service-request-create-example
- key_count: 7
  name: SolarWinds Service Desk Service Request Example
  slug: solarwinds-service-desk-service-request-example
- key_count: 5
  name: SolarWinds Service Desk User Example
  slug: solarwinds-service-desk-user-example
- key_count: 3
  name: SolarWinds Service Desk User Ref Example
  slug: solarwinds-service-desk-user-ref-example
- key_count: 6
  name: SolarWinds Updatecheck Example
  slug: solarwinds-updatecheck-example
- key_count: 6
  name: SolarWinds Updateentity Example
  slug: solarwinds-updateentity-example
- key_count: 6
  name: SolarWinds Updateincident Example
  slug: solarwinds-updateincident-example
- key_count: 6
  name: SolarWinds Updatesystem Example
  slug: solarwinds-updatesystem-example
features:
- Network Device Monitoring via SWIS/SWQL
- IT Service Management and Ticketing
- Cloud-Native Observability (Logs, Metrics, Traces)
- Website Uptime and Synthetic Monitoring
- Cloud-Based Log Aggregation and Search
- Database Performance Analysis
- IP Address Management
- Network Configuration Compliance
finops:
- has_sources: true
  method: derived
  name: SolarWinds Finops
  primary_unit: node
  service_category: ''
  slug: solarwinds-finops
  template: false
image: https://www.solarwinds.com/sites/all/themes/solarwinds_theme/logo.png
integrations:
- Slack
- PagerDuty
- Microsoft Teams
- ServiceNow
- Jira
- AWS CloudWatch
- Azure Monitor
- Splunk
json_schemas:
- name: AccountInfo
  property_count: 5
  slug: solarwinds-account-info
- name: AccountInfo
  property_count: 5
  slug: solarwinds-accountinfo
- name: SolarWinds Alert
  property_count: 13
  slug: solarwinds-alert
- name: Asset
  property_count: 7
  slug: solarwinds-asset
- name: BulkDeleteRequest
  property_count: 1
  slug: solarwinds-bulk-delete-request
- name: BulkUpdateRequest
  property_count: 2
  slug: solarwinds-bulk-update-request
- name: BulkDeleteRequest
  property_count: 1
  slug: solarwinds-bulkdeleterequest
- name: BulkUpdateRequest
  property_count: 2
  slug: solarwinds-bulkupdaterequest
- name: Category
  property_count: 3
  slug: solarwinds-category
- name: CategoryRef
  property_count: 2
  slug: solarwinds-categoryref
- name: Change
  property_count: 8
  slug: solarwinds-change
- name: CheckCreate
  property_count: 6
  slug: solarwinds-check-create
- name: CheckDetail
  property_count: 1
  slug: solarwinds-check-detail
- name: CheckList
  property_count: 2
  slug: solarwinds-check-list
- name: Check
  property_count: 10
  slug: solarwinds-check
- name: CheckUpdate
  property_count: 4
  slug: solarwinds-check-update
- name: CheckCreate
  property_count: 6
  slug: solarwinds-checkcreate
- name: CheckDetail
  property_count: 1
  slug: solarwinds-checkdetail
- name: CheckList
  property_count: 2
  slug: solarwinds-checklist
- name: CheckUpdate
  property_count: 4
  slug: solarwinds-checkupdate
- name: ContactList
  property_count: 1
  slug: solarwinds-contact-list
- name: ContactList
  property_count: 1
  slug: solarwinds-contactlist
- name: Event
  property_count: 12
  slug: solarwinds-event
- name: EventSearchResult
  property_count: 5
  slug: solarwinds-event-search-result
- name: EventsResponse
  property_count: 3
  slug: solarwinds-events-response
- name: EventSearchResult
  property_count: 5
  slug: solarwinds-eventsearchresult
- name: EventsResponse
  property_count: 3
  slug: solarwinds-eventsresponse
- name: Group
  property_count: 4
  slug: solarwinds-group
- name: IncidentCreate
  property_count: 1
  slug: solarwinds-incident-create
- name: Incident
  property_count: 11
  slug: solarwinds-incident
- name: IncidentUpdate
  property_count: 1
  slug: solarwinds-incident-update
- name: IncidentCreate
  property_count: 1
  slug: solarwinds-incidentcreate
- name: IncidentUpdate
  property_count: 1
  slug: solarwinds-incidentupdate
- name: IterateResponse
  property_count: 2
  slug: solarwinds-iterate-response
- name: IterateResponse
  property_count: 2
  slug: solarwinds-iterateresponse
- name: LogEvent
  property_count: 6
  slug: solarwinds-logevent
- name: AccountInfo
  property_count: 5
  slug: solarwinds-loggly-account-info
- name: EventsResponse
  property_count: 3
  slug: solarwinds-loggly-events-response
- name: IterateResponse
  property_count: 2
  slug: solarwinds-loggly-iterate-response
- name: LogEvent
  property_count: 6
  slug: solarwinds-loggly-log-event
- name: SearchResponse
  property_count: 1
  slug: solarwinds-loggly-search-response
- name: MaintenanceList
  property_count: 1
  slug: solarwinds-maintenance-list
- name: MaintenanceList
  property_count: 1
  slug: solarwinds-maintenancelist
- name: SolarWinds Monitored Node
  property_count: 24
  slug: solarwinds-node
- name: BulkDeleteRequest
  property_count: 1
  slug: solarwinds-orion-bulk-delete-request
- name: BulkUpdateRequest
  property_count: 2
  slug: solarwinds-orion-bulk-update-request
- name: QueryRequest
  property_count: 2
  slug: solarwinds-orion-query-request
- name: QueryResult
  property_count: 1
  slug: solarwinds-orion-query-result
- name: Event
  property_count: 12
  slug: solarwinds-papertrail-event
- name: EventSearchResult
  property_count: 5
  slug: solarwinds-papertrail-event-search-result
- name: Group
  property_count: 4
  slug: solarwinds-papertrail-group
- name: SavedSearch
  property_count: 3
  slug: solarwinds-papertrail-saved-search
- name: SystemCreate
  property_count: 1
  slug: solarwinds-papertrail-system-create
- name: System
  property_count: 7
  slug: solarwinds-papertrail-system
- name: SystemUpdate
  property_count: 1
  slug: solarwinds-papertrail-system-update
- name: User
  property_count: 3
  slug: solarwinds-papertrail-user
- name: CheckCreate
  property_count: 6
  slug: solarwinds-pingdom-check-create
- name: CheckDetail
  property_count: 1
  slug: solarwinds-pingdom-check-detail
- name: CheckList
  property_count: 2
  slug: solarwinds-pingdom-check-list
- name: Check
  property_count: 10
  slug: solarwinds-pingdom-check
- name: CheckUpdate
  property_count: 4
  slug: solarwinds-pingdom-check-update
- name: ContactList
  property_count: 1
  slug: solarwinds-pingdom-contact-list
- name: MaintenanceList
  property_count: 1
  slug: solarwinds-pingdom-maintenance-list
- name: ProbeList
  property_count: 1
  slug: solarwinds-pingdom-probe-list
- name: ResultList
  property_count: 1
  slug: solarwinds-pingdom-result-list
- name: Result
  property_count: 6
  slug: solarwinds-pingdom-result
- name: SummaryAverage
  property_count: 1
  slug: solarwinds-pingdom-summary-average
- name: SummaryOutage
  property_count: 1
  slug: solarwinds-pingdom-summary-outage
- name: TeamList
  property_count: 1
  slug: solarwinds-pingdom-team-list
- name: ProbeList
  property_count: 1
  slug: solarwinds-probe-list
- name: ProbeList
  property_count: 1
  slug: solarwinds-probelist
- name: Problem
  property_count: 7
  slug: solarwinds-problem
- name: QueryRequest
  property_count: 2
  slug: solarwinds-query-request
- name: QueryResult
  property_count: 1
  slug: solarwinds-query-result
- name: QueryRequest
  property_count: 2
  slug: solarwinds-queryrequest
- name: QueryResult
  property_count: 1
  slug: solarwinds-queryresult
- name: ResultList
  property_count: 1
  slug: solarwinds-result-list
- name: Result
  property_count: 6
  slug: solarwinds-result
- name: ResultList
  property_count: 1
  slug: solarwinds-resultlist
- name: SavedSearch
  property_count: 4
  slug: solarwinds-saved-search
- name: SavedSearch
  property_count: 4
  slug: solarwinds-savedsearch
- name: SearchResponse
  property_count: 1
  slug: solarwinds-search-response
- name: SearchResponse
  property_count: 1
  slug: solarwinds-searchresponse
- name: Asset
  property_count: 6
  slug: solarwinds-service-desk-asset
- name: CategoryRef
  property_count: 2
  slug: solarwinds-service-desk-category-ref
- name: Category
  property_count: 3
  slug: solarwinds-service-desk-category
- name: Change
  property_count: 8
  slug: solarwinds-service-desk-change
- name: IncidentCreate
  property_count: 1
  slug: solarwinds-service-desk-incident-create
- name: Incident
  property_count: 8
  slug: solarwinds-service-desk-incident
- name: IncidentUpdate
  property_count: 1
  slug: solarwinds-service-desk-incident-update
- name: Problem
  property_count: 7
  slug: solarwinds-service-desk-problem
- name: ServiceRequestCreate
  property_count: 1
  slug: solarwinds-service-desk-service-request-create
- name: ServiceRequest
  property_count: 7
  slug: solarwinds-service-desk-service-request
- name: UserRef
  property_count: 3
  slug: solarwinds-service-desk-user-ref
- name: User
  property_count: 5
  slug: solarwinds-service-desk-user
- name: ServiceRequestCreate
  property_count: 1
  slug: solarwinds-service-request-create
- name: ServiceRequest
  property_count: 8
  slug: solarwinds-service-request
- name: ServiceRequest
  property_count: 8
  slug: solarwinds-servicerequest
- name: ServiceRequestCreate
  property_count: 1
  slug: solarwinds-servicerequestcreate
- name: SummaryAverage
  property_count: 1
  slug: solarwinds-summary-average
- name: SummaryOutage
  property_count: 1
  slug: solarwinds-summary-outage
- name: SummaryAverage
  property_count: 1
  slug: solarwinds-summaryaverage
- name: SummaryOutage
  property_count: 1
  slug: solarwinds-summaryoutage
- name: SystemCreate
  property_count: 1
  slug: solarwinds-system-create
- name: System
  property_count: 7
  slug: solarwinds-system
- name: SystemUpdate
  property_count: 1
  slug: solarwinds-system-update
- name: SystemCreate
  property_count: 1
  slug: solarwinds-systemcreate
- name: SystemUpdate
  property_count: 1
  slug: solarwinds-systemupdate
- name: TeamList
  property_count: 1
  slug: solarwinds-team-list
- name: TeamList
  property_count: 1
  slug: solarwinds-teamlist
- name: User
  property_count: 3
  slug: solarwinds-user
- name: UserRef
  property_count: 3
  slug: solarwinds-userref
json_structures:
- name: SolarWinds Loggly Account Info Structure
  property_count: 5
  slug: solarwinds-loggly-account-info-structure
- name: SolarWinds Loggly Events Response Structure
  property_count: 3
  slug: solarwinds-loggly-events-response-structure
- name: SolarWinds Loggly Iterate Response Structure
  property_count: 2
  slug: solarwinds-loggly-iterate-response-structure
- name: SolarWinds Loggly Log Event Structure
  property_count: 6
  slug: solarwinds-loggly-log-event-structure
- name: SolarWinds Loggly Search Response Structure
  property_count: 1
  slug: solarwinds-loggly-search-response-structure
- name: SolarWinds Orion Bulk Delete Request Structure
  property_count: 1
  slug: solarwinds-orion-bulk-delete-request-structure
- name: SolarWinds Orion Bulk Update Request Structure
  property_count: 2
  slug: solarwinds-orion-bulk-update-request-structure
- name: SolarWinds Orion Query Request Structure
  property_count: 2
  slug: solarwinds-orion-query-request-structure
- name: SolarWinds Orion Query Result Structure
  property_count: 1
  slug: solarwinds-orion-query-result-structure
- name: SolarWinds Papertrail Event Search Result Structure
  property_count: 5
  slug: solarwinds-papertrail-event-search-result-structure
- name: SolarWinds Papertrail Event Structure
  property_count: 12
  slug: solarwinds-papertrail-event-structure
- name: SolarWinds Papertrail Group Structure
  property_count: 4
  slug: solarwinds-papertrail-group-structure
- name: SolarWinds Papertrail Saved Search Structure
  property_count: 3
  slug: solarwinds-papertrail-saved-search-structure
- name: SolarWinds Papertrail System Create Structure
  property_count: 1
  slug: solarwinds-papertrail-system-create-structure
- name: SolarWinds Papertrail System Structure
  property_count: 7
  slug: solarwinds-papertrail-system-structure
- name: SolarWinds Papertrail System Update Structure
  property_count: 1
  slug: solarwinds-papertrail-system-update-structure
- name: SolarWinds Papertrail User Structure
  property_count: 3
  slug: solarwinds-papertrail-user-structure
- name: SolarWinds Pingdom Check Create Structure
  property_count: 6
  slug: solarwinds-pingdom-check-create-structure
- name: SolarWinds Pingdom Check Detail Structure
  property_count: 1
  slug: solarwinds-pingdom-check-detail-structure
- name: SolarWinds Pingdom Check List Structure
  property_count: 2
  slug: solarwinds-pingdom-check-list-structure
- name: SolarWinds Pingdom Check Structure
  property_count: 10
  slug: solarwinds-pingdom-check-structure
- name: SolarWinds Pingdom Check Update Structure
  property_count: 4
  slug: solarwinds-pingdom-check-update-structure
- name: SolarWinds Pingdom Contact List Structure
  property_count: 1
  slug: solarwinds-pingdom-contact-list-structure
- name: SolarWinds Pingdom Maintenance List Structure
  property_count: 1
  slug: solarwinds-pingdom-maintenance-list-structure
- name: SolarWinds Pingdom Probe List Structure
  property_count: 1
  slug: solarwinds-pingdom-probe-list-structure
- name: SolarWinds Pingdom Result List Structure
  property_count: 1
  slug: solarwinds-pingdom-result-list-structure
- name: SolarWinds Pingdom Result Structure
  property_count: 6
  slug: solarwinds-pingdom-result-structure
- name: SolarWinds Pingdom Summary Average Structure
  property_count: 1
  slug: solarwinds-pingdom-summary-average-structure
- name: SolarWinds Pingdom Summary Outage Structure
  property_count: 1
  slug: solarwinds-pingdom-summary-outage-structure
- name: SolarWinds Pingdom Team List Structure
  property_count: 1
  slug: solarwinds-pingdom-team-list-structure
- name: SolarWinds Service Desk Asset Structure
  property_count: 6
  slug: solarwinds-service-desk-asset-structure
- name: SolarWinds Service Desk Category Ref Structure
  property_count: 2
  slug: solarwinds-service-desk-category-ref-structure
- name: SolarWinds Service Desk Category Structure
  property_count: 3
  slug: solarwinds-service-desk-category-structure
- name: SolarWinds Service Desk Change Structure
  property_count: 8
  slug: solarwinds-service-desk-change-structure
- name: SolarWinds Service Desk Incident Create Structure
  property_count: 1
  slug: solarwinds-service-desk-incident-create-structure
- name: SolarWinds Service Desk Incident Structure
  property_count: 8
  slug: solarwinds-service-desk-incident-structure
- name: SolarWinds Service Desk Incident Update Structure
  property_count: 1
  slug: solarwinds-service-desk-incident-update-structure
- name: SolarWinds Service Desk Problem Structure
  property_count: 7
  slug: solarwinds-service-desk-problem-structure
- name: SolarWinds Service Desk Service Request Create Structure
  property_count: 1
  slug: solarwinds-service-desk-service-request-create-structure
- name: SolarWinds Service Desk Service Request Structure
  property_count: 7
  slug: solarwinds-service-desk-service-request-structure
- name: SolarWinds Service Desk User Ref Structure
  property_count: 3
  slug: solarwinds-service-desk-user-ref-structure
- name: SolarWinds Service Desk User Structure
  property_count: 5
  slug: solarwinds-service-desk-user-structure
- name: SolarWinds Structure
  property_count: 0
  slug: solarwinds-structure
jsonld:
- class_count: 0
  name: Solarwinds Context
  property_count: 5
  slug: solarwinds-context
- class_count: 0
  name: Solarwinds Loggly Context
  property_count: 0
  slug: solarwinds-loggly-context
- class_count: 0
  name: Solarwinds Orion Context
  property_count: 0
  slug: solarwinds-orion-context
- class_count: 0
  name: Solarwinds Papertrail Context
  property_count: 0
  slug: solarwinds-papertrail-context
- class_count: 0
  name: Solarwinds Pingdom Context
  property_count: 0
  slug: solarwinds-pingdom-context
- class_count: 0
  name: Solarwinds Service Desk Context
  property_count: 0
  slug: solarwinds-service-desk-context
layout: provider
modified: '2026-05-19'
name: SolarWinds
nav: Providers
network: true
overview: 'SolarWinds publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Account API, Assets API, Categories API, and 28 more. Tagged areas include Application Monitoring, Database Monitoring, Infrastructure, IP Address Management, and IT Management.


  The SolarWinds catalog on APIs.io includes 6 JSON-LD contexts and 3 Spectral governance rulesets.


  SolarWinds'' developer surface includes pricing, changelog, getting-started guide, authentication, developer portal, documentation, support, and 46 more developer resources.'
plans:
- name: SolarWinds Plans Pricing
  plan_count: 18
  slug: solarwinds-plans-pricing
- name: SolarWinds Price Estimates
  plan_count: 0
  slug: solarwinds-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: SolarWinds Rate Limits
  slug: solarwinds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SolarWinds — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: solarwinds-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: SolarWinds API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: solarwinds-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: SolarWinds API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 7
  slug: solarwinds-spectral-rules
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.98
  coverage:
    artifact_dirs: 43
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 74.8
    developer_ergonomics: 75.0
    discoverability: 80.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/solarwinds/solarwinds-2026-06-20T194153.png
security:
- kind: authentication
  name: SolarWinds Authentication
  slug: solarwinds-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: SolarWinds Domain Security
  slug: solarwinds-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: solarwinds-crud-entity
  slug: solarwinds-crud-entity
  url: https://artifacts.apis.io/solarwinds/skills/solarwinds-crud-entity.md
- name: solarwinds-execute-sql-query
  slug: solarwinds-execute-sql-query
  url: https://artifacts.apis.io/solarwinds/skills/solarwinds-execute-sql-query.md
- name: solarwinds-service-requests-create
  slug: solarwinds-service-requests-create
  url: https://artifacts.apis.io/solarwinds/skills/solarwinds-service-requests-create.md
slug: solarwinds
tags:
- Application Monitoring
- Database Monitoring
- Infrastructure
- IP Address Management
- IT Management
- ITSM
- Log Management
- Network Monitoring
- Observability
- Monitoring
use_cases:
- Network Infrastructure Monitoring and Alerting
- IT Incident Management and Ticketing Workflows
- Cloud Application Performance Monitoring
- Centralized Log Management and Search
- Website and API Uptime Monitoring
- Database Query Performance Tuning
website: https://www.solarwinds.com/
---
