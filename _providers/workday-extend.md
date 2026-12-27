---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Workday Extend Agentic Access
  operation_count: 44
  slug: workday-extend-agentic-access
  summary_line: 44 operations · 23 acting
api_count: 4
apis:
- description: API for accessing orchestration execution data and monitoring information. Provides insights into orchestration performance, run history, and operational metrics for troubleshooting and optimization.
  name: Workday Orchestrate Insights API
  slug: workday-orchestrate-insights-api
- description: AI-powered APIs within Workday Illuminate that provide skills and sentiment analysis, document intelligence, natural language WQL queries, and machine learning forecasting capabilities. Enables develo
  name: Workday Illuminate AI API
  slug: workday-illuminate-ai-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing application configuration settings and environment-specific parameters.
  name: Workday Extend App Configurations API
  phrasing_intents:
  - id: listAppConfigurations
    intent: List an Extend application's configurations
    question: What environment-specific settings does my Extend app use?
  - id: updateAppConfigurations
    intent: Update an Extend application's configurations
    question: How do I change the environment settings of an Extend app?
  phrasing_ops: 2
  slug: workday-extend-app-configurations-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for deploying and managing Extend application instances within a tenant.
  name: Workday Extend App Deployments API
  phrasing_intents:
  - id: listAppDeployments
    intent: List deployments of an Extend app
    question: Which versions of my Extend app have been deployed to production?
  - id: deployApp
    intent: Deploy an Extend app version to an environment
    question: How do I deploy a new version of my Extend app?
  - id: getAppDeployment
    intent: Get one deployment of an Extend app
    question: What version and status does a specific app deployment have?
  phrasing_ops: 3
  slug: workday-extend-app-deployments-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing application versions and release lifecycle.
  name: Workday Extend App Versions API
  phrasing_intents:
  - id: listAppVersions
    intent: List versions of an Extend app
    question: Which versions of my Extend app exist, including draft and deprecated ones?
  - id: createAppVersion
    intent: Create a new version of an Extend app
    question: How do I create a new version of an Extend app?
  - id: getAppVersion
    intent: Get an Extend app version
    question: What status and configuration does a specific Extend app version have?
  phrasing_ops: 3
  slug: workday-extend-app-versions-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing Extend applications including registration, deployment, and configuration.
  name: Workday Extend Apps API
  phrasing_intents:
  - id: listApps
    intent: List Extend applications
    question: Which Extend applications are registered in my tenant?
  - id: createApp
    intent: Register a new Extend application
    question: How do I register a new Extend app in my tenant?
  - id: getApp
    intent: Get an Extend application
    question: What is the configuration and deployment status of one Extend app?
  - id: updateApp
    intent: Update an Extend application
    question: Can I rename an existing Extend application?
  - id: deleteApp
    intent: Delete an Extend application
    question: How do I remove an Extend application from my tenant?
  phrasing_ops: 5
  slug: workday-extend-apps-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for defining and managing custom object types including their schemas, attributes, and relationships to standard Workday objects.
  name: Workday Extend Custom Object Definitions API
  phrasing_intents:
  - id: listCustomObjectDefinitions
    intent: List custom object definitions
    question: Which custom object types have I defined in Workday Extend?
  - id: createCustomObjectDefinition
    intent: Create a custom object definition
    question: How do I define a new custom object type for workers or organizations?
  - id: getCustomObjectDefinition
    intent: Get a custom object definition
    question: What fields and validation rules does a custom object definition have?
  - id: updateCustomObjectDefinition
    intent: Update a custom object definition
    question: Can I deactivate a custom object definition?
  - id: deleteCustomObjectDefinition
    intent: Delete a custom object definition
    question: Can I delete a custom object type definition?
  phrasing_ops: 5
  slug: workday-extend-custom-object-definitions-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing the fields and attributes defined within custom object schemas.
  name: Workday Extend Custom Object Fields API
  phrasing_intents:
  - id: listCustomObjectFields
    intent: List fields of a custom object definition
    question: What fields are defined on my custom object type?
  - id: addCustomObjectField
    intent: Add a field to a custom object definition
    question: How do I add a new field to a custom object type?
  phrasing_ops: 2
  slug: workday-extend-custom-object-fields-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for creating, reading, updating, and deleting custom object data instances attached to Workday business objects.
  name: Workday Extend Custom Object Instances API
  phrasing_intents:
  - id: getWorkerCustomObject
    intent: Get a worker's custom object data
    question: What custom object data is attached to a particular worker?
  - id: updateWorkerCustomObject
    intent: Create or update a worker's custom object
    question: How do I add custom object data to a worker?
  - id: deleteWorkerCustomObject
    intent: Delete a worker's custom object
    question: Can I remove custom object data from a worker?
  - id: getOrganizationCustomObject
    intent: Get an organization's custom object data
    question: What custom object data is attached to an organization?
  - id: updateOrganizationCustomObject
    intent: Create or update an organization's custom object
    question: How do I add custom object data to an organization?
  phrasing_ops: 5
  slug: workday-extend-custom-object-instances-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for querying Workday business objects using the Graph API. Supports flexible field selection and relationship traversal.
  name: Workday Extend Graph Query API
  phrasing_intents:
  - id: executeGraphQuery
    intent: Run a Workday graph query
    question: How do I pull a worker's name and job details with a graph query?
  phrasing_ops: 1
  slug: workday-extend-graph-query-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for triggering orchestration runs, monitoring execution status, and retrieving execution results.
  name: Workday Extend Orchestration Executions API
  phrasing_intents:
  - id: listOrchestrationExecutions
    intent: List an orchestration's executions
    question: Which runs of an orchestration have completed, failed or are still running?
  - id: launchOrchestration
    intent: Run an orchestration
    question: How do I trigger an orchestration workflow from an external system?
  - id: getOrchestrationExecution
    intent: Get an orchestration execution
    question: What are the step results and timing of a specific orchestration run?
  - id: cancelOrchestrationExecution
    intent: Cancel a running orchestration
    question: Can I stop an orchestration that is still running?
  phrasing_ops: 4
  slug: workday-extend-orchestration-executions-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing individual steps within an orchestration flow, including connectors, transformations, and conditions.
  name: Workday Extend Orchestration Steps API
  phrasing_intents:
  - id: listOrchestrationSteps
    intent: List the steps of an orchestration
    question: What steps are defined in my orchestration?
  phrasing_ops: 1
  slug: workday-extend-orchestration-steps-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for configuring orchestration triggers including event-based, scheduled, and API-triggered orchestrations.
  name: Workday Extend Orchestration Triggers API
  phrasing_intents:
  - id: listOrchestrationTriggers
    intent: List an orchestration's triggers
    question: What event-based, scheduled and API triggers are configured on an orchestration?
  - id: createOrchestrationTrigger
    intent: Add a trigger to an orchestration
    question: How do I make an orchestration run on a schedule?
  phrasing_ops: 2
  slug: workday-extend-orchestration-triggers-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for managing orchestration definitions including creation, configuration, versioning, and lifecycle management.
  name: Workday Extend Orchestrations API
  phrasing_intents:
  - id: listOrchestrations
    intent: List orchestration definitions
    question: Which orchestrations are defined in my tenant?
  - id: createOrchestration
    intent: Create an orchestration definition
    question: How do I create a new orchestration definition?
  - id: getOrchestration
    intent: Get an orchestration definition
    question: What steps and triggers does a particular orchestration have?
  - id: updateOrchestration
    intent: Update an orchestration definition
    question: Can I rename an orchestration that is already active?
  - id: deleteOrchestration
    intent: Delete an orchestration definition
    question: Can I delete an orchestration that is still active?
  - id: activateOrchestration
    intent: Activate an orchestration
    question: How do I make an inactive orchestration available for triggering?
  - id: deactivateOrchestration
    intent: Deactivate an orchestration
    question: Can I stop new executions of an orchestration without deleting it?
  phrasing_ops: 7
  slug: workday-extend-orchestrations-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for discovering available business objects, their fields, relationships, and query capabilities through the Graph API.
  name: Workday Extend Schema Introspection API
  phrasing_intents:
  - id: getSchema
    intent: Get the full Workday Graph schema
    question: What business object types and fields can I query through the Workday Graph API?
  - id: listSchemaTypes
    intent: List business object types
    question: Which business object types can I query through the Workday Graph API?
  - id: getSchemaType
    intent: Get the schema of one business object type
    question: What fields and relationships does a specific business object type have?
  phrasing_ops: 3
  slug: workday-extend-schema-introspection-api
- baseURL: https://api.workday.com/extend/v1
  baseurl_source: declared
  description: Operations for executing Workday Query Language (WQL) queries against the Workday data model. WQL provides SQL-like syntax for complex data retrieval across business objects.
  name: Workday Extend WQL Query API
  phrasing_intents:
  - id: executeWqlQuery
    intent: Run a Workday Query Language query
    question: How do I run a SQL-like query against Workday business objects?
  phrasing_ops: 1
  slug: workday-extend-wql-query-api
arazzos:
- description: Confirm an Extend app exists, read its current configuration, then replace the configuration values.
  name: Workday Extend Update Application Configuration
  slug: workday-extend-app-configuration-update-workflow
- description: Find the most recent running execution of an orchestration, cancel it, and confirm cancellation.
  name: Workday Extend Cancel a Running Orchestration Execution
  slug: workday-extend-cancel-running-execution-workflow
- description: Create an orchestration, attach a trigger, and activate it for execution.
  name: Workday Extend Create and Activate Orchestration
  slug: workday-extend-create-and-activate-orchestration-workflow
- description: Create a custom object definition, add a field to it, and list the resulting field schema.
  name: Workday Extend Define a Custom Object With Fields
  slug: workday-extend-define-custom-object-with-fields-workflow
- description: Find a queryable business object type, inspect its schema, then run a graph query against it.
  name: Workday Extend Discover Schema and Run a Graph Query
  slug: workday-extend-discover-schema-and-query-workflow
- description: Resolve an orchestration by search, then list its steps and triggers to build a full picture.
  name: Workday Extend Inspect an Orchestration
  slug: workday-extend-inspect-orchestration-workflow
- description: Confirm an orchestration, launch an execution with inputs, and poll until it completes.
  name: Workday Extend Launch Orchestration and Poll Execution
  slug: workday-extend-launch-orchestration-and-poll-workflow
- description: Confirm an app, create a new version, and verify the version was recorded.
  name: Workday Extend Publish a New Application Version
  slug: workday-extend-publish-app-version-workflow
- description: Register an Extend app, publish a version, deploy it, and poll until the deployment settles.
  name: Workday Extend Register and Deploy Application
  slug: workday-extend-register-and-deploy-app-workflow
- description: Deactivate an active orchestration, apply changes, and reactivate it.
  name: Workday Extend Safely Update an Orchestration
  slug: workday-extend-safe-update-orchestration-workflow
- description: Confirm a custom object definition, check whether a worker already has data, then create or update it.
  name: Workday Extend Upsert Worker Custom Object Data
  slug: workday-extend-upsert-worker-custom-object-workflow
- description: Run a WQL query to retrieve worker data, then write the result into a worker's custom object.
  name: Workday Extend WQL Query Into a Worker Custom Object
  slug: workday-extend-wql-query-to-worker-custom-object-workflow
artifact_total: 102
collections:
- collection_type: postman
  name: Workday Extend Workday Custom Objects API
  slug: postman-workday-extend-custom-objects
- collection_type: postman
  name: Workday Extend Workday Graph API
  slug: postman-workday-extend-graph-api
- collection_type: postman
  name: Workday Extend Workday Orchestration API
  slug: postman-workday-extend-orchestration
- collection_type: postman
  name: Workday Extend REST API
  slug: postman-workday-extend-rest-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations API
  slug: open-workday-extend-app-configurations-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations App Deployments API
  slug: open-workday-extend-app-deployments-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations App Versions API
  slug: open-workday-extend-app-versions-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Apps API
  slug: open-workday-extend-apps-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Custom Object Definitions API
  slug: open-workday-extend-custom-object-definitions-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Custom Object Fields API
  slug: open-workday-extend-custom-object-fields-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Custom Object Instances API
  slug: open-workday-extend-custom-object-instances-api
- collection_type: open
  name: Workday Extend Workday Custom Objects API
  slug: open-workday-extend-custom-objects
- collection_type: open
  name: Workday Extend Workday Graph API
  slug: open-workday-extend-graph-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Graph Query API
  slug: open-workday-extend-graph-query-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Orchestration Executions API
  slug: open-workday-extend-orchestration-executions-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Orchestration Steps API
  slug: open-workday-extend-orchestration-steps-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Orchestration Triggers API
  slug: open-workday-extend-orchestration-triggers-api
- collection_type: open
  name: Workday Extend Workday Orchestration API
  slug: open-workday-extend-orchestration
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Orchestrations API
  slug: open-workday-extend-orchestrations-api
- collection_type: open
  name: Workday Extend REST API
  slug: open-workday-extend-rest-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations Schema Introspection API
  slug: open-workday-extend-schema-introspection-api
- collection_type: open
  name: Workday Extend Workday Custom Objects App Configurations WQL Query API
  slug: open-workday-extend-wql-query-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-extend/plans/workday-extend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-extend-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-extend/finops/workday-extend-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-extend-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-extend/capabilities/workday-extend-capability-edges.yml
  title: Workday Extend Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-extend-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workday-extend/agentic-access/workday-extend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-extend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-extend/security/workday-extend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-extend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-extend/security/workday-extend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-extend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-extend/authentication/workday-extend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-extend-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-extend/scopes/workday-extend-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-extend-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-extend/overview
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-app-configuration-update-workflow.yml
  title: Workday Extend Update Application Configuration
  type: Arazzo
  url: arazzo/workday-extend-app-configuration-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-cancel-running-execution-workflow.yml
  title: Workday Extend Cancel a Running Orchestration Execution
  type: Arazzo
  url: arazzo/workday-extend-cancel-running-execution-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-create-and-activate-orchestration-workflow.yml
  title: Workday Extend Create and Activate Orchestration
  type: Arazzo
  url: arazzo/workday-extend-create-and-activate-orchestration-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-define-custom-object-with-fields-workflow.yml
  title: Workday Extend Define a Custom Object With Fields
  type: Arazzo
  url: arazzo/workday-extend-define-custom-object-with-fields-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-discover-schema-and-query-workflow.yml
  title: Workday Extend Discover Schema and Run a Graph Query
  type: Arazzo
  url: arazzo/workday-extend-discover-schema-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-inspect-orchestration-workflow.yml
  title: Workday Extend Inspect an Orchestration
  type: Arazzo
  url: arazzo/workday-extend-inspect-orchestration-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-launch-orchestration-and-poll-workflow.yml
  title: Workday Extend Launch Orchestration and Poll Execution
  type: Arazzo
  url: arazzo/workday-extend-launch-orchestration-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-publish-app-version-workflow.yml
  title: Workday Extend Publish a New Application Version
  type: Arazzo
  url: arazzo/workday-extend-publish-app-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-register-and-deploy-app-workflow.yml
  title: Workday Extend Register and Deploy Application
  type: Arazzo
  url: arazzo/workday-extend-register-and-deploy-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-safe-update-orchestration-workflow.yml
  title: Workday Extend Safely Update an Orchestration
  type: Arazzo
  url: arazzo/workday-extend-safe-update-orchestration-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-upsert-worker-custom-object-workflow.yml
  title: Workday Extend Upsert Worker Custom Object Data
  type: Arazzo
  url: arazzo/workday-extend-upsert-worker-custom-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/arazzo/workday-extend-wql-query-to-worker-custom-object-workflow.yml
  title: Workday Extend WQL Query Into a Worker Custom Object
  type: Arazzo
  url: arazzo/workday-extend-wql-query-to-worker-custom-object-workflow.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.workday.com/extend/getting-started/
- group: start
  title: ''
  type: Portal
  url: https://developer.workday.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.workday.com/documentation
- group: docs
  title: ''
  type: Reference
  url: https://developer.workday.com/documentation/GUID-04def314-83a7-4edf-b84c-c0a5f005b23c-enHYPHENus
- group: docs
  title: ''
  type: APIReference
  url: https://doc.workday.com/extend/reference/
- group: build
  title: ''
  type: SDKs
  url: https://doc.workday.com/extend/sdk/
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/Workday/extend-js-example
- group: operate
  title: ''
  type: Community
  url: https://forum.developer.workday.com
- group: operate
  title: ''
  type: Support
  url: https://support.developer.workday.com/s/
- group: operate
  title: ''
  type: ChangeLog
  url: https://doc.workday.com/extend/release-notes/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workday.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/extend/authentication/
- group: operate
  title: ''
  type: RateLimits
  url: https://doc.workday.com/extend/rate-limits/
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/introducing-workday-build-developer-platform-build-future-work-ai.html
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/en-us/products/platform-product-extensions/app-development.html
- group: start
  title: ''
  type: Login
  url: https://developer.workday.com/login
- group: start
  title: ''
  type: Console
  url: https://developer.workday.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.workday.com/en-US/home
- group: build
  title: ''
  type: Developer Tools
  url: https://api.developer.workday.com/devtools
- group: company
  title: ''
  type: Partners
  url: https://www.workday.com/en-us/company/partners/software-partners.html
- group: design
  href: https://artifacts.apis.io/workday-extend/rules/workday-extend-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-extend-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-extend/json-ld/workday-extend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-extend-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workday-extend/json-schema/workday-extend-app-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-extend-app-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-extend/json-schema/workday-extend-orchestration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-extend-orchestration-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-extend/json-schema/workday-extend-custom-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-extend-custom-object-schema.json
- group: design
  href: https://artifacts.apis.io/workday-extend/vocabulary/workday-extend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-extend-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/workday-extend/privacy/workday-extend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-extend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-extend/compliance/workday-extend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-extend-compliance.yml
created: 2025-03-14 00:00:00+00:00
description: Workday Extend is a platform that enables developers to build custom applications that integrate seamlessly with Workday. It provides APIs, development tools, and a runtime environment for creating tailored solutions that extend Workday's core functionality.
examples:
- key_count: 2
  name: Workday Extend Deploy App Example
  slug: workday-extend-deploy-app-example
- key_count: 2
  name: Workday Extend Execute Orchestration Example
  slug: workday-extend-execute-orchestration-example
- key_count: 2
  name: Workday Extend List Apps Example
  slug: workday-extend-list-apps-example
finops:
- has_sources: true
  method: generated
  name: Workday Extend Finops
  primary_unit: ''
  service_category: Low-Code Platform
  slug: workday-extend-finops
  template: false
image: https://www.workday.com/content/dam/web/en-us/images/logos/workday-logo.svg
json_schemas:
- name: Workday Extend Application
  property_count: 11
  slug: workday-extend-app
- name: AppConfiguration
  property_count: 6
  slug: workday-extend-appconfiguration
- name: AppConfigurationUpdate
  property_count: 1
  slug: workday-extend-appconfigurationupdate
- name: AppCreate
  property_count: 3
  slug: workday-extend-appcreate
- name: AppDeployment
  property_count: 8
  slug: workday-extend-appdeployment
- name: AppDeploymentCreate
  property_count: 2
  slug: workday-extend-appdeploymentcreate
- name: AppUpdate
  property_count: 3
  slug: workday-extend-appupdate
- name: AppVersion
  property_count: 7
  slug: workday-extend-appversion
- name: AppVersionCreate
  property_count: 2
  slug: workday-extend-appversioncreate
- name: Workday Custom Object Definition
  property_count: 9
  slug: workday-extend-custom-object
- name: CustomObjectData
  property_count: 0
  slug: workday-extend-customobjectdata
- name: CustomObjectDefinition
  property_count: 11
  slug: workday-extend-customobjectdefinition
- name: CustomObjectDefinitionCreate
  property_count: 5
  slug: workday-extend-customobjectdefinitioncreate
- name: CustomObjectDefinitionUpdate
  property_count: 2
  slug: workday-extend-customobjectdefinitionupdate
- name: CustomObjectField
  property_count: 10
  slug: workday-extend-customobjectfield
- name: CustomObjectFieldCreate
  property_count: 7
  slug: workday-extend-customobjectfieldcreate
- name: CustomObjectInstance
  property_count: 7
  slug: workday-extend-customobjectinstance
- name: ErrorResponse
  property_count: 2
  slug: workday-extend-errorresponse
- name: GraphQueryRequest
  property_count: 4
  slug: workday-extend-graphqueryrequest
- name: GraphQueryResponse
  property_count: 3
  slug: workday-extend-graphqueryresponse
- name: GraphSchema
  property_count: 2
  slug: workday-extend-graphschema
- name: Workday Orchestration
  property_count: 10
  slug: workday-extend-orchestration
- name: OrchestrationCreate
  property_count: 3
  slug: workday-extend-orchestrationcreate
- name: OrchestrationExecution
  property_count: 13
  slug: workday-extend-orchestrationexecution
- name: OrchestrationLaunch
  property_count: 1
  slug: workday-extend-orchestrationlaunch
- name: OrchestrationStep
  property_count: 6
  slug: workday-extend-orchestrationstep
- name: OrchestrationTrigger
  property_count: 6
  slug: workday-extend-orchestrationtrigger
- name: OrchestrationTriggerCreate
  property_count: 4
  slug: workday-extend-orchestrationtriggercreate
- name: OrchestrationUpdate
  property_count: 2
  slug: workday-extend-orchestrationupdate
- name: ResourceReference
  property_count: 3
  slug: workday-extend-resourcereference
- name: SchemaField
  property_count: 5
  slug: workday-extend-schemafield
- name: SchemaRelationship
  property_count: 4
  slug: workday-extend-schemarelationship
- name: SchemaType
  property_count: 5
  slug: workday-extend-schematype
- name: WqlQueryRequest
  property_count: 1
  slug: workday-extend-wqlqueryrequest
- name: WqlQueryResponse
  property_count: 3
  slug: workday-extend-wqlqueryresponse
json_structures:
- name: Workday Extend App Structure
  property_count: 0
  slug: workday-extend-app-structure
- name: Workday Extend Orchestration Structure
  property_count: 0
  slug: workday-extend-orchestration-structure
- name: Workday Extend Structure
  property_count: 0
  slug: workday-extend-structure
jsonld:
- class_count: 29
  name: Workday Extend Context
  property_count: 2
  slug: workday-extend-context
layout: provider
modified: '2026-05-19'
name: Workday Extend
nav: Providers
network: true
overview: 'Workday Extend publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including App Configurations API, App Deployments API, App Versions API, and 13 more. Tagged areas include Automation, Custom Applications, Enterprise, Extensions, and HCM.


  The Workday Extend catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Extend''s developer surface includes authentication, getting-started guide, developer portal, documentation, API reference, code examples, support, and 45 more developer resources.'
plans:
- name: Workday Extend Plans Pricing
  plan_count: 1
  slug: workday-extend-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Workday Extend Rate Limits
  slug: workday-extend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Extend — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-extend-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Workday Extend API Rules
  rule_count: 15
  severity_counts:
    error: 6
    hint: 1
    info: 0
    warn: 8
  slug: workday-extend-rules
scopes:
- name: Workday Extend Scopes
  scope_count: 9
  slug: workday-extend-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 18.8
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.53
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 71.8
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/workday-extend/workday-extend-2026-06-20T201559.png
security:
- kind: authentication
  name: Workday Extend Authentication
  slug: workday-extend-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Workday Extend Domain Security
  slug: workday-extend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Extend Trust Center
  slug: workday-extend-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-extend
tags:
- Automation
- Custom Applications
- Enterprise
- Extensions
- HCM
- Integration
- Orchestration
- Platform-as-a-Service
website: https://www.workday.com/en-us/products/platform-product-extensions/app-development.html
---
