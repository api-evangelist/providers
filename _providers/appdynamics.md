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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: AppDynamics Agentic Access
  operation_count: 65
  slug: appdynamics-agentic-access
  summary_line: 65 operations · 32 acting
api_count: 9
apis:
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Manage automated response actions triggered by policies including email notifications, HTTP requests, and custom scripts.
  name: AppDynamics Actions API
  phrasing_intents:
  - id: listActions
    intent: List an application's alert actions
    question: Which email and HTTP actions are configured for my application?
  - id: createAction
    intent: Create an alert action
    question: How do I send an email when a health rule is violated?
  - id: getAction
    intent: Get an alert action
    question: What does a specific action on my application do?
  - id: updateAction
    intent: Update an alert action
    question: Can I change the emails an action sends to?
  - id: deleteAction
    intent: Delete an alert response action
    question: How do I stop an automated action from running on my application?
  phrasing_ops: 5
  slug: appdynamics-actions-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Export and import action configurations for alerting workflows.
  name: AppDynamics Actions Export/Import API
  phrasing_intents:
  - id: exportActions
    intent: Export an application's action configurations
    question: How do I back up the action configurations of an application?
  - id: importActions
    intent: Import action configurations into an application
    question: How do I restore action configurations into an application from an XML file?
  phrasing_ops: 2
  slug: appdynamics-actions-export-import-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve business application names, IDs, and related metadata from the Controller.
  name: AppDynamics Applications API
  phrasing_intents:
  - id: listApplications
    intent: List business applications
    question: Which business applications does my user have access to?
  - id: getApplication
    intent: Get a business application
    question: How do I look up one application by its ID?
  phrasing_ops: 2
  slug: appdynamics-applications-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve registered backend components detected by the Controller including their properties and exit point types.
  name: AppDynamics Backends API
  phrasing_intents:
  - id: listBackends
    intent: List backends detected for an application
    question: Which backend components has the Controller detected for my application?
  phrasing_ops: 1
  slug: appdynamics-backends-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve business transaction information including names, IDs, entry points, and detection status.
  name: AppDynamics Business Transactions API
  phrasing_intents:
  - id: listBusinessTransactions
    intent: List an application's business transactions
    question: Which business transactions does my application have?
  phrasing_ops: 1
  slug: appdynamics-business-transactions-api
- baseURL: https://{tenant}.observe.appdynamics.com/cloud
  baseurl_source: declared
  description: Configure data collection settings for cloud connections including service selection, region filtering, and resource group scoping.
  name: AppDynamics Configurations API
  phrasing_intents:
  - id: createConfiguration
    intent: Create a data collection configuration
    question: How do I limit monitoring to specific cloud services and regions?
  - id: listConfigurations
    intent: List data collection configurations
    question: Which cloud connection configurations exist for my tenant?
  phrasing_ops: 2
  slug: appdynamics-configurations-api
- baseURL: https://{tenant}.observe.appdynamics.com/cloud
  baseurl_source: declared
  description: Manage cloud provider connections for AWS, Azure, and GCP to enable automated cloud monitoring at scale.
  name: AppDynamics Connections API
  phrasing_intents:
  - id: createCloudConnection
    intent: Create a cloud provider connection
    question: How do I connect Cloud Observability to my AWS account with role delegation?
  - id: listCloudConnections
    intent: List cloud provider connections
    question: Which cloud provider connections are configured for my tenant?
  - id: getCloudConnection
    intent: Get a cloud connection
    question: What are the details of one cloud connection?
  - id: updateCloudConnection
    intent: Update a cloud connection
    question: Can I change the credentials or role on an existing cloud connection?
  - id: deleteCloudConnection
    intent: Delete a cloud connection
    question: How do I stop monitoring a cloud provider by deleting its connection?
  phrasing_ops: 5
  slug: appdynamics-connections-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Export and import custom dashboard configurations.
  name: AppDynamics Custom Dashboards Export/Import API
  phrasing_intents:
  - id: exportCustomDashboard
    intent: Export a custom dashboard
    question: How do I back up a custom dashboard configuration?
  - id: importCustomDashboard
    intent: Import a custom dashboard
    question: How do I restore a custom dashboard from a JSON file?
  phrasing_ops: 2
  slug: appdynamics-custom-dashboards-export-import-api
- baseURL: http://{machine-agent-host}:{port}
  baseurl_source: declared
  description: Upload custom metrics to the AppDynamics Controller through the Machine Agent HTTP listener. Metrics must be uploaded at least once every 300 seconds to remain active.
  name: AppDynamics Custom Metrics API
  phrasing_intents:
  - id: publishCustomMetrics
    intent: Publish custom metrics to the controller
    question: How do I send custom metrics from my machine agent to the controller?
  phrasing_ops: 1
  slug: appdynamics-custom-metrics-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Manage database collectors that monitor performance and availability of database instances including creation, retrieval, update, and deletion.
  name: AppDynamics Database Collectors API
  phrasing_intents:
  - id: listDatabaseCollectors
    intent: List database collectors
    question: Which databases are being monitored by database collectors?
  - id: getDatabaseCollector
    intent: Get a database collector
    question: How do I see the full configuration of one database collector?
  - id: deleteDatabaseCollector
    intent: Delete a database collector
    question: How do I stop monitoring a database by deleting its collector?
  - id: createDatabaseCollector
    intent: Create a database collector
    question: How do I start monitoring a new database with a collector?
  - id: updateDatabaseCollector
    intent: Update a database collector
    question: How do I change the connection settings of an existing database collector?
  - id: batchDeleteDatabaseCollectors
    intent: Delete several database collectors at once
    question: Can I remove multiple database collectors in one request?
  phrasing_ops: 6
  slug: appdynamics-database-collectors-api
- baseURL: https://{events-service-host}:9080
  baseurl_source: declared
  description: Publish custom analytics events to the Events Service for storage and analysis.
  name: AppDynamics Events API
  phrasing_intents:
  - id: publishEvents
    intent: Publish custom analytics events
    question: How do I send custom business events into AppDynamics for correlation with app performance?
  phrasing_ops: 1
  slug: appdynamics-events-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Export and import health rule configurations for backup, migration, and provisioning across Controller instances.
  name: AppDynamics Health Rules Export/Import API
  phrasing_intents:
  - id: exportHealthRules
    intent: Export an application's health rules
    question: How do I export all health rules for an application as XML?
  - id: importHealthRules
    intent: Import health rules into an application
    question: How do I import health rules from an XML file into an application?
  phrasing_ops: 2
  slug: appdynamics-health-rules-export-import-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve metric hierarchy and metric data for monitored applications with configurable time ranges and aggregation.
  name: AppDynamics Metrics API
  phrasing_intents:
  - id: listMetricHierarchy
    intent: Browse an application's metric hierarchy
    question: What metric paths are available for my application?
  - id: getMetricData
    intent: Get metric data for an application
    question: How do I pull metric values for a time range?
  phrasing_ops: 2
  slug: appdynamics-metrics-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve node information for monitored applications including node names, IDs, machine details, and agent versions.
  name: AppDynamics Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List nodes of an application
    question: Which nodes are running my application?
  - id: listTierNodes
    intent: List nodes of a tier
    question: Which nodes belong to one tier of my application?
  phrasing_ops: 2
  slug: appdynamics-nodes-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Generate and manage OAuth 2.0 access tokens for authenticating against AppDynamics APIs using the Client Credentials Grant flow.
  name: AppDynamics OAuth Tokens API
  phrasing_intents:
  - id: generateAccessToken
    intent: Get an access token for the Controller
    question: How do I get a short-lived access token for the on-prem Controller?
  - id: generatePlatformAccessToken
    intent: Get an access token for the Cloud Platform
    question: How do I authenticate against the Cisco Observability Platform APIs?
  phrasing_ops: 2
  slug: appdynamics-oauth-tokens-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Manage alerting policies that connect health rule violations to automated response actions.
  name: AppDynamics Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List an application's alerting policies
    question: Which alerting policies are configured for my application?
  - id: createPolicy
    intent: Create an alerting policy
    question: How do I create a policy that triggers on certain events?
  - id: getPolicy
    intent: Get an alerting policy
    question: What events and actions does a specific policy use?
  - id: updatePolicy
    intent: Update an alerting policy
    question: Can I change the events a policy watches?
  - id: deletePolicy
    intent: Delete an alerting policy
    question: How do I remove a policy I no longer need?
  phrasing_ops: 5
  slug: appdynamics-policies-api
- baseURL: https://{events-service-host}:9080
  baseurl_source: declared
  description: Query stored events using the AppDynamics Analytics Query Language (ADQL) for custom analytics and reporting.
  name: AppDynamics Queries API
  phrasing_intents:
  - id: queryEvents
    intent: Query analytics events with ADQL
    question: How do I fetch custom events stored in AppDynamics Analytics?
  phrasing_ops: 1
  slug: appdynamics-queries-api
- baseURL: https://{tenant}.observe.appdynamics.com/cloud
  baseurl_source: declared
  description: Query MELT observation data using the Cisco AppDynamics domain-specific query language.
  name: AppDynamics Query Service API
  phrasing_intents:
  - id: executeQuery
    intent: Run a MELT query over observation data
    question: How do I run a MELT query against the AppDynamics observability platform?
  phrasing_ops: 1
  slug: appdynamics-query-service-api
- baseURL: https://{tenant}.observe.appdynamics.com/cloud
  baseurl_source: declared
  description: Retrieve lists of supported cloud regions and services for connection configuration.
  name: AppDynamics Reference Data API
  phrasing_intents:
  - id: listSupportedServices
    intent: List cloud services Cloud Observability supports
    question: Which cloud services can Cloud Observability monitor for a given provider?
  - id: listSupportedRegions
    intent: List cloud regions Cloud Observability supports
    question: Which regions can Cloud Observability collect data from for a cloud provider?
  phrasing_ops: 2
  slug: appdynamics-reference-data-api
- baseURL: https://{events-service-host}:9080
  baseurl_source: declared
  description: Manage custom event schemas that define the structure and data types for custom analytics events.
  name: AppDynamics Schemas API
  phrasing_intents:
  - id: createEventSchema
    intent: Create a custom event schema
    question: How do I define the structure of events I'll publish?
  - id: getEventSchema
    intent: Get a custom event schema
    question: What fields does a custom event schema define?
  - id: updateEventSchema
    intent: Add fields to a custom event schema
    question: Can I extend a custom event schema I already created with extra fields?
  - id: deleteEventSchema
    intent: Delete a custom event schema
    question: Can I delete an event schema and its events?
  phrasing_ops: 4
  slug: appdynamics-schemas-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Check the status of the AppDynamics Controller server.
  name: AppDynamics Server Status API
  phrasing_intents:
  - id: getServerStatus
    intent: Check the Controller server status
    question: Is the AppDynamics Controller server up and responding?
  phrasing_ops: 1
  slug: appdynamics-server-status-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve transaction request snapshots for detailed performance analysis of individual requests.
  name: AppDynamics Snapshots API
  phrasing_intents:
  - id: listRequestSnapshots
    intent: List request snapshots for an application
    question: How do I see the request snapshots that triggered a deep-dive policy?
  phrasing_ops: 1
  slug: appdynamics-snapshots-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Retrieve tier information for monitored applications including tier names and IDs.
  name: AppDynamics Tiers API
  phrasing_intents:
  - id: listTiers
    intent: List tiers of an application
    question: Which tiers make up my application?
  - id: getTier
    intent: Get one tier of an application
    question: What are the details of a specific tier in my application?
  phrasing_ops: 2
  slug: appdynamics-tiers-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Export and import business transaction detection rule configurations.
  name: AppDynamics Transaction Detection Export/Import API
  phrasing_intents:
  - id: exportTransactionDetectionRules
    intent: Export an application's transaction detection rules
    question: How do I export business transaction detection rules for an application?
  - id: importTransactionDetectionRules
    intent: Import transaction detection rules
    question: How do I import business transaction detection rules into an application?
  phrasing_ops: 2
  slug: appdynamics-transaction-detection-export-import-api
- baseURL: https://{controller-host}/controller
  baseurl_source: declared
  description: Manage health rules that define performance thresholds and violation conditions for monitored applications.
  name: AppDynamics Health Rules API
  phrasing_intents:
  - id: listHealthRules
    intent: List health rules for an application
    question: Which health rules are configured for my business application?
  - id: createHealthRule
    intent: Create a health rule for an application
    question: How do I create a health rule that watches a specific metric on my application?
  - id: getHealthRule
    intent: Get one health rule for an application
    question: What conditions and thresholds does a particular application health rule use?
  - id: updateHealthRule
    intent: Update an application health rule
    question: Can I change the thresholds on an existing application health rule?
  - id: deleteHealthRule
    intent: Delete an application health rule
    question: How do I remove a health rule from my business application?
  - id: listCloudHealthRules
    intent: List health rules on the cloud platform
    question: Which health rules are configured on the cloud observability platform?
  - id: createCloudHealthRule
    intent: Create a cloud health rule
    question: How do I create a health rule that watches a cloud entity type?
  - id: getCloudHealthRule
    intent: Get a cloud health rule
    question: What conditions does a specific cloud health rule use?
  phrasing_ops: 10
  slug: appdynamics-health-rules-api
artifact_total: 135
collections:
- collection_type: open
  name: AppDynamics Alert and Respond Actions API
  slug: open-appdynamics-actions-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Actions Export/Import API
  slug: open-appdynamics-actions-export-import-api
- collection_type: open
  name: AppDynamics Alert and Respond API
  slug: open-appdynamics-alert-and-respond-api
- collection_type: open
  name: AppDynamics Analytics Events API
  slug: open-appdynamics-analytics-events-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Applications API
  slug: open-appdynamics-applications-api
- collection_type: open
  name: AppDynamics OAuth Authentication API
  slug: open-appdynamics-authentication-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Backends API
  slug: open-appdynamics-backends-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Business Transactions API
  slug: open-appdynamics-business-transactions-api
- collection_type: open
  name: Cisco Cloud Observability API
  slug: open-appdynamics-cloud-observability-api
- collection_type: open
  name: AppDynamics Configuration API
  slug: open-appdynamics-configuration-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Configurations API
  slug: open-appdynamics-configurations-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Connections API
  slug: open-appdynamics-connections-api
- collection_type: open
  name: AppDynamics Controller REST API
  slug: open-appdynamics-controller-rest-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Custom Dashboards Export/Import API
  slug: open-appdynamics-custom-dashboards-export-import-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Custom Metrics API
  slug: open-appdynamics-custom-metrics-api
- collection_type: open
  name: AppDynamics Database Agent API
  slug: open-appdynamics-database-agent-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Database Collectors API
  slug: open-appdynamics-database-collectors-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Events API
  slug: open-appdynamics-events-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Health Rules API
  slug: open-appdynamics-health-rules-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Health Rules Export/Import API
  slug: open-appdynamics-health-rules-export-import-api
- collection_type: open
  name: AppDynamics Machine Agent API
  slug: open-appdynamics-machine-agent-api
- collection_type: open
  name: AppDynamics Metric and Snapshot API
  slug: open-appdynamics-metric-and-snapshot-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Metrics API
  slug: open-appdynamics-metrics-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Nodes API
  slug: open-appdynamics-nodes-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions OAuth Tokens API
  slug: open-appdynamics-oauth-tokens-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Policies API
  slug: open-appdynamics-policies-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Queries API
  slug: open-appdynamics-queries-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Query Service API
  slug: open-appdynamics-query-service-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Reference Data API
  slug: open-appdynamics-reference-data-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Schemas API
  slug: open-appdynamics-schemas-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Server Status API
  slug: open-appdynamics-server-status-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Snapshots API
  slug: open-appdynamics-snapshots-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Tiers API
  slug: open-appdynamics-tiers-api
- collection_type: open
  name: AppDynamics Alert and Respond Actions Transaction Detection Export/Import API
  slug: open-appdynamics-transaction-detection-export-import-api
common:
- group: design
  href: https://artifacts.apis.io/appdynamics/rules/appdynamics-rules.yml
  title: ''
  type: Spectral
  url: rules/appdynamics-rules.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/rules/appdynamics-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/appdynamics-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/vocabulary/appdynamics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appdynamics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/data-model/appdynamics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appdynamics-data-model.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/conventions/appdynamics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appdynamics-conventions.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/lifecycle/appdynamics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appdynamics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/errors/appdynamics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appdynamics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appdynamics/conformance/appdynamics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appdynamics-conformance.yml
- group: other
  href: https://artifacts.apis.io/appdynamics/overlays/appdynamics-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appdynamics-actions-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/appdynamics/well-known/appdynamics-www-cisco-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appdynamics-www-cisco-com-security.txt
- group: agent
  href: https://artifacts.apis.io/appdynamics/well-known/appdynamics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appdynamics-well-known.yml
- group: other
  href: https://artifacts.apis.io/appdynamics/hosts/appdynamics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appdynamics-hosts.yml
- group: build
  href: https://artifacts.apis.io/appdynamics/integrations/appdynamics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/appdynamics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appdynamics/vendors/appdynamics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appdynamics-vendors.yml
- group: build
  href: https://artifacts.apis.io/appdynamics/packages/appdynamics-packages.yml
  title: ''
  type: SDKs
  url: packages/appdynamics-packages.yml
- group: build
  href: https://artifacts.apis.io/appdynamics/packages/appdynamics-packages.yml
  title: ''
  type: Packages
  url: packages/appdynamics-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appdynamics/overview
- group: commercial
  href: https://artifacts.apis.io/appdynamics/plans/appdynamics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appdynamics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appdynamics/rate-limits/appdynamics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appdynamics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appdynamics/finops/appdynamics-finops.yml
  title: ''
  type: FinOps
  url: finops/appdynamics-finops.yml
- group: other
  href: https://artifacts.apis.io/appdynamics/capabilities/appdynamics-capability-edges.yml
  title: AppDynamics Business Capability Map
  type: CapabilityMap
  url: capabilities/appdynamics-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://appdynamics.com
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: agent
  href: https://artifacts.apis.io/appdynamics/agentic-access/appdynamics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appdynamics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appdynamics/security/appdynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appdynamics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appdynamics/authentication/appdynamics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appdynamics-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appdynamics
- group: design
  href: https://artifacts.apis.io/appdynamics/json-ld/appdynamics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appdynamics-context.jsonld
- group: docs
  href: https://artifacts.apis.io/appdynamics/json-schema/appdynamics-application-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/appdynamics-application-model-schema.json
- group: docs
  href: https://artifacts.apis.io/appdynamics/json-schema/appdynamics-health-rule-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/appdynamics-health-rule-schema.json
- group: docs
  href: https://artifacts.apis.io/appdynamics/json-schema/appdynamics-database-collector-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/appdynamics-database-collector-schema.json
- group: docs
  href: https://artifacts.apis.io/appdynamics/json-schema/appdynamics-analytics-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/appdynamics-analytics-event-schema.json
- group: docs
  title: ''
  type: Documentation
  url: https://help.splunk.com/en/appdynamics-saas/extend-splunk-appdynamics/26.11.0/extend-splunk-appdynamics/splunk-appdynamics-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/site/appdynamics/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/appdynamics/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appdynamics
- group: docs
  title: ''
  type: APIReference
  url: https://help.splunk.com/en/appdynamics-saas/extend-splunk-appdynamics/26.11.0/extend-splunk-appdynamics/splunk-appdynamics-apis/using-the-controller-apis
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/c/en/us/support/index.html
- group: design
  href: https://artifacts.apis.io/appdynamics/json-structure/appdynamics-application-model-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/appdynamics-application-model-structure.json
- group: design
  href: https://artifacts.apis.io/appdynamics/json-structure/appdynamics-health-rule-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/appdynamics-health-rule-structure.json
- group: design
  href: https://artifacts.apis.io/appdynamics/json-structure/appdynamics-database-collector-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/appdynamics-database-collector-structure.json
- group: design
  href: https://artifacts.apis.io/appdynamics/json-structure/appdynamics-analytics-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/appdynamics-analytics-event-structure.json
- group: build
  href: https://artifacts.apis.io/appdynamics/examples/appdynamics-application-model-example.json
  title: ''
  type: Examples
  url: examples/appdynamics-application-model-example.json
- group: build
  href: https://artifacts.apis.io/appdynamics/examples/appdynamics-health-rule-example.json
  title: ''
  type: Examples
  url: examples/appdynamics-health-rule-example.json
- group: build
  href: https://artifacts.apis.io/appdynamics/examples/appdynamics-database-collector-example.json
  title: ''
  type: Examples
  url: examples/appdynamics-database-collector-example.json
- group: build
  href: https://artifacts.apis.io/appdynamics/examples/appdynamics-analytics-event-example.json
  title: ''
  type: Examples
  url: examples/appdynamics-analytics-event-example.json
description: AppDynamics, now part of Cisco, is an application performance monitoring (APM) and observability platform that provides full-stack visibility into application, business, and infrastructure performance. The platform offers REST APIs for controller management, metrics, alerts, analytics events, database monitoring, and the next-generation Cisco Cloud Observability platform.
examples:
- key_count: 3
  name: AppDynamics Analytics Event Example
  slug: appdynamics-analytics-event-example
- key_count: 5
  name: AppDynamics Application Model Example
  slug: appdynamics-application-model-example
- key_count: 11
  name: AppDynamics Database Collector Example
  slug: appdynamics-database-collector-example
- key_count: 8
  name: AppDynamics Health Rule Example
  slug: appdynamics-health-rule-example
features:
- description: Full-stack APM with code-level visibility into Java, .NET, Node.js, PHP, Python, Go, and Ruby applications.
  name: Application Performance Monitoring
- description: End-to-end transaction tracing correlating application performance with business outcomes.
  name: Business Transaction Monitoring
- description: Automatic baselining and AI-driven anomaly detection to identify performance degradation.
  name: AI-Powered Anomaly Detection
- description: Server, container, and Kubernetes infrastructure monitoring via Machine Agent.
  name: Infrastructure Monitoring
- description: Database performance monitoring for PostgreSQL, MySQL, MongoDB, Oracle, and more.
  name: Database Monitoring
- description: Custom analytics events ingestion for correlating business data with application performance.
  name: Analytics Events API
- description: Next-generation Cisco Cloud Observability platform with OpenTelemetry support and cloud provider connections.
  name: Cloud Observability
- description: Configurable health rules and automated alerting with policy-based response actions.
  name: Health Rules and Alerting
- description: Import/export configuration for backup, restore, and migration between Controller instances.
  name: Configuration Management API
- description: Short-lived OAuth 2.0 access tokens for secure API authentication via Cisco platform.
  name: OAuth 2.0 Authentication
finops:
- has_sources: true
  method: generated
  name: AppDynamics Finops
  primary_unit: ''
  service_category: Observability / APM
  slug: appdynamics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appdynamics.png
integrations:
- description: Integration with Cisco FSO platform and Thousand Eyes for end-to-end observability.
  name: Cisco Full-Stack Observability
- description: Support for OpenTelemetry metrics ingestion via Cisco Cloud Observability common ingestion pipeline.
  name: OpenTelemetry
- description: Integration with Splunk for log correlation and SIEM.
  name: Splunk
- description: ITSM integration for automated incident and change management.
  name: ServiceNow
- description: Alerting integration for automated on-call notification and incident management.
  name: PagerDuty
- description: Amazon Web Services cloud connection for infrastructure and application monitoring.
  name: AWS
- description: Microsoft Azure cloud connection for cloud-native observability.
  name: Azure
- description: Google Cloud Platform connection for multi-cloud observability.
  name: GCP
json_schemas:
- name: AccessTokenResponse
  property_count: 4
  slug: appdynamics-access-token-response
- name: AccessTokenResponse
  property_count: 4
  slug: appdynamics-accesstokenresponse
- name: Action
  property_count: 7
  slug: appdynamics-action
- name: AppDynamics Analytics Event
  property_count: 3
  slug: appdynamics-analytics-event
- name: AppDynamics Application Model
  property_count: 5
  slug: appdynamics-application-model
- name: Application
  property_count: 3
  slug: appdynamics-application
- name: Backend
  property_count: 4
  slug: appdynamics-backend
- name: BusinessTransaction
  property_count: 7
  slug: appdynamics-business-transaction
- name: BusinessTransaction
  property_count: 7
  slug: appdynamics-businesstransaction
- name: CloudConnection
  property_count: 8
  slug: appdynamics-cloud-connection
- name: CloudHealthRule
  property_count: 9
  slug: appdynamics-cloud-health-rule
- name: CloudConnection
  property_count: 8
  slug: appdynamics-cloudconnection
- name: CloudHealthRule
  property_count: 9
  slug: appdynamics-cloudhealthrule
- name: ConnectionConfiguration
  property_count: 6
  slug: appdynamics-connection-configuration
- name: ConnectionConfiguration
  property_count: 6
  slug: appdynamics-connectionconfiguration
- name: CustomMetric
  property_count: 3
  slug: appdynamics-custom-metric
- name: CustomMetric
  property_count: 3
  slug: appdynamics-custommetric
- name: AppDynamics Database Collector
  property_count: 11
  slug: appdynamics-database-collector
- name: DatabaseCollector
  property_count: 11
  slug: appdynamics-databasecollector
- name: EventSchema
  property_count: 1
  slug: appdynamics-event-schema
- name: EventSchema
  property_count: 1
  slug: appdynamics-eventschema
- name: AppDynamics Health Rule
  property_count: 8
  slug: appdynamics-health-rule
- name: HealthRule
  property_count: 8
  slug: appdynamics-healthrule
- name: MetricData
  property_count: 5
  slug: appdynamics-metric-data
- name: MetricFolder
  property_count: 2
  slug: appdynamics-metric-folder
- name: MetricData
  property_count: 5
  slug: appdynamics-metricdata
- name: MetricFolder
  property_count: 2
  slug: appdynamics-metricfolder
- name: MetricValue
  property_count: 9
  slug: appdynamics-metricvalue
- name: Node
  property_count: 12
  slug: appdynamics-node
- name: Policy
  property_count: 7
  slug: appdynamics-policy
- name: QueryResult
  property_count: 4
  slug: appdynamics-query-result
- name: QueryResult
  property_count: 4
  slug: appdynamics-queryresult
- name: RequestSnapshot
  property_count: 16
  slug: appdynamics-request-snapshot
- name: RequestSnapshot
  property_count: 16
  slug: appdynamics-requestsnapshot
- name: Tier
  property_count: 5
  slug: appdynamics-tier
json_structures:
- name: AppDynamics Analytics Event Structure
  property_count: 3
  slug: appdynamics-analytics-event-structure
- name: AppDynamics Application Model Structure
  property_count: 5
  slug: appdynamics-application-model-structure
- name: AppDynamics Database Collector Structure
  property_count: 11
  slug: appdynamics-database-collector-structure
- name: AppDynamics Health Rule Structure
  property_count: 8
  slug: appdynamics-health-rule-structure
- name: AppDynamics Structure
  property_count: 0
  slug: appdynamics-structure
jsonld:
- class_count: 0
  name: Appdynamics Context
  property_count: 11
  slug: appdynamics-context
layout: provider
modified: '2026-09-16'
name: AppDynamics
nav: Providers
network: true
overview: 'AppDynamics publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Actions API, Actions Export/Import API, Applications API, and 22 more. Tagged areas include APM, Application Performance Monitoring, Cisco, Cloud Observability, and DevOps.


  The AppDynamics catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AppDynamics'' developer surface includes authentication, documentation, getting-started guide, API reference, support, code examples, and 40 more developer resources.'
plans:
- name: AppDynamics Plans Pricing
  plan_count: 7
  slug: appdynamics-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: AppDynamics Rate Limits
  slug: appdynamics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: AppDynamics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: appdynamics-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: AppDynamics API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 12
  slug: appdynamics-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.85
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 61.6
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/appdynamics/appdynamics-2026-06-20T172314.png
security:
- kind: authentication
  name: AppDynamics Authentication
  slug: appdynamics-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: AppDynamics Domain Security
  slug: appdynamics-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: appdynamics
tags:
- APM
- Application Performance Monitoring
- Cisco
- Cloud Observability
- DevOps
- Monitoring
- Observability
- OpenTelemetry
use_cases:
- description: Identify and resolve performance bottlenecks at the code level before they impact end users.
  name: Application Performance Optimization
- description: Integrate performance monitoring into CI/CD pipelines using the Controller REST API.
  name: DevOps Integration
- description: Monitor application performance during and after cloud migration using Cloud Observability.
  name: Cloud Migration Monitoring
- description: Correlate application performance data with business metrics using the Analytics Events API.
  name: Business Impact Analysis
- description: Automate incident response workflows by integrating AppDynamics alerting with ticketing systems.
  name: Automated Incident Response
website: https://appdynamics.com
---
