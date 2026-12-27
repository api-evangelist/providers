---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: UiPath Agentic Access
  operation_count: 79
  slug: uipath-agentic-access
  summary_line: 79 operations · 31 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Retrieve and manage system and automation alerts
  name: UiPath Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List system and automation alerts
    question: Which jobs, robots or queues have raised alerts?
  phrasing_ops: 1
  slug: uipath-alerts-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage the application inventory used in automation assessments
  name: UiPath AppInventory API
  phrasing_intents:
  - id: listAppInventory
    intent: List business applications in the app inventory
    question: Which business applications are in the application inventory for automation assessments?
  - id: bulkUpsertAppInventory
    intent: Synchronize the application inventory from a CMDB
    question: How do I sync my CMDB application list into the app inventory?
  - id: deleteApplication
    intent: Remove an application from the app inventory
    question: How do I remove an application from the app inventory?
  phrasing_ops: 3
  slug: uipath-appinventory-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage shared assets such as credentials, text values, integers, and boolean values
  name: UiPath Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a folder
    question: Which credentials and values are stored as assets in a folder?
  - id: createAsset
    intent: Create an asset
    question: How do I store a username and password as a credential asset?
  - id: getAsset
    intent: Get an asset by ID
    question: What type and value does a specific asset hold?
  - id: updateAsset
    intent: Update an asset
    question: How do I rotate the password stored in a credential asset?
  - id: deleteAsset
    intent: Delete an asset
    question: What happens to processes that use an asset I delete?
  phrasing_ops: 5
  slug: uipath-assets-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage automation ideas and projects in the pipeline
  name: UiPath Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List automation ideas and projects
    question: Which automation ideas are in the pipeline right now?
  - id: createAutomationIdea
    intent: Submit a new automation idea
    question: How do I submit an automation idea for assessment?
  - id: getAutomation
    intent: Get one automation idea or project
    question: What phase and status is a specific automation in?
  - id: updateAutomation
    intent: Advance an automation through the pipeline
    question: How do I move an automation idea to the next phase?
  - id: deleteAutomation
    intent: Delete an automation idea
    question: Can I permanently delete an automation idea?
  - id: listAutomationCollaborators
    intent: List collaborators on an automation
    question: Who is assigned as a collaborator on an automation?
  - id: removeAutomationCollaborator
    intent: Remove a collaborator from an automation
    question: How do I take a user off an automation idea?
  phrasing_ops: 7
  slug: uipath-automations-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Classify documents into predefined document types
  name: UiPath Classification API
  phrasing_intents:
  - id: classifyDocumentAsync
    intent: Start asynchronous classification of a digitized document
    question: How do I classify a digitized document in a Document Understanding project?
  - id: getClassificationResult
    intent: Get the result of an asynchronous classification request
    question: Has my asynchronous document classification finished?
  phrasing_ops: 2
  slug: uipath-classification-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Convert documents into a digitized format for downstream processing
  name: UiPath Digitization API
  phrasing_intents:
  - id: digitizeDocument
    intent: Digitize a scanned document into a structured record
    question: How do I turn a scanned PDF into a structured document I can classify and extract from?
  phrasing_ops: 1
  slug: uipath-digitization-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Discover available projects, classifiers, and extractors
  name: UiPath Discovery API
  phrasing_intents:
  - id: listProjects
    intent: List Document Understanding projects
    question: Which Document Understanding projects do I have access to?
  - id: listExtractors
    intent: List extractors in a project
    question: What extractors are configured in a Document Understanding project?
  - id: listClassifiers
    intent: List classifiers in a project
    question: Which classifiers are configured in a Document Understanding project?
  phrasing_ops: 3
  slug: uipath-discovery-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Perform CRUD operations on custom data entity records
  name: UiPath Entities API
  phrasing_intents:
  - id: listEntityRecords
    intent: List records of a custom entity
    question: How do I list all records of a custom entity type?
  - id: createEntityRecord
    intent: Create a record in a custom entity
    question: How do I add a new record to a custom entity?
  - id: getEntityRecord
    intent: Get one record from a custom entity
    question: How do I fetch a single entity record by its ID?
  - id: updateEntityRecord
    intent: Update a record in a custom entity
    question: How do I change an existing record in a custom entity?
  - id: deleteEntityRecord
    intent: Delete a record from a custom entity
    question: How do I permanently delete an entity record?
  - id: queryEntityRecords
    intent: Query an entity with a structured filter
    question: How do I run a complex query against a custom entity?
  phrasing_ops: 6
  slug: uipath-entities-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Extract structured data fields from documents
  name: UiPath Extraction API
  phrasing_intents:
  - id: extractDocumentAsync
    intent: Start asynchronous extraction of a digitized document
    question: How do I extract data from a scanned invoice in Document Understanding?
  - id: getExtractionResult
    intent: Get the result of an asynchronous extraction
    question: Did my document extraction job finish successfully?
  phrasing_ops: 2
  slug: uipath-extraction-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage organizational folders for grouping automation resources
  name: UiPath Folders API
  phrasing_intents:
  - id: listFolders
    intent: List organizational folders
    question: Which folders group my processes, robots and assets?
  phrasing_ops: 1
  slug: uipath-folders-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage user groups and group memberships
  name: UiPath Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups in an organization
    question: Which user groups exist in my organization's identity partition?
  - id: getGroup
    intent: Get a user group by ID
    question: How do I look up one group's details by its ID?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new group to assign roles and licenses to?
  phrasing_ops: 3
  slug: uipath-groups-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage automation job execution, including starting, stopping, and querying job state
  name: UiPath Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List automation jobs
    question: Which robot jobs ran in my folder last week?
  - id: getJob
    intent: Get a job's details
    question: What state is a particular job in, and which robot ran it?
  - id: startJobs
    intent: Start a process as a job
    question: How do I kick off a new automation job for a process?
  - id: stopJob
    intent: Stop a running job
    question: How do I stop a robot that's stuck on a job?
  phrasing_ops: 4
  slug: uipath-jobs-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage license allocations across user groups and services
  name: UiPath Licenses API
  phrasing_intents:
  - id: getGroupLicenseAllocation
    intent: Get a group's license allocation
    question: Which license types are allocated to a particular user group?
  - id: updateGroupLicenseAllocation
    intent: Allocate licenses to a group
    question: How do I give a user group its own license allocation?
  phrasing_ops: 2
  slug: uipath-licenses-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage machine templates and registered physical or virtual machines
  name: UiPath Machines API
  phrasing_intents:
  - id: listMachines
    intent: List machines and machine templates
    question: Which machines and machine templates are registered in Orchestrator?
  phrasing_ops: 1
  slug: uipath-machines-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage automation package uploads and versions
  name: UiPath Packages API
  phrasing_intents:
  - id: listPackages
    intent: List uploaded automation packages
    question: Which automation packages have I uploaded to Orchestrator?
  phrasing_ops: 1
  slug: uipath-packages-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Retrieve automation pipeline data and status views
  name: UiPath Pipeline API
  phrasing_intents:
  - id: getAutomationPipeline
    intent: Get automation pipeline data
    question: How are automations distributed across phases and statuses in the automation program?
  phrasing_ops: 1
  slug: uipath-pipeline-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage automation processes (published packages deployed to folders)
  name: UiPath Processes API
  phrasing_intents:
  - id: listProcesses
    intent: List deployed automation processes
    question: Which automation processes are deployed in my folder?
  phrasing_ops: 1
  slug: uipath-processes-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage test projects within Test Manager
  name: UiPath Projects API
  phrasing_intents:
  - id: listProjects
    intent: List test projects
    question: Which test projects do I have access to in Test Manager?
  - id: createProject
    intent: Create a test project
    question: How do I create a new test project for a testing effort?
  - id: getProject
    intent: Get a test project
    question: What are the details of one test project?
  phrasing_ops: 3
  slug: uipath-projects-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage individual queue transaction items and their processing state
  name: UiPath QueueItems API
  phrasing_intents:
  - id: listQueueItems
    intent: List queue transaction items
    question: How do I see the items sitting in a queue?
  - id: addQueueItem
    intent: Add an item to a queue
    question: How do I add a transaction item to a queue?
  phrasing_ops: 2
  slug: uipath-queueitems-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage transaction queues for distributing work items to robots
  name: UiPath Queues API
  phrasing_intents:
  - id: listQueues
    intent: List queue definitions
    question: Which queues are defined in my folder?
  - id: createQueue
    intent: Create a queue definition
    question: How do I create a new queue for transaction items?
  phrasing_ops: 2
  slug: uipath-queues-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage requirements and their traceability links to test cases
  name: UiPath Requirements API
  phrasing_intents:
  - id: listRequirements
    intent: List requirements in a test project
    question: What business or technical requirements are defined in a test project?
  - id: createRequirement
    intent: Create a requirement in a test project
    question: How do I add a new requirement to a test project?
  phrasing_ops: 2
  slug: uipath-requirements-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage software robots registered with Orchestrator
  name: UiPath Robots API
  phrasing_intents:
  - id: listRobots
    intent: List software robots
    question: Which robots are registered in Orchestrator?
  phrasing_ops: 1
  slug: uipath-robots-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage roles and their associated permissions
  name: UiPath Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles in Orchestrator
    question: Which roles are defined in Orchestrator?
  phrasing_ops: 1
  slug: uipath-roles-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage time-based and recurring triggers for automation processes
  name: UiPath Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List process schedules
    question: Which processes are scheduled to run on my robots?
  phrasing_ops: 1
  slug: uipath-schedules-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage cloud storage buckets for storing automation artifacts
  name: UiPath StorageBuckets API
  phrasing_intents:
  - id: listStorageBuckets
    intent: List storage buckets
    question: Which storage buckets are defined in my current folder?
  phrasing_ops: 1
  slug: uipath-storagebuckets-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage users and their roles within Automation Hub
  name: UiPath Users API
  phrasing_intents:
  - id: listUsers
    intent: List Automation Hub users
    question: Which users are registered in Automation Hub?
  - id: addUser
    intent: Add an existing user to Automation Hub
    question: How do I let an existing identity directory user collaborate in Automation Hub?
  - id: editUser
    intent: Change an Automation Hub user's role or status
    question: Can I deactivate an Automation Hub user?
  - id: listRoles
    intent: List roles available in Automation Hub
    question: What roles can I assign to Automation Hub users?
  - id: getOdataUsers
    intent: List Orchestrator users with OData
    question: Can I filter Orchestrator users by state with OData?
  - id: getUser
    intent: Get an Automation Cloud user by ID
    question: What are the authentication settings of a specific Automation Cloud user?
  - id: deleteUser
    intent: Delete an Automation Cloud user account
    question: Can I permanently remove a user from Automation Cloud?
  - id: createUser
    intent: Create a user account in an organization
    question: How do I invite a new user to my organization?
  phrasing_ops: 8
  slug: uipath-users-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Validate and correct digitization, classification, and extraction results
  name: UiPath Validation API
  phrasing_intents:
  - id: validateDocumentAsync
    intent: Validate digitized document results
    question: How do I check the accuracy of extracted document results?
  phrasing_ops: 1
  slug: uipath-validation-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage webhook subscriptions for Orchestrator event notifications
  name: UiPath Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are configured in Orchestrator?
  - id: createWebhook
    intent: Create a webhook subscription
    question: How do I get Orchestrator to send job or queue events to my endpoint?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending notifications?
  - id: getWebhookEventTypes
    intent: List webhook event types
    question: What event types can I subscribe to for webhooks?
  phrasing_ops: 4
  slug: uipath-webhooks-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Retrieve and download organization and tenant audit event logs
  name: UiPath Audit Logs API
  phrasing_intents:
  - id: getOrganizationAuditSources
    intent: List audit event sources for an org
    question: Which services generate audit events for my organization?
  - id: queryOrganizationAuditEvents
    intent: Search an organization's audit events
    question: Who logged in to my organization recently?
  - id: queryTenantAuditEvents
    intent: Search a tenant's audit events
    question: What actions were taken in a specific tenant?
  phrasing_ops: 3
  slug: uipath-audit-logs-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage test cases and their definitions
  name: UiPath Test Cases API
  phrasing_intents:
  - id: listTestCases
    intent: List test cases in a project
    question: What test cases are defined in my test project?
  - id: createTestCase
    intent: Create a test case in a project
    question: How do I add a new test case to a test project?
  - id: getTestCase
    intent: Get a test case by ID
    question: How do I view the steps and preconditions of one test case?
  phrasing_ops: 3
  slug: uipath-test-cases-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Retrieve test execution results and logs
  name: UiPath Test Executions API
  phrasing_intents:
  - id: listTestExecutions
    intent: List test execution results in a project
    question: What was the pass or fail result of each test set run in a project?
  phrasing_ops: 1
  slug: uipath-test-executions-api
- baseURL: https://cloud.uipath.com/{organizationName}/{tenantName}/orchestrator_
  baseurl_source: declared
  description: Manage test sets that group test cases for execution
  name: UiPath Test Sets API
  phrasing_intents:
  - id: listTestSets
    intent: List test sets in a test project
    question: Which test sets are in my test project?
  - id: createTestSet
    intent: Create a test set in a test project
    question: How do I group test cases into a test set?
  phrasing_ops: 2
  slug: uipath-test-sets-api
arazzos:
- description: Resolve an existing queue, add a transaction item, and read back its status.
  name: UiPath Add and Track a Queue Item
  slug: uipath-add-and-track-queue-item-workflow
- description: Create, read, update, and delete a shared asset end to end.
  name: UiPath Asset Lifecycle
  slug: uipath-asset-lifecycle-workflow
- description: Create a test project, seed a test case and a test set, then read back the project.
  name: UiPath Bootstrap a Test Project
  slug: uipath-bootstrap-test-project-workflow
- description: Locate a webhook by its target URL and delete the subscription.
  name: UiPath Find and Remove a Webhook
  slug: uipath-cleanup-webhook-workflow
- description: Run the full document understanding pipeline with polling for async results.
  name: UiPath Digitize, Classify, and Extract a Document
  slug: uipath-digitize-classify-extract-workflow
- description: Resolve a project, discover its extractors, digitize a document, and extract data with polling.
  name: UiPath Discover Extractors and Extract a Document
  slug: uipath-discover-and-extract-document-workflow
- description: Create, read, update, and delete a custom entity record end to end.
  name: UiPath Data Service Entity Record Lifecycle
  slug: uipath-entity-record-lifecycle-workflow
- description: Resolve a folder, then inventory its machines, robots, and recent jobs.
  name: UiPath Fleet Readiness Audit
  slug: uipath-fleet-readiness-audit-workflow
- description: Create a credential asset and confirm it by reading it back.
  name: UiPath Provision a Credential Asset
  slug: uipath-provision-credential-asset-workflow
- description: Create a transaction queue and seed it with its first work item.
  name: UiPath Provision a Queue and Add an Item
  slug: uipath-provision-queue-and-add-item-workflow
- description: Discover available event types, create a webhook, and confirm its registration.
  name: UiPath Register a Job Event Webhook
  slug: uipath-register-job-webhook-workflow
- description: Resolve a test project, create a requirement and a covering test case, then list test cases.
  name: UiPath Establish Requirement Traceability
  slug: uipath-requirement-traceability-workflow
- description: Resolve a folder context, pick a deployed process, and start a job in it.
  name: UiPath Resolve Folder and Start a Job
  slug: uipath-resolve-folder-start-job-workflow
- description: Read an existing asset, write an updated value, and verify the change.
  name: UiPath Rotate an Asset Value
  slug: uipath-rotate-asset-value-workflow
- description: Start a job for a process and poll its state until it reaches a terminal outcome.
  name: UiPath Start and Monitor a Job
  slug: uipath-start-and-monitor-job-workflow
- description: Locate a currently running job and send it a stop signal.
  name: UiPath Find and Stop a Running Job
  slug: uipath-stop-running-job-workflow
- description: Find a configured schedule, resolve its process, and run it immediately.
  name: UiPath Trigger a Scheduled Process On Demand
  slug: uipath-trigger-scheduled-process-now-workflow
- description: Query an entity by a key field and update the match or create a new record.
  name: UiPath Upsert a Data Service Entity Record
  slug: uipath-upsert-entity-record-workflow
artifact_total: 465
asyncapis:
- description: The UiPath Orchestrator webhook system delivers real-time event notifications to registered HTTP endpoints when automation events occur within the platform. Webhooks cover events for jobs, robots, que
  name: UiPath Orchestrator Webhook Events
  slug: uipath-orchestrator-webhooks-asyncapi
collections:
- collection_type: postman
  name: UiPath Automation Hub API
  slug: postman-uipath-automation-hub
- collection_type: postman
  name: UiPath Data Service API
  slug: postman-uipath-data-service
- collection_type: postman
  name: UiPath Document Understanding API
  slug: postman-uipath-document-understanding
- collection_type: postman
  name: UiPath Orchestrator API
  slug: postman-uipath-orchestrator
- collection_type: postman
  name: UiPath Platform Management API
  slug: postman-uipath-platform-management
- collection_type: postman
  name: UiPath Test Manager API
  slug: postman-uipath-test-manager
- collection_type: open
  name: UiPath Automation Hub Alerts API
  slug: open-uipath-alerts-api
- collection_type: open
  name: UiPath Automation Hub Alerts AppInventory API
  slug: open-uipath-appinventory-api
- collection_type: open
  name: UiPath Automation Hub Alerts Assets API
  slug: open-uipath-assets-api
- collection_type: open
  name: UiPath Automation Hub Alerts AuditLogs API
  slug: open-uipath-auditlogs-api
- collection_type: open
  name: UiPath Automation Hub API
  slug: open-uipath-automation-hub
- collection_type: open
  name: UiPath Automation Hub Alerts Automations API
  slug: open-uipath-automations-api
- collection_type: open
  name: UiPath Automation Hub Alerts Classification API
  slug: open-uipath-classification-api
- collection_type: open
  name: UiPath Data Service API
  slug: open-uipath-data-service
- collection_type: open
  name: UiPath Automation Hub Alerts Digitization API
  slug: open-uipath-digitization-api
- collection_type: open
  name: UiPath Automation Hub Alerts Discovery API
  slug: open-uipath-discovery-api
- collection_type: open
  name: UiPath Document Understanding API
  slug: open-uipath-document-understanding
- collection_type: open
  name: UiPath Automation Hub Alerts Entities API
  slug: open-uipath-entities-api
- collection_type: open
  name: UiPath Automation Hub Alerts Extraction API
  slug: open-uipath-extraction-api
- collection_type: open
  name: UiPath Automation Hub Alerts Folders API
  slug: open-uipath-folders-api
- collection_type: open
  name: UiPath Automation Hub Alerts Groups API
  slug: open-uipath-groups-api
- collection_type: open
  name: UiPath Automation Hub Alerts Jobs API
  slug: open-uipath-jobs-api
- collection_type: open
  name: UiPath Automation Hub Alerts Licenses API
  slug: open-uipath-licenses-api
- collection_type: open
  name: UiPath Automation Hub Alerts Machines API
  slug: open-uipath-machines-api
- collection_type: open
  name: UiPath Orchestrator API
  slug: open-uipath-orchestrator
- collection_type: open
  name: UiPath Automation Hub Alerts Packages API
  slug: open-uipath-packages-api
- collection_type: open
  name: UiPath Automation Hub Alerts Pipeline API
  slug: open-uipath-pipeline-api
- collection_type: open
  name: UiPath Platform Management API
  slug: open-uipath-platform-management
- collection_type: open
  name: UiPath Automation Hub Alerts Processes API
  slug: open-uipath-processes-api
- collection_type: open
  name: UiPath Automation Hub Alerts Projects API
  slug: open-uipath-projects-api
- collection_type: open
  name: UiPath Automation Hub Alerts QueueItems API
  slug: open-uipath-queueitems-api
- collection_type: open
  name: UiPath Automation Hub Alerts Queues API
  slug: open-uipath-queues-api
- collection_type: open
  name: UiPath Automation Hub Alerts Requirements API
  slug: open-uipath-requirements-api
- collection_type: open
  name: UiPath Automation Hub Alerts Robots API
  slug: open-uipath-robots-api
- collection_type: open
  name: UiPath Automation Hub Alerts Roles API
  slug: open-uipath-roles-api
- collection_type: open
  name: UiPath Automation Hub Alerts Schedules API
  slug: open-uipath-schedules-api
- collection_type: open
  name: UiPath Automation Hub Alerts StorageBuckets API
  slug: open-uipath-storagebuckets-api
- collection_type: open
  name: UiPath Test Manager API
  slug: open-uipath-test-manager
- collection_type: open
  name: UiPath Automation Hub Alerts TestCases API
  slug: open-uipath-testcases-api
- collection_type: open
  name: UiPath Automation Hub Alerts TestExecutions API
  slug: open-uipath-testexecutions-api
- collection_type: open
  name: UiPath Automation Hub Alerts TestSets API
  slug: open-uipath-testsets-api
- collection_type: open
  name: UiPath Automation Hub Alerts Users API
  slug: open-uipath-users-api
- collection_type: open
  name: UiPath Automation Hub Alerts Validation API
  slug: open-uipath-validation-api
- collection_type: open
  name: UiPath Automation Hub Alerts Webhooks API
  slug: open-uipath-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/uipath/plans/uipath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uipath-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uipath/rate-limits/uipath-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uipath-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uipath/finops/uipath-finops.yml
  title: ''
  type: FinOps
  url: finops/uipath-finops.yml
- group: other
  href: https://artifacts.apis.io/uipath/capabilities/uipath-capability-edges.yml
  title: UiPath Business Capability Map
  type: CapabilityMap
  url: capabilities/uipath-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uipath/agentic-access/uipath-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uipath-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uipath/security/uipath-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uipath-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uipath/security/uipath-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uipath-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uipath/security/uipath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uipath-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uipath/authentication/uipath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uipath-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/uipath/overview
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-add-and-track-queue-item-workflow.yml
  title: UiPath Add and Track a Queue Item
  type: Arazzo
  url: arazzo/uipath-add-and-track-queue-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-asset-lifecycle-workflow.yml
  title: UiPath Asset Lifecycle
  type: Arazzo
  url: arazzo/uipath-asset-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-bootstrap-test-project-workflow.yml
  title: UiPath Bootstrap a Test Project
  type: Arazzo
  url: arazzo/uipath-bootstrap-test-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-cleanup-webhook-workflow.yml
  title: UiPath Find and Remove a Webhook
  type: Arazzo
  url: arazzo/uipath-cleanup-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-digitize-classify-extract-workflow.yml
  title: UiPath Digitize, Classify, and Extract a Document
  type: Arazzo
  url: arazzo/uipath-digitize-classify-extract-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-discover-and-extract-document-workflow.yml
  title: UiPath Discover Extractors and Extract a Document
  type: Arazzo
  url: arazzo/uipath-discover-and-extract-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-entity-record-lifecycle-workflow.yml
  title: UiPath Data Service Entity Record Lifecycle
  type: Arazzo
  url: arazzo/uipath-entity-record-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-fleet-readiness-audit-workflow.yml
  title: UiPath Fleet Readiness Audit
  type: Arazzo
  url: arazzo/uipath-fleet-readiness-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-provision-credential-asset-workflow.yml
  title: UiPath Provision a Credential Asset
  type: Arazzo
  url: arazzo/uipath-provision-credential-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-provision-queue-and-add-item-workflow.yml
  title: UiPath Provision a Queue and Add an Item
  type: Arazzo
  url: arazzo/uipath-provision-queue-and-add-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-register-job-webhook-workflow.yml
  title: UiPath Register a Job Event Webhook
  type: Arazzo
  url: arazzo/uipath-register-job-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-requirement-traceability-workflow.yml
  title: UiPath Establish Requirement Traceability
  type: Arazzo
  url: arazzo/uipath-requirement-traceability-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-resolve-folder-start-job-workflow.yml
  title: UiPath Resolve Folder and Start a Job
  type: Arazzo
  url: arazzo/uipath-resolve-folder-start-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-rotate-asset-value-workflow.yml
  title: UiPath Rotate an Asset Value
  type: Arazzo
  url: arazzo/uipath-rotate-asset-value-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-start-and-monitor-job-workflow.yml
  title: UiPath Start and Monitor a Job
  type: Arazzo
  url: arazzo/uipath-start-and-monitor-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-stop-running-job-workflow.yml
  title: UiPath Find and Stop a Running Job
  type: Arazzo
  url: arazzo/uipath-stop-running-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-trigger-scheduled-process-now-workflow.yml
  title: UiPath Trigger a Scheduled Process On Demand
  type: Arazzo
  url: arazzo/uipath-trigger-scheduled-process-now-workflow.yml
- group: design
  href: https://artifacts.apis.io/uipath/arazzo/uipath-upsert-entity-record-workflow.yml
  title: UiPath Upsert a Data Service Entity Record
  type: Arazzo
  url: arazzo/uipath-upsert-entity-record-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uipath
- group: company
  title: ''
  type: Website
  url: https://www.uipath.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uipath.com
- group: start
  title: ''
  type: Portal
  url: https://cloud.uipath.com
- group: company
  title: ''
  type: Blog
  url: https://www.uipath.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uipath.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uipath.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uipath.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.uipath.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uipath.com
- group: learn
  title: ''
  type: Academy
  url: https://academy.uipath.com
- group: operate
  title: ''
  type: Forums
  url: https://forum.uipath.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UiPath
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/uipath/
- group: build
  title: Python SDK GitHub
  type: SDKs
  url: https://github.com/UiPath/uipath-python
- group: build
  title: LangChain Python SDK
  type: SDKs
  url: https://github.com/UiPath/uipath-langchain-python
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/UiPath/uipath-typescript
- group: build
  title: Python Integrations SDK
  type: SDKs
  url: https://github.com/UiPath/uipath-integrations-python
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/UiPath/uipath-mcp-python
- group: build
  title: UiPath CLI
  type: CLI
  url: https://github.com/UiPath/uipathcli
- group: build
  title: ''
  type: CLI
  url: https://docs.uipath.com/automation-cloud/docs/uipath-cli
- group: start
  title: ''
  type: Signup
  url: https://cloud.uipath.com/portal_/cloudrpa
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uipath.com/automation-cloud/docs/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://docs.uipath.com/automation-cloud/automation-cloud/latest/api-guide/accessing-uipath-resources-using-external-apps
- group: design
  href: https://artifacts.apis.io/uipath/rules/uipath-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/uipath-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/uipath/vocabulary/uipath-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/uipath-vocabulary.yaml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/UiPath/uipath-mcp-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/UiPath/skills
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.uipath.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/uipath/terms/uipath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uipath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uipath/privacy/uipath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uipath-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/coder_eval
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/skills-library
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/uipath-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/uipath-typescript
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/uipath-dev-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uipath/uipath-langchain-python
created: '2025-01-01'
description: UiPath is an enterprise automation platform offering robotic process automation (RPA), AI-powered automation, and agentic automation capabilities. The platform includes Orchestrator for managing robots and automation jobs, Studio for developing automation workflows, Document Understanding for intelligent document processing, Data Service for structured data storage, Automation Hub for pipeline management and governance, Test Manager for automated testing, and Platform Management for organization and tenant administration. UiPath provides Python SDKs, REST APIs, and a rich integration ecosystem supporting enterprise automation at scale.
examples:
- key_count: 2
  name: Automation Hub Add User Request Example
  slug: automation-hub-add-user-request-example
- key_count: 2
  name: Automation Hub App Inventory List Response Example
  slug: automation-hub-app-inventory-list-response-example
- key_count: 5
  name: Automation Hub Application Example
  slug: automation-hub-application-example
- key_count: 10
  name: Automation Hub Automation Example
  slug: automation-hub-automation-example
- key_count: 4
  name: Automation Hub Automation List Response Example
  slug: automation-hub-automation-list-response-example
- key_count: 3
  name: Automation Hub Benefit Data Example
  slug: automation-hub-benefit-data-example
- key_count: 4
  name: Automation Hub Collaborator Example
  slug: automation-hub-collaborator-example
- key_count: 4
  name: Automation Hub Create Automation Idea Request Example
  slug: automation-hub-create-automation-idea-request-example
- key_count: 3
  name: Automation Hub Edit User Request Example
  slug: automation-hub-edit-user-request-example
- key_count: 2
  name: Automation Hub Phase Count Example
  slug: automation-hub-phase-count-example
- key_count: 1
  name: Automation Hub Pipeline Data Example
  slug: automation-hub-pipeline-data-example
- key_count: 3
  name: Automation Hub Role Example
  slug: automation-hub-role-example
- key_count: 4
  name: Automation Hub Update Automation Request Example
  slug: automation-hub-update-automation-request-example
- key_count: 5
  name: Automation Hub User Example
  slug: automation-hub-user-example
- key_count: 2
  name: Automation Hub User List Response Example
  slug: automation-hub-user-list-response-example
- key_count: 5
  name: Data Service Entity Query Request Example
  slug: data-service-entity-query-request-example
- key_count: 3
  name: Data Service Entity Record Collection Example
  slug: data-service-entity-record-collection-example
- key_count: 5
  name: Data Service Entity Record Example
  slug: data-service-entity-record-example
- key_count: 0
  name: Data Service Entity Record Input Example
  slug: data-service-entity-record-input-example
- key_count: 3
  name: Data Service Filter Group Example
  slug: data-service-filter-group-example
- key_count: 2
  name: Data Service Order By Clause Example
  slug: data-service-order-by-clause-example
- key_count: 3
  name: Data Service Query Filter Example
  slug: data-service-query-filter-example
- key_count: 2
  name: Document Understanding Async Job Start Response Example
  slug: document-understanding-async-job-start-response-example
- key_count: 2
  name: Document Understanding Classification Request Example
  slug: document-understanding-classification-request-example
- key_count: 3
  name: Document Understanding Classification Result Example
  slug: document-understanding-classification-result-example
- key_count: 5
  name: Document Understanding Classification Result Item Example
  slug: document-understanding-classification-result-item-example
- key_count: 4
  name: Document Understanding Classifier Example
  slug: document-understanding-classifier-example
- key_count: 1
  name: Document Understanding Classifier Option Example
  slug: document-understanding-classifier-option-example
- key_count: 3
  name: Document Understanding Digitization Request Example
  slug: document-understanding-digitization-request-example
- key_count: 3
  name: Document Understanding Digitization Result Example
  slug: document-understanding-digitization-result-example
- key_count: 4
  name: Document Understanding Extracted Field Example
  slug: document-understanding-extracted-field-example
- key_count: 3
  name: Document Understanding Extraction Request Example
  slug: document-understanding-extraction-request-example
- key_count: 3
  name: Document Understanding Extraction Result Data Example
  slug: document-understanding-extraction-result-data-example
- key_count: 3
  name: Document Understanding Extraction Result Example
  slug: document-understanding-extraction-result-example
- key_count: 4
  name: Document Understanding Extractor Example
  slug: document-understanding-extractor-example
- key_count: 1
  name: Document Understanding Extractor Option Example
  slug: document-understanding-extractor-option-example
- key_count: 4
  name: Document Understanding Field Value Example
  slug: document-understanding-field-value-example
- key_count: 5
  name: Document Understanding Project Example
  slug: document-understanding-project-example
- key_count: 3
  name: Document Understanding Validation Request Example
  slug: document-understanding-validation-request-example
- key_count: 1
  name: Orchestrator Add Queue Item Request Example
  slug: orchestrator-add-queue-item-request-example
- key_count: 10
  name: Orchestrator Asset Example
  slug: orchestrator-asset-example
- key_count: 15
  name: Orchestrator Job Example
  slug: orchestrator-job-example
- key_count: 1
  name: Orchestrator O Data Alert Collection Example
  slug: orchestrator-o-data-alert-collection-example
- key_count: 1
  name: Orchestrator O Data Asset Collection Example
  slug: orchestrator-o-data-asset-collection-example
- key_count: 1
  name: Orchestrator O Data Folder Collection Example
  slug: orchestrator-o-data-folder-collection-example
- key_count: 3
  name: Orchestrator O Data Job Collection Example
  slug: orchestrator-o-data-job-collection-example
- key_count: 1
  name: Orchestrator O Data Machine Collection Example
  slug: orchestrator-o-data-machine-collection-example
- key_count: 1
  name: Orchestrator O Data Package Collection Example
  slug: orchestrator-o-data-package-collection-example
- key_count: 1
  name: Orchestrator O Data Process Collection Example
  slug: orchestrator-o-data-process-collection-example
- key_count: 1
  name: Orchestrator O Data Queue Definition Collection Example
  slug: orchestrator-o-data-queue-definition-collection-example
- key_count: 1
  name: Orchestrator O Data Queue Item Collection Example
  slug: orchestrator-o-data-queue-item-collection-example
- key_count: 1
  name: Orchestrator O Data Robot Collection Example
  slug: orchestrator-o-data-robot-collection-example
- key_count: 1
  name: Orchestrator O Data Role Collection Example
  slug: orchestrator-o-data-role-collection-example
- key_count: 1
  name: Orchestrator O Data Schedule Collection Example
  slug: orchestrator-o-data-schedule-collection-example
- key_count: 1
  name: Orchestrator O Data Storage Bucket Collection Example
  slug: orchestrator-o-data-storage-bucket-collection-example
- key_count: 1
  name: Orchestrator O Data User Collection Example
  slug: orchestrator-o-data-user-collection-example
- key_count: 1
  name: Orchestrator O Data Webhook Collection Example
  slug: orchestrator-o-data-webhook-collection-example
- key_count: 7
  name: Orchestrator Queue Definition Example
  slug: orchestrator-queue-definition-example
- key_count: 6
  name: Orchestrator Queue Item Data Example
  slug: orchestrator-queue-item-data-example
- key_count: 14
  name: Orchestrator Queue Item Example
  slug: orchestrator-queue-item-example
- key_count: 6
  name: Orchestrator Robot Ref Example
  slug: orchestrator-robot-ref-example
- key_count: 7
  name: Orchestrator Start Info Example
  slug: orchestrator-start-info-example
- key_count: 1
  name: Orchestrator Start Jobs Request Example
  slug: orchestrator-start-jobs-request-example
- key_count: 2
  name: Orchestrator Stop Job Request Example
  slug: orchestrator-stop-job-request-example
- key_count: 2
  name: Orchestrator Webhook Event Type Example
  slug: orchestrator-webhook-event-type-example
- key_count: 7
  name: Orchestrator Webhook Example
  slug: orchestrator-webhook-example
- key_count: 3
  name: Platform Management Audit Event Collection Example
  slug: platform-management-audit-event-collection-example
- key_count: 12
  name: Platform Management Audit Event Example
  slug: platform-management-audit-event-example
- key_count: 2
  name: Platform Management Audit Source Example
  slug: platform-management-audit-source-example
- key_count: 1
  name: Platform Management Audit Sources Example
  slug: platform-management-audit-sources-example
- key_count: 2
  name: Platform Management Client Info Example
  slug: platform-management-client-info-example
- key_count: 2
  name: Platform Management Create Group Request Example
  slug: platform-management-create-group-request-example
- key_count: 3
  name: Platform Management Create User Request Example
  slug: platform-management-create-user-request-example
- key_count: 4
  name: Platform Management Group Example
  slug: platform-management-group-example
- key_count: 2
  name: Platform Management Group License Allocation Example
  slug: platform-management-group-license-allocation-example
- key_count: 3
  name: Platform Management License Allocation Entry Example
  slug: platform-management-license-allocation-entry-example
- key_count: 1
  name: Platform Management Update Group License Allocation Request Example
  slug: platform-management-update-group-license-allocation-request-example
- key_count: 6
  name: Platform Management User Example
  slug: platform-management-user-example
- key_count: 2
  name: Test Manager Create Project Request Example
  slug: test-manager-create-project-request-example
- key_count: 3
  name: Test Manager Create Requirement Request Example
  slug: test-manager-create-requirement-request-example
- key_count: 3
  name: Test Manager Create Test Case Request Example
  slug: test-manager-create-test-case-request-example
- key_count: 2
  name: Test Manager Create Test Set Request Example
  slug: test-manager-create-test-set-request-example
- key_count: 7
  name: Test Manager Project Example
  slug: test-manager-project-example
- key_count: 4
  name: Test Manager Project List Response Example
  slug: test-manager-project-list-response-example
- key_count: 7
  name: Test Manager Requirement Example
  slug: test-manager-requirement-example
- key_count: 2
  name: Test Manager Requirement List Response Example
  slug: test-manager-requirement-list-response-example
- key_count: 7
  name: Test Manager Test Case Example
  slug: test-manager-test-case-example
- key_count: 2
  name: Test Manager Test Case List Response Example
  slug: test-manager-test-case-list-response-example
- key_count: 10
  name: Test Manager Test Execution Example
  slug: test-manager-test-execution-example
- key_count: 2
  name: Test Manager Test Execution List Response Example
  slug: test-manager-test-execution-list-response-example
- key_count: 5
  name: Test Manager Test Set Example
  slug: test-manager-test-set-example
- key_count: 2
  name: Test Manager Test Set List Response Example
  slug: test-manager-test-set-list-response-example
- key_count: 0
  name: UiPath Document Understanding Example
  slug: uipath-document-understanding-example
- key_count: 3
  name: UiPath Orchestrator Example
  slug: uipath-orchestrator-example
features:
- description: Automate repetitive tasks across any application using software robots with no-code, low-code, and coded automation options.
  name: Robotic Process Automation
- description: Integrate AI capabilities including document understanding, computer vision, and natural language processing into automation workflows.
  name: AI-Powered Automation
- description: Build and deploy intelligent agents using Python, LangGraph, or LlamaIndex frameworks on the UiPath Agent Cloud.
  name: Agentic Automation
- description: Extract structured data from unstructured documents using ML models for OCR, classification, and field extraction.
  name: Document Understanding
- description: Centrally manage and monitor automation robots, jobs, queues, schedules, and assets across the enterprise.
  name: Orchestration
- description: Discover and analyze business processes to identify automation opportunities and measure impact.
  name: Process Mining
- description: Create, manage, and execute automated tests for RPA and application testing with enterprise CI/CD integration.
  name: Test Automation
- description: Connect to 1,000+ applications and services through pre-built connectors for enterprise integration.
  name: Integration Service
finops:
- has_sources: true
  method: derived
  name: UiPath Finops
  primary_unit: 2,500 vus
  service_category: ''
  slug: uipath-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uipath.png
integrations:
- description: Automate CRM operations, data sync, and customer workflows with native Salesforce integration.
  name: Salesforce
- description: Connect with SAP ERP and S/4HANA for automated finance, HR, and supply chain processes.
  name: SAP
- description: Automate Office applications, SharePoint, Teams, and Azure services through Microsoft 365 integration.
  name: Microsoft 365
- description: Integrate with ServiceNow for ITSM automation, ticket management, and service catalog workflows.
  name: ServiceNow
- description: Connect with Workday HCM for HR automation, payroll processing, and workforce management.
  name: Workday
- description: Build and deploy AI agents using LangChain and LangGraph frameworks on the UiPath platform.
  name: LangChain and LangGraph
json_schemas:
- name: AddUserRequest
  property_count: 2
  slug: automation-hub-add-user-request
- name: AppInventoryListResponse
  property_count: 2
  slug: automation-hub-app-inventory-list-response
- name: Application
  property_count: 5
  slug: automation-hub-application
- name: AutomationListResponse
  property_count: 4
  slug: automation-hub-automation-list-response
- name: Automation
  property_count: 10
  slug: automation-hub-automation
- name: BenefitData
  property_count: 3
  slug: automation-hub-benefit-data
- name: Collaborator
  property_count: 4
  slug: automation-hub-collaborator
- name: CreateAutomationIdeaRequest
  property_count: 4
  slug: automation-hub-create-automation-idea-request
- name: EditUserRequest
  property_count: 3
  slug: automation-hub-edit-user-request
- name: PhaseCount
  property_count: 2
  slug: automation-hub-phase-count
- name: PipelineData
  property_count: 1
  slug: automation-hub-pipeline-data
- name: Role
  property_count: 3
  slug: automation-hub-role
- name: UpdateAutomationRequest
  property_count: 4
  slug: automation-hub-update-automation-request
- name: UserListResponse
  property_count: 2
  slug: automation-hub-user-list-response
- name: User
  property_count: 5
  slug: automation-hub-user
- name: EntityQueryRequest
  property_count: 5
  slug: data-service-entity-query-request
- name: EntityRecordCollection
  property_count: 3
  slug: data-service-entity-record-collection
- name: EntityRecordInput
  property_count: 0
  slug: data-service-entity-record-input
- name: EntityRecord
  property_count: 5
  slug: data-service-entity-record
- name: FilterGroup
  property_count: 3
  slug: data-service-filter-group
- name: OrderByClause
  property_count: 2
  slug: data-service-order-by-clause
- name: QueryFilter
  property_count: 3
  slug: data-service-query-filter
- name: AsyncJobStartResponse
  property_count: 2
  slug: document-understanding-async-job-start-response
- name: ClassificationRequest
  property_count: 2
  slug: document-understanding-classification-request
- name: ClassificationResultItem
  property_count: 5
  slug: document-understanding-classification-result-item
- name: ClassificationResult
  property_count: 3
  slug: document-understanding-classification-result
- name: ClassifierOption
  property_count: 1
  slug: document-understanding-classifier-option
- name: Classifier
  property_count: 4
  slug: document-understanding-classifier
- name: DigitizationRequest
  property_count: 3
  slug: document-understanding-digitization-request
- name: DigitizationResult
  property_count: 3
  slug: document-understanding-digitization-result
- name: ExtractedField
  property_count: 4
  slug: document-understanding-extracted-field
- name: ExtractionRequest
  property_count: 3
  slug: document-understanding-extraction-request
- name: ExtractionResultData
  property_count: 3
  slug: document-understanding-extraction-result-data
- name: ExtractionResult
  property_count: 3
  slug: document-understanding-extraction-result
- name: ExtractorOption
  property_count: 1
  slug: document-understanding-extractor-option
- name: Extractor
  property_count: 4
  slug: document-understanding-extractor
- name: FieldValue
  property_count: 4
  slug: document-understanding-field-value
- name: Project
  property_count: 5
  slug: document-understanding-project
- name: ValidationRequest
  property_count: 3
  slug: document-understanding-validation-request
- name: AddQueueItemRequest
  property_count: 1
  slug: orchestrator-add-queue-item-request
- name: Asset
  property_count: 10
  slug: orchestrator-asset
- name: Job
  property_count: 15
  slug: orchestrator-job
- name: ODataAlertCollection
  property_count: 1
  slug: orchestrator-o-data-alert-collection
- name: ODataAssetCollection
  property_count: 1
  slug: orchestrator-o-data-asset-collection
- name: ODataFolderCollection
  property_count: 1
  slug: orchestrator-o-data-folder-collection
- name: ODataJobCollection
  property_count: 3
  slug: orchestrator-o-data-job-collection
- name: ODataMachineCollection
  property_count: 1
  slug: orchestrator-o-data-machine-collection
- name: ODataPackageCollection
  property_count: 1
  slug: orchestrator-o-data-package-collection
- name: ODataProcessCollection
  property_count: 1
  slug: orchestrator-o-data-process-collection
- name: ODataQueueDefinitionCollection
  property_count: 1
  slug: orchestrator-o-data-queue-definition-collection
- name: ODataQueueItemCollection
  property_count: 1
  slug: orchestrator-o-data-queue-item-collection
- name: ODataRobotCollection
  property_count: 1
  slug: orchestrator-o-data-robot-collection
- name: ODataRoleCollection
  property_count: 1
  slug: orchestrator-o-data-role-collection
- name: ODataScheduleCollection
  property_count: 1
  slug: orchestrator-o-data-schedule-collection
- name: ODataStorageBucketCollection
  property_count: 1
  slug: orchestrator-o-data-storage-bucket-collection
- name: ODataUserCollection
  property_count: 1
  slug: orchestrator-o-data-user-collection
- name: ODataWebhookCollection
  property_count: 1
  slug: orchestrator-o-data-webhook-collection
- name: QueueDefinition
  property_count: 7
  slug: orchestrator-queue-definition
- name: QueueItemData
  property_count: 6
  slug: orchestrator-queue-item-data
- name: QueueItem
  property_count: 14
  slug: orchestrator-queue-item
- name: RobotRef
  property_count: 6
  slug: orchestrator-robot-ref
- name: StartInfo
  property_count: 7
  slug: orchestrator-start-info
- name: StartJobsRequest
  property_count: 1
  slug: orchestrator-start-jobs-request
- name: StopJobRequest
  property_count: 2
  slug: orchestrator-stop-job-request
- name: WebhookEventType
  property_count: 2
  slug: orchestrator-webhook-event-type
- name: Webhook
  property_count: 7
  slug: orchestrator-webhook
- name: AuditEventCollection
  property_count: 3
  slug: platform-management-audit-event-collection
- name: AuditEvent
  property_count: 12
  slug: platform-management-audit-event
- name: AuditSource
  property_count: 2
  slug: platform-management-audit-source
- name: AuditSources
  property_count: 1
  slug: platform-management-audit-sources
- name: ClientInfo
  property_count: 2
  slug: platform-management-client-info
- name: CreateGroupRequest
  property_count: 2
  slug: platform-management-create-group-request
- name: CreateUserRequest
  property_count: 3
  slug: platform-management-create-user-request
- name: GroupLicenseAllocation
  property_count: 2
  slug: platform-management-group-license-allocation
- name: Group
  property_count: 4
  slug: platform-management-group
- name: LicenseAllocationEntry
  property_count: 3
  slug: platform-management-license-allocation-entry
- name: UpdateGroupLicenseAllocationRequest
  property_count: 1
  slug: platform-management-update-group-license-allocation-request
- name: User
  property_count: 6
  slug: platform-management-user
- name: CreateProjectRequest
  property_count: 2
  slug: test-manager-create-project-request
- name: CreateRequirementRequest
  property_count: 3
  slug: test-manager-create-requirement-request
- name: CreateTestCaseRequest
  property_count: 3
  slug: test-manager-create-test-case-request
- name: CreateTestSetRequest
  property_count: 2
  slug: test-manager-create-test-set-request
- name: ProjectListResponse
  property_count: 4
  slug: test-manager-project-list-response
- name: Project
  property_count: 7
  slug: test-manager-project
- name: RequirementListResponse
  property_count: 2
  slug: test-manager-requirement-list-response
- name: Requirement
  property_count: 7
  slug: test-manager-requirement
- name: TestCaseListResponse
  property_count: 2
  slug: test-manager-test-case-list-response
- name: TestCase
  property_count: 7
  slug: test-manager-test-case
- name: TestExecutionListResponse
  property_count: 2
  slug: test-manager-test-execution-list-response
- name: TestExecution
  property_count: 10
  slug: test-manager-test-execution
- name: TestSetListResponse
  property_count: 2
  slug: test-manager-test-set-list-response
- name: TestSet
  property_count: 5
  slug: test-manager-test-set
- name: CreateUserCommand
  property_count: 15
  slug: uipath-create-user-command
- name: UiPath Document Understanding Entities
  property_count: 0
  slug: uipath-document-understanding
- name: GroupDto
  property_count: 7
  slug: uipath-group-dto
- name: JobDto
  property_count: 58
  slug: uipath-job-dto
- name: UiPath Orchestrator Entities
  property_count: 3
  slug: uipath-orchestrator
- name: ProcessScheduleDto
  property_count: 50
  slug: uipath-process-schedule-dto
- name: QueueItemDto
  property_count: 45
  slug: uipath-queue-item-dto
- name: RobotAccountDto
  property_count: 6
  slug: uipath-robot-account-dto
- name: RobotDto
  property_count: 25
  slug: uipath-robot-dto
- name: TaskFormDto
  property_count: 38
  slug: uipath-task-form-dto
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Discovery.GetClassifierDetailsResponse
  property_count: 11
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-discovery-get-classifier-details-response
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Discovery.GetDocumentTypeDetailsResponse
  property_count: 8
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-discovery-get-document-type-details-response
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Discovery.GetExtractorDetailsResponse
  property_count: 14
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-discovery-get-extractor-details-response
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Discovery.GetProjectDetailsResponse
  property_count: 10
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-discovery-get-project-details-response
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Validation.StartClassificationValidationTaskRequest
  property_count: 9
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-validation-start-classification-validation-task-request
- name: UiPath.DocumentUnderstanding.Framework.Api.Controllers.Model.Validation.StartExtractionValidationTaskRequest
  property_count: 11
  slug: uipath-ui-path-document-understanding-framework-api-controllers-model-validation-start-extraction-validation-task-request
- name: UpdateRobotAccountCommand
  property_count: 4
  slug: uipath-update-robot-account-command
- name: UpdateUserCommand
  property_count: 12
  slug: uipath-update-user-command
- name: UserDto
  property_count: 44
  slug: uipath-user-dto
json_structures:
- name: Automation Hub Add User Request Structure
  property_count: 2
  slug: automation-hub-add-user-request-structure
- name: Automation Hub App Inventory List Response Structure
  property_count: 2
  slug: automation-hub-app-inventory-list-response-structure
- name: Automation Hub Application Structure
  property_count: 5
  slug: automation-hub-application-structure
- name: Automation Hub Automation List Response Structure
  property_count: 4
  slug: automation-hub-automation-list-response-structure
- name: Automation Hub Automation Structure
  property_count: 10
  slug: automation-hub-automation-structure
- name: Automation Hub Benefit Data Structure
  property_count: 3
  slug: automation-hub-benefit-data-structure
- name: Automation Hub Collaborator Structure
  property_count: 4
  slug: automation-hub-collaborator-structure
- name: Automation Hub Create Automation Idea Request Structure
  property_count: 4
  slug: automation-hub-create-automation-idea-request-structure
- name: Automation Hub Edit User Request Structure
  property_count: 3
  slug: automation-hub-edit-user-request-structure
- name: Automation Hub Phase Count Structure
  property_count: 2
  slug: automation-hub-phase-count-structure
- name: Automation Hub Pipeline Data Structure
  property_count: 1
  slug: automation-hub-pipeline-data-structure
- name: Automation Hub Role Structure
  property_count: 3
  slug: automation-hub-role-structure
- name: Automation Hub Update Automation Request Structure
  property_count: 4
  slug: automation-hub-update-automation-request-structure
- name: Automation Hub User List Response Structure
  property_count: 2
  slug: automation-hub-user-list-response-structure
- name: Automation Hub User Structure
  property_count: 5
  slug: automation-hub-user-structure
- name: Data Service Entity Query Request Structure
  property_count: 5
  slug: data-service-entity-query-request-structure
- name: Data Service Entity Record Collection Structure
  property_count: 3
  slug: data-service-entity-record-collection-structure
- name: Data Service Entity Record Input Structure
  property_count: 0
  slug: data-service-entity-record-input-structure
- name: Data Service Entity Record Structure
  property_count: 5
  slug: data-service-entity-record-structure
- name: Data Service Filter Group Structure
  property_count: 3
  slug: data-service-filter-group-structure
- name: Data Service Order By Clause Structure
  property_count: 2
  slug: data-service-order-by-clause-structure
- name: Data Service Query Filter Structure
  property_count: 3
  slug: data-service-query-filter-structure
- name: Document Understanding Async Job Start Response Structure
  property_count: 2
  slug: document-understanding-async-job-start-response-structure
- name: Document Understanding Classification Request Structure
  property_count: 2
  slug: document-understanding-classification-request-structure
- name: Document Understanding Classification Result Item Structure
  property_count: 5
  slug: document-understanding-classification-result-item-structure
- name: Document Understanding Classification Result Structure
  property_count: 3
  slug: document-understanding-classification-result-structure
- name: Document Understanding Classifier Option Structure
  property_count: 1
  slug: document-understanding-classifier-option-structure
- name: Document Understanding Classifier Structure
  property_count: 4
  slug: document-understanding-classifier-structure
- name: Document Understanding Digitization Request Structure
  property_count: 3
  slug: document-understanding-digitization-request-structure
- name: Document Understanding Digitization Result Structure
  property_count: 3
  slug: document-understanding-digitization-result-structure
- name: Document Understanding Extracted Field Structure
  property_count: 4
  slug: document-understanding-extracted-field-structure
- name: Document Understanding Extraction Request Structure
  property_count: 3
  slug: document-understanding-extraction-request-structure
- name: Document Understanding Extraction Result Data Structure
  property_count: 3
  slug: document-understanding-extraction-result-data-structure
- name: Document Understanding Extraction Result Structure
  property_count: 3
  slug: document-understanding-extraction-result-structure
- name: Document Understanding Extractor Option Structure
  property_count: 1
  slug: document-understanding-extractor-option-structure
- name: Document Understanding Extractor Structure
  property_count: 4
  slug: document-understanding-extractor-structure
- name: Document Understanding Field Value Structure
  property_count: 4
  slug: document-understanding-field-value-structure
- name: Document Understanding Project Structure
  property_count: 5
  slug: document-understanding-project-structure
- name: Document Understanding Validation Request Structure
  property_count: 3
  slug: document-understanding-validation-request-structure
- name: Orchestrator Add Queue Item Request Structure
  property_count: 1
  slug: orchestrator-add-queue-item-request-structure
- name: Orchestrator Asset Structure
  property_count: 10
  slug: orchestrator-asset-structure
- name: Orchestrator Job Structure
  property_count: 15
  slug: orchestrator-job-structure
- name: Orchestrator O Data Alert Collection Structure
  property_count: 1
  slug: orchestrator-o-data-alert-collection-structure
- name: Orchestrator O Data Asset Collection Structure
  property_count: 1
  slug: orchestrator-o-data-asset-collection-structure
- name: Orchestrator O Data Folder Collection Structure
  property_count: 1
  slug: orchestrator-o-data-folder-collection-structure
- name: Orchestrator O Data Job Collection Structure
  property_count: 3
  slug: orchestrator-o-data-job-collection-structure
- name: Orchestrator O Data Machine Collection Structure
  property_count: 1
  slug: orchestrator-o-data-machine-collection-structure
- name: Orchestrator O Data Package Collection Structure
  property_count: 1
  slug: orchestrator-o-data-package-collection-structure
- name: Orchestrator O Data Process Collection Structure
  property_count: 1
  slug: orchestrator-o-data-process-collection-structure
- name: Orchestrator O Data Queue Definition Collection Structure
  property_count: 1
  slug: orchestrator-o-data-queue-definition-collection-structure
- name: Orchestrator O Data Queue Item Collection Structure
  property_count: 1
  slug: orchestrator-o-data-queue-item-collection-structure
- name: Orchestrator O Data Robot Collection Structure
  property_count: 1
  slug: orchestrator-o-data-robot-collection-structure
- name: Orchestrator O Data Role Collection Structure
  property_count: 1
  slug: orchestrator-o-data-role-collection-structure
- name: Orchestrator O Data Schedule Collection Structure
  property_count: 1
  slug: orchestrator-o-data-schedule-collection-structure
- name: Orchestrator O Data Storage Bucket Collection Structure
  property_count: 1
  slug: orchestrator-o-data-storage-bucket-collection-structure
- name: Orchestrator O Data User Collection Structure
  property_count: 1
  slug: orchestrator-o-data-user-collection-structure
- name: Orchestrator O Data Webhook Collection Structure
  property_count: 1
  slug: orchestrator-o-data-webhook-collection-structure
- name: Orchestrator Queue Definition Structure
  property_count: 7
  slug: orchestrator-queue-definition-structure
- name: Orchestrator Queue Item Data Structure
  property_count: 6
  slug: orchestrator-queue-item-data-structure
- name: Orchestrator Queue Item Structure
  property_count: 14
  slug: orchestrator-queue-item-structure
- name: Orchestrator Robot Ref Structure
  property_count: 6
  slug: orchestrator-robot-ref-structure
- name: Orchestrator Start Info Structure
  property_count: 7
  slug: orchestrator-start-info-structure
- name: Orchestrator Start Jobs Request Structure
  property_count: 1
  slug: orchestrator-start-jobs-request-structure
- name: Orchestrator Stop Job Request Structure
  property_count: 2
  slug: orchestrator-stop-job-request-structure
- name: Orchestrator Webhook Event Type Structure
  property_count: 2
  slug: orchestrator-webhook-event-type-structure
- name: Orchestrator Webhook Structure
  property_count: 7
  slug: orchestrator-webhook-structure
- name: Platform Management Audit Event Collection Structure
  property_count: 3
  slug: platform-management-audit-event-collection-structure
- name: Platform Management Audit Event Structure
  property_count: 12
  slug: platform-management-audit-event-structure
- name: Platform Management Audit Source Structure
  property_count: 2
  slug: platform-management-audit-source-structure
- name: Platform Management Audit Sources Structure
  property_count: 1
  slug: platform-management-audit-sources-structure
- name: Platform Management Client Info Structure
  property_count: 2
  slug: platform-management-client-info-structure
- name: Platform Management Create Group Request Structure
  property_count: 2
  slug: platform-management-create-group-request-structure
- name: Platform Management Create User Request Structure
  property_count: 3
  slug: platform-management-create-user-request-structure
- name: Platform Management Group License Allocation Structure
  property_count: 2
  slug: platform-management-group-license-allocation-structure
- name: Platform Management Group Structure
  property_count: 4
  slug: platform-management-group-structure
- name: Platform Management License Allocation Entry Structure
  property_count: 3
  slug: platform-management-license-allocation-entry-structure
- name: Platform Management Update Group License Allocation Request Structure
  property_count: 1
  slug: platform-management-update-group-license-allocation-request-structure
- name: Platform Management User Structure
  property_count: 6
  slug: platform-management-user-structure
- name: Test Manager Create Project Request Structure
  property_count: 2
  slug: test-manager-create-project-request-structure
- name: Test Manager Create Requirement Request Structure
  property_count: 3
  slug: test-manager-create-requirement-request-structure
- name: Test Manager Create Test Case Request Structure
  property_count: 3
  slug: test-manager-create-test-case-request-structure
- name: Test Manager Create Test Set Request Structure
  property_count: 2
  slug: test-manager-create-test-set-request-structure
- name: Test Manager Project List Response Structure
  property_count: 4
  slug: test-manager-project-list-response-structure
- name: Test Manager Project Structure
  property_count: 7
  slug: test-manager-project-structure
- name: Test Manager Requirement List Response Structure
  property_count: 2
  slug: test-manager-requirement-list-response-structure
- name: Test Manager Requirement Structure
  property_count: 7
  slug: test-manager-requirement-structure
- name: Test Manager Test Case List Response Structure
  property_count: 2
  slug: test-manager-test-case-list-response-structure
- name: Test Manager Test Case Structure
  property_count: 7
  slug: test-manager-test-case-structure
- name: Test Manager Test Execution List Response Structure
  property_count: 2
  slug: test-manager-test-execution-list-response-structure
- name: Test Manager Test Execution Structure
  property_count: 10
  slug: test-manager-test-execution-structure
- name: Test Manager Test Set List Response Structure
  property_count: 2
  slug: test-manager-test-set-list-response-structure
- name: Test Manager Test Set Structure
  property_count: 5
  slug: test-manager-test-set-structure
- name: UiPath Document Understanding Structure
  property_count: 0
  slug: uipath-document-understanding-structure
- name: UiPath Orchestrator Structure
  property_count: 3
  slug: uipath-orchestrator-structure
jsonld:
- class_count: 18
  name: Uipath Automation Hub Context
  property_count: 24
  slug: uipath-automation-hub-context
- class_count: 0
  name: Uipath Context
  property_count: 15
  slug: uipath-context
- class_count: 7
  name: Uipath Data Service Context
  property_count: 19
  slug: uipath-data-service-context
- class_count: 19
  name: Uipath Document Understanding Context
  property_count: 35
  slug: uipath-document-understanding-context
- class_count: 2
  name: Uipath General Context
  property_count: 3
  slug: uipath-general-context
- class_count: 27
  name: Uipath Orchestrator Context
  property_count: 77
  slug: uipath-orchestrator-context
- class_count: 14
  name: Uipath Platform Management Context
  property_count: 29
  slug: uipath-platform-management-context
- class_count: 16
  name: Uipath Test Manager Context
  property_count: 26
  slug: uipath-test-manager-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: UiPath
nav: Providers
network: true
overview: 'UiPath publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Alerts API, AppInventory API, Assets API, and 29 more. Tagged areas include Automation, RPA, Artificial Intelligence, Document Processing, and Enterprise Automation.


  The UiPath catalog on APIs.io includes 1 event-driven AsyncAPI specification, 8 JSON-LD contexts, and 4 Spectral governance rulesets.


  UiPath''s developer surface includes authentication, documentation, developer portal, engineering blog, pricing, support, academy / training, and 58 more developer resources.'
plans:
- name: UiPath Plans Pricing
  plan_count: 10
  slug: uipath-plans-pricing
- name: UiPath Price Estimates
  plan_count: 0
  slug: uipath-price-estimates
random_paper: 11
rate_limits:
- limit_count: 5
  name: UiPath Rate Limits
  slug: uipath-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: UiPath — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: uipath-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: UiPath — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: uipath-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: UiPath API Rules
  rule_count: 71
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 26
  slug: uipath-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: UiPath API Rules
  rule_count: 45
  severity_counts:
    error: 15
    hint: 0
    info: 6
    warn: 24
  slug: uipath-spectral-rules
scopes:
- name: UiPath Scopes
  scope_count: 13
  slug: uipath-scopes
  summary_line: 13 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.3
      facet: regulatory
      mean: 15.1
      score: 43.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 65.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.64
  coverage:
    artifact_dirs: 49
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.3
  facets:
    access_clarity: 83.0
    contract_governance: 45.5
    contract_quality: 80.0
    developer_ergonomics: 51.7
    discoverability: 86.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/uipath/uipath-2026-06-20T200001.png
security:
- kind: authentication
  name: UiPath Authentication
  slug: uipath-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: UiPath Domain Security
  slug: uipath-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UiPath Vulnerability Disclosure
  slug: uipath-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: UiPath Trust Center
  slug: uipath-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA
skill_count: 40
skills:
- name: uipath-admin
  slug: uipath-admin-2
- name: uipath-admin
  slug: uipath-admin
- name: uipath-agents
  slug: uipath-agents-2
- name: uipath-agents
  slug: uipath-agents
- name: uipath-api-workflow
  slug: uipath-api-workflow-2
- name: uipath-api-workflow
  slug: uipath-api-workflow
- name: uipath-coded-apps
  slug: uipath-coded-apps-2
- name: uipath-coded-apps
  slug: uipath-coded-apps
- name: uipath-data-fabric
  slug: uipath-data-fabric-2
- name: uipath-data-fabric
  slug: uipath-data-fabric
- name: uipath-feedback
  slug: uipath-feedback-2
- name: uipath-feedback
  slug: uipath-feedback
- name: uipath-governance
  slug: uipath-governance-2
- name: uipath-governance
  slug: uipath-governance
- name: uipath-human-in-the-loop
  slug: uipath-human-in-the-loop-2
- name: uipath-human-in-the-loop
  slug: uipath-human-in-the-loop
- name: uipath-ixp
  slug: uipath-ixp-2
- name: uipath-ixp
  slug: uipath-ixp
- name: uipath-maestro-bpmn
  slug: uipath-maestro-bpmn-2
- name: uipath-maestro-bpmn
  slug: uipath-maestro-bpmn
- name: uipath-maestro-case
  slug: uipath-maestro-case-2
- name: uipath-maestro-case
  slug: uipath-maestro-case
- name: uipath-maestro-flow
  slug: uipath-maestro-flow-2
- name: uipath-maestro-flow
  slug: uipath-maestro-flow
slug: uipath
solutions:
- description: Entry-level cloud automation for individuals and small teams with basic RPA and limited scale.
  name: Automation Cloud Basic
- description: Professional automation platform for businesses with unlimited users, robots, and enterprise data extraction.
  name: Automation Cloud Standard
- description: Strategic enterprise automation with full infrastructure control, BYOK, multi-region deployment, and advanced AI capabilities.
  name: Automation Cloud Enterprise
- description: FedRAMP Moderate authorized automation solution for U.S. government and public sector organizations.
  name: Automation Cloud Public Sector
tags:
- Automation
- RPA
- Artificial Intelligence
- Document Processing
- Enterprise Automation
- Orchestration
- Testing
- Workflow Automation
use_cases:
- description: Automate invoice processing, accounts payable/receivable, financial reporting, and compliance workflows.
  name: Finance and Accounting Automation
- description: Streamline employee onboarding, offboarding, payroll processing, and HR data management across systems.
  name: HR Onboarding Automation
- description: Automate customer inquiry routing, case management, data lookup, and response generation.
  name: Customer Service Automation
- description: Automate IT service desk tickets, provisioning, monitoring alerts, and infrastructure management tasks.
  name: IT Process Automation
- description: Automate patient data management, claims processing, prior authorization, and regulatory reporting.
  name: Healthcare Administration
- description: Automate procurement, order management, inventory tracking, and logistics workflows.
  name: Supply Chain Automation
website: https://www.uipath.com
---
