---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 5
  name: Celonis Agentic Access
  operation_count: 78
  slug: celonis-agentic-access
  summary_line: 78 operations · 31 acting · 5 human-in-the-loop
api_count: 7
apis:
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Agents - Conversation API from Celonis — 1 operation(s) for agents - conversation.
  name: Celonis Agents - Conversation API
  phrasing_intents:
  - id: pushConversations
    intent: Send a message to an agent conversation
    question: How do I send a message to an agent and get a text response back?
  phrasing_ops: 1
  slug: celonis-agents-conversation-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: 'The Beta: OData Protocol API from Celonis — 3 operation(s) for beta: odata protocol.'
  name: 'Celonis Beta: OData Protocol API'
  phrasing_intents:
  - id: odataMetadataResult
    intent: Get a knowledge model's OData metadata
    question: What OData metadata does a knowledge model expose?
  - id: odataServiceDefinitionResult
    intent: Get a knowledge model's OData service definition
    question: Where is the service definition of a knowledge model?
  - id: odataServiceDataResult
    intent: Query entries of a knowledge model record
    question: How do I read the entries of a record in a knowledge model?
  phrasing_ops: 3
  slug: celonis-beta-odata-protocol-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: 'The Beta: Semantics for 3P AI Agents API from Celonis — 4 operation(s) for beta: semantics for 3p ai agents.'
  name: 'Celonis Beta: Semantics for 3P AI Agents API'
  phrasing_intents:
  - id: getRecordQueryResult
    intent: Query a Knowledge Model record
    question: How do I get the data behind one record in a Knowledge Model?
  - id: getKnowledgeModelQueryResult
    intent: Query a Knowledge Model across records
    question: How do I get combined data across all records of a Knowledge Model?
  - id: getKnowledgeModelSpec
    intent: Generate an OpenAPI spec for a Knowledge Model
    question: Can I get an OpenAPI spec generated from a Knowledge Model?
  - id: summaryResult
    intent: Summarize a Knowledge Model record's attributes
    question: What statistics are available for the attributes of a Knowledge Model record?
  phrasing_ops: 4
  slug: celonis-beta-semantics-for-3p-ai-agents-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Data API from Celonis — 2 operation(s) for data.
  name: Celonis Data API
  phrasing_intents:
  - id: getKnowledgeModelDataResult
    intent: List data for a Knowledge Model
    question: How do I get all the data rows from a Knowledge Model?
  - id: getKnowledgeModelQueryResultByUsingQueryInBody
    intent: Query Knowledge Model data with a body query
    question: Can I combine several record types in one Knowledge Model query?
  - id: getRecordDataResult
    intent: List data for a Knowledge Model record
    question: How do I get the data rows for one record in a Knowledge Model?
  - id: getRecordDataResultByUsingQueryInBody
    intent: Query Knowledge Model record data with a body query
    question: Can I run a complex query against a single Knowledge Model record?
  phrasing_ops: 4
  slug: celonis-data-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Job Execution API is used to trigger, stop, and track job executions.
  name: Celonis Job Execution API
  phrasing_intents:
  - id: getExecutions
    intent: List executions of a job
    question: What executions have run on a machine learning job?
  - id: execute
    intent: Trigger a job execution
    question: How do I run a machine learning job on demand?
  - id: updateApplicationKey
    intent: Update a job's application key
    question: How do I rotate the application key a job uses?
  - id: stop_2
    intent: Stop a running execution
    question: How do I stop a machine learning job that is still running?
  - id: getLogs
    intent: Get logs for an execution
    question: Where can I see the logs of a job execution?
  - id: getExecution
    intent: Get a job execution
    question: What is the status of a particular job execution?
  phrasing_ops: 6
  slug: celonis-job-execution-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Job Execution Group API retrieves job execution groups.
  name: Celonis Job Execution Group API
  phrasing_intents:
  - id: getExecutionGroups
    intent: List job execution groups
    question: Which job execution groups have been run in my Machine Learning Workbench?
  phrasing_ops: 1
  slug: celonis-job-execution-group-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Allows you to query the Login History for a team and export it for use with external monitoring tools to capture and monitor platform login events.
  name: Celonis Login History API
  phrasing_intents:
  - id: findAllAuthenticationEvents
    intent: List login history events
    question: Which users logged in to our Celonis account last month?
  phrasing_ops: 1
  slug: celonis-login-history-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Allows you to query and export a list of all members assigned to a Celonis Platform team.
  name: Celonis Members API
  phrasing_intents:
  - id: getMemberProfileExternalTransport
    intent: List external members
    question: How do I get the external members of a team?
  phrasing_ops: 1
  slug: celonis-members-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook API is used to create, read, update, and delete notebooks.
  name: Celonis Notebook API
  phrasing_intents:
  - id: findOne_1
    intent: Get a notebook app
    question: How do I look up one notebook app by its ID?
  - id: update_1
    intent: Update a notebook app
    question: How do I change the name or model of an existing notebook app?
  - id: delete_1
    intent: Delete a notebook app
    question: How do I delete a notebook app I no longer use?
  - id: upgrade
    intent: Upgrade a notebook app to the latest version
    question: How do I upgrade a notebook app to the newest version?
  - id: activeProbe
    intent: Check if a notebook app is running
    question: Is my notebook app currently running?
  - id: moveToWorkspace
    intent: Move a notebook app to another workspace
    question: How do I move a notebook app into a different workspace?
  - id: getApplicationKey
    intent: Get a notebook app's application key
    question: What application key is assigned to a notebook app?
  - id: setApplicationKey
    intent: Set a notebook app's application key
    question: How do I assign a new application key to a notebook app?
  phrasing_ops: 21
  slug: celonis-notebook-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook Executions API is used to trigger, stop, and track notebook executions.
  name: Celonis Notebook Execution API
  phrasing_intents:
  - id: stop
    intent: Stop a running notebook execution
    question: How do I stop a notebook execution that is still running?
  - id: execute_1
    intent: Run a notebook execution
    question: How do I trigger a notebook execution with specific parameters?
  - id: find
    intent: Get a notebook execution
    question: What is the status of a particular notebook execution?
  - id: getLogs_1
    intent: Get logs for a notebook execution
    question: Where can I see the logs from a notebook execution?
  - id: getTriggeredExecutions
    intent: List executions triggered by a source
    question: Which executions were triggered by a given execution source?
  - id: getTriggeredExecutionGroups
    intent: List execution groups triggered by a notebook
    question: What execution groups have been triggered by a notebook?
  - id: getTriggeredExecutionGroup
    intent: Get one execution group
    question: What is the status of a specific execution group?
  phrasing_ops: 7
  slug: celonis-notebook-execution-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook Resources API configures notebook resource such as CPU, memory, storage, and gpu.
  name: Celonis Notebook Resources API
  phrasing_intents:
  - id: getResources
    intent: Get a notebook's compute resources
    question: What CPU, memory and storage does a notebook currently use?
  - id: updateResources
    intent: Change a notebook's compute resources
    question: How do I give a notebook more CPU or memory?
  phrasing_ops: 2
  slug: celonis-notebook-resources-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: OpenAPI endpoints for calling tools configured in the Agent Tools (MCP) Asset.
  name: Celonis OpenAPI Tool Calling API
  phrasing_intents:
  - id: postMcpServerToolResponse
    intent: Call an Agent Tools (MCP) tool
    question: How do I call a tool configured in an Agent Tools (MCP) asset?
  phrasing_ops: 1
  slug: celonis-openapi-tool-calling-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Export all permissions for the team as a JSON file.
  name: Celonis Permissions Export API
  phrasing_intents:
  - id: findAllPermissions
    intent: Export team permissions as JSON
    question: How do I download all access permissions for my team as a file?
  phrasing_ops: 1
  slug: celonis-permissions-export-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Schedule API is used to create, read, update, and delete schedules.
  name: Celonis Schedule API
  phrasing_intents:
  - id: findOne
    intent: Get a scheduled execution
    question: How do I see the schedule for a notebook execution?
  - id: update
    intent: Update a scheduled execution
    question: How do I change the schedule of a notebook execution?
  - id: delete
    intent: Delete a scheduled execution
    question: How do I remove a schedule for a notebook?
  - id: changeStatus
    intent: Enable or disable a schedule
    question: How do I pause a scheduled notebook execution?
  - id: findAll
    intent: List scheduled executions
    question: Which schedules are set up for a notebook?
  - id: create
    intent: Schedule a notebook execution
    question: How do I schedule a notebook to run automatically?
  - id: runSchedule
    intent: Run a schedule now
    question: How do I trigger a scheduled execution immediately?
  - id: findAllExecutions
    intent: List executions of a schedule
    question: What were the past runs of a scheduled execution?
  phrasing_ops: 8
  slug: celonis-schedule-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Schema API from Celonis — 6 operation(s) for schema.
  name: Celonis Schema API
  phrasing_intents:
  - id: getKnowledgeModel
    intent: List knowledge models
    question: Which knowledge models exist in my EMS team?
  - id: getKnowledgeModelDetails
    intent: Get a knowledge model's details
    question: What are the details of a knowledge model?
  - id: getFilters
    intent: List filters in a knowledge model
    question: What filters are defined in a knowledge model?
  - id: getRecords
    intent: List record schemas in a knowledge model
    question: Which record schemas are in a knowledge model?
  - id: getRecordDetails
    intent: Get a record schema's details
    question: What are the details of one record schema in a knowledge model?
  - id: getKpis
    intent: List KPI schemas in a knowledge model
    question: What KPIs are defined in a knowledge model?
  phrasing_ops: 6
  slug: celonis-schema-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Subscriptions API from Celonis — 8 operation(s) for subscriptions.
  name: Celonis Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe to a Knowledge Model trigger
    question: How do I get notified when a Knowledge Model trigger fires?
  - id: getSubscriptions
    intent: List all subscriptions
    question: Which subscriptions exist across my Knowledge Models?
  - id: unsubscribe
    intent: Unsubscribe from a trigger
    question: How do I stop receiving events from a trigger?
  - id: updateSubscription
    intent: Update a subscription's callback
    question: How do I change the callback URL of an existing subscription?
  - id: nextPageFromRemainingData
    intent: Get the next page of failed events
    question: How do I fetch the next page of events that failed to deliver?
  - id: pauseSubscription
    intent: Pause a subscription
    question: How do I temporarily stop a subscription from emitting events?
  - id: resumeSubscription
    intent: Resume a paused subscription
    question: How do I resume a subscription so queued events start flowing again?
  - id: resumeSubscriptionNoHistory
    intent: Resume a subscription from the latest event
    question: How do I resume a subscription but drop the events it missed while paused?
  phrasing_ops: 9
  slug: celonis-subscriptions-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Triggers API from Celonis — 2 operation(s) for triggers.
  name: Celonis Triggers API
  phrasing_intents:
  - id: getTriggers
    intent: List the triggers of a knowledge model
    question: Which triggers are set up on a knowledge model?
  - id: getTriggerDetails
    intent: Get a trigger's schema details
    question: What does a particular trigger on a knowledge model look for?
  phrasing_ops: 2
  slug: celonis-triggers-api
artifact_total: 61
asyncapis:
- description: ''
  name: Celonis Subscription Webhooks
  slug: celonis-subscription-webhooks
collections:
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation API
  slug: postman-celonis-agents-conversation-api
- collection_type: postman
  name: 'OpenAPI Specification Agents - Conversation Beta: OData Protocol API'
  slug: postman-celonis-beta-odata-protocol-api
- collection_type: postman
  name: 'OpenAPI Specification Agents - Conversation Beta: Semantics for 3P AI Agents API'
  slug: postman-celonis-beta-semantics-for-3p-ai-agents-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Data API
  slug: postman-celonis-data-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Job Execution API
  slug: postman-celonis-job-execution-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Job Execution Group API
  slug: postman-celonis-job-execution-group-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Login History API API
  slug: postman-celonis-login-history-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Members API API
  slug: postman-celonis-members-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook API
  slug: postman-celonis-notebook-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook Execution API
  slug: postman-celonis-notebook-execution-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook Resources API
  slug: postman-celonis-notebook-resources-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation OpenAPI Tool Calling API
  slug: postman-celonis-openapi-tool-calling-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Permissions Export API API
  slug: postman-celonis-permissions-export-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Schedule API
  slug: postman-celonis-schedule-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Schema API
  slug: postman-celonis-schema-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Subscriptions API
  slug: postman-celonis-subscriptions-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Triggers API
  slug: postman-celonis-triggers-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation API
  slug: open-celonis-agents-conversation-api
- collection_type: open
  name: 'OpenAPI Specification Agents - Conversation Beta: OData Protocol API'
  slug: open-celonis-beta-odata-protocol-api
- collection_type: open
  name: 'OpenAPI Specification Agents - Conversation Beta: Semantics for 3P AI Agents API'
  slug: open-celonis-beta-semantics-for-3p-ai-agents-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Data API
  slug: open-celonis-data-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Job Execution API
  slug: open-celonis-job-execution-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Job Execution Group API
  slug: open-celonis-job-execution-group-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Login History API API
  slug: open-celonis-login-history-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Members API API
  slug: open-celonis-members-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook API
  slug: open-celonis-notebook-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook Execution API
  slug: open-celonis-notebook-execution-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook Resources API
  slug: open-celonis-notebook-resources-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation OpenAPI Tool Calling API
  slug: open-celonis-openapi-tool-calling-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Permissions Export API API
  slug: open-celonis-permissions-export-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Schedule API
  slug: open-celonis-schedule-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Schema API
  slug: open-celonis-schema-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Subscriptions API
  slug: open-celonis-subscriptions-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Triggers API
  slug: open-celonis-triggers-api
common:
- group: other
  href: https://artifacts.apis.io/celonis/capabilities/celonis-capability-edges.yml
  title: Celonis Business Capability Map
  type: CapabilityMap
  url: capabilities/celonis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/celonis/overlays/celonis-knowledge-model-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/celonis-knowledge-model-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/celonis/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.celonis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.celonis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.celonis.com/celonis-apis/get-started-with-celonis-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.celonis.com/celonis-apis/get-started-with-celonis-apis/
- group: operate
  title: ''
  type: Support
  url: https://community.celonis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.celonis.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/celonis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.celonis.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.celonis.com/ui/sign-up/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celonis.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celonis.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/celonis/authentication/celonis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celonis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/celonis/scopes/celonis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/celonis-scopes.yml
- group: agent
  href: https://artifacts.apis.io/celonis/mcp/celonis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/celonis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/celonis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/celonis/agentic-access/celonis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/celonis-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/celonis/packages/celonis-packages.yml
  title: ''
  type: Packages
  url: packages/celonis-packages.yml
- group: build
  href: https://artifacts.apis.io/celonis/packages/celonis-packages.yml
  title: ''
  type: SDKs
  url: packages/celonis-packages.yml
- group: build
  href: https://artifacts.apis.io/celonis/cli/celonis-cli.yml
  title: ''
  type: CLI
  url: cli/celonis-cli.yml
- group: start
  href: https://artifacts.apis.io/celonis/sandbox/celonis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/celonis-sandbox.yml
- group: design
  href: https://artifacts.apis.io/celonis/conventions/celonis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celonis-conventions.yml
- group: design
  href: https://artifacts.apis.io/celonis/errors/celonis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/celonis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/celonis/data-model/celonis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/celonis-data-model.yml
- group: design
  href: https://artifacts.apis.io/celonis/asyncapi/celonis-subscription-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/celonis-subscription-webhooks.yml
- group: design
  href: https://artifacts.apis.io/celonis/lifecycle/celonis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celonis-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celonis.com
- group: operate
  href: https://artifacts.apis.io/celonis/lifecycle/celonis-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/celonis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/celonis/changelog/celonis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/celonis-changelog.yml
- group: design
  href: https://artifacts.apis.io/celonis/conformance/celonis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celonis-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.celonis.com/
- group: auth
  href: https://artifacts.apis.io/celonis/security/celonis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/celonis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/celonis/security/celonis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celonis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/celonis/well-known/celonis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/celonis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/celonis/llms/celonis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celonis-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.celonis.com
- group: commercial
  href: https://artifacts.apis.io/celonis/terms/celonis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celonis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celonis/privacy/celonis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celonis-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/celonis/data-license/celonis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/celonis-data-license.yml
created: '2026-07-17'
description: Celonis is the process intelligence and process mining company. Its cloud platform ingests event data from enterprise systems, builds Knowledge Models of how business processes actually run, and surfaces KPIs, bottlenecks and automation opportunities. For developers Celonis publishes a Developer Center with REST APIs across Process Intelligence (Knowledge Model, AI Agent, Event Subscription), data ingestion and push, Machine Learning Workbench, Team, Permissions and SCIM, plus an official hosted Agent Tools (MCP) server, the PyCelonis Python SDK and the content-cli. Auth is via OAuth 2.0 (recommended) or API keys, with page-based pagination, x-ratelimit signaling and OData-style querying on the Knowledge Model API.
image: https://delivery-p141552-e1488202.adobeaemcloud.com/adobe/assets/urn:aaid:aem:df855fa1-2c83-4a48-8cad-536a7d5cb952/as/Meta_Image.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Celonis Agent Tools (MCP) Asset
  slug: celonis-agent-tools-mcp-asset
modified: '2026-09-16'
name: Celonis
nav: Providers
network: true
overview: 'Celonis publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents - Conversation API, Beta: OData Protocol API, Beta: Semantics for 3P AI Agents API, and 14 more. Tagged areas include Company, Automation, Process Mining, Process Intelligence, and Data.


  The Celonis catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Celonis'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Celonis API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 8
  slug: celonis-rules
scopes:
- name: Celonis Scopes
  scope_count: 2
  slug: celonis-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.41
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 62.1
    developer_ergonomics: 82.0
    discoverability: 76.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 47.1
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/celonis/celonis-2026-07-25T204910.png
security:
- kind: authentication
  name: Celonis Authentication
  slug: celonis-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Celonis Domain Security
  slug: celonis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Celonis Trust Center
  slug: celonis-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, CSA STAR
skill_count: 2
skills:
- name: Query a Celonis Knowledge Model
  slug: celonis-query-knowledge-model
  url: https://artifacts.apis.io/celonis/skills/celonis-query-knowledge-model.md
- name: Subscribe to Celonis Knowledge Model events
  slug: celonis-subscribe-to-events
  url: https://artifacts.apis.io/celonis/skills/celonis-subscribe-to-events.md
slug: celonis
tags:
- Company
- Automation
- Process Mining
- Process Intelligence
- Data
- Analytics
- Machine Learning
- AI Agents
- Enterprise
- Workflow Automation
website: https://www.celonis.com
---
