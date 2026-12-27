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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Tanium Agentic Access
  operation_count: 70
  slug: tanium-agentic-access
  summary_line: 70 operations · 27 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Tanium API Gateway is a GraphQL interface for querying data and taking action in Tanium. It is the preferred method for integrating with Tanium, supporting asset queries, endpoint actions, and dat
  name: Tanium API Gateway
  slug: api-gateway
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Deploy and manage actions on endpoints
  name: Tanium Actions API
  phrasing_intents:
  - id: createSavedAction
    intent: Create and run a saved action
    question: How do I deploy a package to a group of endpoints with an approval workflow?
  - id: getActionGroupByName
    intent: Look up an action group
    question: What approval policies and targets does a given action group have?
  phrasing_ops: 2
  slug: tanium-actions-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage threat alerts
  name: Tanium Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List threat response alerts
    question: Which threat alerts are showing up on my endpoints?
  - id: getAlert
    intent: Get a threat alert
    question: What computer and intel document are linked to a specific threat alert?
  - id: updateAlertState
    intent: Update threat alert state
    question: How do I mark a threat alert as resolved or dismissed?
  phrasing_ops: 3
  slug: tanium-alerts-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Session and token management
  name: Tanium Authentication API
  phrasing_intents:
  - id: createSession
    intent: Log in with username and password
    question: How do I get a session token to call the Tanium API with a username and password?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate an API token for my integration?
  phrasing_ops: 2
  slug: tanium-authentication-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage data delivery connections
  name: Tanium Connections API
  phrasing_intents:
  - id: listConnections
    intent: List configured data connections
    question: Which data sources are connected to external destinations in Tanium Connect?
  - id: createConnection
    intent: Create a data connection
    question: How do I send data from a Tanium data source to an external destination?
  - id: getConnection
    intent: Get a configured connection
    question: What source, destination and schedule does a particular connection use?
  - id: updateConnection
    intent: Update a connection
    question: Can I change the schedule or filter on an existing connection?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I permanently remove a connection?
  - id: runConnection
    intent: Run a connection on demand
    question: Can I trigger a connection immediately instead of waiting for its schedule?
  - id: enableConnection
    intent: Enable a disabled connection
    question: How do I turn a disabled connection back on?
  - id: disableConnection
    intent: Disable a connection
    question: Can I pause a connection without deleting it?
  phrasing_ops: 13
  slug: tanium-connections-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage connection destinations
  name: Tanium Destinations API
  phrasing_intents:
  - id: listDestinations
    intent: List data delivery destinations
    question: Which destinations are set up to receive connection data?
  - id: createDestination
    intent: Create a destination for connection data
    question: How do I set up a new destination for connection data?
  - id: getDestination
    intent: Get a destination's configuration
    question: What type and configuration does a specific destination have?
  - id: updateDestination
    intent: Update a destination's configuration
    question: How do I change an existing destination's settings?
  - id: deleteDestination
    intent: Delete a destination
    question: Can I delete a destination that a connection still uses?
  phrasing_ops: 5
  slug: tanium-destinations-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Retrieve Recorder events from endpoints
  name: Tanium Events API
  phrasing_intents:
  - id: listEvents
    intent: List Recorder events from an endpoint
    question: What file, network or registry events has an endpoint generated?
  - id: getEventsSummary
    intent: Count Recorder events by type
    question: How many events of each type has an endpoint generated?
  phrasing_ops: 2
  slug: tanium-events-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Collect and manage investigation evidence
  name: Tanium Evidence API
  phrasing_intents:
  - id: listEvidence
    intent: List evidence from investigations
    question: Which files and processes were collected as evidence in an investigation?
  - id: createEvidence
    intent: Record evidence from a process
    question: How do I save a process as evidence during an investigation?
  - id: getEvidence
    intent: Get an evidence item
    question: What process and timestamps are stored for a piece of evidence?
  - id: deleteEvidence
    intent: Delete evidence items
    question: How do I remove evidence I collected during an investigation?
  - id: getEvidenceProperties
    intent: List evidence property definitions
    question: Which fields can I filter investigation evidence by?
  phrasing_ops: 5
  slug: tanium-evidence-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Download and manage files from endpoints
  name: Tanium File Downloads API
  phrasing_intents:
  - id: listFileDownloads
    intent: List files downloaded from endpoints
    question: Which files were captured from endpoints during investigations?
  - id: getFileDownload
    intent: Get metadata of a downloaded file
    question: What hash and size does a captured file have?
  - id: deleteFileDownload
    intent: Delete a downloaded file
    question: How do I free storage by deleting a captured file?
  - id: downloadFileContent
    intent: Download the content of a captured file
    question: How do I download the actual content of a captured file?
  phrasing_ops: 4
  slug: tanium-file-downloads-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Browse and manage files on connected endpoints
  name: Tanium File Operations API
  phrasing_intents:
  - id: requestFileFromEndpoint
    intent: Request a file download from an endpoint
    question: How do I pull a file off a connected endpoint for analysis?
  phrasing_ops: 1
  slug: tanium-file-operations-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage computer and action groups
  name: Tanium Groups API
  phrasing_intents:
  - id: getGroupByName
    intent: Look up a computer group by name
    question: How do I find the details of a computer group by its name?
  - id: listGroups
    intent: List all computer groups
    question: Which computer groups are configured on my Tanium server?
  phrasing_ops: 2
  slug: tanium-groups-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage threat intelligence documents
  name: Tanium Intel Documents API
  phrasing_intents:
  - id: uploadIntelDocument
    intent: Upload a threat intelligence document
    question: How do I upload a YARA rule or STIX file as threat intel?
  - id: listIntelDocuments
    intent: List threat intelligence documents
    question: Which threat intel documents are configured in Threat Response?
  - id: getIntelDocument
    intent: Get a threat intelligence document
    question: How many alerts has a particular intel document generated?
  phrasing_ops: 3
  slug: tanium-intel-documents-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage classification labels for intel documents
  name: Tanium Labels API
  phrasing_intents:
  - id: listIntelDocumentLabels
    intent: List labels on an intel document
    question: Which labels are attached to a specific intel document?
  - id: addLabelToIntelDocument
    intent: Label an intel document
    question: How do I tag an intel document with a label?
  - id: listLabels
    intent: List all threat response labels
    question: What labels are available for categorizing intel documents?
  - id: getLabel
    intent: Get a label's details
    question: How many indicators and signals are attached to a label?
  phrasing_ops: 4
  slug: tanium-labels-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage deployment packages
  name: Tanium Packages API
  phrasing_intents:
  - id: getPackageByName
    intent: Get a package by name
    question: How do I look up a deployment package by its name?
  - id: listPackages
    intent: List all deployment packages
    question: Which deployment packages are configured on my Tanium server?
  phrasing_ops: 2
  slug: tanium-packages-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Inspect endpoint processes and process trees
  name: Tanium Processes API
  phrasing_intents:
  - id: getProcessEvents
    intent: Get events for a process
    question: What events happened on a process on a connected endpoint?
  - id: getProcessTree
    intent: Get a process tree
    question: Who are the parent, child and sibling processes of a process?
  phrasing_ops: 2
  slug: tanium-processes-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Ask and retrieve questions from endpoints
  name: Tanium Questions API
  phrasing_intents:
  - id: createQuestion
    intent: Ask a question across endpoints
    question: How do I ask a question across all my managed endpoints?
  - id: getQuestion
    intent: Get a question's status and sensors
    question: Has my question finished running yet?
  - id: getQuestionResults
    intent: Get the results of a question
    question: What did each endpoint return for a question?
  - id: parseQuestion
    intent: Parse plain text into a question
    question: How do I turn a plain text question into a structured one?
  phrasing_ops: 4
  slug: tanium-questions-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage saved questions
  name: Tanium Saved Questions API
  phrasing_intents:
  - id: listSavedQuestions
    intent: List saved questions
    question: Which saved questions are configured on my Tanium server?
  - id: getSavedQuestionByName
    intent: Get a saved question by name
    question: How do I look up a saved question when I only know its name?
  - id: getSavedQuestionResults
    intent: Get the latest results of a saved question
    question: What data did my saved question return most recently?
  phrasing_ops: 3
  slug: tanium-saved-questions-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage connection schedules
  name: Tanium Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List all connection schedules
    question: Which connection schedules are defined in Tanium Connect?
  - id: getSchedule
    intent: Get a connection schedule
    question: How often does a specific schedule run?
  phrasing_ops: 2
  slug: tanium-schedules-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage endpoint sensors
  name: Tanium Sensors API
  phrasing_intents:
  - id: getSensorByName
    intent: Look up a sensor by name
    question: How do I see the details of a sensor by its name?
  - id: listSensors
    intent: List all sensors
    question: Which sensors are configured on my Tanium server?
  phrasing_ops: 2
  slug: tanium-sensors-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Capture and manage endpoint memory snapshots
  name: Tanium Snapshots API
  phrasing_intents:
  - id: createSnapshot
    intent: Capture a point-in-time endpoint snapshot
    question: How do I capture Recorder data from an endpoint for an investigation?
  - id: listSnapshots
    intent: List endpoint investigation snapshots
    question: Which endpoint snapshots have been captured for investigations?
  - id: deleteSnapshots
    intent: Delete several endpoint snapshots
    question: How do I delete multiple snapshots at once?
  - id: deleteLocalSnapshot
    intent: Delete one endpoint snapshot
    question: How do I free disk space by deleting a local snapshot?
  phrasing_ops: 4
  slug: tanium-snapshots-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Manage connection data sources
  name: Tanium Sources API
  phrasing_intents:
  - id: listSources
    intent: List data sources for connections
    question: Which saved questions and system status data can I use as a source for a connection?
  - id: getSource
    intent: Get a data source's details
    question: How do I see the columns and configuration of one data source?
  phrasing_ops: 2
  slug: tanium-sources-api
- baseURL_template: https://{tanium_server}
  baseurl_source: spec_template
  description: Connect service status and logs
  name: Tanium Status API
  phrasing_intents:
  - id: getConnectStatus
    intent: Check the Tanium Connect service status
    question: Is the Tanium Connect service up and what version is it running?
  - id: listConnectionLogs
    intent: List data connection execution logs
    question: Which data connections failed to deliver data recently?
  - id: getThreatResponseStatus
    intent: Check the Threat Response service status
    question: Is the Threat Response service operational?
  phrasing_ops: 3
  slug: tanium-status-api
arazzos:
- description: Parse question text, ask it across endpoints, poll until answered, then read the result data.
  name: Tanium Ask A Question And Get Results
  slug: tanium-ask-question-get-results-workflow
- description: Confirm a Connect connection by id, then trigger an immediate on-demand execution.
  name: Tanium Connect Run A Connection On Demand
  slug: tanium-connect-run-on-demand-workflow
- description: Resolve a package, action group, and target computer group by name, then create and execute the action.
  name: Tanium Deploy A Package As An Action
  slug: tanium-deploy-package-action-workflow
- description: Open a live connection to an endpoint, poll until connected, then capture a snapshot for offline analysis.
  name: Tanium Threat Response Live Connection And Snapshot
  slug: tanium-live-connection-snapshot-workflow
- description: Resolve a saved question by name, then read its latest endpoint result data.
  name: Tanium Run A Saved Question By Name
  slug: tanium-run-saved-question-workflow
- description: Resolve a sensor by name, ask a question that selects it, poll until answered, then read the result data.
  name: Tanium Ask A Sensor Question And Get Results
  slug: tanium-sensor-question-results-workflow
- description: Resolve a computer group by name, ask a question scoped to it, then read the result data.
  name: Tanium Ask A Question Scoped To A Computer Group
  slug: tanium-target-group-question-workflow
artifact_total: 78
collections:
- collection_type: postman
  name: Tanium Connect API
  slug: postman-tanium-connect-api
- collection_type: postman
  name: Tanium Platform REST API
  slug: postman-tanium-platform-rest-api
- collection_type: postman
  name: Tanium Threat Response API
  slug: postman-tanium-threat-response-api
- collection_type: open
  name: Tanium Connect Actions API
  slug: open-tanium-actions-api
- collection_type: open
  name: Tanium Connect Actions Alerts API
  slug: open-tanium-alerts-api
- collection_type: open
  name: Tanium Connect Actions Authentication API
  slug: open-tanium-authentication-api
- collection_type: open
  name: Tanium Connect API
  slug: open-tanium-connect-api
- collection_type: open
  name: Tanium Connect Actions Connections API
  slug: open-tanium-connections-api
- collection_type: open
  name: Tanium Connect Actions Destinations API
  slug: open-tanium-destinations-api
- collection_type: open
  name: Tanium Connect Actions Events API
  slug: open-tanium-events-api
- collection_type: open
  name: Tanium Connect Actions Evidence API
  slug: open-tanium-evidence-api
- collection_type: open
  name: Tanium Connect Actions File Downloads API
  slug: open-tanium-file-downloads-api
- collection_type: open
  name: Tanium Connect Actions File Operations API
  slug: open-tanium-file-operations-api
- collection_type: open
  name: Tanium Connect Actions Groups API
  slug: open-tanium-groups-api
- collection_type: open
  name: Tanium Connect Actions Intel Documents API
  slug: open-tanium-intel-documents-api
- collection_type: open
  name: Tanium Connect Actions Labels API
  slug: open-tanium-labels-api
- collection_type: open
  name: Tanium Connect Actions Packages API
  slug: open-tanium-packages-api
- collection_type: open
  name: Tanium Platform REST API
  slug: open-tanium-platform-rest-api
- collection_type: open
  name: Tanium Connect Actions Processes API
  slug: open-tanium-processes-api
- collection_type: open
  name: Tanium Connect Actions Questions API
  slug: open-tanium-questions-api
- collection_type: open
  name: Tanium Connect Actions Saved Questions API
  slug: open-tanium-saved-questions-api
- collection_type: open
  name: Tanium Connect Actions Schedules API
  slug: open-tanium-schedules-api
- collection_type: open
  name: Tanium Connect Actions Sensors API
  slug: open-tanium-sensors-api
- collection_type: open
  name: Tanium Connect Actions Snapshots API
  slug: open-tanium-snapshots-api
- collection_type: open
  name: Tanium Connect Actions Sources API
  slug: open-tanium-sources-api
- collection_type: open
  name: Tanium Connect Actions Status API
  slug: open-tanium-status-api
- collection_type: open
  name: Tanium Threat Response API
  slug: open-tanium-threat-response-api
common:
- group: commercial
  href: https://artifacts.apis.io/tanium/plans/tanium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tanium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tanium/rate-limits/tanium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tanium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tanium/finops/tanium-finops.yml
  title: ''
  type: FinOps
  url: finops/tanium-finops.yml
- group: other
  href: https://artifacts.apis.io/tanium/capabilities/tanium-capability-edges.yml
  title: Tanium Business Capability Map
  type: CapabilityMap
  url: capabilities/tanium-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tanium/agentic-access/tanium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tanium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tanium/security/tanium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tanium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tanium/authentication/tanium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tanium-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tanium/overview
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-ask-question-get-results-workflow.yml
  title: Tanium Ask A Question And Get Results
  type: Arazzo
  url: arazzo/tanium-ask-question-get-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-connect-run-on-demand-workflow.yml
  title: Tanium Connect Run A Connection On Demand
  type: Arazzo
  url: arazzo/tanium-connect-run-on-demand-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-deploy-package-action-workflow.yml
  title: Tanium Deploy A Package As An Action
  type: Arazzo
  url: arazzo/tanium-deploy-package-action-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-live-connection-snapshot-workflow.yml
  title: Tanium Threat Response Live Connection And Snapshot
  type: Arazzo
  url: arazzo/tanium-live-connection-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-run-saved-question-workflow.yml
  title: Tanium Run A Saved Question By Name
  type: Arazzo
  url: arazzo/tanium-run-saved-question-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-sensor-question-results-workflow.yml
  title: Tanium Ask A Sensor Question And Get Results
  type: Arazzo
  url: arazzo/tanium-sensor-question-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/tanium/arazzo/tanium-target-group-question-workflow.yml
  title: Tanium Ask A Question Scoped To A Computer Group
  type: Arazzo
  url: arazzo/tanium-target-group-question-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tanium
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-endpoint-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-endpoint-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-question-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-question-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-alert-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-alert-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-sensor-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-sensor-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-package-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-package-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-action-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-action-schema.json
- group: docs
  href: https://artifacts.apis.io/tanium/json-schema/tanium-connection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tanium-connection-schema.json
- group: design
  href: https://artifacts.apis.io/tanium/json-structure/tanium-endpoint-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tanium-endpoint-structure.json
- group: design
  href: https://artifacts.apis.io/tanium/json-structure/tanium-action-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tanium-action-structure.json
- group: design
  href: https://artifacts.apis.io/tanium/json-ld/tanium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tanium-context.jsonld
- group: design
  href: https://artifacts.apis.io/tanium/rules/tanium-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tanium-rules.yml
- group: design
  href: https://artifacts.apis.io/tanium/vocabulary/tanium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tanium-vocabulary.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tanium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.tanium.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tanium.com/apis/api_intro
- group: auth
  title: ''
  type: Authentication
  url: https://docs.tanium.com/platform_user/platform_user/console_api_tokens.html
- group: company
  title: ''
  type: Blog
  url: https://www.tanium.com/p/tanium-blog/
- group: operate
  title: ''
  type: Support
  url: https://community.tanium.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tanium.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tanium.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tanium
- group: operate
  title: ''
  type: Community
  url: https://community.tanium.com/s/
- group: company
  title: ''
  type: Website
  url: https://www.tanium.com/
- group: start
  title: ''
  type: Login
  url: https://community.tanium.com/s/login/
- group: start
  title: ''
  type: Signup
  url: https://community.tanium.com/CommunitiesSelfReg
- group: build
  title: ''
  type: SDKs
  url: https://tanium.github.io/pytan/
- group: docs
  title: ''
  type: IntegrationGuide
  url: https://developer.tanium.com/guides/core-platform/integration_methods
- group: other
  title: ''
  type: UseCases
  url: https://developer.tanium.com/use_cases
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.tanium.com/bundle/releasenotes/page/releasenotes/index.html
- group: operate
  title: ''
  type: Contact
  url: https://www.tanium.com/contact/
- group: build
  title: ''
  type: Integrations
  url: https://www.tanium.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.tanium.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/tanium/terms/tanium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tanium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tanium/privacy/tanium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tanium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tanium/eligibility/tanium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tanium-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tanium/data-license/tanium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tanium-data-license.yml
created: '2025-02-06'
description: Tanium is a unified endpoint management and security platform that provides real-time visibility and control across all endpoints. It offers a suite of APIs including a GraphQL-based API Gateway and platform REST APIs for integrating with endpoint management, security, compliance, and threat response capabilities.
examples:
- key_count: 2
  name: Tanium Ask Question Example
  slug: tanium-ask-question-example
- key_count: 2
  name: Tanium Create Connection Example
  slug: tanium-create-connection-example
- key_count: 2
  name: Tanium Deploy Action Example
  slug: tanium-deploy-action-example
finops:
- has_sources: true
  method: generated
  name: Tanium Finops
  primary_unit: ''
  service_category: Endpoint Management
  slug: tanium-finops
  template: false
graphqls:
- description: The Tanium API Gateway is a GraphQL interface for querying data and taking action in Tanium. It is the preferred method for integrating with Tanium, supporting asset queries, endpoint actions, and dat
  name: Tanium GraphQL API
  slug: tanium-graphql
image: https://www.tanium.com/images/tanium-logo.png
json_schemas:
- name: Tanium Action
  property_count: 10
  slug: tanium-action
- name: Tanium Threat Alert
  property_count: 13
  slug: tanium-alert
- name: Tanium Connect Connection
  property_count: 12
  slug: tanium-connection
- name: Tanium Endpoint
  property_count: 21
  slug: tanium-endpoint
- name: Tanium Package
  property_count: 11
  slug: tanium-package
- name: Tanium Question
  property_count: 7
  slug: tanium-question
- name: Tanium Sensor
  property_count: 11
  slug: tanium-sensor
json_structures:
- name: Tanium Action Structure
  property_count: 0
  slug: tanium-action-structure
- name: Tanium Endpoint Structure
  property_count: 0
  slug: tanium-endpoint-structure
jsonld:
- class_count: 3
  name: Tanium Context
  property_count: 13
  slug: tanium-context
layout: provider
modified: '2026-05-19'
name: Tanium
nav: Providers
network: true
overview: 'Tanium publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Actions API, Alerts API, Authentication API, and 19 more. Tagged areas include Compliance, Endpoint Management, Patch Management, Security, and Threat Detection.


  The Tanium catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tanium''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, signup flow, and 45 more developer resources.'
plans:
- name: Tanium Plans Pricing
  plan_count: 1
  slug: tanium-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Tanium Rate Limits
  slug: tanium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tanium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tanium-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Tanium API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 2
    info: 1
    warn: 5
  slug: tanium-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.67
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 27.3
    contract_quality: 63.1
    developer_ergonomics: 52.3
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tanium/tanium-2026-06-20T194916.png
security:
- kind: authentication
  name: Tanium Authentication
  slug: tanium-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tanium Domain Security
  slug: tanium-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tanium
tags:
- Compliance
- Endpoint Management
- Patch Management
- Security
- Threat Detection
- Unified Endpoint Management
- Endpoint Security
website: https://www.tanium.com/
---
