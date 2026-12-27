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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: TIBCO Agentic Access
  operation_count: 85
  slug: tibco-agentic-access
  summary_line: 85 operations · 38 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://messaging.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Enterprise messaging API supporting EMS (Enterprise Message Service) and FTL (Fast Transport Layer).
  name: TIBCO Messaging API
  slug: tibco-messaging-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage inference agents
  name: TIBCO Agents API
  phrasing_intents:
  - id: listAgents
    intent: List inference agents
    question: Which inference agents are running in my BusinessEvents deployment?
  - id: getAgent
    intent: Get an inference agent
    question: How do I see the details and status of one inference agent?
  - id: startAgent
    intent: Start an inference agent
    question: How do I start an inference agent that is stopped?
  - id: stopAgent
    intent: Stop an inference agent
    question: How do I stop a running inference agent?
  phrasing_ops: 4
  slug: tibco-agents-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire analysis files
  name: TIBCO Analyses API
  phrasing_intents:
  - id: listAnalyses
    intent: List Spotfire analysis files
    question: Which Spotfire analyses can I access?
  - id: getAnalysis
    intent: Get an analysis's details
    question: What metadata is stored on a Spotfire analysis?
  - id: exportAnalysis
    intent: Export an analysis
    question: How do I export a Spotfire analysis as a PDF?
  phrasing_ops: 3
  slug: tibco-analyses-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage developer applications
  name: TIBCO Applications API
  phrasing_intents:
  - id: listApplications
    intent: List developer applications
    question: Which developer applications are registered in Mashery?
  - id: getApplication
    intent: Get a developer application
    question: What are the details of one registered application?
  phrasing_ops: 2
  slug: tibco-applications-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage integration applications
  name: TIBCO Apps API
  phrasing_intents:
  - id: listApps
    intent: List integration apps
    question: Which Flogo and Business Studio apps exist in my organization?
  - id: createApp
    intent: Create an integration app
    question: How do I create a new integration app from a Flogo JSON manifest?
  - id: getApp
    intent: Get an integration app
    question: What are the details of one integration app?
  - id: updateApp
    intent: Update an integration app
    question: How do I rename an existing integration app?
  - id: deleteApp
    intent: Delete an integration app
    question: How do I delete an integration app and its resources?
  - id: exportApp
    intent: Export an integration app
    question: Can I download an integration app as a JSON manifest?
  phrasing_ops: 6
  slug: tibco-apps-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage event channels and destinations
  name: TIBCO Channels API
  phrasing_intents:
  - id: listChannels
    intent: List event channels and destinations
    question: Which event channels and destinations are configured in BusinessEvents?
  phrasing_ops: 1
  slug: tibco-channels-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage connector connections
  name: TIBCO Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connector connections
    question: Which connector connections are configured in my organization?
  - id: createConnection
    intent: Create a connector connection
    question: How do I add a new connection to a database or API?
  - id: getConnection
    intent: Get a connection
    question: What type and configuration does a specific connection have?
  - id: deleteConnection
    intent: Delete a connector connection
    question: How do I remove a connector connection I no longer use?
  phrasing_ops: 4
  slug: tibco-connections-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage data source connections
  name: TIBCO Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List data source connections
    question: Which data sources are configured on Spotfire Server?
  - id: createDataSource
    intent: Create a data source connection
    question: How do I add a new database connection as a data source?
  - id: getDataSource
    intent: Get a data source connection
    question: What connection details are stored for one data source?
  - id: deleteDataSource
    intent: Delete a data source connection
    question: How do I remove a data source connection from Spotfire?
  phrasing_ops: 4
  slug: tibco-data-sources-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage decision tables for rule evaluation
  name: TIBCO Decision Tables API
  phrasing_intents:
  - id: listDecisionTables
    intent: List decision tables
    question: Which decision tables exist in my BusinessEvents project?
  - id: createDecisionTable
    intent: Create a decision table
    question: How do I create a new decision table with its columns?
  - id: getDecisionTable
    intent: Get a decision table
    question: What columns and rows does a particular decision table have?
  - id: updateDecisionTable
    intent: Update a decision table
    question: How do I change the columns of an existing decision table?
  - id: deleteDecisionTable
    intent: Delete a decision table
    question: How do I delete a decision table I no longer need?
  phrasing_ops: 5
  slug: tibco-decision-tables-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Deploy and manage running app instances
  name: TIBCO Deployments API
  phrasing_intents:
  - id: deployApp
    intent: Deploy an integration app to an environment
    question: How do I push an integration app to a target environment?
  - id: listDeployments
    intent: List active deployments
    question: Which integration apps are currently deployed across the organization?
  - id: getDeployment
    intent: Get a deployment's status
    question: Is my integration app still running in production?
  - id: undeployApp
    intent: Undeploy an integration app
    question: How do I stop and remove a running integration app?
  - id: scaleDeployment
    intent: Scale a running deployment
    question: Can I increase the number of instances for a running app?
  phrasing_ops: 5
  slug: tibco-deployments-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage API endpoints within services
  name: TIBCO Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List endpoints of an API service
    question: Which endpoints are configured on my API service?
  - id: createEndpoint
    intent: Add an endpoint to an API service
    question: How do I add a new endpoint to an existing API service?
  - id: getEndpoint
    intent: Get one endpoint of an API service
    question: What protocol and authentication does a specific endpoint use?
  - id: updateEndpoint
    intent: Update an existing endpoint
    question: Can I change the authentication type of an endpoint I already created?
  - id: deleteEndpoint
    intent: Delete an endpoint from an API service
    question: How do I remove an endpoint from a service?
  phrasing_ops: 5
  slug: tibco-endpoints-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage deployment environments
  name: TIBCO Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List deployment environments
    question: Which deployment environments are configured for my organization?
  - id: getEnvironment
    intent: Get a deployment environment
    question: What are the details of one deployment environment?
  phrasing_ops: 2
  slug: tibco-environments-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Submit and query complex events
  name: TIBCO Events API
  phrasing_intents:
  - id: submitEvent
    intent: Submit an event for inference
    question: How do I send an event to the inference engine?
  - id: listEvents
    intent: List processed events
    question: Which events has BusinessEvents processed?
  - id: getEvent
    intent: Get an event and its result
    question: What happened to a specific event I submitted?
  phrasing_ops: 3
  slug: tibco-events-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage Flogo flows and activities
  name: TIBCO Flows API
  phrasing_intents:
  - id: listFlows
    intent: List the flows in an integration app
    question: What flows are defined in my integration app?
  phrasing_ops: 1
  slug: tibco-flows-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage user groups
  name: TIBCO Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups on Spotfire Server
    question: Which user groups exist on my Spotfire Server?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getGroup
    intent: Get a user group
    question: What are the details of one user group?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: listGroupMembers
    intent: List members of a user group
    question: Who are the members of a user group?
  - id: addGroupMember
    intent: Add a user to a group
    question: How do I add a user to a group?
  phrasing_ops: 6
  slug: tibco-groups-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire library items and folders
  name: TIBCO Library API
  phrasing_intents:
  - id: listLibraryItems
    intent: List items in the Spotfire library
    question: What analysis files are in my Spotfire library?
  - id: getLibraryItem
    intent: Get a library item
    question: How do I look up one analysis file in the library by its ID?
  - id: updateLibraryItem
    intent: Rename or redescribe a library item
    question: Can I rename an analysis file in the library?
  - id: deleteLibraryItem
    intent: Delete a library item
    question: How do I remove an analysis file from the library?
  - id: getLibraryItemPermissions
    intent: Get a library item's permissions
    question: Who has access to a particular library item?
  - id: updateLibraryItemPermissions
    intent: Change a library item's permissions
    question: How do I share an analysis file with a user or group?
  phrasing_ops: 6
  slug: tibco-library-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage developer portal members
  name: TIBCO Members API
  phrasing_intents:
  - id: listMembers
    intent: List developer portal members
    question: Who are the developers registered on my API portal?
  - id: getMember
    intent: Get a portal member
    question: What details are stored for one developer portal member?
  phrasing_ops: 2
  slug: tibco-members-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire Server nodes and services
  name: TIBCO Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List Spotfire Server nodes
    question: Which nodes make up my Spotfire Server cluster?
  phrasing_ops: 1
  slug: tibco-nodes-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage API packages for bundling services
  name: TIBCO Packages API
  phrasing_intents:
  - id: listPackages
    intent: List API packages
    question: Which API packages have we created for our developers?
  - id: createPackage
    intent: Create an API package
    question: How do I bundle several services into one API package?
  - id: getPackage
    intent: Get an API package
    question: What services and limits does a particular API package include?
  - id: updatePackage
    intent: Update an API package
    question: Can I rename an existing API package?
  - id: deletePackage
    intent: Delete an API package
    question: How do I remove an API package we no longer offer?
  phrasing_ops: 5
  slug: tibco-packages-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage subscription plans within packages
  name: TIBCO Plans API
  phrasing_intents:
  - id: listPlans
    intent: List subscription plans in a package
    question: What subscription plans are available in an API package?
  - id: createPlan
    intent: Create a subscription plan
    question: How do I add a new subscription plan to an API package?
  phrasing_ops: 2
  slug: tibco-plans-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: API usage reporting and analytics
  name: TIBCO Reports API
  phrasing_intents:
  - id: getCallReport
    intent: Get API call volume and performance
    question: How many calls did an API service get over a date range?
  phrasing_ops: 1
  slug: tibco-reports-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: The Rest API from TIBCO — 2 operation(s) for rest.
  name: TIBCO Rest API
  phrasing_intents:
  - id: listServices
    intent: List API services
    question: Which API services are defined in my Mashery account?
  - id: createService
    intent: Create an API service
    question: How do I define a new API service?
  - id: getService
    intent: Get an API service
    question: What are the details of one API service?
  - id: updateService
    intent: Update an API service
    question: How do I change the name or rate limit of an existing API service?
  - id: deleteService
    intent: Delete an API service
    question: How do I remove an API service definition?
  phrasing_ops: 5
  slug: tibco-rest-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage business rules and rule sets
  name: TIBCO Rules API
  phrasing_intents:
  - id: listRules
    intent: List business rules
    question: Which business rules are defined in my project?
  - id: createRule
    intent: Create a business rule
    question: How do I add a new business rule with a condition and action?
  - id: getRule
    intent: Get a business rule
    question: What condition and action does a specific rule have?
  - id: updateRule
    intent: Update a business rule
    question: How do I change the condition or action of an existing rule?
  - id: deleteRule
    intent: Delete a business rule
    question: How do I remove a business rule I no longer need?
  phrasing_ops: 5
  slug: tibco-rules-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage scheduled analysis updates
  name: TIBCO Scheduled Updates API
  phrasing_intents:
  - id: listScheduledUpdates
    intent: List scheduled analysis updates
    question: Which scheduled updates are set up on Spotfire Server?
  - id: createScheduledUpdate
    intent: Schedule an analysis update
    question: How do I schedule an analysis to update automatically?
  - id: getScheduledUpdate
    intent: Get a scheduled update
    question: What schedule and status does a scheduled update have?
  - id: deleteScheduledUpdate
    intent: Delete a scheduled update
    question: How do I stop a scheduled update?
  phrasing_ops: 4
  slug: tibco-scheduled-updates-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage metric scorecards and dashboards
  name: TIBCO Scorecards API
  phrasing_intents:
  - id: listScorecards
    intent: List metric scorecards
    question: Which metric scorecards are available for rule performance monitoring?
  phrasing_ops: 1
  slug: tibco-scorecards-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire users
  name: TIBCO Users API
  phrasing_intents:
  - id: listUsers
    intent: List Spotfire Server users
    question: Which users exist on our Spotfire Server?
  - id: getUser
    intent: Get a Spotfire user
    question: How do I look up one Spotfire user by ID?
  phrasing_ops: 2
  slug: tibco-users-api
artifact_total: 73
asyncapis:
- description: Enterprise messaging API supporting TIBCO Enterprise Message Service (EMS) and FTL (TIBCO FTL) for reliable, high-performance messaging. Supports JMS-compatible publish-subscribe and point-to-point me
  name: TIBCO Messaging API
  slug: tibco-messaging-asyncapi
collections:
- collection_type: open
  name: TIBCO BusinessEvents Agents API
  slug: open-tibco-agents-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Analyses API
  slug: open-tibco-analyses-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Applications API
  slug: open-tibco-applications-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Apps API
  slug: open-tibco-apps-api
- collection_type: open
  name: TIBCO BusinessEvents API
  slug: open-tibco-businessevents
- collection_type: open
  name: TIBCO BusinessEvents Agents Channels API
  slug: open-tibco-channels-api
- collection_type: open
  name: TIBCO Cloud Integration API
  slug: open-tibco-cloud-integration
- collection_type: open
  name: TIBCO BusinessEvents Agents Connections API
  slug: open-tibco-connections-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Data Sources API
  slug: open-tibco-data-sources-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Decision Tables API
  slug: open-tibco-decision-tables-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Deployments API
  slug: open-tibco-deployments-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Endpoints API
  slug: open-tibco-endpoints-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Environments API
  slug: open-tibco-environments-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Events API
  slug: open-tibco-events-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Flows API
  slug: open-tibco-flows-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Groups API
  slug: open-tibco-groups-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Library API
  slug: open-tibco-library-api
- collection_type: open
  name: TIBCO Mashery API Management
  slug: open-tibco-mashery
- collection_type: open
  name: TIBCO BusinessEvents Agents Members API
  slug: open-tibco-members-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Nodes API
  slug: open-tibco-nodes-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Packages API
  slug: open-tibco-packages-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Plans API
  slug: open-tibco-plans-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Reports API
  slug: open-tibco-reports-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Rest API
  slug: open-tibco-rest-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Rules API
  slug: open-tibco-rules-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Scheduled Updates API
  slug: open-tibco-scheduled-updates-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Scorecards API
  slug: open-tibco-scorecards-api
- collection_type: open
  name: TIBCO Spotfire Analytics API
  slug: open-tibco-spotfire
- collection_type: open
  name: TIBCO BusinessEvents Agents Users API
  slug: open-tibco-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tibco/overview
- group: commercial
  href: https://artifacts.apis.io/tibco/plans/tibco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tibco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tibco/rate-limits/tibco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tibco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tibco/finops/tibco-finops.yml
  title: ''
  type: FinOps
  url: finops/tibco-finops.yml
- group: company
  title: ''
  type: Website
  url: https://tibco.com
- group: other
  href: https://artifacts.apis.io/tibco/capabilities/tibco-capability-edges.yml
  title: TIBCO Business Capability Map
  type: CapabilityMap
  url: capabilities/tibco-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tibco/agentic-access/tibco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tibco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tibco/security/tibco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tibco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tibco/authentication/tibco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tibco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tibco/scopes/tibco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tibco-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tibco.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tibco.com
- group: operate
  title: ''
  type: Support
  url: https://support.tibco.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tibco.com
- group: company
  title: ''
  type: Blog
  url: https://www.tibco.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tibco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tibco
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tibco
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tibco.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tibco.com/legal/privacy
- group: design
  href: https://artifacts.apis.io/tibco/json-ld/tibco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tibco-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tibco/json-schema/tibco-integration-app-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tibco-integration-app-schema.json
- group: docs
  href: https://artifacts.apis.io/tibco/json-schema/tibco-api-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tibco-api-service-schema.json
- group: design
  href: https://artifacts.apis.io/tibco/rules/tibco-rules.yml
  title: ''
  type: Spectral
  url: rules/tibco-rules.yml
- group: design
  href: https://artifacts.apis.io/tibco/vocabulary/tibco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tibco-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tibco.com/llms.txt
created: '2024'
description: APIs and services provided by TIBCO Software Inc., a global leader in integration, API management, and analytics software.
examples:
- key_count: 2
  name: TIBCO Cloud Integration List Apps Example
  slug: tibco-cloud-integration-list-apps-example
- key_count: 2
  name: TIBCO Mashery List Api Services Example
  slug: tibco-mashery-list-api-services-example
- key_count: 2
  name: TIBCO Spotfire List Library Items Example
  slug: tibco-spotfire-list-library-items-example
finops:
- has_sources: true
  method: generated
  name: TIBCO Finops
  primary_unit: ''
  service_category: Integration & Analytics
  slug: tibco-finops
  template: false
image: https://www.tibco.com/sites/tibco/files/media_entity/2021-04/TIBCO-logo.svg
json_schemas:
- name: TIBCO Mashery API Service
  property_count: 10
  slug: tibco-api-service
- name: TIBCO Cloud Integration App
  property_count: 11
  slug: tibco-integration-app
json_structures:
- name: TIBCO Integration App Structure
  property_count: 0
  slug: tibco-integration-app-structure
jsonld:
- class_count: 0
  name: Tibco Context
  property_count: 13
  slug: tibco-context
layout: provider
modified: '2026-09-16'
name: TIBCO
nav: Providers
network: true
overview: 'TIBCO publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Messaging API, Agents API, Analyses API, and 23 more. Tagged areas include Analytics, API Management, Cloud, Enterprise Software, and Integration.


  The TIBCO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  TIBCO''s developer surface includes authentication, developer portal, documentation, support, engineering blog, GitHub presence, and 20 more developer resources.'
plans:
- name: TIBCO Plans Pricing
  plan_count: 1
  slug: tibco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: TIBCO Rate Limits
  slug: tibco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: TIBCO — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: tibco-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TIBCO — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tibco-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: TIBCO API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 5
  slug: tibco-rules
scopes:
- name: TIBCO Scopes
  scope_count: 0
  slug: tibco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 66.6
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 48.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tibco/tibco-2026-08-17T082218.png
security:
- kind: authentication
  name: TIBCO Authentication
  slug: tibco-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: TIBCO Domain Security
  slug: tibco-domain-security
  summary_line: TLSv1.2 · DMARC
slug: tibco
tags:
- Analytics
- API Management
- Cloud
- Enterprise Software
- Integration
- Messaging
- Real-Time Data
- Real-Time
website: https://tibco.com
---
