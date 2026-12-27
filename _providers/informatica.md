---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    pagination_ratio: false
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 2
  name: Informatica Agentic Access
  operation_count: 57
  slug: informatica-agentic-access
  summary_line: 57 operations · 23 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: The Data Integration REST API provides programmatic access to manage data integration assets and operations, including connections, mappings, mapping tasks, dynamic mapping tasks, taskflows, code task
  name: Informatica Data Integration REST API
  slug: data-integration-rest-api
- description: 'The Cloud Data Governance and Catalog API enables programmatic creation and management of assets, searching for assets, and viewing asset details within Informatica Data Governance and Catalog. Calls '
  name: Informatica Cloud Data Governance and Catalog API
  slug: cloud-data-governance-and-catalog-api
- description: The Cloud Address Verification API is a REST API-based solution for verifying and validating postal addresses in real time. You can integrate the Address Verification service API endpoints into your a
  name: Informatica Cloud Address Verification API
  slug: cloud-address-verification-api
- description: The B2B Gateway REST APIs enable running inbound and outbound partner flows, querying the status of events, and getting control numbers for outbound EDI X12 and EDIFACT messages through programmatic A
  name: Informatica B2B Gateway REST API
  slug: b2b-gateway-rest-api
- description: 'The Reference 360 REST API enables programmatic management of reference data, including exporting and importing reference data sets, managing code values and value mappings, retrieving asset details, '
  name: Informatica Reference 360 REST API
  slug: reference-360-rest-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Login and session management operations.
  name: Informatica Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to IICS and get a session ID
    question: How do I authenticate to the IICS REST API and get a session ID?
  - id: logout
    intent: End the current IICS API session
    question: How do I end my current IICS REST API session?
  phrasing_ops: 2
  slug: informatica-authentication-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Manage connections to data sources and targets including databases, flat files, cloud applications, and SaaS services.
  name: Informatica Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connections in the organization
    question: Which connections have we configured across the organization?
  - id: createConnection
    intent: Create a new connection
    question: How do I add a new Oracle or Salesforce connection to the organization?
  - id: getConnection
    intent: Get a connection by ID
    question: What are the configuration details of one specific connection?
  - id: updateConnection
    intent: Update an existing connection
    question: How do I change the password on a connection that already exists?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: getConnectionByName
    intent: Get a connection by name
    question: Can I look up a connection when I only know its name?
  - id: searchConnections
    intent: Search connections by agent or runtime environment
    question: Which connections are configured on a particular Secure Agent?
  - id: testConnection
    intent: Test a connection's credentials
    question: How do I verify that a connection's credentials still work?
  phrasing_ops: 8
  slug: informatica-connections-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Start, stop, and monitor job execution for tasks, taskflows, and other runnable assets.
  name: Informatica Jobs API
  phrasing_intents:
  - id: startJob
    intent: Start a mapping or taskflow job
    question: How do I kick off a mapping task or taskflow run?
  - id: stopJob
    intent: Stop a running job
    question: How do I stop a job that is still running?
  - id: getActivityLog
    intent: Read job activity log entries
    question: What jobs ran in my organization recently?
  phrasing_ops: 3
  slug: informatica-jobs-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Create, retrieve, update, and delete mapping task configurations that execute mappings with specific runtime parameters.
  name: Informatica Mapping Tasks API
  phrasing_intents:
  - id: listMappingTasks
    intent: List all mapping tasks
    question: Which mapping tasks are configured in my organization?
  - id: createMappingTask
    intent: Create a mapping task
    question: How do I create a new mapping task that runs a mapping on a schedule?
  - id: getMappingTask
    intent: Get a mapping task
    question: What are the full details of one mapping task?
  - id: updateMappingTask
    intent: Update a mapping task
    question: Can I change the schedule or runtime environment of an existing mapping task?
  - id: deleteMappingTask
    intent: Delete a mapping task
    question: How do I delete a mapping task I no longer need?
  - id: getMappingTaskByName
    intent: Look up a mapping task by its name
    question: Can I find a mapping task's configuration when I only know its name, not its ID?
  phrasing_ops: 6
  slug: informatica-mapping-tasks-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Retrieve mapping definitions and metadata for data integration mappings within the organization.
  name: Informatica Mappings API
  phrasing_intents:
  - id: listMappings
    intent: List all mappings in the organization
    question: Which mappings exist across my whole organization?
  - id: getMapping
    intent: Get a mapping by ID
    question: How do I see the full details of one mapping?
  - id: getMappingByName
    intent: Get a mapping by name
    question: Can I look up a mapping by its name instead of its ID?
  - id: searchMappings
    intent: Search mappings by name pattern
    question: How do I find mappings whose names match a pattern?
  phrasing_ops: 4
  slug: informatica-mappings-api
- baseURL: https://dm-us.informaticacloud.com
  baseurl_source: declared
  description: Manage task execution schedules.
  name: Informatica Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List all schedules in the organization
    question: Which schedules are set up across my organization?
  - id: createSchedule
    intent: Create a schedule
    question: How do I create a recurring schedule for a task?
  - id: getSchedule
    intent: Get a schedule
    question: What are the details of one schedule?
  - id: updateSchedule
    intent: Update a schedule
    question: How do I change the start time of an existing schedule?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I delete a schedule?
  phrasing_ops: 5
  slug: informatica-schedules-api
- baseURL: https://na1-dqprofile.dm-us.informaticacloud.com
  baseurl_source: declared
  description: The Job API from Informatica — 5 operation(s) for job.
  name: Informatica Job API
  phrasing_intents:
  - id: getJobById
    intent: Get a data profiling job
    question: What are the details of a data profiling job?
  - id: getRunningJobs
    intent: List profiling jobs for a profile
    question: Which profiling jobs are running for a profile?
  - id: getSessionLogs
    intent: Download session logs for a job step
    question: Can I download the session logs for a profiling job step?
  - id: resumeJob
    intent: Resume a profiling job
    question: How do I resume a profiling job that was paused?
  - id: stopJob
    intent: Stop a profiling job
    question: Can I stop a profiling job that is running?
  phrasing_ops: 5
  slug: informatica-job-api
- baseURL: https://na1-dqprofile.dm-us.informaticacloud.com
  baseurl_source: declared
  description: The Profile API from Informatica — 3 operation(s) for profile.
  name: Informatica Profile API
  phrasing_intents:
  - id: deleteProfile
    intent: Delete a data profiling asset
    question: How do I delete a data profiling asset?
  - id: getProfileById
    intent: Get a data profiling asset
    question: How do I see the details of one data profiling asset?
  - id: executeProfile
    intent: Run a data profiling asset
    question: How do I run a profiling asset to analyze my data?
  - id: listAllProfiles
    intent: List my data profiling assets
    question: Which data profiling assets have I created?
  phrasing_ops: 4
  slug: informatica-profile-api
- baseURL: https://na1-dqprofile.dm-us.informaticacloud.com
  baseurl_source: declared
  description: Use the Profile Results resource to view the results of the profile run and compare profile runs.
  name: Informatica Profile Results API
  phrasing_intents:
  - id: compareColumns
    intent: Compare two columns in a profile run
    question: How do I compare two columns in a data profiling run?
  - id: compareColumnValues
    intent: Compare values of two columns in a run
    question: How do I compare the actual values of two columns in a profiling run?
  - id: compareRuns
    intent: Compare two profile runs
    question: How do I compare two different runs of the same profile?
  - id: compareRunsByColumn
    intent: Compare a column across two profile runs
    question: How do I compare one column across two runs of a profile?
  - id: exportProfileResults
    intent: Export profiling results
    question: How do I download profiling results for a run?
  - id: getColumnById
    intent: Get a column's profiling results
    question: How do I see the profiling results for one column in a run?
  - id: getDatatypesInferencesByColumnId
    intent: Get inferred data types for a column
    question: What data types did profiling infer for a column?
  - id: getPatternInferencesByColumnId
    intent: Get inferred patterns for a column
    question: What patterns did profiling find in a column?
  phrasing_ops: 10
  slug: informatica-profile-results-api
- baseURL: https://na1-dqprofile.dm-us.informaticacloud.com
  baseurl_source: declared
  description: The Query API from Informatica — 4 operation(s) for query.
  name: Informatica Query API
  phrasing_intents:
  - id: createQueryOperation
    intent: Create a query on a data profile
    question: How do I create a query that runs against a flat file connection?
  - id: listAllQueryOperationsByProfileLight
    intent: List queries on a data profile
    question: Which queries have been run against a particular data profile?
  - id: deleteDrillDownOperation
    intent: Delete a query
    question: How do I delete a query I no longer need?
  - id: getQueryOperationById
    intent: Get a query by ID
    question: What queries have been saved in Data Profiling?
  - id: updateQueryOperation
    intent: Update a query
    question: Can I change the queries or operator in an existing query?
  - id: executePublic
    intent: Run a query on a profile
    question: How do I run a drilldown query against a profile?
  - id: getQueryResultsPublic
    intent: Get a query's results
    question: What rows did a query return?
  phrasing_ops: 7
  slug: informatica-query-api
- baseURL: https://na1-dqprofile.dm-us.informaticacloud.com
  baseurl_source: declared
  description: The Run Management API from Informatica — 2 operation(s) for run management.
  name: Informatica Run Management API
  phrasing_intents:
  - id: deleteRuns
    intent: Delete profiling runs
    question: Can I delete several profiling runs at once?
  - id: listRunDetails
    intent: List profiling runs for a profile
    question: Which profiling runs have been run for a given profile?
  - id: getRunDetailById
    intent: Get a profiling run
    question: What details are recorded for one profiling run?
  phrasing_ops: 3
  slug: informatica-run-management-api
artifact_total: 168
collections:
- collection_type: open
  name: Informatica IICS Platform REST Authentication API
  slug: open-informatica-authentication-api
- collection_type: open
  name: Informatica IICS Platform REST Authentication Connections API
  slug: open-informatica-connections-api
- collection_type: open
  name: Informatica IICS Platform REST Authentication Jobs API
  slug: open-informatica-jobs-api
- collection_type: open
  name: Informatica IICS Platform REST Authentication Mapping Tasks API
  slug: open-informatica-mapping-tasks-api
- collection_type: open
  name: Informatica IICS Platform REST Authentication Mappings API
  slug: open-informatica-mappings-api
- collection_type: open
  name: Informatica IICS Platform REST API
  slug: open-informatica-platform-rest-api
- collection_type: open
  name: Informatica IICS Platform REST Authentication Schedules API
  slug: open-informatica-schedules-api
common:
- group: other
  href: https://artifacts.apis.io/informatica/capabilities/informatica-capability-edges.yml
  title: Informatica Business Capability Map
  type: CapabilityMap
  url: capabilities/informatica-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/informatica/integrations/informatica-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/informatica-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.informatica.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.informatica.com/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.informatica.com/pricing.html
- group: commercial
  href: https://artifacts.apis.io/informatica/finops/informatica-finops.yml
  title: ''
  type: FinOps
  url: finops/informatica-finops.yml
- group: operate
  href: https://artifacts.apis.io/informatica/rate-limits/informatica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/informatica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/informatica/plans/informatica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/informatica-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/informatica/rules/informatica-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/informatica-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/informatica/rules/informatica-rules.yml
  title: ''
  type: Spectral
  url: rules/informatica-rules.yml
- group: design
  href: https://artifacts.apis.io/informatica/rules/informatica-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/informatica-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/informatica/vocabulary/informatica-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/informatica-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/informatica/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/informatica/data-model/informatica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/informatica-data-model.yml
- group: design
  href: https://artifacts.apis.io/informatica/conventions/informatica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/informatica-conventions.yml
- group: auth
  href: https://artifacts.apis.io/informatica/security/informatica-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/informatica-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/informatica/lifecycle/informatica-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/informatica-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/informatica/lifecycle/informatica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/informatica-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/informatica/errors/informatica-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/informatica-problem-types.yml
- group: design
  href: https://artifacts.apis.io/informatica/conformance/informatica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/informatica-conformance.yml
- group: auth
  href: https://artifacts.apis.io/informatica/well-known/informatica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/informatica-security.txt
- group: agent
  href: https://artifacts.apis.io/informatica/well-known/informatica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/informatica-well-known.yml
- group: other
  href: https://artifacts.apis.io/informatica/hosts/informatica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/informatica-hosts.yml
- group: other
  href: https://artifacts.apis.io/informatica/vendors/informatica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/informatica-vendors.yml
- group: build
  href: https://artifacts.apis.io/informatica/packages/informatica-packages.yml
  title: ''
  type: SDKs
  url: packages/informatica-packages.yml
- group: build
  href: https://artifacts.apis.io/informatica/packages/informatica-packages.yml
  title: ''
  type: Packages
  url: packages/informatica-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.informatica.com/
- group: auth
  href: https://artifacts.apis.io/informatica/security/informatica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/informatica-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.informatica.com/
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/informatica/agentic-access/informatica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/informatica-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/informatica/security/informatica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/informatica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/informatica/authentication/informatica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/informatica-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/informatica
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/informatica
- group: start
  title: ''
  type: Portal
  url: https://developer.informatica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.informatica.com/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://knowledge.informatica.com/
- group: operate
  title: ''
  type: Support
  url: https://www.informatica.com/support.html
- group: operate
  title: Community
  type: Support
  url: https://network.informatica.com/
- group: start
  title: ''
  type: Login
  url: https://dm-us.informaticacloud.com/identity-service/home
- group: design
  href: https://artifacts.apis.io/informatica/rules/informatica-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/informatica-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/informatica/vocabulary/informatica-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/informatica-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.informatica.com/blogs.html
- group: commercial
  href: https://artifacts.apis.io/informatica/terms/informatica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/informatica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/informatica/privacy/informatica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/informatica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/informatica/compliance/informatica-compliance.yml
  title: ''
  type: Attestations
  url: compliance/informatica-compliance.yml
- group: other
  href: https://artifacts.apis.io/informatica/eligibility/informatica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/informatica-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/informatica/ai-preferences/informatica-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/informatica-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/informatica/data-license/informatica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/informatica-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.informatica.com/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.informatica.com/registration.html?from=prm
created: '2025-01-08'
description: Collection of APIs for Informatica Intelligent Cloud Services (IICS) and Intelligent Data Management Cloud (IDMC), providing programmatic access to data integration, data governance, data quality, master data management, B2B gateway, and platform administration capabilities.
examples:
- key_count: 6
  name: Informatica Createconnection Example
  slug: informatica-createconnection-example
- key_count: 6
  name: Informatica Createmappingtask Example
  slug: informatica-createmappingtask-example
- key_count: 6
  name: Informatica Createschedule Example
  slug: informatica-createschedule-example
- key_count: 6
  name: Informatica Deleteconnection Example
  slug: informatica-deleteconnection-example
- key_count: 6
  name: Informatica Deletemappingtask Example
  slug: informatica-deletemappingtask-example
- key_count: 6
  name: Informatica Getactivitylog Example
  slug: informatica-getactivitylog-example
- key_count: 6
  name: Informatica Getconnection Example
  slug: informatica-getconnection-example
- key_count: 6
  name: Informatica Getconnectionbyname Example
  slug: informatica-getconnectionbyname-example
- key_count: 6
  name: Informatica Getmapping Example
  slug: informatica-getmapping-example
- key_count: 6
  name: Informatica Getmappingbyname Example
  slug: informatica-getmappingbyname-example
- key_count: 6
  name: Informatica Getmappingtask Example
  slug: informatica-getmappingtask-example
- key_count: 6
  name: Informatica Getmappingtaskbyname Example
  slug: informatica-getmappingtaskbyname-example
- key_count: 6
  name: Informatica Getschedule Example
  slug: informatica-getschedule-example
- key_count: 6
  name: Informatica Listconnections Example
  slug: informatica-listconnections-example
- key_count: 6
  name: Informatica Listmappings Example
  slug: informatica-listmappings-example
- key_count: 6
  name: Informatica Listmappingtasks Example
  slug: informatica-listmappingtasks-example
- key_count: 6
  name: Informatica Listschedules Example
  slug: informatica-listschedules-example
- key_count: 6
  name: Informatica Login Example
  slug: informatica-login-example
- key_count: 6
  name: Informatica Logout Example
  slug: informatica-logout-example
- key_count: 20
  name: Informatica Platform Rest Activity Log Entry Example
  slug: informatica-platform-rest-activity-log-entry-example
- key_count: 15
  name: Informatica Platform Rest Connection Create Request Example
  slug: informatica-platform-rest-connection-create-request-example
- key_count: 22
  name: Informatica Platform Rest Connection Example
  slug: informatica-platform-rest-connection-example
- key_count: 13
  name: Informatica Platform Rest Connection Update Request Example
  slug: informatica-platform-rest-connection-update-request-example
- key_count: 5
  name: Informatica Platform Rest Error Response Example
  slug: informatica-platform-rest-error-response-example
- key_count: 6
  name: Informatica Platform Rest Job Start Request Example
  slug: informatica-platform-rest-job-start-request-example
- key_count: 3
  name: Informatica Platform Rest Job Start Response Example
  slug: informatica-platform-rest-job-start-response-example
- key_count: 5
  name: Informatica Platform Rest Job Stop Request Example
  slug: informatica-platform-rest-job-stop-request-example
- key_count: 3
  name: Informatica Platform Rest Login Request Example
  slug: informatica-platform-rest-login-request-example
- key_count: 16
  name: Informatica Platform Rest Login Response Example
  slug: informatica-platform-rest-login-response-example
- key_count: 23
  name: Informatica Platform Rest Mapping Example
  slug: informatica-platform-rest-mapping-example
- key_count: 10
  name: Informatica Platform Rest Mapping In Out Parameter Example
  slug: informatica-platform-rest-mapping-in-out-parameter-example
- key_count: 6
  name: Informatica Platform Rest Mapping Parameter Example
  slug: informatica-platform-rest-mapping-parameter-example
- key_count: 11
  name: Informatica Platform Rest Mapping Task Create Request Example
  slug: informatica-platform-rest-mapping-task-create-request-example
- key_count: 19
  name: Informatica Platform Rest Mapping Task Example
  slug: informatica-platform-rest-mapping-task-example
- key_count: 10
  name: Informatica Platform Rest Mapping Task Update Request Example
  slug: informatica-platform-rest-mapping-task-update-request-example
- key_count: 8
  name: Informatica Platform Rest Schedule Create Request Example
  slug: informatica-platform-rest-schedule-create-request-example
- key_count: 18
  name: Informatica Platform Rest Schedule Example
  slug: informatica-platform-rest-schedule-example
- key_count: 6
  name: Informatica Searchconnections Example
  slug: informatica-searchconnections-example
- key_count: 6
  name: Informatica Searchmappings Example
  slug: informatica-searchmappings-example
- key_count: 6
  name: Informatica Startjob Example
  slug: informatica-startjob-example
- key_count: 6
  name: Informatica Stopjob Example
  slug: informatica-stopjob-example
- key_count: 6
  name: Informatica Testconnection Example
  slug: informatica-testconnection-example
- key_count: 6
  name: Informatica Updateconnection Example
  slug: informatica-updateconnection-example
- key_count: 6
  name: Informatica Updatemappingtask Example
  slug: informatica-updatemappingtask-example
- key_count: 6
  name: Informatica Updateschedule Example
  slug: informatica-updateschedule-example
features:
- description: Connect, transform, and move data across cloud and on-premises environments using visual mapping interfaces.
  name: Data Integration
- description: Discover, catalog, and govern data assets with automated classification and lineage tracking.
  name: Data Governance
- description: Profile, cleanse, standardize, and validate data to ensure accuracy and consistency.
  name: Data Quality
- description: Create and manage golden records for critical business entities across the enterprise.
  name: Master Data Management
- description: Validate and standardize postal addresses globally in real time.
  name: Address Verification
- description: Exchange EDI documents with trading partners using X12, EDIFACT, and other B2B protocols.
  name: B2B Gateway
- description: Manage code lists, crosswalks, and hierarchies for standardized reference data across systems.
  name: Reference Data Management
- description: Build and manage API-led integrations connecting SaaS, cloud, and on-premises applications.
  name: API and Application Integration
finops:
- has_sources: true
  method: generated
  name: Informatica Finops
  primary_unit: IPU
  service_category: Data Integration + Management
  slug: informatica-finops
  template: false
image: https://companieslogo.com/img/orig/INFA-3e1d4e5a.png
integrations:
- description: Native connectors for bidirectional data integration with Salesforce CRM and platform.
  name: Salesforce
- description: Pre-built connectors for SAP ERP, S/4HANA, and SAP BW data integration.
  name: SAP
- description: Optimized connectors for loading, transforming, and managing data in Snowflake.
  name: Snowflake
- description: Native connectors for S3, Redshift, DynamoDB, and other AWS data services.
  name: Amazon Web Services
- description: Connectors for Azure SQL, Blob Storage, Synapse Analytics, and other Azure services.
  name: Microsoft Azure
- description: Connectors for BigQuery, Cloud Storage, and other GCP data services.
  name: Google Cloud Platform
- description: Pre-built connectors for Workday HCM and financial data integration.
  name: Workday
- description: Connectors for ServiceNow ITSM and platform data integration.
  name: ServiceNow
json_schemas:
- name: ActivityLogEntry
  property_count: 20
  slug: informatica-activitylogentry
- name: CompareColumnsResult
  property_count: 21
  slug: informatica-compare-columns-result
- name: Informatica IICS Connection
  property_count: 22
  slug: informatica-connection
- name: ConnectionCreateRequest
  property_count: 15
  slug: informatica-connectioncreaterequest
- name: ConnectionUpdateRequest
  property_count: 13
  slug: informatica-connectionupdaterequest
- name: ErrorResponse
  property_count: 5
  slug: informatica-errorresponse
- name: JobRM
  property_count: 11
  slug: informatica-job-rm
- name: JobStartRequest
  property_count: 6
  slug: informatica-jobstartrequest
- name: JobStartResponse
  property_count: 3
  slug: informatica-jobstartresponse
- name: JobStopRequest
  property_count: 5
  slug: informatica-jobstoprequest
- name: LoginRequest
  property_count: 3
  slug: informatica-loginrequest
- name: LoginResponse
  property_count: 16
  slug: informatica-loginresponse
- name: Mapping
  property_count: 23
  slug: informatica-mapping
- name: MappingInOutParameter
  property_count: 10
  slug: informatica-mappinginoutparameter
- name: MappingParameter
  property_count: 6
  slug: informatica-mappingparameter
- name: MappingTask
  property_count: 19
  slug: informatica-mappingtask
- name: MappingTaskCreateRequest
  property_count: 11
  slug: informatica-mappingtaskcreaterequest
- name: MappingTaskUpdateRequest
  property_count: 10
  slug: informatica-mappingtaskupdaterequest
- name: ActivityLogEntry
  property_count: 20
  slug: informatica-platform-rest-activity-log-entry
- name: ConnectionCreateRequest
  property_count: 15
  slug: informatica-platform-rest-connection-create-request
- name: Connection
  property_count: 22
  slug: informatica-platform-rest-connection
- name: ConnectionUpdateRequest
  property_count: 13
  slug: informatica-platform-rest-connection-update-request
- name: ErrorResponse
  property_count: 5
  slug: informatica-platform-rest-error-response
- name: JobStartRequest
  property_count: 6
  slug: informatica-platform-rest-job-start-request
- name: JobStartResponse
  property_count: 3
  slug: informatica-platform-rest-job-start-response
- name: JobStopRequest
  property_count: 5
  slug: informatica-platform-rest-job-stop-request
- name: LoginRequest
  property_count: 3
  slug: informatica-platform-rest-login-request
- name: LoginResponse
  property_count: 16
  slug: informatica-platform-rest-login-response
- name: MappingInOutParameter
  property_count: 10
  slug: informatica-platform-rest-mapping-in-out-parameter
- name: MappingParameter
  property_count: 6
  slug: informatica-platform-rest-mapping-parameter
- name: Mapping
  property_count: 23
  slug: informatica-platform-rest-mapping
- name: MappingTaskCreateRequest
  property_count: 11
  slug: informatica-platform-rest-mapping-task-create-request
- name: MappingTask
  property_count: 19
  slug: informatica-platform-rest-mapping-task
- name: MappingTaskUpdateRequest
  property_count: 10
  slug: informatica-platform-rest-mapping-task-update-request
- name: ScheduleCreateRequest
  property_count: 8
  slug: informatica-platform-rest-schedule-create-request
- name: Schedule
  property_count: 18
  slug: informatica-platform-rest-schedule
- name: ProfileRM
  property_count: 24
  slug: informatica-profile-rm
- name: QueryExecutionResultRM
  property_count: 8
  slug: informatica-query-execution-result-rm
- name: QueryOperationRM
  property_count: 18
  slug: informatica-query-operation-rm
- name: RunDetailRM
  property_count: 24
  slug: informatica-run-detail-rm
- name: Schedule
  property_count: 18
  slug: informatica-schedule
- name: ScheduleCreateRequest
  property_count: 8
  slug: informatica-schedulecreaterequest
json_structures:
- name: Informatica Platform Rest Activity Log Entry Structure
  property_count: 20
  slug: informatica-platform-rest-activity-log-entry-structure
- name: Informatica Platform Rest Connection Create Request Structure
  property_count: 15
  slug: informatica-platform-rest-connection-create-request-structure
- name: Informatica Platform Rest Connection Structure
  property_count: 22
  slug: informatica-platform-rest-connection-structure
- name: Informatica Platform Rest Connection Update Request Structure
  property_count: 13
  slug: informatica-platform-rest-connection-update-request-structure
- name: Informatica Platform Rest Error Response Structure
  property_count: 5
  slug: informatica-platform-rest-error-response-structure
- name: Informatica Platform Rest Job Start Request Structure
  property_count: 6
  slug: informatica-platform-rest-job-start-request-structure
- name: Informatica Platform Rest Job Start Response Structure
  property_count: 3
  slug: informatica-platform-rest-job-start-response-structure
- name: Informatica Platform Rest Job Stop Request Structure
  property_count: 5
  slug: informatica-platform-rest-job-stop-request-structure
- name: Informatica Platform Rest Login Request Structure
  property_count: 3
  slug: informatica-platform-rest-login-request-structure
- name: Informatica Platform Rest Login Response Structure
  property_count: 16
  slug: informatica-platform-rest-login-response-structure
- name: Informatica Platform Rest Mapping In Out Parameter Structure
  property_count: 10
  slug: informatica-platform-rest-mapping-in-out-parameter-structure
- name: Informatica Platform Rest Mapping Parameter Structure
  property_count: 6
  slug: informatica-platform-rest-mapping-parameter-structure
- name: Informatica Platform Rest Mapping Structure
  property_count: 23
  slug: informatica-platform-rest-mapping-structure
- name: Informatica Platform Rest Mapping Task Create Request Structure
  property_count: 11
  slug: informatica-platform-rest-mapping-task-create-request-structure
- name: Informatica Platform Rest Mapping Task Structure
  property_count: 19
  slug: informatica-platform-rest-mapping-task-structure
- name: Informatica Platform Rest Mapping Task Update Request Structure
  property_count: 10
  slug: informatica-platform-rest-mapping-task-update-request-structure
- name: Informatica Platform Rest Schedule Create Request Structure
  property_count: 8
  slug: informatica-platform-rest-schedule-create-request-structure
- name: Informatica Platform Rest Schedule Structure
  property_count: 18
  slug: informatica-platform-rest-schedule-structure
- name: Informatica Structure
  property_count: 0
  slug: informatica-structure
jsonld:
- class_count: 0
  name: Informatica Context
  property_count: 7
  slug: informatica-context
- class_count: 0
  name: Informatica Platform Rest Context
  property_count: 0
  slug: informatica-platform-rest-context
layout: provider
modified: '2026-08-30'
name: Informatica
nav: Providers
network: true
overview: 'Informatica publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authentication API, Connections API, Jobs API, and 13 more. Tagged areas include Address Verification, B2B Gateway, Cloud Services, Data Governance, and Data Integration.


  The Informatica catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Informatica''s developer surface includes pricing, authentication, developer portal, documentation, support, engineering blog, signup flow, and 45 more developer resources.'
plans:
- name: Informatica Plans Pricing
  plan_count: 3
  slug: informatica-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Informatica Rate Limits
  slug: informatica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Informatica — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: informatica-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Informatica API Rules
  rule_count: 70
  severity_counts:
    error: 50
    hint: 0
    info: 12
    warn: 8
  slug: informatica-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Informatica API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: informatica-spectral-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 47
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 76.6
    developer_ergonomics: 52.9
    discoverability: 57.1
    operational_transparency: 33.3
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 45.5
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/informatica/informatica-2026-06-20T183340.png
security:
- kind: authentication
  name: Informatica Authentication
  slug: informatica-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Informatica Domain Security
  slug: informatica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Informatica Vulnerability Disclosure
  slug: informatica-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: authentication
  slug: informatica-authentication
  url: https://artifacts.apis.io/informatica/skills/informatica-authentication.md
- name: informatica-create-and-retrieve-mapping-task
  slug: informatica-create-and-retrieve-mapping-task
  url: https://artifacts.apis.io/informatica/skills/informatica-create-and-retrieve-mapping-task.md
- name: informatica-create-and-test-connection
  slug: informatica-create-and-test-connection
  url: https://artifacts.apis.io/informatica/skills/informatica-create-and-test-connection.md
- name: informatica-run-data-profile
  slug: informatica-run-data-profile
  url: https://artifacts.apis.io/informatica/skills/informatica-run-data-profile.md
- name: informatica-schedule-lifecycle
  slug: informatica-schedule-lifecycle
  url: https://artifacts.apis.io/informatica/skills/informatica-schedule-lifecycle.md
- name: informatica-start-job-monitor
  slug: informatica-start-job-monitor
  url: https://artifacts.apis.io/informatica/skills/informatica-start-job-monitor.md
slug: informatica
tags:
- Address Verification
- B2B Gateway
- Cloud Services
- Data Governance
- Data Integration
- Data Profiling
- Data Quality
- Enterprise Software
- ETL
- IDMC
- IICS
- Master Data Management
- Reference Data Management
- Data Catalog
use_cases:
- description: Extract data from multiple sources and load into cloud data warehouses like Snowflake, Redshift, or BigQuery.
  name: Cloud Data Warehouse Loading
- description: Synchronize data across CRM, ERP, and marketing platforms in real time using change data capture.
  name: Real-Time Data Synchronization
- description: Migrate data between legacy systems and modern cloud platforms with automated mapping and transformation.
  name: Data Migration
- description: Ensure data quality and governance standards to meet GDPR, CCPA, and industry-specific regulations.
  name: Regulatory Compliance
- description: Create unified customer profiles by integrating and matching data from multiple source systems.
  name: Customer 360
website: https://www.informatica.com/
---
