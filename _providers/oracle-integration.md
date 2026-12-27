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
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Oracle Integration Agentic Access
  operation_count: 104
  slug: oracle-integration-agentic-access
  summary_line: 104 operations · 45 acting · 1 human-in-the-loop
api_count: 25
apis:
- description: REST API for configuring and administering the Oracle Integration File Server, an SFTP-compliant file repository for managing file-based integrations.
  name: Oracle Integration File Server API
  slug: oracle-integration-file-server-api
- description: OCI control plane API for provisioning and managing Oracle Integration instances, custom endpoints, and data retention configuration.
  name: Oracle Integration Administrative API
  slug: oracle-integration-administrative-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Rapid Adapter Builder for custom adapters.
  name: Oracle Integration Adapters API
  phrasing_intents:
  - id: listAdapterBundles
    intent: List custom adapter bundles
    question: Which custom adapter bundles have I registered?
  - id: registerAdapterBundle
    intent: Register a custom adapter bundle
    question: How do I register a new custom adapter bundle?
  - id: getAdapterBundle
    intent: Get a custom adapter bundle
    question: What does one of my adapter bundles contain?
  - id: updateAdapterBundle
    intent: Update a custom adapter bundle
    question: Can I replace an existing adapter bundle with a new archive?
  - id: deleteAdapterBundle
    intent: Delete a custom adapter bundle
    question: Can I remove a custom adapter bundle I no longer use?
  phrasing_ops: 5
  slug: oracle-integration-adapters-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Process analytics queries and data.
  name: Oracle Integration Analytics API
  phrasing_intents:
  - id: listAnalyticsQueries
    intent: List analytics queries
    question: Which analytics queries are defined in Process Automation?
  - id: createOrExecuteAnalyticsQuery
    intent: Create or run an analytics query
    question: How do I run an analytics query against a data source?
  phrasing_ops: 2
  slug: oracle-integration-analytics-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: B2B document customization and schema management.
  name: Oracle Integration B2B Documents API
  phrasing_intents:
  - id: listB2bDocuments
    intent: List B2B document standards
    question: Which B2B document standards can I use in integration?
  - id: createB2bDocument
    intent: Create a B2B document standard
    question: How do I add a new B2B document standard?
  - id: getB2bDocument
    intent: Get a B2B document standard
    question: What standard and version does a B2B document use?
  - id: updateB2bDocument
    intent: Update a B2B document standard
    question: Can I change the standard or version of an existing B2B document?
  - id: deleteB2bDocument
    intent: Delete a B2B document standard
    question: Can I delete a B2B document I no longer use?
  - id: listB2bSchemas
    intent: List B2B schemas
    question: What B2B schemas are available?
  - id: listB2bStandards
    intent: List B2B document standards
    question: Which B2B standards exist for documents?
  phrasing_ops: 7
  slug: oracle-integration-b2b-documents-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Monitor B2B business and wire messages.
  name: Oracle Integration B2B Monitoring API
  phrasing_intents:
  - id: listBusinessMessages
    intent: List B2B business messages
    question: Which B2B business messages have been sent or received?
  - id: listWireMessages
    intent: List B2B wire messages
    question: What B2B wire messages are in the monitoring feed?
  phrasing_ops: 2
  slug: oracle-integration-b2b-monitoring-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage SSL certificates for secure connections.
  name: Oracle Integration Certificates API
  phrasing_intents:
  - id: listCertificates
    intent: List integration certificates
    question: Which certificates are uploaded to Oracle Integration?
  - id: uploadCertificate
    intent: Upload an integration certificate
    question: How do I upload a new certificate for an integration connection?
  phrasing_ops: 2
  slug: oracle-integration-certificates-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage connections that define integration endpoints.
  name: Oracle Integration Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connections
    question: Which connections are configured in my integration instance?
  - id: getConnection
    intent: Get a connection
    question: What are the properties of one connection?
  - id: updateConnection
    intent: Update a connection
    question: How do I change the properties of an existing connection?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: testConnection
    intent: Test a connection's connectivity
    question: Is a connection still reachable?
  - id: refreshConnectionMetadata
    intent: Refresh a connection's metadata
    question: How do I reload the metadata of a connection?
  phrasing_ops: 6
  slug: oracle-integration-connections-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage DMN decision models and services.
  name: Oracle Integration Decision Models API
  phrasing_intents:
  - id: listDmnSpaces
    intent: List DMN spaces
    question: Which DMN spaces exist for business rules?
  - id: listDecisionModels
    intent: List decision models in a space
    question: What decision models are in a DMN space?
  - id: getDecisionModel
    intent: Get a decision model
    question: How do I view the definition of one decision model?
  - id: createDecisionModel
    intent: Create an empty decision model
    question: How do I create a new empty decision model?
  - id: deleteDecisionModel
    intent: Delete a decision model and its snapshots
    question: How do I delete a decision model and all its snapshots?
  phrasing_ops: 5
  slug: oracle-integration-decision-models-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage deployed BPM projects.
  name: Oracle Integration Deployed Projects API
  phrasing_intents:
  - id: listQuickStartApps
    intent: List QuickStart applications
    question: What QuickStart applications are available for Process Automation?
  phrasing_ops: 1
  slug: oracle-integration-deployed-projects-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage dynamic process definitions and instances.
  name: Oracle Integration Dynamic Processes API
  phrasing_intents:
  - id: listDynamicProcessDefinitions
    intent: List dynamic process definitions
    question: Which dynamic process definitions are available to start workflows?
  - id: listDynamicProcessInstances
    intent: List dynamic process instances
    question: What dynamic process instances are running right now?
  - id: createDynamicProcessInstance
    intent: Start a dynamic process instance
    question: How do I start a new instance of a dynamic process?
  phrasing_ops: 3
  slug: oracle-integration-dynamic-processes-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Configure CORS and environment settings.
  name: Oracle Integration Environment API
  phrasing_intents:
  - id: listCorsDomains
    intent: List allowed CORS domains
    question: Which domains are allowed to call my integration's endpoints?
  - id: createCorsDomains
    intent: Add domains to the CORS whitelist
    question: How do I allow a new domain to call my integrations?
  phrasing_ops: 2
  slug: oracle-integration-environment-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage users, groups, and roles.
  name: Oracle Integration Identities API
  phrasing_intents:
  - id: listIdentities
    intent: List users, groups and roles
    question: Which users, groups and roles exist in Process Automation?
  - id: getLoggedInUser
    intent: Get the logged-in user
    question: Who am I logged in as in Process Automation?
  phrasing_ops: 2
  slug: oracle-integration-identities-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Create, manage, and deploy integrations.
  name: Oracle Integration Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are available in Oracle Integration?
  - id: getIntegration
    intent: Get an integration
    question: What is configured in a specific integration?
  - id: updateIntegrationStatus
    intent: Activate or deactivate an integration
    question: How do I turn an integration on or off?
  - id: deleteIntegration
    intent: Delete an integration version
    question: Can I delete an old version of an integration?
  - id: cloneIntegration
    intent: Clone an integration
    question: How do I make a copy of an integration?
  - id: exportIntegration
    intent: Export an integration as an archive
    question: Can I download an integration as a file?
  - id: importIntegration
    intent: Import an integration from an archive
    question: Can I import an integration from a file?
  - id: replaceIntegration
    intent: Replace an integration from an archive
    question: How do I replace an existing integration with an archive file?
  phrasing_ops: 9
  slug: oracle-integration-integrations-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage JavaScript libraries for use in integrations.
  name: Oracle Integration Libraries API
  phrasing_intents:
  - id: listLibraries
    intent: List JavaScript libraries
    question: Which JavaScript libraries are available in Oracle Integration?
  - id: getLibrary
    intent: Get a JavaScript library
    question: How do I fetch one JavaScript library by its ID?
  - id: deleteLibrary
    intent: Delete a JavaScript library version
    question: How do I remove an old version of a JavaScript library?
  phrasing_ops: 3
  slug: oracle-integration-libraries-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage lookup tables for data mapping.
  name: Oracle Integration Lookups API
  phrasing_intents:
  - id: listLookups
    intent: List lookup tables
    question: Which lookup tables are defined in Oracle Integration?
  - id: createLookup
    intent: Create a lookup table
    question: How do I define a new lookup table?
  - id: getLookup
    intent: Get a lookup table
    question: What columns does a particular lookup table have?
  - id: updateLookup
    intent: Update a lookup table
    question: How do I change the columns of an existing lookup?
  - id: deleteLookup
    intent: Delete a lookup table
    question: How do I remove a lookup table?
  phrasing_ops: 5
  slug: oracle-integration-lookups-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Monitor and manage integration instances.
  name: Oracle Integration Monitoring API
  phrasing_intents:
  - id: listMonitoringInstances
    intent: List integration instances for monitoring
    question: Which integration instances are running and how do I monitor them?
  - id: getMonitoringInstance
    intent: Get a monitored integration instance
    question: What are the details of one running integration instance?
  - id: getInstanceActivityStream
    intent: Get the activity stream of an instance
    question: What has happened in the activity stream of a running integration instance?
  - id: abortMonitoringInstance
    intent: Abort a running integration instance
    question: How do I stop a running integration instance that is stuck?
  - id: listErroredInstances
    intent: List errored integration instances
    question: Which integration instances have failed recently?
  - id: resubmitErroredInstance
    intent: Resubmit an errored integration instance
    question: How do I reprocess an integration instance that failed?
  - id: listMonitoringIntegrations
    intent: List all integrations with monitoring data
    question: What monitoring data is available for each integration?
  - id: downloadLogFile
    intent: Download a log file for an integration
    question: How do I download the log file for an integration?
  phrasing_ops: 11
  slug: oracle-integration-monitoring-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage packages for grouping integrations.
  name: Oracle Integration Packages API
  phrasing_intents:
  - id: listPackages
    intent: List integration packages
    question: Which integration packages exist in my Oracle Integration tenant?
  - id: getPackage
    intent: Get an integration package
    question: What is in a specific integration package?
  - id: deletePackage
    intent: Delete an integration package
    question: How do I delete an integration package?
  phrasing_ops: 3
  slug: oracle-integration-packages-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Retrieve process definition metadata and configurations.
  name: Oracle Integration Process Definitions API
  phrasing_intents:
  - id: listProcessDefinitions
    intent: List process definitions
    question: Which process definitions are available in Process Automation?
  - id: getProcessMetadata
    intent: Get metadata for a process definition
    question: What metadata is stored for a process definition?
  phrasing_ops: 2
  slug: oracle-integration-process-definitions-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage process instances and related data.
  name: Oracle Integration Process Instances API
  phrasing_intents:
  - id: listProcessInstances
    intent: List process instances
    question: Which process instances are running in Process Automation?
  - id: createProcessInstance
    intent: Start a process instance
    question: How do I start a new process instance from a definition?
  - id: getProcessInstance
    intent: Get a process instance
    question: What state is a particular process instance in?
  - id: updateProcessState
    intent: Update a process instance's state
    question: Can I change the state of a running process instance?
  - id: listProcessComments
    intent: List comments on a process instance
    question: What comments have been left on a process instance?
  - id: addProcessComment
    intent: Comment on a process instance
    question: How do I add a comment to a process instance?
  - id: listProcessAttachments
    intent: List attachments on a process instance
    question: What files are attached to a process instance?
  - id: getInstanceMetrics
    intent: Get process instance metrics
    question: What metrics are available for process instances?
  phrasing_ops: 8
  slug: oracle-integration-process-instances-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage integration projects and deployments.
  name: Oracle Integration Projects API
  phrasing_intents:
  - id: listProjects
    intent: List integration projects
    question: Which integration projects exist in my Oracle Integration tenant?
  - id: createProject
    intent: Create an integration project
    question: How do I create a new integration project?
  - id: getProject
    intent: Get an integration project
    question: What are the details of one integration project?
  - id: deleteProject
    intent: Delete an integration project
    question: How do I delete an integration project?
  phrasing_ops: 4
  slug: oracle-integration-projects-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage scheduled integration execution.
  name: Oracle Integration Scheduled Integrations API
  phrasing_intents:
  - id: startIntegrationSchedule
    intent: Start a scheduled integration
    question: How do I kick off a scheduled integration right away?
  - id: stopIntegrationSchedule
    intent: Stop a scheduled integration
    question: How do I permanently stop a scheduled integration?
  - id: pauseIntegrationSchedule
    intent: Pause a scheduled integration
    question: How do I temporarily pause a scheduled integration?
  - id: resumeIntegrationSchedule
    intent: Resume a paused integration
    question: How do I restart a paused integration schedule?
  - id: runScheduledIntegrationNow
    intent: Trigger an immediate run of a scheduled integration
    question: How do I run a scheduled integration right now instead of waiting for its schedule?
  phrasing_ops: 5
  slug: oracle-integration-scheduled-integrations-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage workspace spaces.
  name: Oracle Integration Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List workspace spaces
    question: Which workspace spaces exist in my Process Automation tenant?
  - id: createSpace
    intent: Create a workspace space
    question: How do I create a new workspace space for a project?
  - id: getSpace
    intent: Get a workspace space
    question: What are the details of one workspace space?
  - id: deleteSpace
    intent: Delete a workspace space
    question: How do I delete a workspace space?
  phrasing_ops: 4
  slug: oracle-integration-spaces-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage user tasks and task actions.
  name: Oracle Integration Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List user tasks
    question: Which user tasks are waiting for me to act on?
  - id: getTask
    intent: Get a user task
    question: What are the details of one user task?
  - id: performTaskAction
    intent: Approve, reject or reassign a task
    question: How do I approve a pending user task?
  - id: getTaskPayload
    intent: Get the payload of a user task
    question: What data is attached to a user task?
  - id: getTaskHistory
    intent: Get the history of a user task
    question: What has happened to a user task over time?
  - id: getTaskMetrics
    intent: Get task metrics
    question: How many tasks have been completed and rejected?
  phrasing_ops: 6
  slug: oracle-integration-tasks-api
- baseURL: https://{instance}.integration.ocp.oraclecloud.com/ic/api/integration/v1
  baseurl_source: declared
  description: Manage B2B trading partners and agreements.
  name: Oracle Integration Trading Partners API
  phrasing_intents:
  - id: listTradingPartners
    intent: List B2B trading partners
    question: Which trading partners are set up in my B2B integration?
  - id: createTradingPartner
    intent: Create a trading partner
    question: How do I add a new trading partner for EDI exchanges?
  - id: getTradingPartner
    intent: Get a trading partner
    question: What details are stored for one trading partner?
  - id: updateTradingPartner
    intent: Update a trading partner
    question: How do I rename an existing trading partner?
  - id: deleteTradingPartner
    intent: Delete a trading partner
    question: How do I remove a trading partner I no longer trade with?
  - id: getHostProfile
    intent: Get the B2B host profile
    question: Which host profile is my B2B integration using?
  - id: createOrUpdateHostProfile
    intent: Create or update the B2B host profile
    question: How do I set the host profile for my B2B integration?
  phrasing_ops: 7
  slug: oracle-integration-trading-partners-api
arazzos:
- description: Record an explanatory comment on a process instance, then abort it when it is still open.
  name: Oracle Integration Abort a Process with an Audit Comment
  slug: oracle-integration-abort-process-with-comment-workflow
- description: Find a monitored instance, confirm it is in progress, and abort it.
  name: Oracle Integration Abort a Running Instance
  slug: oracle-integration-abort-running-instance-workflow
- description: Locate an integration, confirm it is ready, activate it, and poll until the activation completes.
  name: Oracle Integration Activate an Integration
  slug: oracle-integration-activate-integration-workflow
- description: Clone an existing integration to a new code, then activate the clone.
  name: Oracle Integration Clone and Activate an Integration
  slug: oracle-integration-clone-and-activate-integration-workflow
- description: Confirm an integration is active and deactivate it back to a configured state.
  name: Oracle Integration Deactivate an Integration
  slug: oracle-integration-deactivate-integration-workflow
- description: Update a connection's properties, test connectivity, and refresh its metadata on success.
  name: Oracle Integration Configure and Test a Connection
  slug: oracle-integration-provision-connection-workflow
- description: Create a workspace space, create an empty decision model inside its DMN space, and read the model back.
  name: Oracle Integration Provision a Decision Model
  slug: oracle-integration-provision-decision-model-workflow
- description: Find errored integration instances, inspect the activity stream of one, and resubmit it for reprocessing.
  name: Oracle Integration Triage and Resubmit an Errored Instance
  slug: oracle-integration-resubmit-errored-instance-workflow
- description: Pull a user task, read its payload, and approve or reject it based on the assignee's review.
  name: Oracle Integration Review and Action a User Task
  slug: oracle-integration-review-and-action-task-workflow
- description: Confirm a scheduled integration is active, start its schedule, and trigger an immediate run.
  name: Oracle Integration Start Schedule and Run Now
  slug: oracle-integration-run-scheduled-integration-workflow
- description: Start a structured process instance, locate the user task it generates, and act on that task.
  name: Oracle Integration Start a Process and Handle Its Task
  slug: oracle-integration-start-process-and-handle-task-workflow
- description: Detect whether a lookup exists, then update it if present or create it if missing, and read the result back.
  name: Oracle Integration Upsert a Lookup Table
  slug: oracle-integration-upsert-lookup-workflow
artifact_total: 170
collections:
- collection_type: postman
  name: Oracle Integration Developer API
  slug: postman-oracle-integration-developer-api
- collection_type: postman
  name: Oracle Integration Process Automation API
  slug: postman-oracle-integration-process-automation-api
- collection_type: open
  name: Oracle Integration Developer Adapters API
  slug: open-oracle-integration-adapters-api
- collection_type: open
  name: Oracle Integration Developer Adapters Analytics API
  slug: open-oracle-integration-analytics-api
- collection_type: open
  name: Oracle Integration Developer Adapters B2B Documents API
  slug: open-oracle-integration-b2b-documents-api
- collection_type: open
  name: Oracle Integration Developer Adapters B2B Monitoring API
  slug: open-oracle-integration-b2b-monitoring-api
- collection_type: open
  name: Oracle Integration Developer Adapters Certificates API
  slug: open-oracle-integration-certificates-api
- collection_type: open
  name: Oracle Integration Developer Adapters Connections API
  slug: open-oracle-integration-connections-api
- collection_type: open
  name: Oracle Integration Developer Adapters Decision Models API
  slug: open-oracle-integration-decision-models-api
- collection_type: open
  name: Oracle Integration Developer Adapters Deployed Projects API
  slug: open-oracle-integration-deployed-projects-api
- collection_type: open
  name: Oracle Integration Developer Adapters Dynamic Processes API
  slug: open-oracle-integration-dynamic-processes-api
- collection_type: open
  name: Oracle Integration Developer Adapters Environment API
  slug: open-oracle-integration-environment-api
- collection_type: open
  name: Oracle Integration Developer Adapters Identities API
  slug: open-oracle-integration-identities-api
- collection_type: open
  name: Oracle Integration Developer Adapters Integrations API
  slug: open-oracle-integration-integrations-api
- collection_type: open
  name: Oracle Integration Developer Adapters Libraries API
  slug: open-oracle-integration-libraries-api
- collection_type: open
  name: Oracle Integration Developer Adapters Lookups API
  slug: open-oracle-integration-lookups-api
- collection_type: open
  name: Oracle Integration Developer Adapters Monitoring API
  slug: open-oracle-integration-monitoring-api
- collection_type: open
  name: Oracle Integration Developer Adapters Packages API
  slug: open-oracle-integration-packages-api
- collection_type: open
  name: Oracle Integration Developer Adapters Process Definitions API
  slug: open-oracle-integration-process-definitions-api
- collection_type: open
  name: Oracle Integration Developer Adapters Process Instances API
  slug: open-oracle-integration-process-instances-api
- collection_type: open
  name: Oracle Integration Developer Adapters Projects API
  slug: open-oracle-integration-projects-api
- collection_type: open
  name: Oracle Integration Developer Adapters Scheduled Integrations API
  slug: open-oracle-integration-scheduled-integrations-api
- collection_type: open
  name: Oracle Integration Developer Adapters Spaces API
  slug: open-oracle-integration-spaces-api
- collection_type: open
  name: Oracle Integration Developer Adapters Tasks API
  slug: open-oracle-integration-tasks-api
- collection_type: open
  name: Oracle Integration Developer Adapters Trading Partners API
  slug: open-oracle-integration-trading-partners-api
common:
- group: commercial
  href: https://artifacts.apis.io/oracle-integration/plans/oracle-integration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-integration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-integration/rate-limits/oracle-integration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-integration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-integration/finops/oracle-integration-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-integration-finops.yml
- group: company
  title: ''
  type: Website
  url: https://oracle.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/oracle/oci-cli/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/oracle/oci-cli/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/oracle/oci-cli/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/oracle/oci-cli/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/oracle/oci-cli/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/oracle-integration/agentic-access/oracle-integration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-integration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-integration/security/oracle-integration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-integration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-integration/authentication/oracle-integration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-integration-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oracle-integration/scopes/oracle-integration-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oracle-integration-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-integration/overview
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-abort-process-with-comment-workflow.yml
  title: Oracle Integration Abort a Process with an Audit Comment
  type: Arazzo
  url: arazzo/oracle-integration-abort-process-with-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-abort-running-instance-workflow.yml
  title: Oracle Integration Abort a Running Instance
  type: Arazzo
  url: arazzo/oracle-integration-abort-running-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-activate-integration-workflow.yml
  title: Oracle Integration Activate an Integration
  type: Arazzo
  url: arazzo/oracle-integration-activate-integration-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-clone-and-activate-integration-workflow.yml
  title: Oracle Integration Clone and Activate an Integration
  type: Arazzo
  url: arazzo/oracle-integration-clone-and-activate-integration-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-deactivate-integration-workflow.yml
  title: Oracle Integration Deactivate an Integration
  type: Arazzo
  url: arazzo/oracle-integration-deactivate-integration-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-provision-connection-workflow.yml
  title: Oracle Integration Configure and Test a Connection
  type: Arazzo
  url: arazzo/oracle-integration-provision-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-provision-decision-model-workflow.yml
  title: Oracle Integration Provision a Decision Model
  type: Arazzo
  url: arazzo/oracle-integration-provision-decision-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-resubmit-errored-instance-workflow.yml
  title: Oracle Integration Triage and Resubmit an Errored Instance
  type: Arazzo
  url: arazzo/oracle-integration-resubmit-errored-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-review-and-action-task-workflow.yml
  title: Oracle Integration Review and Action a User Task
  type: Arazzo
  url: arazzo/oracle-integration-review-and-action-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-run-scheduled-integration-workflow.yml
  title: Oracle Integration Start Schedule and Run Now
  type: Arazzo
  url: arazzo/oracle-integration-run-scheduled-integration-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-start-process-and-handle-task-workflow.yml
  title: Oracle Integration Start a Process and Handle Its Task
  type: Arazzo
  url: arazzo/oracle-integration-start-process-and-handle-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/arazzo/oracle-integration-upsert-lookup-workflow.yml
  title: Oracle Integration Upsert a Lookup Table
  type: Arazzo
  url: arazzo/oracle-integration-upsert-lookup-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://cloud.oracle.com/integration
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/paas/application-integration/oracle-integration-oci/explore-oracle-integration-apis.html
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.oracle.com/en/cloud/paas/integration-cloud/tutorials.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/paas/application-integration/index.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/integration/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/cloud/paas/integration-cloud/whats-new/
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/integration/pricing/
- group: start
  title: ''
  type: Console
  url: https://cloud.oracle.com/integration
- group: build
  title: OCI SDKs
  type: SDKs
  url: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdks.htm
- group: build
  title: OCI CLI
  type: CLI
  url: https://github.com/oracle/oci-cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: build
  title: OCI CLI Repository
  type: GitHubRepository
  url: https://github.com/oracle/oci-cli
- group: build
  title: Python SDK Repository
  type: GitHubRepository
  url: https://github.com/oracle/oci-python-sdk
- group: build
  title: Go SDK Repository
  type: GitHubRepository
  url: https://github.com/oracle/oci-go-sdk
- group: learn
  title: ''
  type: Training
  url: https://education.oracle.com/
- group: other
  title: ''
  type: Marketplace
  url: https://cloudmarketplace.oracle.com/marketplace/en_US/homeLinkPage
- group: design
  href: https://artifacts.apis.io/oracle-integration/rules/oracle-integration-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/oracle-integration-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-integration/vocabulary/oracle-integration-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-integration-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/oracle-integration/terms/oracle-integration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-integration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-integration/privacy/oracle-integration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-integration-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-integration/eligibility/oracle-integration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-integration-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-integration/ai-preferences/oracle-integration-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-integration-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-integration/data-license/oracle-integration-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-integration-data-license.yml
created: '2024-01-15'
description: Oracle Integration provides native connectivity to Oracle and non-Oracle Software as a Service (SaaS) and on-premises applications, such as Oracle ERP Cloud, Oracle Service Cloud, HCM Cloud, Salesforce, Workday, EBS, SAP, NetSuite and others. It combines application integration, process automation, visual application building, and integration analytics into a single unified cloud service.
examples:
- key_count: 10
  name: Developer Api Connection Example
  slug: developer-api-connection-example
- key_count: 12
  name: Developer Api Integration Example
  slug: developer-api-integration-example
- key_count: 6
  name: Developer Api Monitoring Instance Example
  slug: developer-api-monitoring-instance-example
- key_count: 6
  name: Developer Api Trading Partner Example
  slug: developer-api-trading-partner-example
- key_count: 8
  name: Process Automation Api Process Instance Example
  slug: process-automation-api-process-instance-example
- key_count: 10
  name: Process Automation Api Task Example
  slug: process-automation-api-task-example
features:
- description: Library of prebuilt integration recipes and adapters for rapid deployment of common integration patterns.
  name: Prebuilt Integrations
- description: Native connectivity to Oracle SaaS, on-premises applications, and third-party services including Salesforce, SAP, Workday, and ServiceNow.
  name: Application Adapters
- description: Low-code drag-and-drop integration designer for building integration flows without extensive coding.
  name: Visual Integration Designer
- description: EDI and B2B document processing with support for trading partner management, document standards, and agreement lifecycle.
  name: B2B Document Exchange
- description: Business process management with structured and unstructured workflows, case management, and task management.
  name: Process Automation
- description: DMN-based decision model management for business rules execution and deployment.
  name: Decision Modeling
- description: Time-based scheduling of integration flows with pause, resume, start, and stop controls.
  name: Scheduled Integrations
- description: Real-time monitoring of integration instances, error tracking, activity streams, and audit records.
  name: Integration Monitoring
- description: SFTP-compliant embedded file server for file-based integration scenarios.
  name: File Server
- description: Custom adapter development framework for building reusable connectivity to proprietary or niche systems.
  name: Rapid Adapter Builder
- description: AI agent capabilities within integration projects for intelligent automation patterns and prompt templates.
  name: AI Agents
- description: ML-based guidance and recommendations for building and optimizing integrations.
  name: Machine Learning Recommendations
- description: Built-in analytics and process analytics with custom query builders and data visualization.
  name: Integration Analytics
- description: Native Fast Healthcare Interoperability Resources support for healthcare integration workflows.
  name: FHIR Support
finops:
- has_sources: true
  method: derived
  name: Oracle Integration Finops
  primary_unit: function invocation
  service_category: ''
  slug: oracle-integration-finops
  template: false
image: /assets/icons/oracle-integration.png
integrations:
- description: Native adapter for Oracle Enterprise Resource Planning Cloud including financials, procurement, and supply chain.
  name: Oracle ERP Cloud
- description: Native adapter for Oracle Human Capital Management Cloud for HR, payroll, and talent management.
  name: Oracle HCM Cloud
- description: Native adapter for Oracle Customer Experience Cloud including sales, service, and marketing.
  name: Oracle CX Cloud
- description: Native adapter for Oracle NetSuite ERP and CRM cloud services.
  name: Oracle NetSuite
- description: Prebuilt adapter for Salesforce CRM integration with Oracle cloud and on-premises applications.
  name: Salesforce
- description: Adapter for SAP ERP and S/4HANA integration via IDoc, BAPI, and RFC protocols.
  name: SAP
- description: Prebuilt adapter for Workday HCM and financial management integration.
  name: Workday
- description: Adapter for ServiceNow ITSM and ITOM integration with Oracle applications.
  name: ServiceNow
- description: Adapter for Shopify e-commerce platform integration with order management and inventory systems.
  name: Shopify
- description: Adapter for Snowflake data warehouse integration for analytics and data pipelines.
  name: Snowflake
- description: Connectivity to Microsoft Azure services and applications for multi-cloud integration.
  name: Microsoft Azure
- description: Connectivity to Amazon Web Services for multi-cloud integration scenarios.
  name: AWS
- description: Adapter for Slack messaging integration with workflow notifications and approvals.
  name: Slack
- description: Adapter for Atlassian JIRA project management and issue tracking integration.
  name: JIRA
json_schemas:
- name: Connection
  property_count: 10
  slug: developer-api-connection
- name: Integration
  property_count: 12
  slug: developer-api-integration
- name: MonitoringInstance
  property_count: 6
  slug: developer-api-monitoring-instance
- name: TradingPartner
  property_count: 6
  slug: developer-api-trading-partner
- name: AdapterBundleList
  property_count: 1
  slug: oracle-integration-adapter-bundle-list
- name: AdapterBundle
  property_count: 5
  slug: oracle-integration-adapter-bundle
- name: AnalyticsQueryCreate
  property_count: 3
  slug: oracle-integration-analytics-query-create
- name: AnalyticsQueryList
  property_count: 1
  slug: oracle-integration-analytics-query-list
- name: AnalyticsQueryResult
  property_count: 2
  slug: oracle-integration-analytics-query-result
- name: B2BDocumentCreate
  property_count: 4
  slug: oracle-integration-b2-bdocument-create
- name: B2BDocumentList
  property_count: 3
  slug: oracle-integration-b2-bdocument-list
- name: B2BDocument
  property_count: 6
  slug: oracle-integration-b2-bdocument
- name: B2BSchemaList
  property_count: 1
  slug: oracle-integration-b2-bschema-list
- name: B2BStandardList
  property_count: 1
  slug: oracle-integration-b2-bstandard-list
- name: BusinessMessageList
  property_count: 1
  slug: oracle-integration-business-message-list
- name: CertificateList
  property_count: 1
  slug: oracle-integration-certificate-list
- name: Certificate
  property_count: 4
  slug: oracle-integration-certificate
- name: CorsDomainList
  property_count: 1
  slug: oracle-integration-cors-domain-list
- name: DecisionModelList
  property_count: 1
  slug: oracle-integration-decision-model-list
- name: DecisionModel
  property_count: 3
  slug: oracle-integration-decision-model
- name: DynamicProcessDefinitionList
  property_count: 1
  slug: oracle-integration-dynamic-process-definition-list
- name: DynamicProcessInstanceCreate
  property_count: 2
  slug: oracle-integration-dynamic-process-instance-create
- name: DynamicProcessInstanceList
  property_count: 1
  slug: oracle-integration-dynamic-process-instance-list
- name: DynamicProcessInstance
  property_count: 4
  slug: oracle-integration-dynamic-process-instance
- name: IdentityList
  property_count: 1
  slug: oracle-integration-identity-list
- name: LibraryList
  property_count: 3
  slug: oracle-integration-library-list
- name: Library
  property_count: 4
  slug: oracle-integration-library
- name: LookupCreate
  property_count: 3
  slug: oracle-integration-lookup-create
- name: LookupList
  property_count: 3
  slug: oracle-integration-lookup-list
- name: Lookup
  property_count: 4
  slug: oracle-integration-lookup
- name: PackageList
  property_count: 3
  slug: oracle-integration-package-list
- name: Package
  property_count: 5
  slug: oracle-integration-package
- name: ProcessDefinitionList
  property_count: 1
  slug: oracle-integration-process-definition-list
- name: ProcessMetadata
  property_count: 2
  slug: oracle-integration-process-metadata
- name: ProjectCreate
  property_count: 3
  slug: oracle-integration-project-create
- name: ProjectList
  property_count: 3
  slug: oracle-integration-project-list
- name: Project
  property_count: 5
  slug: oracle-integration-project
- name: QuickStartAppList
  property_count: 1
  slug: oracle-integration-quick-start-app-list
- name: ScheduledJob
  property_count: 3
  slug: oracle-integration-scheduled-job
- name: SpaceCreate
  property_count: 2
  slug: oracle-integration-space-create
- name: SpaceList
  property_count: 1
  slug: oracle-integration-space-list
- name: User
  property_count: 4
  slug: oracle-integration-user
- name: WireMessageList
  property_count: 1
  slug: oracle-integration-wire-message-list
- name: WorkspaceSpaceList
  property_count: 1
  slug: oracle-integration-workspace-space-list
- name: WorkspaceSpace
  property_count: 3
  slug: oracle-integration-workspace-space
- name: ProcessInstance
  property_count: 8
  slug: process-automation-api-process-instance
- name: Task
  property_count: 10
  slug: process-automation-api-task
json_structures:
- name: Developer Api Connection Structure
  property_count: 10
  slug: developer-api-connection-structure
- name: Developer Api Integration Structure
  property_count: 12
  slug: developer-api-integration-structure
- name: Developer Api Monitoring Instance Structure
  property_count: 6
  slug: developer-api-monitoring-instance-structure
- name: Developer Api Trading Partner Structure
  property_count: 6
  slug: developer-api-trading-partner-structure
- name: Process Automation Api Process Instance Structure
  property_count: 8
  slug: process-automation-api-process-instance-structure
- name: Process Automation Api Task Structure
  property_count: 10
  slug: process-automation-api-task-structure
jsonld:
- class_count: 7
  name: Oracle Integration Developer Api Context
  property_count: 27
  slug: oracle-integration-developer-api-context
- class_count: 3
  name: Oracle Integration Process Automation Api Context
  property_count: 16
  slug: oracle-integration-process-automation-api-context
layout: provider
modified: '2026-09-16'
name: Oracle Integration
nav: Providers
network: true
overview: 'Oracle Integration is listed with 25 APIs on the [APIs.io](https://apis.io/) network, including Adapters API, Analytics API, B2B Documents API, and 22 more. Tagged areas include API Management, Automation, B2B Integration, Cloud Integration, and Enterprise Integration.


  The Oracle Integration catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Oracle Integration''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, changelog, support, and 46 more developer resources.'
plans:
- name: Oracle Integration Plans Pricing
  plan_count: 7
  slug: oracle-integration-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 24
  name: Oracle Integration Rate Limits
  slug: oracle-integration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Integration — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-integration-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Oracle Integration API Rules
  rule_count: 42
  severity_counts:
    error: 18
    hint: 0
    info: 7
    warn: 17
  slug: oracle-integration-spectral-rules
scopes:
- name: Oracle Integration Scopes
  scope_count: 1
  slug: oracle-integration-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 27.3
    contract_quality: 36.2
    developer_ergonomics: 73.3
    discoverability: 71.4
    operational_transparency: 50.0
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 25
      marker_coverage: 100.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/oracle-integration/oracle-integration-2026-08-07T190823.png
security:
- kind: authentication
  name: Oracle Integration Authentication
  slug: oracle-integration-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Oracle Integration Domain Security
  slug: oracle-integration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-integration
tags:
- API Management
- Automation
- B2B Integration
- Cloud Integration
- Enterprise Integration
- Integration
- iPaaS
- Process Automation
use_cases:
- description: Connect Oracle SaaS applications like ERP Cloud, HCM Cloud, and CX Cloud with third-party SaaS platforms.
  name: SaaS Application Integration
- description: Integrate Oracle ERP Cloud or on-premises EBS with procurement, supply chain, and financial systems.
  name: ERP Integration
- description: Synchronize human capital management data across Oracle HCM Cloud, Workday, and other HR systems.
  name: HCM Integration
- description: Automate EDI-based trading partner setup, agreement management, and document exchange.
  name: B2B Trading Partner Onboarding
- description: Automate business processes with approval workflows, case management, and task orchestration.
  name: Process Automation
- description: Build FHIR-compliant healthcare integration workflows for patient data exchange and interoperability.
  name: Healthcare Data Exchange
- description: Connect on-premises applications to Oracle Cloud and third-party cloud services via connectivity agents.
  name: Hybrid Cloud Integration
- description: Automate file transfers and processing with the embedded SFTP-compliant file server.
  name: File-Based Integration
- description: Manage integration lifecycle with export, import, and deployment APIs for DevOps automation.
  name: CI/CD For Integrations
- description: Process events and messages in real time using event-driven integration patterns and stream analytics.
  name: Real-Time Event Processing
website: https://oracle.com
---
