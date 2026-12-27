---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 952
  human_in_the_loop: 14
  name: Collate Agentic Access
  operation_count: 1867
  slug: collate-agentic-access
  summary_line: 1867 operations · 952 acting · 14 human-in-the-loop
api_count: 2
apis:
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Lightweight activity notifications for dashboards and feeds.
  name: Collate Activity Stream API
  phrasing_intents:
  - id: addReactionToActivity
    intent: React to an activity event
    question: How do I add an emoji reaction to an activity event?
  - id: removeReactionFromActivity
    intent: Remove a reaction from an activity
    question: How do I take back an emoji reaction on an activity?
  - id: getActivityByEntityLink
    intent: Get activity for an entity by link
    question: What activity has happened on a record referenced by an entity link?
  - id: getActivityCount
    intent: Count activity events in a period
    question: How many activity events happened in the last 30 days?
  - id: getEntityActivityByFqn
    intent: Get an entity's recent activity by its name
    question: What has changed lately on a table or dashboard that I can name by its fully qualified name?
  - id: getEntityActivityById
    intent: Get an entity's recent activity by its UUID
    question: What has happened to an entity when all I have is its UUID?
  - id: getFollowingActivityFeed
    intent: Get activity for followed entities
    question: What activity is happening on the entities I follow?
  - id: getMyActivityFeed
    intent: Get my personalized activity feed
    question: What activity has happened on records I own or my team owns?
  phrasing_ops: 14
  slug: collate-activity-stream-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Agent Executions` are time-series records of AI agent execution runs, capturing observability metrics, governance checks, and performance data.'
  name: Collate Agent Executions API
  phrasing_intents:
  - id: listAgentExecutions
    intent: List agent executions
    question: How do I see the execution history of an AI agent?
  - id: createAgentExecution
    intent: Record an agent execution
    question: How do I log a new agent execution with its input and output?
  - id: getAgentExecutionByID
    intent: Get an agent execution
    question: How do I fetch one agent execution by its ID?
  - id: deleteAgentExecution
    intent: Delete an agent execution
    question: How do I permanently delete an agent execution?
  - id: deleteAgentExecutionData
    intent: Delete an agent's execution data at a timestamp
    question: How do I clear an agent's execution data for a single timestamp?
  phrasing_ops: 5
  slug: collate-agent-executions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`AI Applications` are autonomous software entities that use LLM models to perform tasks, make decisions, and interact with data sources.'
  name: Collate AI Applications API
  phrasing_intents:
  - id: addFollower
    intent: Follow an AI application
    question: How do I follow an AI application so I get updates?
  - id: listAIApplications
    intent: List AI applications
    question: What AI applications exist in my account?
  - id: createOrUpdateAIApplication
    intent: Create or update an AI application
    question: How do I create an AI application with a primary model and prompt templates?
  - id: createAIApplication
    intent: Create an AI application
    question: How do I create a new AI application from scratch?
  - id: getAIApplicationByFQN
    intent: Get an AI application by fully qualified name
    question: How do I look up an AI application by its fully qualified name?
  - id: deleteAIApplicationByFQN
    intent: Delete an AI application by fully qualified name
    question: How do I delete an AI application using its fully qualified name?
  - id: patchAIApplication
    intent: Update an AI application by name
    question: How do I update an AI application's configuration using a JSON patch by its FQN?
  - id: getAIApplicationByID
    intent: Get an AI application
    question: What are the details of a specific AI application?
  phrasing_ops: 18
  slug: collate-ai-applications-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Auto-generated audit packs (JSON/PDF evidence bundles) for AI governance. Submitted asynchronously and consumed by auditors and regulators.
  name: Collate AI Audit Reports API
  phrasing_intents:
  - id: cancelAuditReport
    intent: Cancel a queued or running audit report
    question: How do I stop an audit report that is still running?
  - id: listAuditReports
    intent: List audit reports
    question: Which data privacy audit reports have I run?
  - id: createOrUpdateAuditReport
    intent: Create or update an audit report
    question: How do I create a new audit report for a data product?
  - id: createAuditReport
    intent: Submit a new audit pack job
    question: How do I kick off a fresh audit pack for a data product?
  - id: getAuditReportById
    intent: Get an audit report by id
    question: What is the status of a specific audit report?
  - id: deleteAuditReport
    intent: Delete an audit report
    question: How do I delete an audit report I no longer need?
  - id: patchAuditReport
    intent: Update an audit report
    question: How do I change the reviewers on an existing audit report?
  - id: getEntityAiContextById_4
    intent: Get an audit report's AI context by id
    question: What business knowledge and lineage does an audit report's entity have?
  phrasing_ops: 11
  slug: collate-ai-audit-reports-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: 'Question-anchored AI context discovery: semantically search the company-knowledge layer (glossary terms, metrics, articles) and route each hit to the candidate data assets it points to. Asset-anchored'
  name: Collate AI Context API
  phrasing_intents:
  - id: getAttachedKnowledgeBatch
    intent: Get knowledge attached to a batch of assets
    question: Which glossary terms, metrics and articles are attached to a batch of assets?
  - id: findAiContext
    intent: Find company knowledge for a question
    question: What does the company know about a given question?
  phrasing_ops: 2
  slug: collate-ai-context-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Controls within an AI Governance Framework (e.g. EU AI Act Article 10).
  name: Collate AI Framework Controls API
  phrasing_intents:
  - id: listAIFrameworkControls
    intent: List AI framework controls
    question: Which AI framework controls are defined in my Collate AI Framework?
  - id: createOrUpdateAIFrameworkControl
    intent: Create or update a framework control
    question: How do I create a new AI framework control?
  - id: createAIFrameworkControl
    intent: Create an AI framework control
    question: How do I register a brand-new AI framework control with owners, reviewers and evidence requirements?
  - id: getAIFrameworkControlById
    intent: Get a framework control by id
    question: What is the definition of a framework control?
  - id: deleteAIFrameworkControl
    intent: Delete a framework control
    question: How do I delete an AI framework control?
  - id: patchAIFrameworkControl
    intent: Update a framework control
    question: How do I change the owners of an existing framework control?
  - id: getEntityAiContextById_1
    intent: Get an AI context profile for a control
    question: What business knowledge is attached to a framework control?
  - id: getEntityAiContextByName_1
    intent: Get an entity's AI context by FQN
    question: Can I get an LLM-ready context profile for an entity by name?
  phrasing_ops: 10
  slug: collate-ai-framework-controls-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: 'Cross-asset AI governance endpoints: intake checks, submitForReview, approve, reject, shadow triage.'
  name: Collate AI Governance API
  phrasing_intents:
  - id: approveAIAsset
    intent: Approve a pending AI asset
    question: How do I approve an AI asset that is still pending approval?
  - id: shadowBulkTriage
    intent: Register or dismiss Shadow AI detections
    question: How do I bulk register Shadow AI detections as pending approval?
  - id: getAIGovernanceActivity
    intent: Read the AI governance activity feed
    question: What governance events have happened across the AI estate recently?
  - id: getAIGovernanceDashboard
    intent: Get the AI governance dashboard
    question: What are the estate stats, risk matrix counts and framework readiness for AI governance?
  - id: getIntakeChecksByFqn
    intent: Check intake requirements for an AI asset
    question: Have all the intake checks passed for an AI asset?
  - id: getPolicyStatus
    intent: Evaluate governance policies on an AI asset
    question: Is an AI asset breaching any of its governance policies?
  - id: getPolicyViolations
    intent: List recent breaches of a governance policy
    question: Which AI assets have recently breached a particular governance policy?
  - id: rejectAIAsset
    intent: Reject a pending AI asset
    question: How do I reject an AI asset that is still pending approval?
  phrasing_ops: 9
  slug: collate-ai-governance-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Workspace-level AI governance frameworks (EU AI Act, NIST AI RMF, ISO/IEC 42001, custom). Enabled frameworks drive per-asset compliance assessments.
  name: Collate AI Governance Frameworks API
  slug: collate-ai-governance-frameworks-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`AI Governance Policies` define rules, compliance requirements, bias thresholds, and control measures for AI agents and models.'
  name: Collate AI Governance Policies API
  slug: collate-ai-governance-policies-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Time-bound notifications for data assets
  name: Collate Announcements API
  phrasing_intents:
  - id: listAnnouncements
    intent: List announcements
    question: Which product announcements are currently active?
  - id: createOrUpdateAnnouncement
    intent: Create or update an announcement
    question: How do I create an announcement that starts and ends at a set time?
  - id: createAnnouncement
    intent: Create a new announcement
    question: How do I create a brand-new announcement?
  - id: getAnnouncementById
    intent: Get an announcement by ID
    question: How do I fetch one announcement by its ID?
  - id: deleteAnnouncement
    intent: Delete an announcement
    question: How do I delete an announcement?
  - id: patchAnnouncement
    intent: Update an announcement
    question: How do I change the owners of an existing announcement?
  - id: getEntityAiContextById_36
    intent: Get an entity's AI knowledge context
    question: How does an LLM get the business knowledge attached to an entity?
  - id: getEntityAiContextByName_36
    intent: Get an entity's AI context by FQN
    question: How do I get AI context for an entity when I only know its fully qualified name?
  phrasing_ops: 13
  slug: collate-announcements-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `API Collection` is an optional way of grouping API Endpoints that belong to a API Service.
  name: Collate API Collections API
  phrasing_intents:
  - id: bulkCreateOrUpdateAPICollections
    intent: Create or update many API collections at once
    question: Can I bulk create or update API collections in one call?
  - id: listAPICollections
    intent: List API collections
    question: Which API collections exist in my service?
  - id: createOrUpdateAPICollection
    intent: Create or update an API collection
    question: How do I create an API collection that already exists?
  - id: createAPICollection
    intent: Create an API collection
    question: How do I create a new API collection under a service?
  - id: getAPICollectionByFQN
    intent: Get an API collection by fully qualified name
    question: How do I look up an API collection by its fully qualified name?
  - id: deleteAPICollectionByFQN
    intent: Delete an API collection by fully qualified name
    question: How do I delete an API collection using its fully qualified name?
  - id: patchAPICollection
    intent: Update an API collection by name
    question: How do I patch an API collection using its fully qualified name?
  - id: getAPICollectionByID
    intent: Get an API collection by its id
    question: What are the details of the API collection with a given internal id?
  phrasing_ops: 19
  slug: collate-api-collections-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `API Endpoint` is a specific endpoint of an API that is part of an API Collection..
  name: Collate API Endpoint API
  slug: collate-api-endpoint-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related `API Service` entities, such as REST or MicroService.
  name: Collate API Services API
  slug: collate-api-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Apps marketplace holds to application available for Open-metadata
  name: Collate Apps API
  phrasing_intents:
  - id: listApplications
    intent: List applications in the marketplace
    question: Which applications are available in the Collate marketplace?
  - id: createOrUpdateApp
    intent: Create or update a marketplace application
    question: How do I register a new application in the marketplace?
  - id: createApplication
    intent: Create a new application
    question: How do I add a brand-new application to the marketplace?
  - id: getAppByName
    intent: Get an application by name
    question: What are the details of an application when I know its name?
  - id: deleteAppByName
    intent: Delete an application by name
    question: How do I remove an application from the marketplace by name?
  - id: get
    intent: Get an app by id
    question: How do I look up an app in the marketplace by its id?
  - id: deleteApp
    intent: Delete an application by ID
    question: How do I delete an application from the marketplace by ID?
  - id: patchApplication_1
    intent: Update an application by ID
    question: How do I change an existing application's configuration by its ID?
  phrasing_ops: 43
  slug: collate-apps-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to uploading attachments.
  name: Collate Attachments API
  phrasing_intents:
  - id: getAssetById
    intent: Get an attachment
    question: Can I fetch an uploaded attachment by its ID?
  - id: deleteAttachment
    intent: Delete an attachment
    question: How do I remove an attachment?
  - id: downloadAsset
    intent: Download an attachment
    question: Can I download an attachment as a file?
  - id: listAttachmentsByFqn
    intent: List attachments by entity
    question: Which attachments are attached to a given entity?
  - id: uploadAttachment
    intent: Upload an attachment
    question: How do I attach a file to an entity?
  phrasing_ops: 5
  slug: collate-attachments-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for listing user initiated change events persisted for auditing
  name: Collate Audit Logs API
  phrasing_intents:
  - id: downloadAuditExportResult
    intent: Download a completed audit log export
    question: How do I download the file from an audit log export that finished?
  - id: exportAuditLogs
    intent: Export audit log events as CSV
    question: How do I export audit log events to a CSV file?
  - id: getAuditExportJob
    intent: Check an audit log export job
    question: Has my audit log export finished yet?
  - id: listAuditLogs
    intent: List audit log events
    question: Who changed what in my data recently?
  phrasing_ops: 4
  slug: collate-audit-logs-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Bot` automates tasks, such as ingesting metadata, and running data quality It performs this task as a special user in the system.
  name: Collate Bots API
  phrasing_intents:
  - id: listBots
    intent: List bots
    question: Which bots are registered in Collate?
  - id: createOrUpdateBot
    intent: Create or update a bot
    question: How do I create a bot that already exists, so it gets updated?
  - id: createBot
    intent: Create a bot
    question: How do I create a new bot from scratch?
  - id: getBotByFQN
    intent: Get a bot by name
    question: How do I look up a bot using its fully qualified name?
  - id: deleteBotByFQN
    intent: Delete a bot by name
    question: How do I delete a bot using its fully qualified name?
  - id: getBotByID
    intent: Get a bot by ID
    question: What details are stored on a bot object?
  - id: deleteBot
    intent: Delete a bot by its ID
    question: How do I remove a bot from Collate when I have its ID?
  - id: patchBot_1
    intent: Update a bot by ID
    question: How do I change a bot's description using a JSON patch by ID?
  phrasing_ops: 16
  slug: collate-bots-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs to retrieve change summary metadata for entities. Change summary tracks who changed each field, the source of the change (e.g., Suggested for AI-generated, Manual for user edits), and when the ch
  name: Collate Change Summary API
  phrasing_intents:
  - id: getChangeSummaryByFqn
    intent: Get a change summary by fully qualified name
    question: Who changed each field of a table or topic, and when, by its fully qualified name?
  - id: getChangeSummaryById
    intent: Get the change history for an entity
    question: Who changed each column of a table and when?
  phrasing_ops: 2
  slug: collate-changesummary-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Chart` are computed from data presents data visually and can be part of `Dashboards`.
  name: Collate Charts API
  phrasing_intents:
  - id: addFollowerToChart
    intent: Follow a chart
    question: How do I follow a chart so I get updates?
  - id: bulkCreateOrUpdateCharts
    intent: Create or update charts in bulk
    question: Can I create or update many charts in one request?
  - id: listCharts
    intent: List charts
    question: Which charts exist in a service?
  - id: createOrUpdateChart
    intent: Create or update a chart
    question: How do I create a chart that already exists, or update it if it does?
  - id: createChart
    intent: Create a chart under a service
    question: How do I create a new chart under an existing service?
  - id: getChartByFQN
    intent: Get a chart by fully qualified name
    question: How do I look up a chart by its fully qualified name?
  - id: deleteChartByFQN
    intent: Delete a chart by fully qualified name
    question: How do I delete a chart using its fully qualified name?
  - id: patchChart
    intent: Update a chart by fully qualified name
    question: How do I update a chart using its fully qualified name?
  phrasing_ops: 21
  slug: collate-charts-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: These APIs are related to `Classification` and `Tags`. A `Classification` entity contains hierarchical terms called `Tags` used for categorizing and classifying data assets and other entities.
  name: Collate Classifications API
  slug: collate-classifications-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Columns represent individual data fields within tables and dashboard data models. This API provides operations to update column metadata such as tags, glossary terms, descriptions, and other propertie
  name: Collate Columns API
  phrasing_intents:
  - id: bulkUpdateColumnsAsync
    intent: Apply many column updates in the background
    question: How do I update metadata on many columns across different tables at once?
  - id: bulkUpdateColumnsPreview
    intent: Preview a bulk column update
    question: What would change if I updated several columns by name?
  - id: exportUniqueColumns
    intent: Export unique column names as CSV
    question: How do I get a CSV of every column name across my data?
  - id: getColumnByFQN
    intent: Get a column by fully qualified name
    question: How do I look up one column by its fully qualified name?
  - id: updateColumnByFQN
    intent: Update a column by fully qualified name
    question: How do I change the display name or description of one column?
  - id: getColumnGrid
    intent: Group columns by name for bulk editing
    question: How do I find columns with the same name but different metadata?
  - id: importUniqueColumns
    intent: Import column metadata from CSV
    question: How do I bulk import column metadata from a CSV file?
  - id: importUniqueColumnsAsync
    intent: Import column metadata from CSV in the background
    question: How do I import column metadata updates from a CSV and follow the job's progress?
  phrasing_ops: 9
  slug: collate-columns-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A Container is an abstraction for any path(including the top level eg. bucket in S3) storing data in an Object store such as S3, GCP, Azure. It maps a tree-like structure, where each Container can hav
  name: Collate Containers API
  phrasing_intents:
  - id: addFollower_13
    intent: Add a user as a container follower
    question: How do I make a user a follower of a container?
  - id: getSampleData_3
    intent: Get sample data from a container
    question: Can I pull a sample of the data in a container?
  - id: addSampleData_3
    intent: Add sample data to a container
    question: How do I add sample rows to a container?
  - id: deleteSampleData_2
    intent: Delete a container's sample data
    question: How do I clear the sample data from a container?
  - id: bulkCreateOrUpdateContainers
    intent: Create or update containers in bulk
    question: Can I create or update many containers in one request?
  - id: listContainers
    intent: List object store containers
    question: Which object store containers do I have access to?
  - id: createOrUpdateContainer
    intent: Create or update a container
    question: How do I create a container or update it if it already exists?
  - id: createContainer
    intent: Create a container
    question: How do I create a new container from scratch?
  phrasing_ops: 27
  slug: collate-containers-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for managing files in the Context Center Drive.
  name: Collate Context Center Drive Files API
  phrasing_intents:
  - id: bulkDeleteDriveFiles
    intent: Delete several drive files at once
    question: How do I permanently remove a batch of drive files in one request?
  - id: bulkDownloadDriveFiles
    intent: Download several drive files as a zip
    question: Can I download multiple drive files as a single zip archive?
  - id: bulkMoveDriveFiles
    intent: Move several drive files to a folder
    question: How do I move a batch of drive files into a new folder?
  - id: listDriveFiles
    intent: List drive files
    question: Which files are in my drive?
  - id: createOrUpdateDriveFile
    intent: Create or update a drive file
    question: How do I create a new file entry in the drive?
  - id: createDriveFile
    intent: Create a file entry without updating
    question: Is there a way to create a file entry without touching an existing one?
  - id: getDriveFile
    intent: Get a drive file by ID
    question: What are the details of a drive file?
  - id: deleteDriveFile
    intent: Delete a drive file
    question: How do I delete a single drive file?
  phrasing_ops: 18
  slug: collate-context-center-drive-files-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for managing folders in the Context Center Drive.
  name: Collate Context Center Drive Folders API
  slug: collate-context-center-drive-folders-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to Context Center pages (articles and quick links).
  name: Collate Context Center Pages API
  slug: collate-context-center-pages-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for managing reusable Context Center memories.
  name: Collate Context Memories API
  phrasing_intents:
  - id: listContextMemories
    intent: List context memories
    question: Which context memories have been pinned?
  - id: createOrUpdateContextMemory
    intent: Create or update a context memory
    question: How do I create a new context memory from a conversation?
  - id: createContextMemory
    intent: Save a new context memory
    question: How do I save a new Q&A pair for an AI agent to remember?
  - id: getContextMemory
    intent: Get a context memory
    question: What does a specific context memory contain?
  - id: deleteContextMemory
    intent: Delete a context memory
    question: How do I delete a context memory?
  - id: patchContextMemory
    intent: Update a context memory with a JSON patch
    question: How do I change just the answer of a context memory?
  - id: getContextMemoryByFqn
    intent: Get a context memory by name
    question: How do I read a memory when I only know its fully qualified name?
  - id: deleteContextMemoryByFqn
    intent: Delete a context memory by name
    question: How do I delete a memory using only its fully qualified name?
  phrasing_ops: 21
  slug: collate-context-memories-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: CSV import and export metadata APIs.
  name: Collate CSV API
  phrasing_intents:
  - id: getCsvDocumentation
    intent: Get CSV column documentation for an entity
    question: What column names and descriptions does the CSV export use for a given entity?
  phrasing_ops: 1
  slug: collate-csv-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: CSV import and export job status APIs.
  name: Collate CSV Async Jobs API
  phrasing_intents:
  - id: cancelCsvAsyncJob
    intent: Cancel a CSV import or export job
    question: How do I stop a CSV import or export job that's still running?
  - id: getCsvAsyncJob
    intent: Get a CSV import or export job
    question: What status is a particular CSV job in?
  - id: getCsvAsyncJobResult
    intent: Download the CSV from a completed export job
    question: Where do I download the CSV file a completed export job produced?
  - id: listCsvAsyncJobs
    intent: List CSV import and export jobs
    question: Which CSV import and export jobs have I run?
  - id: getCsvAsyncImportResult
    intent: Get the result of a completed import job
    question: What did a completed CSV import job actually import?
  phrasing_ops: 5
  slug: collate-csv-async-jobs-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Data Models` are the schemas used to build dashboards, charts, or other data assets.'
  name: Collate Dashboard Data Models API
  phrasing_intents:
  - id: addFollowerToDataModel
    intent: Follow a dashboard data model
    question: How do I follow a dashboard data model so I get notified of changes?
  - id: bulkCreateOrUpdateDashboardDataModels
    intent: Create or update many dashboard data models
    question: Can I create or update several dashboard data models in one request?
  - id: listDashboardDataModels
    intent: List dashboard data models
    question: Which dashboard data models exist in a given service?
  - id: createOrUpdateDataModel
    intent: Create or update a dashboard data model
    question: How do I create a dashboard data model that doesn't exist yet?
  - id: createDataModel
    intent: Create a dashboard data model
    question: Can I create a new dashboard data model under an existing service?
  - id: getDataModelByFQN
    intent: Get a dashboard data model by fully qualified name
    question: How do I look up a dashboard data model using its fully qualified name?
  - id: deleteDataModelByFQN
    intent: Delete a dashboard data model by fully qualified name
    question: How do I delete a dashboard data model using its fully qualified name?
  - id: patchDataModel
    intent: Update a dashboard data model by name
    question: Can I change a dashboard data model's description using a JSON patch by its fully qualified name?
  phrasing_ops: 25
  slug: collate-dashboard-data-models-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The Dashboard Services API from Collate — 14 operation(s) for dashboard services.
  name: Collate Dashboard Services API
  phrasing_intents:
  - id: addFollowerToDashboardService
    intent: Follow a dashboard service
    question: How do I make a user a follower of a dashboard service?
  - id: addTestConnectionResult_1
    intent: Record a dashboard service connection test
    question: How do I record the result of a connection test for a dashboard service?
  - id: listDashboardsService
    intent: List dashboard services
    question: Which dashboard services exist in my data catalog?
  - id: createOrUpdateDashboardService
    intent: Update a dashboard service
    question: How do I update an existing dashboard service?
  - id: createDashboardService
    intent: Create a dashboard service
    question: How do I create a new dashboard service?
  - id: getDashboardServiceByFQN
    intent: Get a dashboard service by name
    question: How do I look up a dashboard service by its fully qualified name?
  - id: deleteDashboardServiceByName
    intent: Delete a dashboard service by name
    question: How do I delete a dashboard service when I only know its name?
  - id: getDashboardServiceByID
    intent: Get a dashboard service by its ID
    question: How do I retrieve a dashboard service when I have its unique ID?
  phrasing_ops: 19
  slug: collate-dashboard-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Dashboards are computed from data and visually present data, metrics, and KPIs. They are typically updated in real-time and allow interactive data exploration.
  name: Collate Dashboards API
  slug: collate-dashboards-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`DataContract` defines the schema and quality guarantees for a data asset.'
  name: Collate Data Contracts API
  phrasing_intents:
  - id: listDataContracts
    intent: List data contracts
    question: Which data contracts exist for a given entity?
  - id: createOrUpdateDataContractFromYaml
    intent: Create or update a data contract from YAML
    question: How do I create a data contract from YAML content?
  - id: createDataContractFromYaml
    intent: Create a data contract from YAML
    question: Can I create a new data contract from YAML without touching an existing one?
  - id: createOrUpdateDataContractFromODCS
    intent: Create or update a data contract from ODCS JSON
    question: How do I import an Open Data Contract Standard JSON contract?
  - id: importDataContractFromODCS
    intent: Import a data contract from ODCS JSON
    question: Can I import an Open Data Contract Standard JSON contract without creating a new one?
  - id: createOrUpdateDataContractFromODCSYaml
    intent: Create or update a data contract from ODCS YAML
    question: How do I create or update a data contract from ODCS YAML?
  - id: importDataContractFromODCSYaml
    intent: Import a data contract from ODCS YAML
    question: Can I import an Open Data Contract Standard YAML contract?
  - id: listDataContractResults
    intent: List a data contract's execution results
    question: What did a data contract return in its latest execution?
  phrasing_ops: 37
  slug: collate-data-contracts-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs to retrieve dimensional test case results data.
  name: Collate Data Quality API
  phrasing_intents:
  - id: listAvailableDimensions
    intent: List dimensions and values for a test case
    question: What dimensional breakdowns are available for a data quality test case?
  - id: listTestCaseDimensionResults
    intent: List dimensional results for a test case
    question: How has a data quality test case performed across its dimensions?
  phrasing_ops: 2
  slug: collate-data-quality-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Database Schema` is collection of tables, views, stored procedures, and other database objects.
  name: Collate Database Schemas API
  phrasing_intents:
  - id: getDataProfilerConfig_1
    intent: Get a database schema's profiler config
    question: How do I see the sample data profile config set on a database schema?
  - id: addDataProfilerConfig_1
    intent: Set a database schema's profiler config
    question: How do I change how many rows a database schema samples for profiling?
  - id: deleteDataProfilerConfig_1
    intent: Remove a database schema's profiler config
    question: How do I clear the sample data profile config from a schema?
  - id: addFollowerToDatabaseSchema
    intent: Follow a database schema
    question: How do I follow a database schema so I get notified of changes?
  - id: bulkCreateOrUpdateDatabaseSchemas
    intent: Create or update many database schemas at once
    question: How do I create or update a batch of database schemas in one call?
  - id: listDBSchemas
    intent: List database schemas
    question: Which database schemas exist in a given database?
  - id: createOrUpdateDBSchema
    intent: Create or update a database schema
    question: How do I create a database schema if it doesn't exist yet?
  - id: createDBSchema
    intent: Create a database schema
    question: How do I create a new database schema under a service?
  phrasing_ops: 29
  slug: collate-database-schemas-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Database Service` is a service such as MySQL, BigQuery, Redshift, Postgres, or Snowflake. Alternative terms such as Database Cluster, Database Server instance are also used for database service.'
  name: Collate Database Services API
  phrasing_intents:
  - id: addFollowerToDatabaseService
    intent: Follow a database service
    question: How do I make a user a follower of a database service?
  - id: addTestConnectionResult_2
    intent: Record a database connection test result
    question: How do I save the outcome of a database connection test?
  - id: listDatabaseServices
    intent: List database services
    question: Which database services exist in my domain?
  - id: createOrUpdateDatabaseService
    intent: Create or update a database service
    question: How do I create a new database service or update an existing one in one call?
  - id: createDatabaseService
    intent: Create a database service
    question: How do I create a database service from scratch?
  - id: getDatabaseServiceByFQN
    intent: Get a database service by name
    question: How do I look up a database service by its name?
  - id: deleteDatabaseServiceByName
    intent: Delete a database service by name
    question: How do I delete a database service when I only know its name?
  - id: getDatabaseServiceByID
    intent: Get a database service by its id
    question: Can I look up the details of one database service using its id?
  phrasing_ops: 23
  slug: collate-database-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Database` also referred to as `Database Catalog` is a collection of schemas.
  name: Collate Databases API
  phrasing_intents:
  - id: getDataProfilerConfig
    intent: Get a database's data profiler config
    question: What sample data count and storage config does a database profiler use?
  - id: addDataProfilerConfig
    intent: Set a database's data profiler config
    question: How do I change the sample data count a database profiler takes?
  - id: deleteDataProfilerConfig
    intent: Remove a database's data profiler config
    question: How do I stop profiling a database by removing its profiler config?
  - id: addFollowerToDatabase
    intent: Follow a database
    question: How do I follow a database so I get updates on it?
  - id: bulkCreateOrUpdateDatabases
    intent: Create or update databases in bulk
    question: Can I create or update many databases in one request?
  - id: listDatabases
    intent: List databases
    question: Which databases exist in my data catalog?
  - id: createOrUpdateDatabase
    intent: Create or update a database
    question: How do I create a database that doesn't exist yet or update an existing one?
  - id: createDatabase
    intent: Create a database under a service
    question: How do I create a new database under an existing service?
  phrasing_ops: 28
  slug: collate-databases-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Directory` is a folder or organizational unit in a Drive Service that can contain files, spreadsheets, and other directories.
  name: Collate Directories API
  phrasing_intents:
  - id: addFollowerToDirectory
    intent: Add a user as a directory follower
    question: How do I add a user as a follower of a directory?
  - id: bulkCreateOrUpdateDirectorys
    intent: Create or update many directories at once
    question: Can I create or update a batch of directories in one call?
  - id: listDirectories
    intent: List directories
    question: Which directories exist in my drive?
  - id: createOrUpdateDirectory
    intent: Create or update a directory
    question: How do I create a directory that doesn't exist yet, or update one that does?
  - id: createDirectory
    intent: Create a directory under a parent
    question: How do I create a directory inside an existing parent directory?
  - id: getDirectoryByFQN
    intent: Get a directory by fully qualified name
    question: How do I look up a directory when I know its fully qualified name?
  - id: deleteDirectoryByFQN
    intent: Delete a directory by fully qualified name
    question: How do I delete a directory when I only have its fully qualified name?
  - id: patchDirectory
    intent: Update a directory by fully qualified name
    question: How do I change a directory's description or tags using its fully qualified name?
  phrasing_ops: 24
  slug: collate-directories-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Document` is an generic entity in OpenMetadata.
  name: Collate Document Store API
  slug: collate-document-store-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Data Product` or `Data as a Product` is a logical unit that contains all components to process and store domain data for analytical or data-intensive use cases made available to data consumers.
  name: Collate Domains API
  slug: collate-domains-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Drive Service` is a cloud file storage service such as Google Drive, OneDrive, SharePoint, Box, or Dropbox where documents, spreadsheets, and other files are stored.'
  name: Collate Drive Services API
  phrasing_intents:
  - id: addFollowerToDriveService
    intent: Add a user as a follower of a drive service
    question: How do I add a user as a follower of a drive service?
  - id: addTestConnectionResult_3
    intent: Record a test connection result for a drive service
    question: How do I record the result of a connection test for a drive service?
  - id: listDriveServices
    intent: List drive services
    question: Which drive services exist in my account?
  - id: createOrUpdateDriveService
    intent: Create or update a drive service
    question: How do I create a new drive service or update an existing one?
  - id: createDriveService
    intent: Create a drive service
    question: How do I create a drive service from scratch?
  - id: deleteDriveServiceByName
    intent: Delete a drive service by name
    question: How do I delete a drive service when I only know its name?
  - id: getDriveServiceByID
    intent: Get a drive service by id
    question: How do I look up a drive service by its id?
  - id: deleteDriveService
    intent: Delete a drive service by its id
    question: How do I delete a drive service when I have its id?
  phrasing_ops: 20
  slug: collate-drive-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The `Events` are changes to metadata and are sent when entities are created, modified, or updated. External systems can subscribe to events using event subscription API over Webhooks, Slack, or Micros
  name: Collate Events API
  phrasing_intents:
  - id: listChangeEvents
    intent: List change events within a time range
    question: How do I pull change events for a data product over a date range?
  - id: checkIfThePublisherProcessedALlEvents
    intent: Check whether a subscription has processed all events
    question: Has the publisher caught up with all events for my subscription?
  - id: listEventSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions are set up for my data product?
  - id: createOrUpdateEventSubscription
    intent: Create or update an event subscription
    question: How do I create a new event subscription for a data product?
  - id: createEventSubscription
    intent: Create an event subscription
    question: Can I create a brand-new event subscription for a data product?
  - id: getEventSubscriptionByID
    intent: Get an event subscription by ID
    question: What destinations and alert type does a particular subscription have?
  - id: deleteEventSubscription
    intent: Delete an event subscription by ID
    question: How do I delete an event subscription by its ID?
  - id: patchEventSubscription_1
    intent: Update an event subscription with a JsonPatch
    question: Can I modify an existing event subscription by its ID using a JsonPatch?
  phrasing_ops: 35
  slug: collate-events-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Feeds API supports `Activity Feeds` and `Conversation Threads`.
  name: Collate Feeds API
  phrasing_intents:
  - id: getAllPostOfThread
    intent: List all posts in a thread
    question: What posts have been posted in a particular thread?
  - id: addPostToThread
    intent: Post a message to a thread
    question: How do I reply to a thread with a new message?
  - id: closeTask
    intent: Close a task thread
    question: How do I close a task thread without changing the entity?
  - id: listThreads
    intent: List discussion threads
    question: Which conversations are open about a particular data asset?
  - id: createThread
    intent: Start a discussion thread about a data asset
    question: How do I start a conversation about a data asset?
  - id: deletePostFromThread
    intent: Delete a post from a thread
    question: How do I remove a message from a thread?
  - id: patchPostOfThread
    intent: Edit a post in a thread
    question: Can I fix a typo in one post of a thread?
  - id: deleteThread
    intent: Delete a thread and its relationships
    question: How do I delete a whole conversation thread?
  phrasing_ops: 13
  slug: collate-feeds-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `File` is a document or resource stored in a Drive Service.
  name: Collate Files API
  phrasing_intents:
  - id: addFollowerToFile
    intent: Follow a file
    question: How do I follow a file so I get notified of changes?
  - id: getSampleData_1
    intent: Get sample data from a file
    question: Can I preview the first few rows of a file?
  - id: addSampleData_1
    intent: Add sample data to a file
    question: How do I add sample rows to a file?
  - id: deleteSampleData_1
    intent: Delete sample data from a file
    question: Can I clear the sample data I added to a file?
  - id: bulkCreateOrUpdateFiles
    intent: Create or update many files at once
    question: Can I create or update multiple files in one request?
  - id: listFiles
    intent: List files in a drive
    question: Which files exist in my drive?
  - id: createOrUpdateFile
    intent: Create or update a file
    question: How do I create a file that already exists?
  - id: createFile
    intent: Create a file in a directory
    question: How do I create a new file under an existing directory?
  phrasing_ops: 25
  slug: collate-files-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Glossary` is collection of hierarchical `GlossaryTerms`.
  name: Collate Glossaries API
  phrasing_intents:
  - id: listGlossaries
    intent: List glossaries
    question: Which business glossaries have been defined?
  - id: createOrUpdateGlossary
    intent: Create or update a glossary
    question: How do I create a glossary that already exists?
  - id: createGlossary
    intent: Create a glossary
    question: How do I create a new glossary from scratch?
  - id: getGlossaryByFQN
    intent: Get a glossary by name
    question: What are the details of a glossary I know by name?
  - id: deleteGlossaryByName
    intent: Delete a glossary by name
    question: How do I delete a glossary when I only know its name?
  - id: getGlossaryByID
    intent: Get a glossary by its ID
    question: What does the glossary with a given UUID contain?
  - id: deleteGlossary
    intent: Delete a glossary by its ID
    question: How do I remove a glossary when I have its UUID?
  - id: patchGlossary_1
    intent: Update a glossary with JSON Patch
    question: Can I change a glossary's description with a JSON Patch?
  phrasing_ops: 66
  slug: collate-glossaries-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related pipelines/workflows created by the system to ingest metadata.
  name: Collate Ingestion Pipelines API
  slug: collate-ingestion-pipelines-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: An IntakeForm declares fields shown for a governance entity and which are required. Required fields are enforced at the API layer, layered on top of the entity's schema-required fields.
  name: Collate Intake Forms API
  phrasing_intents:
  - id: listIntakeForms
    intent: List intake forms
    question: Which intake forms have been configured?
  - id: createOrUpdateIntakeForm
    intent: Create or update an intake form
    question: How do I create an intake form for a data product?
  - id: createIntakeForm
    intent: Create a new intake form
    question: How do I create a brand-new intake form for a data product?
  - id: getIntakeFormByID
    intent: Get an intake form by ID
    question: What fields does a given intake form have?
  - id: deleteIntakeForm
    intent: Delete an intake form
    question: How do I delete an intake form?
  - id: patchIntakeForm
    intent: Patch an intake form
    question: Can I change just the reviewers on an intake form?
  - id: getEntityAiContextById_40
    intent: Get an intake form's AI context
    question: What business knowledge is attached to an intake form?
  - id: getEntityAiContextByName_40
    intent: Get an intake form's AI context by name
    question: How do I pull the LLM-ready context for an intake form when I only know its fully qualified name?
  phrasing_ops: 13
  slug: collate-intakeforms-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Inline tutorials and expert content surfaced across OpenMetadata product surfaces.
  name: Collate Learning Resources API
  phrasing_intents:
  - id: listLearningResources
    intent: List learning resources
    question: Which learning resources exist in Collate?
  - id: createOrUpdateLearningResource
    intent: Create or update a learning resource
    question: How do I create a new learning resource entry?
  - id: createLearningResource
    intent: Create a learning resource
    question: How do I add a new training article or video to the learning library?
  - id: getLearningResource
    intent: Get a learning resource by id
    question: How do I fetch a learning resource by its id?
  - id: deleteLearningResource
    intent: Delete a learning resource
    question: How do I delete a learning resource?
  - id: patchLearningResource
    intent: Update a learning resource with a JSON patch
    question: How do I apply a partial update to a learning resource?
  - id: getEntityAiContextById_43
    intent: Get the AI context of a learning resource
    question: How do I get the AI context profile for a learning resource?
  - id: getEntityAiContextByName_43
    intent: Get a learning resource's AI context
    question: What knowledge items does the AI use to answer questions about a learning resource?
  phrasing_ops: 13
  slug: collate-learning-resources-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The `Lineage` for a given data asset, has information of the input datasets used and the ETL pipeline that created it.
  name: Collate Lineage API
  phrasing_intents:
  - id: addLineageEdge
    intent: Add a lineage edge between two entities
    question: How do I connect two data assets with a lineage edge?
  - id: addLineageEdgeByName
    intent: Add a lineage edge by fully qualified name
    question: Can I add a lineage edge using the fully qualified names of the entities?
  - id: deleteLineageEdgeByName
    intent: Delete a lineage edge by fully qualified name
    question: Can I remove a lineage edge using the FQNs of the entities?
  - id: patchLineageEdgeByName
    intent: Patch a lineage edge by fully qualified name
    question: Can I update a lineage edge using the FQNs of the entities?
  - id: deleteLineageEdge
    intent: Delete a lineage edge using entity IDs
    question: How do I remove a lineage edge when I have the IDs of the upstream and downstream entities?
  - id: patchLineageEdge
    intent: Patch a lineage edge using entity IDs
    question: Can I modify an existing lineage edge when I have the IDs of both entities?
  - id: deleteLineageEdgeByType
    intent: Delete a lineage edge by source type
    question: Can I remove all lineage edges of one source type from an asset?
  - id: deleteLineageEdgeByTypeAndName
    intent: Delete lineage edges of one source type for an entity
    question: How do I delete all lineage edges coming from a specific upstream source type for an entity?
  phrasing_ops: 23
  slug: collate-lineage-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`LLM Models` are Large Language Model instances such as GPT-4, Claude, Llama, or custom-trained models used for AI applications.'
  name: Collate LLM Models API
  phrasing_intents:
  - id: addFollower_2
    intent: Follow an LLM model
    question: How do I follow an LLM model so I receive its updates?
  - id: listLLMModels
    intent: List LLM models
    question: Which LLM models exist in my Collate service?
  - id: createOrUpdateLLMModel
    intent: Create or update an LLM model
    question: How do I register a new LLM model with its base model?
  - id: createLLMModel
    intent: Create an LLM model
    question: How do I create a new LLM model from scratch?
  - id: getLLMModelByID
    intent: Get an LLM model by id
    question: What are the details of an LLM model when I have its id?
  - id: deleteLLMModel
    intent: Delete an LLM model
    question: How do I delete an LLM model by id?
  - id: patchLLMModel_1
    intent: Update an LLM model by id
    question: How do I change an existing LLM model's description using JsonPatch?
  - id: getLLMModelByFQN
    intent: Look up an LLM model by its qualified name
    question: How can I look up an LLM model when I only know its fully qualified name?
  phrasing_ops: 18
  slug: collate-llm-models-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`LLM Service` is a service for Large Language Model providers such as OpenAI, Anthropic, Azure OpenAI, AWS Bedrock, Google Vertex AI, or custom LLM deployments.'
  name: Collate LLM Services API
  phrasing_intents:
  - id: addFollowerToLLMService
    intent: Add a user as a follower of an LLM service
    question: How do I make a user a follower of an LLM service?
  - id: addTestConnectionResult_4
    intent: Record a test connection result for an LLM service
    question: How do I record the result of a connection test for an LLM service?
  - id: listLLMServices
    intent: List LLM services
    question: Which LLM services exist in my data catalog?
  - id: createOrUpdateLLMService
    intent: Create or update an LLM service
    question: How do I create an LLM service with a connection and owners?
  - id: createLLMService
    intent: Create a new LLM service
    question: How do I register a new LLM service in my catalog?
  - id: getLLMServiceByFQN
    intent: Get an LLM service by name
    question: How do I look up an LLM service by its fully qualified name?
  - id: deleteLLMServiceByName
    intent: Delete an LLM service by name
    question: How do I delete an LLM service when I only know its name?
  - id: getLLMServiceByID
    intent: Get an LLM service by its ID
    question: What are the details of an LLM service when I have its ID?
  phrasing_ops: 19
  slug: collate-llm-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`MCP Executions` are time-series records of MCP server execution sessions, capturing tool calls, resource accesses, data lineage, compliance checks, and audit trails for AI governance.'
  name: Collate MCP Executions API
  phrasing_intents:
  - id: listMcpExecutions
    intent: List MCP server executions
    question: Which MCP executions ran on a particular server?
  - id: createMcpExecution
    intent: Record an MCP execution
    question: How do I log a new MCP execution on a server?
  - id: getMcpExecutionByID
    intent: Get an MCP execution
    question: What status and duration did a specific MCP execution have?
  - id: deleteMcpExecution
    intent: Delete an MCP execution
    question: How do I delete an MCP execution record?
  - id: deleteMcpExecutionData
    intent: Delete MCP execution data at a timestamp
    question: Can I remove MCP execution data for a server at a given timestamp?
  phrasing_ops: 5
  slug: collate-mcp-executions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`MCP Servers` are Model Context Protocol servers that expose tools, resources, and prompts for AI applications. They enable AI governance including risk assessment, compliance tracking, and shadow AI '
  name: Collate MCP Servers API
  phrasing_intents:
  - id: addFollower_3
    intent: Follow an MCP server
    question: How do I make a user a follower of an MCP server?
  - id: listMcpServers
    intent: List MCP servers
    question: Which MCP servers are registered?
  - id: createOrUpdateMcpServer
    intent: Create or update an MCP server
    question: How do I create an MCP server if it doesn't exist yet?
  - id: createMcpServer
    intent: Create an MCP server
    question: How do I create a new MCP server from scratch?
  - id: getMcpServerByFQN
    intent: Get an MCP server by fully qualified name
    question: How do I look up an MCP server using its fully qualified name?
  - id: deleteMcpServerByFQN
    intent: Delete an MCP server by fully qualified name
    question: How do I delete an MCP server using its fully qualified name?
  - id: patchMcpServerByName
    intent: Update an MCP server by name
    question: How do I update an MCP server using a JSON patch by its name?
  - id: getMcpServerByID
    intent: Retrieve an MCP server by its Id
    question: Can I look up a single MCP server using its Id?
  phrasing_ops: 18
  slug: collate-mcp-servers-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`MCP Service` is a service for discovering and managing MCP (Model Context Protocol) servers, their tools, resources, and prompts for AI governance.'
  name: Collate MCP Services API
  phrasing_intents:
  - id: addFollowerToMcpService
    intent: Add a user as a follower of an MCP service
    question: How do I make a user a follower of an MCP service?
  - id: addTestConnectionResult_5
    intent: Record a connection test result for an MCP service
    question: How do I record the outcome of a connection test for an MCP service?
  - id: listMcpServices
    intent: List MCP services
    question: Which MCP services exist in my domain?
  - id: createOrUpdateMcpService
    intent: Create or update an MCP service
    question: How do I create a new MCP service with a connection?
  - id: createMcpService
    intent: Register a new MCP service
    question: How do I register a brand-new MCP service in Collate?
  - id: getMcpServiceByFQN
    intent: Get an MCP service by name
    question: How do I look up an MCP service by its fully qualified name?
  - id: deleteMcpServiceByName
    intent: Delete an MCP service by name
    question: How do I delete an MCP service by its name?
  - id: getMcpServiceByID
    intent: Get an MCP service by its ID
    question: What are the details of the MCP service with a given ID?
  phrasing_ops: 19
  slug: collate-mcp-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: MCP tool-call usage counters and breakdowns.
  name: Collate MCP Usage API
  phrasing_intents:
  - id: getMcpUsageByTool
    intent: Break down MCP usage per tool
    question: Which MCP tools get the most calls and errors?
  - id: getMcpUsageByUser
    intent: Break down MCP usage per user
    question: Which users are making the most MCP calls?
  - id: getMcpUsageHistory
    intent: Get daily MCP usage counts
    question: How many MCP calls went through each day?
  - id: getMcpUsageForMe
    intent: See my own MCP usage
    question: How many MCP calls have I made?
  - id: getMcpUsageSummary
    intent: Get aggregate MCP usage counters
    question: What are the total, success and failed MCP counts?
  phrasing_ops: 5
  slug: collate-mcp-usage-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The Messaging Services API from Collate — 14 operation(s) for messaging services.
  name: Collate Messaging Services API
  phrasing_intents:
  - id: addFollowerToDatabaseService_1
    intent: Follow a messaging service
    question: How do I make a user follow a messaging service?
  - id: addTestConnectionResult_6
    intent: Record a messaging service connection test result
    question: How do I record the outcome of a connection test for a messaging service?
  - id: listMessagingService
    intent: List messaging services
    question: Which messaging services exist in my data catalog?
  - id: createOrUpdateMessagingService
    intent: Create or update a messaging service
    question: How do I create a messaging service with a connection and owners?
  - id: createMessagingService
    intent: Create a messaging service
    question: How do I create a messaging service?
  - id: getMessagingServiceByFQN
    intent: Get a messaging service by name
    question: How do I look up a messaging service by its fully qualified name?
  - id: deleteMessagingServiceByName
    intent: Delete a messaging service by name
    question: How do I delete a messaging service by its name?
  - id: getMessagingServiceByID
    intent: Get a messaging service by its id
    question: How do I look up a messaging service when I have its id?
  phrasing_ops: 19
  slug: collate-messaging-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: These APIs are for managing custom property definitions in OpenMetadata. Use these APIs to create custom properties with predefined data types (String, Integer, Date, etc.) that extend entity metadata
  name: Collate Metadata API
  slug: collate-metadata-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to creating and managing other Metadata Services that OpenMetadata integrates with such as `Apache Atlas`, `Amundsen`, etc.
  name: Collate Metadata Services API
  slug: collate-metadata-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Metrics` are measurements computed from data such as `Monthly Active Users`. Some of the metrics that measures used to determine performance against an objective are called KPIs or Key Performance In'
  name: Collate Metrics API
  slug: collate-metrics-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The ML Model Services API from Collate — 14 operation(s) for ml model services.
  name: Collate ML Model Services API
  phrasing_intents:
  - id: addFollowerToMlModelService
    intent: Follow an ML model service
    question: How do I follow an ML model service so I get notified of changes?
  - id: addTestConnectionResult_8
    intent: Record a model service connection test result
    question: How do I record the outcome of a connection test for a model service?
  - id: listMlModelService
    intent: List ML model services
    question: Which ML model services exist in my domain?
  - id: createOrUpdateMlModelService
    intent: Create or update an ML model service
    question: How do I create a new ML model service with a connection?
  - id: createMlModelService
    intent: Create an ML model service
    question: How do I create a new ML model service from scratch?
  - id: getMlModelServiceByFQN
    intent: Get an ML model service by name
    question: How do I look up an ML model service by its fully qualified name?
  - id: deleteMlModelServiceByName
    intent: Delete an ML model service by name
    question: How do I delete an ML model service using its name?
  - id: getMlModelServiceByID
    intent: Get an ML model service by its id
    question: What are the details of the ML model service with a given id?
  phrasing_ops: 19
  slug: collate-ml-model-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Machine Learning Models` are algorithms trained on data to find patterns or make predictions.'
  name: Collate ML Models API
  slug: collate-ml-models-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Notification templates for customizing event notifications
  name: Collate Notification Templates API
  phrasing_intents:
  - id: listNotificationTemplates
    intent: List notification templates
    question: Which notification templates are available for my data products?
  - id: createOrUpdateNotificationTemplate
    intent: Create or update a notification template
    question: How do I create a notification template with a subject and body?
  - id: createNotificationTemplate
    intent: Create a notification template
    question: How do I create a new notification template from scratch?
  - id: getNotificationTemplateByFQN
    intent: Get a notification template by fully qualified name
    question: How do I look up a notification template by its fully qualified name?
  - id: deleteNotificationTemplateByFQN
    intent: Delete a notification template by fully qualified name
    question: How do I delete a notification template using its fully qualified name?
  - id: patchNotificationTemplateByFQN
    intent: Update a notification template by fully qualified name
    question: How do I patch a notification template using its fully qualified name?
  - id: getNotificationTemplateById
    intent: Get a notification template by its Id
    question: Where can I pull up a single notification template when I already know its Id?
  - id: deleteNotificationTemplate
    intent: Delete a notification template by its Id
    question: How do I remove a notification template when I have its Id?
  phrasing_ops: 22
  slug: collate-notification-templates-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related `Object Store Service` entities, such as S3, GCS or AZURE.
  name: Collate Object Store Services API
  phrasing_intents:
  - id: addFollowerToDatabaseService_4
    intent: Add a user as a follower of a storage service
    question: How do I make a user follow a storage service?
  - id: addTestConnectionResult_12
    intent: Record a storage service connection test result
    question: How do I save the outcome of a connection test on a storage service?
  - id: listStorageServices
    intent: List storage services
    question: Which storage services exist in my domain?
  - id: createOrUpdateStorageService
    intent: Create or update a storage service
    question: How do I create a storage service with a connection and ingestion runner?
  - id: createStorageService
    intent: Create a storage service
    question: How do I create a new storage service from scratch?
  - id: deleteStorageServiceByFQN
    intent: Delete a storage service by fully qualified name
    question: How do I delete a storage service using its fully qualified name?
  - id: patchStorageServiceByFQN
    intent: Update a storage service by fully qualified name
    question: How do I update a storage service using its FQN with JsonPatch?
  - id: getStorageServiceByID
    intent: Get a storage service by ID
    question: What are the details of a storage service by its ID?
  phrasing_ops: 19
  slug: collate-object-store-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: OpenLineage API for receiving lineage events from external systems like Spark, Airflow, etc.
  name: Collate Open Lineage API
  phrasing_intents:
  - id: postOpenLineageEvent
    intent: Send a complete OpenLineage event
    question: How do I record data lineage in OpenMetadata from a workflow run?
  - id: postOpenLineageBatch
    intent: Send a batch of OpenLineage events
    question: Can I send several OpenLineage events in one request?
  phrasing_ops: 2
  slug: collate-openlineage-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The OpenMetadata APIs API from Collate — 1 operation(s) for openmetadata apis.
  name: Collate OpenMetadata APIs API
  phrasing_intents:
  - id: getIndex
    intent: Get the OpenMetadata API index
    question: What endpoints does the OpenMetadata API expose?
  phrasing_ops: 1
  slug: collate-openmetadata-apis-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to getting access permission for a User.
  name: Collate Permissions API
  phrasing_intents:
  - id: debugMyPermissions
    intent: Debug my own permissions
    question: Which roles and teams give me access to data?
  - id: debugPermissionEvaluation
    intent: Debug a permission evaluation for an operation
    question: Why was a user denied a VIEW_ALL operation on a table?
  - id: debugUserPermissions
    intent: Debug a user's permissions
    question: What roles and teams does a teammate have?
  - id: getEntityTypeFieldPermissions
    intent: Get field-level permissions for an entity type
    question: Which fields of a table can I view or edit?
  - id: getResourceTypePermission
    intent: Get a user's permissions on a resource type
    question: What can I do with all tables as a logged-in user?
  - id: getResourcePermissionByName
    intent: Get a user's permissions on an entity by name
    question: What can I do with a specific table by its name?
  - id: getResourcePermission
    intent: Check a user's permissions on an entity
    question: What access do I have to a given document or folder?
  - id: getPermissionsForPolicies
    intent: Get permissions covered by a set of policies
    question: Which permissions do a set of policies grant?
  phrasing_ops: 9
  slug: collate-permissions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Persona` is to represent job function a user does. OpenMetadata uses Persona to define customizable experience in the UI.
  name: Collate Personas API
  phrasing_intents:
  - id: listPersonas
    intent: List personas
    question: Which personas exist in my Collate account?
  - id: createOrUpdatePersona
    intent: Create or update a persona
    question: How do I create a persona with a context definition?
  - id: createPersona
    intent: Create a persona
    question: How do I create a new persona from scratch?
  - id: createPersonaAiContextRule
    intent: Create a persona AI context rule
    question: How do I make a persona include only certain entities in its context?
  - id: getPersonaByFQN
    intent: Get a persona by name
    question: How do I look up a persona by its fully qualified name?
  - id: deletePersonaByName
    intent: Delete a persona by name
    question: How do I delete a persona when I only know its name?
  - id: getPersonaByID
    intent: Get a persona by id
    question: How do I fetch a persona's details from its id?
  - id: deletePersona
    intent: Delete a persona by id
    question: How do I delete a persona when I only have its id?
  phrasing_ops: 26
  slug: collate-personas-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The Pipeline Services API from Collate — 13 operation(s) for pipeline services.
  name: Collate Pipeline Services API
  slug: collate-pipeline-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Pipeline` enables the flow of data from source to destination through a series of processing steps. ETL is a type of pipeline where the series of steps Extract, Transform and Load the data.
  name: Collate Pipelines API
  phrasing_intents:
  - id: addBulkStatusData
    intent: Add many status records to a pipeline
    question: How do I add several status records to a pipeline in one request?
  - id: addFollower_10
    intent: Follow a pipeline by ID
    question: How do I follow a pipeline by its ID?
  - id: listPipelineStatuses
    intent: List a pipeline's status over a time window
    question: What status did a pipeline have between two timestamps?
  - id: addStatusData
    intent: Record a single status update for a pipeline
    question: How do I record one status update for a pipeline?
  - id: bulkCreateOrUpdatePipelines
    intent: Create or update many pipelines at once
    question: How do I create or update a batch of pipelines in one call?
  - id: listPipelines
    intent: List pipelines
    question: Which pipelines exist in a given service?
  - id: createOrUpdatePipeline
    intent: Create or update a pipeline
    question: How do I create a pipeline that doesn't exist yet or update an existing one?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline from scratch?
  phrasing_ops: 31
  slug: collate-pipelines-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Policy` defines control that needs to be applied across different Data Entities.
  name: Collate Policies API
  slug: collate-policies-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Prompt Templates` are reusable, parameterized templates for LLM interactions that ensure consistent and effective prompting across AI agents.'
  name: Collate Prompt Templates API
  slug: collate-prompt-templates-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Query` entity represents a SQL query associated with data assets it is run against.
  name: Collate Queries API
  phrasing_intents:
  - id: addFollower_11
    intent: Follow a query
    question: How do I follow a query so I get notified of changes?
  - id: addQueryUsage
    intent: Record a query's usage
    question: How do I record that a query was used in a report?
  - id: removeQueryUsedIn
    intent: Remove a query from the used-in list
    question: How do I remove a query from the queries that used it?
  - id: addQueryUsedBy
    intent: Record queries that use a query
    question: How do I record which queries use a given query?
  - id: addQueryUsers
    intent: Add users to a query
    question: How do I add users to a query so they can edit it?
  - id: bulkCreateOrUpdateQueries
    intent: Create or update queries in bulk
    question: How do I create or update many queries in one request?
  - id: listQueries
    intent: List queries
    question: Which queries exist in a service?
  - id: createOrUpdateQuery
    intent: Create or update a query
    question: How do I create a query that already exists, or update it if it does?
  phrasing_ops: 24
  slug: collate-queries-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs to query cost records from usage workflow.
  name: Collate Query Cost Record Manager API
  phrasing_intents:
  - id: createQueryCostRecord
    intent: Record the cost of a query
    question: How do I log the cost of a query run against a service?
  - id: getQueryCostRecord
    intent: Get a query cost record
    question: What cost and duration were recorded for a specific query run?
  - id: getQueryCostByService
    intent: Get total query cost for a service
    question: How much has a given service cost in total query cost?
  phrasing_ops: 3
  slug: collate-query-cost-record-manager-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for RDF and SPARQL operations
  name: Collate RDF API
  phrasing_intents:
  - id: debugGlossaryRelations
    intent: Inspect glossary term relations in RDF
    question: Which RDF predicates link glossary terms together?
  - id: exploreEntityGraph
    intent: Explore an entity's graph relationships
    question: How far up and downstream does an entity's lineage go?
  - id: exportEntityGraph
    intent: Export an explored entity graph
    question: Can I export the entity graph I just explored?
  - id: exportGlossaryAsOntology
    intent: Export a glossary as an ontology
    question: Can I export a glossary with its terms and relations as an ontology?
  - id: findSimilarEntities
    intent: Find entities similar to one
    question: Which entities are most similar to a given entity?
  - id: getEntityAsRdf
    intent: Get an entity in RDF
    question: Can I retrieve an entity as Turtle or JSON-LD?
  - id: getFullLineage
    intent: Get full upstream and downstream lineage
    question: What upstream and downstream lineage does an entity have, including transitive relationships?
  - id: getGlossaryTermGraph
    intent: Get glossary terms and their relations as a graph
    question: Can I get a graph of all glossary terms and their relations?
  phrasing_ops: 41
  slug: collate-rdf-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to RDF reindexing failures and status.
  name: Collate RDF Reindex API
  phrasing_intents:
  - id: getRdfReindexFailures
    intent: List failures from the last RDF reindex
    question: Which records failed to reindex in the last RDF run?
  phrasing_ops: 1
  slug: collate-rdf-reindex-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Execute SQL queries over RDF data
  name: Collate RDF SQL API
  phrasing_intents:
  - id: executeSqlOverRdf
    intent: Run SQL over RDF data
    question: How do I query RDF data with SQL and get results back?
  - id: translateSqlToSparql
    intent: Translate SQL to SPARQL
    question: Can I convert an SQL query to SPARQL without running it?
  phrasing_ops: 2
  slug: collate-rdf-sql-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Reports` are static information computed from data periodically that includes data in text, table, and visual form.'
  name: Collate Reports (beta) API
  phrasing_intents:
  - id: listReports
    intent: List data reports
    question: Which data reports have been created in Collate?
  - id: createOrUpdateReport
    intent: Create or update a data report
    question: How do I create a new data report?
  - id: getReportByFQN
    intent: Create a data report by FQN
    question: Can I create a report using its fully qualified name?
  - id: getReportByID
    intent: Get a data report by ID
    question: How do I fetch one data report by its ID?
  - id: getEntityAiContextById_49
    intent: Get a report's AI context by ID
    question: What business knowledge and lineage is attached to a data report?
  - id: getEntityAiContextByName_49
    intent: Get an entity's AI context profile
    question: How does the AI know which entity context profile to use for a given FQN?
  - id: listAllEntityVersionsByTimestamp_48
    intent: List data report versions in a time range
    question: Which versions of a data report were created between two timestamps?
  - id: updateVoteForEntity_14
    intent: Vote on a data report
    question: How do I vote on a data report?
  phrasing_ops: 8
  slug: collate-reports-beta-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Role` is a collection of `Policies` that provides access control. A user or a team can be assigned one or multiple roles that provide privileges to a user and members of a team to perform the job f
  name: Collate Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: Which roles exist in the data catalog?
  - id: createOrUpdateRole
    intent: Create or update a role
    question: How do I create a role with a set of policies?
  - id: createRole
    intent: Create a role
    question: How do I create a new role from scratch?
  - id: getRoleByFQN
    intent: Get a role by name
    question: What policies and owners does a role have?
  - id: deleteRoleByName
    intent: Delete a role by name
    question: How do I delete a role by its name?
  - id: getRoleByID
    intent: Get a role's details by its id
    question: Can I look up a single role using its id?
  - id: deleteRole
    intent: Delete a role by its id
    question: Can I delete a role using its id?
  - id: patchRole_1
    intent: Update a role by id with JsonPatch
    question: How do I change a role's description with a JsonPatch patch?
  phrasing_ops: 17
  slug: collate-roles-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: SCIM 2.0 compliant user and group provisioning endpoints.
  name: Collate SCIM API
  phrasing_intents:
  - id: listScimGroups
    intent: List SCIM groups
    question: Which SCIM groups exist in my directory?
  - id: createScimGroup
    intent: Create a SCIM group
    question: How do I create a group for a set of users in SCIM?
  - id: listScimUsers
    intent: List SCIM users
    question: Who are the SCIM users in my directory?
  - id: createScimUser
    intent: Create a SCIM user
    question: How do I provision a new user in SCIM?
  - id: getScimGroup
    intent: Get a SCIM group
    question: What are the details of one SCIM group?
  - id: updateScimGroup
    intent: Replace a SCIM group
    question: How do I overwrite a SCIM group's display name and members?
  - id: deleteScimGroup
    intent: Delete a SCIM group
    question: How do I remove a SCIM group?
  - id: patchScimGroup
    intent: Patch a SCIM group
    question: How do I change just one field of a SCIM group?
  phrasing_ops: 15
  slug: collate-scim-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to search and suggest.
  name: Collate Search API
  phrasing_intents:
  - id: getAggregateFields
    intent: Get aggregated fields for a search query
    question: How do I get the top values of a field across my search results?
  - id: aggregateSearchRequest
    intent: Aggregate a field with a POST body
    question: Can I aggregate a field using a POST body instead of query parameters?
  - id: cleanOrphanIndexes
    intent: Delete orphan indexes from the search cluster
    question: How do I clean up indexes that have no aliases?
  - id: exportSearchResults
    intent: Export search results to CSV
    question: How do I download search results as a CSV file?
  - id: exportSearchResultsAsync
    intent: Queue a background CSV export of search results
    question: Can I export large search results in the background?
  - id: getEntityTypeCounts
    intent: Count entities by type for a query
    question: How many entities of each type match my search?
  - id: getSearchStats
    intent: Get search cluster statistics
    question: What indexes, shards and orphan indexes does the search cluster have?
  - id: previewSearch
    intent: Preview search results without saving
    question: Can I preview search results before saving them?
  phrasing_ops: 18
  slug: collate-search-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to search reindexing failures and status.
  name: Collate Search Reindex API
  phrasing_intents:
  - id: getReindexFailures
    intent: List failures from the last reindex
    question: Which documents failed to reindex in the last run?
  phrasing_ops: 1
  slug: collate-search-reindex-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related `Search Service` entities, such as ElasticSearch, OpenSearch.
  name: Collate Search Services API
  slug: collate-search-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related to Security Service entities, such as Apache Ranger.
  name: Collate Security Services API
  phrasing_intents:
  - id: addFollowerToSecurityService
    intent: Follow a security service
    question: How do I make a user a follower of a security service?
  - id: addTestConnectionResult_11
    intent: Record a security service connection test result
    question: How do I record the outcome of a connection test for a security service?
  - id: listSecurityServices
    intent: List security services
    question: Which security services exist in Collate?
  - id: createOrUpdateSecurityService
    intent: Create or update a security service
    question: How do I create a new security service or update an existing one?
  - id: createSecurityService
    intent: Create a security service
    question: How do I create a brand-new security service?
  - id: getSecurityServiceByFQN
    intent: Get a security service by name
    question: How do I look up a security service by its fully qualified name?
  - id: deleteSecurityServiceByName
    intent: Delete a security service by name
    question: How do I delete a security service when I only know its name?
  - id: getSecurityServiceByID
    intent: Look up a security service by its ID
    question: How do I look up a single security service when I have its ID?
  phrasing_ops: 23
  slug: collate-security-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Cross-service-type APIs spanning every kind of service in one request.
  name: Collate Services API
  phrasing_intents:
  - id: getServicesOverview
    intent: Count and list services across the domain
    question: How many services are connected to each connector type?
  phrasing_ops: 1
  slug: collate-services-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Spreadsheet` is a file format for organizing data in a tabular format, like Google Sheets or Excel files.
  name: Collate Spreadsheets API
  phrasing_intents:
  - id: addFollowerToSpreadsheet
    intent: Add a user as a spreadsheet follower
    question: How do I share a spreadsheet with a specific user by adding them as a follower?
  - id: bulkCreateOrUpdateSpreadsheets
    intent: Create or update many spreadsheets at once
    question: Can I create or update several spreadsheets in one request?
  - id: listSpreadsheets
    intent: List spreadsheets in a directory or service
    question: Which spreadsheets are in a particular directory or service?
  - id: createOrUpdateSpreadsheet
    intent: Create or update a spreadsheet
    question: How do I create a spreadsheet that's already in the system, or update it if it exists?
  - id: createSpreadsheet
    intent: Create a spreadsheet under a directory
    question: How do I create a new spreadsheet inside an existing directory?
  - id: getSpreadsheetByFQN
    intent: Get a spreadsheet by fully qualified name
    question: How do I look up a spreadsheet when I only know its fully qualified name?
  - id: deleteSpreadsheetByFQN
    intent: Delete a spreadsheet by fully qualified name
    question: How do I delete a spreadsheet when I only have its fully qualified name?
  - id: patchSpreadsheet
    intent: Update a spreadsheet by name
    question: Can I update a shared spreadsheet by its fully qualified name?
  phrasing_ops: 21
  slug: collate-spreadsheets-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `StoredProcedure` entity that contains the set of code statements with an assigned name .
  name: Collate Stored Procedures API
  phrasing_intents:
  - id: addFollower_6
    intent: Follow a stored procedure
    question: How do I follow a stored procedure so I get notified of changes?
  - id: bulkCreateOrUpdateStoredProcedures
    intent: Create or update stored procedures in bulk
    question: Can I create or update many stored procedures in one call?
  - id: listStoredProcedures
    intent: List stored procedures
    question: Which stored procedures exist in a database schema?
  - id: createOrUpdateStoredProcedure
    intent: Create or update a stored procedure
    question: How do I create a stored procedure if it doesn't exist yet?
  - id: createStoredProcedure
    intent: Create a stored procedure
    question: How do I create a stored procedure from its SQL code?
  - id: getStoredProcedureByFQN
    intent: Get a stored procedure by fully qualified name
    question: How do I look up a stored procedure by its fully qualified name?
  - id: deleteDBSchemaByFQN_1
    intent: Delete a stored procedure by fully qualified name
    question: How do I delete a stored procedure by its fully qualified name?
  - id: patchStoredProcedure
    intent: Update a stored procedure by name
    question: How do I change a stored procedure's description using a JSON patch by its name?
  phrasing_ops: 21
  slug: collate-stored-procedures-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The Swagger.json API from Collate — 1 operation(s) for swagger.json.
  name: Collate Swagger.json API
  phrasing_intents:
  - id: getOpenApiJson
    intent: Get the OpenAPI JSON document
    question: Where is the OpenAPI JSON document published?
  phrasing_ops: 1
  slug: collate-swagger-json-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: The Swagger.yaml API from Collate — 1 operation(s) for swagger.yaml.
  name: Collate Swagger.yaml API
  phrasing_intents:
  - id: getOpenApiYaml
    intent: Get the OpenAPI YAML file
    question: Where can I download the OpenAPI YAML definition of the API?
  phrasing_ops: 1
  slug: collate-swagger-yaml-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: System diagnostics providing a performance snapshot for load test correlation
  name: Collate System API
  phrasing_intents:
  - id: getSystemDiagnostics
    intent: Get system performance diagnostics
    question: How is my system performing right now?
  - id: getCatalogVersion
    intent: Get the metadata service version
    question: Which build of OpenMetadata is my metadata service on?
  phrasing_ops: 2
  slug: collate-system-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Table` organizes data in rows and columns and is defined in a `Database Schema`.'
  name: Collate Tables API
  slug: collate-tables-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Form schemas for task types
  name: Collate Task Form Schemas API
  slug: collate-task-form-schemas-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Tasks for data governance workflows
  name: Collate Tasks API
  phrasing_intents:
  - id: addTaskComment
    intent: Comment on a task
    question: How do I add a comment to a task?
  - id: applySuggestion
    intent: Approve and apply a suggestion task
    question: How do I approve a suggestion task and apply the suggested change?
  - id: bulkTaskOperation
    intent: Bulk approve, reject or assign tasks
    question: Can I approve, reject or assign many tasks in one call?
  - id: closeTask_1
    intent: Close a task without resolving it
    question: How do I close a task without marking it resolved?
  - id: listTasks
    intent: List tasks
    question: Which tasks are open in a domain?
  - id: createOrUpdateTask
    intent: Create or update a task
    question: How do I create a task that already exists?
  - id: createTask
    intent: Create a data governance task
    question: How do I create a new task for data governance workflows?
  - id: getTaskById
    intent: Get a task by id
    question: What is the status and assignees of a task?
  phrasing_ops: 25
  slug: collate-tasks-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Team` is a group of zero or more users and/or other teams. Teams can own zero or more data assets. Hierarchical teams are supported `Organization` -> `BusinessUnit` -> `Division` -> `Department`.
  name: Collate Teams API
  phrasing_intents:
  - id: bulkAddAssets_2
    intent: Add several assets to a team
    question: How do I bulk-add a list of assets to a team?
  - id: bulkRemoveAssets_2
    intent: Remove several assets from a team
    question: How do I bulk-remove a list of assets from a team?
  - id: listTeams
    intent: List teams
    question: Which teams exist in Collate?
  - id: createOrUpdateTeam
    intent: Create or update a team
    question: How do I create a team with a display name and email?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team from scratch?
  - id: getTeamByFQN
    intent: Get a team by name
    question: How do I look up a team by its fully qualified name?
  - id: deleteTeamByName
    intent: Delete a team by name
    question: How do I delete a team when I only know its name?
  - id: getTeamByID
    intent: Look up a team by its ID
    question: How do I fetch a single team record when I have its ID?
  phrasing_ops: 29
  slug: collate-teams-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs to test case incident status from incident manager.
  name: Collate Test Case Incident Manager API
  phrasing_intents:
  - id: getTestCaseResolutionStatus
    intent: List test case failure statuses
    question: Which test case failures are open in a given domain?
  - id: createTestCaseResolutionStatus
    intent: Record a test case failure status
    question: How do I record that a data quality test case has failed?
  - id: getTestCaseResolutionStatusById
    intent: Get a test case failure status
    question: What is the current resolution status of one test case failure?
  - id: updateTestCaseResolutionStatus
    intent: Update a test case failure status
    question: How do I change the resolution status of an existing test case failure?
  - id: getTestCaseResolutionStatusesForAStateId
    intent: List test case failures for a state
    question: Which test case failures belong to a given state id?
  - id: listTestCaseResolutionStatusFromSearchService
    intent: Search test case failure statuses
    question: How do I search test case failures by test case or assignee?
  - id: bulkCreateTestCaseResolutionStatus
    intent: Bulk create test case failure statuses
    question: Can I resolve many test case failures in one request?
  - id: listTestCaseIncidentGroups
    intent: Count open test case failures by dimension
    question: How many open test case failures are assigned to each owner?
  phrasing_ops: 8
  slug: collate-test-case-incident-manager-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Test case results are the results of running a test case on a dataset. This resource provides APIs to manage test case results.
  name: Collate Test Case Results API
  phrasing_intents:
  - id: listTestCaseResults
    intent: List results for a test case
    question: How do I see every result a data quality test case has returned?
  - id: addTestCaseResult
    intent: Record a test case result
    question: How do I record the outcome of a data quality test run?
  - id: DeleteTestCaseResult
    intent: Delete a data quality test case result
    question: Can I remove a data quality test result after fixing the failing test?
  - id: patchTestCaseResult
    intent: Update a data quality test case result
    question: Can I patch the outcome of a data quality test result?
  - id: latestTestCaseResultsFromSearchService
    intent: Get the latest test case results
    question: What is the most recent result for each data quality test case?
  - id: listTestCaseResultsFromSearchService
    intent: Search test case results
    question: How do I search data quality test results across test suites?
  phrasing_ops: 6
  slug: collate-test-case-results-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Test case is a test definition to capture data quality tests against tables, columns, and other data assets.
  name: Collate Test Cases API
  phrasing_intents:
  - id: getFailedRowsSample
    intent: Get a sample of failed rows for a test case
    question: Can I see sample rows that failed a data quality test?
  - id: addFailedRowsSample
    intent: Add a sample of failed rows to a test case
    question: How do I add a sample of rows that a test case failed?
  - id: deleteFailedRowsSample
    intent: Delete a test case's failed rows sample
    question: Can I clear the failed rows sample from a test case?
  - id: addInspectionQuery
    intent: Add an inspection query to a test case
    question: How do I attach an SQL inspection query to a data quality test case?
  - id: addManyTestCasesToBundleTestSuite
    intent: Add test cases to a logical test suite
    question: Can I add several test cases to a logical test suite at once?
  - id: addTestCasesToBundleTestSuite
    intent: Add test cases to a logical test suite
    question: How do I add specific test cases to a logical test suite?
  - id: listTestCases
    intent: List data quality test cases
    question: Which data quality tests exist for a column or table?
  - id: createOrUpdateTest
    intent: Create or update a data quality test case
    question: How do I create a data quality test case that already exists?
  phrasing_ops: 29
  slug: collate-test-cases-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`Test Definition` is a definition of a type of test using which test cases are created that run against data to capture data quality.'
  name: Collate Test Definitions API
  phrasing_intents:
  - id: listTestDefinitions
    intent: List data quality test definitions
    question: Which data quality tests are defined for a given service?
  - id: createOrUpdateTestDefinition
    intent: Create or update a data quality test definition
    question: How do I create a data quality test definition for a data product?
  - id: createTestDefinition
    intent: Create a test definition
    question: How do I define a new data quality test?
  - id: getTestDefinitionByName
    intent: Get a data quality test definition by name
    question: What SQL expression does a given data quality test use?
  - id: deleteTestDefinitionByName
    intent: Delete a data quality test definition by name
    question: How do I delete a data quality test definition by its name?
  - id: get_4
    intent: Get a test definition
    question: How do I look up a data quality test definition by id?
  - id: deleteTestDefinition
    intent: Delete a test definition by ID
    question: How do I delete a data quality test definition using its ID?
  - id: patchTestDefinition
    intent: Update a data quality test definition with a JSON patch
    question: Can I change just the SQL expression of an existing data quality test?
  phrasing_ops: 15
  slug: collate-test-definitions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: '`TestSuite` is a set of test cases grouped together to capture data quality.'
  name: Collate Test Suites API
  phrasing_intents:
  - id: listTestSuites
    intent: List data quality test suites
    question: Which data quality test suites exist in Collate?
  - id: createOrUpdateLogicalTestSuite
    intent: Create or update a logical test suite
    question: How do I create a logical test suite that runs against a data contract?
  - id: createLogicalTestSuite
    intent: Create a logical test suite
    question: Can I create a new logical test suite without overwriting an existing one?
  - id: createOrUpdateBasicTestSuite
    intent: Create or update a basic test suite
    question: How do I create a basic test suite for a data contract?
  - id: createBasicTestSuite
    intent: Create a basic test suite
    question: Can I create a basic test suite without overwriting an existing one?
  - id: createOrUpdateExecutableTestSuite
    intent: Create or update an executable test suite
    question: How do I create an executable test suite that runs against a data contract?
  - id: getTestSuiteByName
    intent: Get a test suite by name
    question: How do I look up a test suite by its name?
  - id: deleteLogicalTestSuite
    intent: Delete a logical test suite by name
    question: How do I delete a logical test suite by its name?
  phrasing_ops: 26
  slug: collate-test-suites-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Admin-only read-only search introspection for tests
  name: Collate Test Support API
  phrasing_intents:
  - id: testSupportSearchAlias
    intent: List backing indices of an alias
    question: Which indices back a given alias?
  - id: testSupportClusterAlias
    intent: Get the search cluster alias prefix
    question: What index name prefix does the test cluster use?
  - id: testSupportSearchCount
    intent: Count documents in an index or alias
    question: How many documents are in an index?
  - id: testSupportSearchCountWithQuery
    intent: Count documents matching a query
    question: How many documents match a search query?
  - id: testSupportSearchExists
    intent: Check if an index or alias exists
    question: Does a given index or alias exist?
  - id: testSupportSearchIndices
    intent: List indices matching a pattern
    question: Which indices match a pattern?
  - id: testSupportSearchMapping
    intent: Get the mapping of an index or alias
    question: What fields does an index have?
  - id: testSupportSearchQuery
    intent: Search an index or alias with a query body
    question: How do I search an index with a query body?
  phrasing_ops: 8
  slug: collate-testsupport-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Topic` is a feed or an event stream in a `Messaging Service` into which publishers publish messages and consumed by consumers.
  name: Collate Topics API
  phrasing_intents:
  - id: addFollower_14
    intent: Follow a topic
    question: How do I follow a topic so I get notified of changes?
  - id: getSampleData_4
    intent: Get sample data from a topic
    question: What sample messages does a topic contain?
  - id: addSampleData_4
    intent: Add sample data to a topic
    question: How do I add sample messages to a topic?
  - id: deleteSampleData_3
    intent: Delete a topic's sample data
    question: How do I clear the sample data from a topic?
  - id: bulkCreateOrUpdateTopics
    intent: Create or update topics in bulk
    question: Can I create or update many topics in one request?
  - id: listTopics
    intent: List topics
    question: Which topics exist in a service?
  - id: createOrUpdateTopic
    intent: Create or update a topic
    question: How do I create a topic if it doesn't exist yet?
  - id: createTopic
    intent: Create a topic under a service
    question: How do I create a new topic under an existing service?
  phrasing_ops: 26
  slug: collate-topics-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs related usage of data assets.
  name: Collate Usage API
  phrasing_intents:
  - id: getEntityUsageByID
    intent: Get usage for an entity by id
    question: How many times has a given account or repository been used over the last 30 days?
  - id: reportEntityUsageWithID_1
    intent: Report usage for an entity by id (PUT)
    question: Can I store usage for an account or repository by id using a PUT request?
  - id: reportEntityUsageWithID
    intent: Report usage for an entity by id (POST)
    question: How do I report usage for an account or repository by id with a POST?
  - id: getEntityUsageByFQN
    intent: Get usage for an entity by fully qualified name
    question: Can I look up usage for an entity using its fully qualified name?
  - id: reportEntityUsageWithFQN_1
    intent: Report usage by fully qualified name (PUT)
    question: How do I send usage for a model by its fully qualified name?
  - id: reportEntityUsageWithFQN
    intent: Report usage by fully qualified name (POST)
    question: Which POST call reports usage for an entity by name?
  phrasing_ops: 6
  slug: collate-usage-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: 'A `User` represents a user of OpenMetadata. A user can be part of 0 or more teams. A special type of user called Bot is used for automation. A user can be an owner of zero or more data assets. A user '
  name: Collate Users API
  phrasing_intents:
  - id: changeUserPassword
    intent: Change a user's password
    question: How do I change a user's password?
  - id: checkEmailIsVerified
    intent: Check whether an email is verified
    question: Is a given email address verified?
  - id: confirmUserEmail
    intent: Confirm a user's email address
    question: How do I confirm a user's email with the token I received?
  - id: getPersonalAccessToken
    intent: Get a personal access token for a user
    question: How do I get a personal access token for a user?
  - id: createPersonalAccessToken
    intent: Create a personal access token for a user
    question: How do I generate a personal access token for a user?
  - id: listUsers
    intent: List users
    question: Who are the users in a team?
  - id: createOrUpdateUser
    intent: Create or update a user
    question: How do I create a new user with a password?
  - id: createUser
    intent: Create a user
    question: How do I create a new user with a display name and timezone?
  phrasing_ops: 47
  slug: collate-users-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: APIs for vector-based semantic search.
  name: Collate Vector Search API
  phrasing_intents:
  - id: getFingerprint
    intent: Get the vector fingerprint of an entity
    question: What vector fingerprint does an entity already have?
  - id: vectorSearch
    intent: Search entities with vector embeddings
    question: How do I find entities using a vector embedding query?
  phrasing_ops: 2
  slug: collate-vector-search-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Workflow Definition` is a configured workflow setup for a given governance task.
  name: Collate Workflow Definitions API
  phrasing_intents:
  - id: listWorkflowDefinitions
    intent: List workflow definitions
    question: Which workflow definitions are in my data catalog?
  - id: createOrUpdateWorkflowDefinition
    intent: Create or update a workflow definition
    question: How do I create a workflow definition if it doesn't exist?
  - id: createWorkflowDefinition
    intent: Create a workflow definition
    question: How do I create a new workflow definition from scratch?
  - id: getWorkflowDefinitionByFQN
    intent: Get a workflow definition by fully qualified name
    question: How do I look up a workflow definition by its fully qualified name?
  - id: deleteWorkflowDefinitionByFQN
    intent: Delete a workflow definition by fully qualified name
    question: How do I delete a workflow definition using its fully qualified name?
  - id: patchWorkflowDefinition
    intent: Update a workflow definition by name
    question: Can I patch an existing workflow definition by its fully qualified name?
  - id: getWorkflowDefinitionByID
    intent: Get a workflow definition by its ID
    question: How do I open a single workflow definition using its UUID?
  - id: deleteWorkflowDefinition
    intent: Delete a workflow definition by its ID
    question: How do I remove a workflow definition when I have its id?
  phrasing_ops: 21
  slug: collate-workflow-definitions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A Workflow Instance State is a specific state of a Workflow Instance.
  name: Collate Workflow Instance States API
  phrasing_intents:
  - id: getWorkflowInstanceStateById
    intent: Get one workflow instance state
    question: What is the state of a single workflow instance state?
  - id: listWorkflowInstanceStates
    intent: List workflow instance states
    question: Which workflow instance states were created between two timestamps?
  - id: getWorkflowInstanceStatesForAWorkflowInstanceId
    intent: List states of a workflow instance
    question: What states has a particular workflow instance gone through?
  phrasing_ops: 3
  slug: collate-workflow-instance-states-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A Workflow Instance is a specific instance of a Workflow Definition.
  name: Collate Workflow Instances API
  phrasing_intents:
  - id: listWorkflowInstances
    intent: List workflow instances
    question: Which workflow instances ran between two dates?
  - id: terminateWorkflowInstance
    intent: Terminate a workflow instance
    question: How do I stop a workflow instance that is stuck?
  phrasing_ops: 2
  slug: collate-workflow-instances-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Worksheet` is an individual sheet or tab within a Spreadsheet.
  name: Collate Worksheets API
  slug: collate-worksheets-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Edits to approval-gated fields, waiting for or finished with review.
  name: Collate Change Requests API
  phrasing_intents:
  - id: cancelChangeRequest
    intent: Cancel a pending change request
    question: How do I cancel a change request that's still pending review?
  - id: listChangeRequestDecisions
    intent: List the review decisions on a change request
    question: What did reviewers decide on a change request?
  - id: listChangeRequestEvents
    intent: List the lifecycle events of a change request
    question: What happened to a change request over time?
  - id: getChangeRequest
    intent: Get a change request with its active revision
    question: What does a change request look like with its current revision?
  - id: listChangeRequests
    intent: List change requests for an asset or requester
    question: Which change requests were made on a particular asset?
  - id: overrideChangeRequest
    intent: Publish a pending change request without review
    question: How do I publish a change request without waiting for review?
  - id: previewChangeRequest
    intent: Preview whether a change would be held for review
    question: Would a change to an entity be held for review if I submitted it?
  - id: listChangeRequestRevisions
    intent: List all revisions of a change request
    question: What revisions have been made on a change request?
  phrasing_ops: 9
  slug: collate-change-requests-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: User conversations associated with metadata entities.
  name: Collate Conversations API
  phrasing_intents:
  - id: listConversationReplies
    intent: List replies to a conversation
    question: What has been said in a conversation so far?
  - id: createConversationReply
    intent: Reply to a conversation
    question: How do I post a reply to a conversation?
  - id: listConversations
    intent: List conversations
    question: Which conversations exist about a given entity?
  - id: createConversation
    intent: Start a conversation about an entity
    question: How do I start a conversation about a data entity?
  - id: getConversation
    intent: Get a conversation
    question: What is in a specific conversation?
  - id: deleteConversation
    intent: Delete a conversation
    question: How do I delete a conversation?
  - id: patchConversation
    intent: Update a conversation
    question: Can I edit a conversation's details?
  - id: addConversationReaction
    intent: React to a conversation
    question: How do I react to a conversation with a like or heart?
  phrasing_ops: 13
  slug: collate-conversations-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Data Quality Dimension` classifies what a test is checking, such as Completeness or Accuracy. Test definitions and test cases reference a dimension by relationship. OpenMetadata ships a set of syst
  name: Collate Data Quality Dimensions API
  phrasing_intents:
  - id: listDataQualityDimensions
    intent: List data quality dimensions
    question: What data quality dimensions are defined in OpenMetadata?
  - id: createOrUpdateDataQualityDimension
    intent: Create or update a data quality dimension
    question: How do I create a new data quality dimension?
  - id: createDataQualityDimension
    intent: Create a data quality dimension
    question: How do I add a new custom data quality dimension?
  - id: getDataQualityDimensionByName
    intent: Get a data quality dimension by name
    question: How do I look up a data quality dimension by its name?
  - id: deleteDataQualityDimensionByName
    intent: Delete a data quality dimension by name
    question: How do I delete a data quality dimension by name?
  - id: getDataQualityDimensionByID
    intent: Get a data quality dimension by ID
    question: How do I fetch a data quality dimension by its ID?
  - id: deleteDataQualityDimension
    intent: Delete a custom data quality dimension
    question: How do I delete a custom data quality dimension by ID?
  - id: patchDataQualityDimension
    intent: Update a data quality dimension with a JSON patch
    question: Can I patch an existing data quality dimension?
  phrasing_ops: 16
  slug: collate-data-quality-dimensions-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Authenticated dereferencing for OpenMetadata IRIs.
  name: Collate Linked Data API
  phrasing_intents:
  - id: dereferenceEntityIri
    intent: Get an entity's RDF representation by IRI
    question: How do I fetch the RDF representation of an OpenMetadata entity by its IRI?
  phrasing_ops: 1
  slug: collate-linked-data-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Administer registered MCP OAuth clients.
  name: Collate MCP OAuth Clients API
  phrasing_intents:
  - id: deleteMcpOAuthClient
    intent: Remove an MCP client
    question: How do I delete an MCP client and revoke all its grants?
  - id: listMcpOAuthClients
    intent: List MCP clients without credentials
    question: Which MCP clients are registered without credentials?
  - id: revokeMcpOAuthClientTokens
    intent: Revoke an MCP client's tokens
    question: How do I revoke all tokens for an MCP client without deleting it?
  phrasing_ops: 3
  slug: collate-mcp-oauth-clients-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `Metric Group` is a named collection of Metrics, such as `Profitability` or `Supply Chain`. Groups organize metrics for browsing and governance without owning them — deleting a group leaves its metr
  name: Collate Metric Groups API
  phrasing_intents:
  - id: bulkAddMetricsToGroup
    intent: Add metrics to a metric group
    question: How do I add several metrics to a metric group in one call?
  - id: bulkRemoveMetricsFromGroup
    intent: Remove metrics from a metric group
    question: How do I remove metrics from a metric group?
  - id: listMetricGroups
    intent: List metric groups
    question: What metric groups exist in OpenMetadata?
  - id: createOrUpdateMetricGroup
    intent: Create or replace a metric group
    question: How do I create a metric group that already exists?
  - id: createMetricGroup
    intent: Create a metric group
    question: How do I create a new metric group?
  - id: getMetricGroupByFQN
    intent: Get a metric group by fully qualified name
    question: How do I look up a metric group by its fully qualified name?
  - id: deleteMetricGroupByFQN
    intent: Delete a metric group by fully qualified name
    question: How do I delete a metric group using its fully qualified name?
  - id: getMetricGroupByID
    intent: Get a metric group by its id
    question: How do I look up a metric group when I already know its id?
  phrasing_ops: 17
  slug: collate-metric-groups-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Independent ontology definitions governed through approval workflows.
  name: Collate Ontologies API
  phrasing_intents:
  - id: activateOntologyRelease
    intent: Activate or roll back an ontology release
    question: How do I publish an approved ontology release?
  - id: cancelNativeOntologyPackInstallJob
    intent: Cancel an ontology library install job
    question: How do I stop an ontology pack install partway through?
  - id: listOntologyReleaseHistory
    intent: List an ontology's sealed releases
    question: What sealed releases exist for an ontology?
  - id: captureOntologyRelease
    intent: Capture an immutable ontology release
    question: How do I capture the current working content of an ontology as a sealed release?
  - id: listOntologies
    intent: List ontology definitions
    question: Which ontologies are defined in OpenMetadata?
  - id: createOrUpdateOntology
    intent: Create or update an ontology
    question: How do I create an ontology with a namespace and IRI?
  - id: createOntology
    intent: Create a new ontology
    question: How do I register a brand-new ontology by giving it a name, IRI and namespace?
  - id: getOntologyById
    intent: Get an ontology
    question: What are the details of a specific ontology?
  phrasing_ops: 35
  slug: collate-ontologies-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Optional, review-gated AI proposals for Ontology.
  name: Collate Ontology AI API
  phrasing_intents:
  - id: generateOntologyDomainDraft
    intent: Draft a new domain for the glossary
    question: How do I draft a new domain for my glossary?
  - id: generateOntologySparql
    intent: Generate a SPARQL query for the glossary
    question: Can AI generate a SPARQL query from a question about my glossary?
  - id: suggestOntologyMappings
    intent: Suggest mappings between terms and standards
    question: Can AI suggest which external standards a glossary term maps to?
  - id: suggestOntologyRelationships
    intent: Suggest relationships between terms
    question: Can AI suggest relationships between terms in my glossary?
  phrasing_ops: 4
  slug: collate-ontology-ai-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Governed OWL axioms authored in Ontology.
  name: Collate Ontology Axioms API
  phrasing_intents:
  - id: listOntologyAxioms
    intent: List ontology axioms
    question: What axioms exist in an ontology?
  - id: createOrUpdateOntologyAxiom
    intent: Create or update an ontology axiom
    question: How do I create an axiom in an ontology?
  - id: createOntologyAxiom
    intent: Create an ontology axiom
    question: How do I model a new fact or rule inside an ontology?
  - id: getOntologyAxiomById
    intent: Get an ontology axiom
    question: What does a particular ontology axiom contain?
  - id: deleteOntologyAxiom
    intent: Delete an ontology axiom
    question: How do I delete an axiom from an ontology?
  - id: patchOntologyAxiom
    intent: Patch an ontology axiom
    question: Can I partially update an ontology axiom?
  - id: getEntityAiContextById_48
    intent: Get an axiom's AI context by ID
    question: What business knowledge is attached to an ontology axiom?
  - id: getEntityAiContextByName_48
    intent: Get an entity's AI context
    question: Can I get a LLM-ready knowledge profile for a data entity?
  phrasing_ops: 14
  slug: collate-ontology-axioms-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Typed QTT-style Ontology bulk authoring.
  name: Collate Ontology Bulk API
  phrasing_intents:
  - id: getOntologyBulkResultArtifact
    intent: Download a bulk job's result artifact
    question: Where do I download the typed result file from a completed bulk job?
  - id: cancelOntologyBulkJob
    intent: Cancel an ontology bulk job
    question: Can I stop an ontology bulk job that is still running?
  - id: getOntologyBulkJob
    intent: Get an ontology bulk job
    question: What is the status of a specific ontology bulk job?
  - id: listOntologyBulkJobs
    intent: List ontology bulk jobs
    question: Which ontology bulk jobs have I run?
  - id: submitOntologyBulkOperation
    intent: Validate or create a Draft from a bulk operation
    question: How do I validate a bulk change to a glossary before applying it?
  - id: getOntologyBulkTemplate
    intent: Get the bulk operation CSV template
    question: What does the CSV format need to be for a bulk glossary operation?
  phrasing_ops: 6
  slug: collate-ontology-bulk-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Durable, reversible Ontology authoring sessions.
  name: Collate Ontology Change Sets API
  phrasing_intents:
  - id: applyOntologyChangeSet
    intent: Apply the active operations of a change set
    question: How do I apply the changes in an ontology change set?
  - id: listOntologyChangeSets
    intent: List ontology change sets
    question: Which ontology change sets exist?
  - id: createOntologyChangeSet
    intent: Create an ontology change set
    question: How do I create a change set to edit glossaries?
  - id: getOntologyChangeSetById
    intent: Get an ontology change set
    question: What operations are in a change set?
  - id: deleteOntologyChangeSet
    intent: Delete an ontology change set
    question: How do I delete an ontology change set?
  - id: discardOntologyChangeSet
    intent: Discard an ontology change set
    question: How do I throw away a change set I no longer need?
  - id: getEntityAiContextById_49
    intent: Get an entity's AI context by id
    question: What business knowledge is attached to an entity?
  - id: getEntityAiContextByName_49
    intent: Get an entity's LLM-ready AI context
    question: What AI context would an LLM use to summarize a given entity's profile?
  phrasing_ops: 16
  slug: collate-ontology-change-sets-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Independent ontology definitions governed through approval workflows.
  name: Collate Ontology Concepts API
  slug: collate-ontology-concepts-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Renewable Ontology authoring leases.
  name: Collate Ontology Edit Locks API
  phrasing_intents:
  - id: acquireOntologyEditLock
    intent: Acquire an authoring lease
    question: How do I get a lease to edit an ontology term?
  - id: getOntologyEditLock
    intent: Check an authoring lease
    question: Who holds the edit lease on an ontology term?
  - id: releaseOntologyEditLock
    intent: Release an authoring lease
    question: How do I release my edit lease on an ontology term?
  - id: renewOntologyEditLock
    intent: Renew an authoring lease
    question: Can I extend the time I hold an edit lease?
  phrasing_ops: 4
  slug: collate-ontology-edit-locks-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Version-bound ontology impact analysis.
  name: Collate Ontology Impacts API
  phrasing_intents:
  - id: previewGlossaryTermDeleteImpact
    intent: Preview the impact of deleting a glossary term
    question: What would happen to glossary terms and data assets if I deleted one?
  - id: deleteGlossaryTermWithImpact
    intent: Delete a glossary term with impact confirmation
    question: How do I delete a glossary term after confirming its impact?
  phrasing_ops: 2
  slug: collate-ontology-impacts-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Verified Ontology library catalogue.
  name: Collate Ontology Packs API
  phrasing_intents:
  - id: getOntologyPack
    intent: Get an ontology library pack
    question: What does a particular ontology pack contain?
  - id: installOntologyPack
    intent: Install or dry-run an ontology pack
    question: How do I install an ontology pack into a glossary?
  - id: listOntologyPacks
    intent: List ontology library packs
    question: Which ontology packs are available?
  - id: sampleOntologyPack
    intent: Preview concepts in an ontology pack
    question: Can I preview selected concepts from an ontology pack?
  phrasing_ops: 4
  slug: collate-ontology-packs-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Governed Ontology modeling patterns.
  name: Collate Ontology Patterns API
  phrasing_intents:
  - id: instantiateOntologyPattern
    intent: Create a draft change set from a pattern
    question: How do I turn a data modeling pattern into a draft change set?
  - id: listOntologyPatterns
    intent: List data modeling patterns
    question: What data modeling patterns are available for change sets?
  phrasing_ops: 2
  slug: collate-ontology-patterns-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Independent ontology definitions governed through approval workflows.
  name: Collate Ontology Properties API
  phrasing_intents:
  - id: listOntologyPropertys
    intent: List ontology property definitions
    question: What properties are defined in an ontology?
  - id: createOrUpdateOntologyProperty
    intent: Create or update an ontology property
    question: How do I add a new property to an ontology?
  - id: createOntologyProperty
    intent: Create an ontology property
    question: How do I define a new property in an ontology?
  - id: getOntologyPropertyById
    intent: Get an ontology property
    question: What is defined for a given ontology property?
  - id: deleteOntologyProperty
    intent: Delete an ontology property
    question: How do I remove a property from an ontology?
  - id: patchOntologyProperty
    intent: Patch an ontology property
    question: Can I partially update an ontology property?
  - id: getOntologyPropertyByName
    intent: Get an ontology property
    question: How do I look up one of my ontology properties by its name?
  - id: deleteOntologyPropertyByName
    intent: Delete an ontology property
    question: How do I remove a property from my ontology?
  phrasing_ops: 14
  slug: collate-ontology-properties-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Scoped materialized-inference explanations.
  name: Collate Ontology Reasoning API
  phrasing_intents:
  - id: explainOntologyInference
    intent: Explain an RDF statement in a glossary
    question: Why is a particular data term classified a certain way in a glossary?
  phrasing_ops: 1
  slug: collate-ontology-reasoning-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Governed semantic predicates used to connect ontology concepts.
  name: Collate Ontology Relationship Types API
  slug: collate-ontology-relationship-types-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: Immutable captured ontology definitions and their workflow status.
  name: Collate Ontology Releases API
  phrasing_intents:
  - id: compareOntologyReleases
    intent: Compare definitions between two sealed releases
    question: How do I see what changed between two sealed ontology releases?
  - id: exportOntologyRelease
    intent: Export a sealed ontology release
    question: Can I export the asserted definitions of a sealed ontology release?
  - id: getOntologyRelease
    intent: Get a sealed ontology release
    question: How do I read the definitions of a sealed ontology release?
  - id: getEntityAiContextById_52
    intent: Get an entity's AI context by id
    question: Can I get the glossary terms and metrics applied to an entity?
  - id: getEntityAiContextByName_52
    intent: Get an entity's AI context by name
    question: Can I get an entity's AI context from its fully qualified name?
  - id: getOntologyReleaseMember
    intent: Read one member of a sealed release
    question: How do I read a single member of a sealed ontology release?
  - id: getOntologyReleaseVersion
    intent: Read a release header version
    question: How do I see the header version a sealed release submitted to approval?
  - id: listOntologyReleases
    intent: List sealed ontology releases
    question: Which sealed ontology releases exist?
  phrasing_ops: 14
  slug: collate-ontology-releases-api
- baseURL: https://sandbox.open-metadata.org/api/v1
  baseurl_source: declared
  description: A `SearchIndex` is a index mapping for indexing documents in a `Search Service`.
  name: Collate Search Index API
  phrasing_intents:
  - id: addFollower_12
    intent: Follow and be notified of a search index
    question: How do I follow a search index so I get notified when it changes?
  - id: getSampleData_2
    intent: Get sample data from a search index
    question: What sample data does a search index contain?
  - id: addSampleData_2
    intent: Add sample data to a search index
    question: How do I load sample data into a search index?
  - id: bulkCreateOrUpdateSearchIndexes
    intent: Create or update search indexes in bulk
    question: Can I create or update many search indexes at once?
  - id: listSearchIndexes
    intent: List search indexes
    question: Which search indexes exist in a service?
  - id: createOrUpdateSearchIndex
    intent: Create or update a search index
    question: How do I create a search index if it doesn't exist?
  - id: createSearchIndex
    intent: Create a search index
    question: How do I create a new search index under an existing service?
  - id: getSearchIndexByFQN
    intent: Get a search index by fully qualified name
    question: How do I look up a search index by its fully qualified name?
  phrasing_ops: 24
  slug: collate-search-index-api
artifact_total: 477
asyncapis:
- description: ''
  name: Collate Webhooks
  slug: collate-webhooks
collections:
- collection_type: open
  name: OpenMetadata APIs
  slug: open-collate-openmetadata
common:
- group: agent
  href: https://artifacts.apis.io/collate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/collate/agentic-access/collate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/collate/rules/collate-rules.yml
  title: ''
  type: Spectral
  url: rules/collate-rules.yml
- group: design
  href: https://artifacts.apis.io/collate/json-ld/collate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collate-context.jsonld
- group: design
  href: https://artifacts.apis.io/collate/vocabulary/collate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/collate/errors/collate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collate-problem-types.yml
- group: other
  href: https://artifacts.apis.io/collate/a2a/collate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/collate-a2a.yml
- group: other
  href: https://artifacts.apis.io/collate/hosts/collate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collate-hosts.yml
- group: other
  href: https://artifacts.apis.io/collate/vendors/collate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collate-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.collate.com/
- group: other
  href: https://artifacts.apis.io/collate/capabilities/collate-capability-edges.yml
  title: Collate Business Capability Map
  type: CapabilityMap
  url: capabilities/collate-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/collate/overlays/collate-openmetadata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collate-openmetadata-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://collate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.open-metadata.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.open-metadata.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.open-metadata.org/latest/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.open-metadata.org/latest/quick-start
- group: auth
  href: https://artifacts.apis.io/collate/authentication/collate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collate-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.open-metadata.org/
- group: operate
  title: ''
  type: Support
  url: https://open-metadata.org/community
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-metadata
- group: start
  title: ''
  type: SignUp
  url: https://collate.com/#demo-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collate.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collate.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/collate/mcp/collate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collate/well-known/collate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/collate/well-known/collate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/collate-security.txt
- group: auth
  href: https://artifacts.apis.io/collate/security/collate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/collate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/collate/security/collate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/collate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/collate/security/collate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collate-domain-security.yml
- group: build
  href: https://artifacts.apis.io/collate/cli/collate-cli.yml
  title: ''
  type: CLI
  url: cli/collate-cli.yml
- group: operate
  href: https://artifacts.apis.io/collate/changelog/collate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/collate-changelog.yml
- group: design
  href: https://artifacts.apis.io/collate/lifecycle/collate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collate/conventions/collate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collate-conventions.yml
- group: design
  href: https://artifacts.apis.io/collate/conformance/collate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collate-conformance.yml
- group: design
  href: https://artifacts.apis.io/collate/data-model/collate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/collate-data-model.yml
- group: design
  href: https://artifacts.apis.io/collate/errors/collate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/collate-error-codes.yml
- group: design
  href: https://artifacts.apis.io/collate/asyncapi/collate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/collate-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/collate/terms/collate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collate/privacy/collate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collate/eligibility/collate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collate/ai-preferences/collate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collate/data-license/collate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collate-data-license.yml
coverage:
  detail: Collate's API is provided via the OpenMetadata SaaS platform hosted on sandbox.open-metadata.org, which is not owned by Collate.
  evidence:
  - status: 200
    url: https://sandbox.open-metadata.org/swagger.json
  reason: tenant-only
  state: none
created: '2026-07-17'
description: Collate is the commercial company behind OpenMetadata, the open-source unified metadata platform and data catalog for data and AI. OpenMetadata provides a single place to discover, govern, observe, and collaborate on data assets — databases, tables, dashboards, pipelines, ML models, topics, containers, and API collections/endpoints — with a JSON-schema-first metadata standard, 90+ ingestion connectors, data quality and profiling, lineage, glossary, and role-based access control. Everything in the product is driven by a comprehensive JWT-authenticated REST API (plus Python and Java SDKs, a `metadata` CLI, webhook change-events, and a hosted MCP server), making the metadata layer fully programmable for humans, AI assistants, and agents. Collate offers a managed, enterprise SaaS edition of OpenMetadata. Backed by CRV and Redpoint Ventures.
image: https://avatars.githubusercontent.com/u/74767841
json_schemas:
- name: AcquireOntologyEditLock
  property_count: 5
  slug: collate-acquire-ontology-edit-lock
- name: ActivityEventList
  property_count: 5
  slug: collate-activity-event-list
- name: ActivityEvent
  property_count: 13
  slug: collate-activity-event
- name: AddLineage
  property_count: 1
  slug: collate-add-lineage
- name: AgentExecutionList
  property_count: 5
  slug: collate-agent-execution-list
- name: AgentExecution
  property_count: 21
  slug: collate-agent-execution
- name: AggregationRequest
  property_count: 9
  slug: collate-aggregation-request
- name: AIApplicationList
  property_count: 5
  slug: collate-aiapplication-list
- name: AIApplication
  property_count: 54
  slug: collate-aiapplication
- name: AIGovernanceBulkTriageRequest
  property_count: 3
  slug: collate-aigovernance-bulk-triage-request
- name: AIGovernancePolicyList
  property_count: 5
  slug: collate-aigovernance-policy-list
- name: AIGovernancePolicy
  property_count: 47
  slug: collate-aigovernance-policy
- name: AIGovernanceTransitionRequest
  property_count: 1
  slug: collate-aigovernance-transition-request
- name: AnnouncementList
  property_count: 5
  slug: collate-announcement-list
- name: Announcement
  property_count: 39
  slug: collate-announcement
- name: ApiService
  property_count: 37
  slug: collate-api-service
- name: APICollectionList
  property_count: 5
  slug: collate-apicollection-list
- name: APICollection
  property_count: 35
  slug: collate-apicollection
- name: APIEndpointList
  property_count: 5
  slug: collate-apiendpoint-list
- name: APIEndpoint
  property_count: 38
  slug: collate-apiendpoint
- name: APIServiceList
  property_count: 5
  slug: collate-apiservice-list
- name: AppMarketPlaceDefinition
  property_count: 55
  slug: collate-app-market-place-definition
- name: AppRunRecord
  property_count: 15
  slug: collate-app-run-record
- name: App
  property_count: 60
  slug: collate-app
- name: ApplyOntologyChangeSet
  property_count: 1
  slug: collate-apply-ontology-change-set
- name: AssetKey
  property_count: 2
  slug: collate-asset-key
- name: AssetKnowledge
  property_count: 3
  slug: collate-asset-knowledge
- name: BotList
  property_count: 5
  slug: collate-bot-list
- name: Bot
  property_count: 33
  slug: collate-bot
- name: BulkColumnUpdateRequest
  property_count: 11
  slug: collate-bulk-column-update-request
- name: BulkMoveFilesRequest
  property_count: 2
  slug: collate-bulk-move-files-request
- name: BulkOperationResult
  property_count: 8
  slug: collate-bulk-operation-result
- name: CaptureOntologyRelease
  property_count: 5
  slug: collate-capture-ontology-release
- name: ChangeEvent
  property_count: 15
  slug: collate-change-event
- name: ChartList
  property_count: 5
  slug: collate-chart-list
- name: Chart
  property_count: 36
  slug: collate-chart
- name: Classification
  property_count: 37
  slug: collate-classification
- name: Column
  property_count: 18
  slug: collate-column
- name: ContainerList
  property_count: 5
  slug: collate-container-list
- name: Container
  property_count: 43
  slug: collate-container
- name: ContextFileList
  property_count: 5
  slug: collate-context-file-list
- name: ContextFile
  property_count: 48
  slug: collate-context-file
- name: ContextMemoryList
  property_count: 5
  slug: collate-context-memory-list
- name: ContextMemory
  property_count: 57
  slug: collate-context-memory
- name: ContextRule
  property_count: 12
  slug: collate-context-rule
- name: CreateAIApplication
  property_count: 30
  slug: collate-create-aiapplication
- name: CreateAIFrameworkControl
  property_count: 14
  slug: collate-create-aiframework-control
- name: CreateAIGovernanceFramework
  property_count: 19
  slug: collate-create-aigovernance-framework
- name: CreateAIGovernancePolicy
  property_count: 20
  slug: collate-create-aigovernance-policy
- name: CreateAnnouncement
  property_count: 7
  slug: collate-create-announcement
- name: CreateApiService
  property_count: 13
  slug: collate-create-api-service
- name: CreateAPICollection
  property_count: 14
  slug: collate-create-apicollection
- name: CreateAPIEndpoint
  property_count: 17
  slug: collate-create-apiendpoint
- name: CreateAppMarketPlaceDefinitionReq
  property_count: 33
  slug: collate-create-app-market-place-definition-req
- name: CreateApp
  property_count: 16
  slug: collate-create-app
- name: CreateAuditReport
  property_count: 16
  slug: collate-create-audit-report
- name: CreateBot
  property_count: 13
  slug: collate-create-bot
- name: CreateChart
  property_count: 15
  slug: collate-create-chart
- name: CreateClassification
  property_count: 13
  slug: collate-create-classification
- name: CreateContainer
  property_count: 20
  slug: collate-create-container
- name: CreateContextFile
  property_count: 20
  slug: collate-create-context-file
- name: CreateContextMemory
  property_count: 29
  slug: collate-create-context-memory
- name: CreateConversation
  property_count: 2
  slug: collate-create-conversation
- name: CreateDashboardDataModel
  property_count: 18
  slug: collate-create-dashboard-data-model
- name: CreateDashboard
  property_count: 17
  slug: collate-create-dashboard
- name: CreateDashboardService
  property_count: 14
  slug: collate-create-dashboard-service
- name: CreateDataContract
  property_count: 23
  slug: collate-create-data-contract
- name: CreateDataQualityDimension
  property_count: 12
  slug: collate-create-data-quality-dimension
- name: CreateDatabaseSchema
  property_count: 14
  slug: collate-create-database-schema
- name: CreateDatabase
  property_count: 15
  slug: collate-create-database
- name: CreateDatabaseService
  property_count: 14
  slug: collate-create-database-service
- name: CreateDirectory
  property_count: 20
  slug: collate-create-directory
- name: CreateDocument
  property_count: 13
  slug: collate-create-document
- name: CreateDriveService
  property_count: 14
  slug: collate-create-drive-service
- name: CreateEventSubscription
  property_count: 23
  slug: collate-create-event-subscription
- name: CreateFile
  property_count: 25
  slug: collate-create-file
- name: CreateFolder
  property_count: 13
  slug: collate-create-folder
- name: CreateGlossary
  property_count: 12
  slug: collate-create-glossary
- name: CreateGlossaryTerm
  property_count: 20
  slug: collate-create-glossary-term
- name: CreateIngestionPipeline
  property_count: 19
  slug: collate-create-ingestion-pipeline
- name: CreateIntakeForm
  property_count: 14
  slug: collate-create-intake-form
- name: CreateLearningResource
  property_count: 18
  slug: collate-create-learning-resource
- name: CreateLLMModel
  property_count: 25
  slug: collate-create-llmmodel
- name: CreateLLMService
  property_count: 13
  slug: collate-create-llmservice
- name: CreateMcpServer
  property_count: 27
  slug: collate-create-mcp-server
- name: CreateMcpService
  property_count: 13
  slug: collate-create-mcp-service
- name: CreateMetadataService
  property_count: 13
  slug: collate-create-metadata-service
- name: CreateMetricGroup
  property_count: 12
  slug: collate-create-metric-group
- name: CreateMetric
  property_count: 21
  slug: collate-create-metric
- name: CreateMlModel
  property_count: 20
  slug: collate-create-ml-model
- name: CreateMlModelService
  property_count: 14
  slug: collate-create-ml-model-service
- name: CreateNotificationTemplate
  property_count: 12
  slug: collate-create-notification-template
- name: CreateOntologyAxiom
  property_count: 19
  slug: collate-create-ontology-axiom
- name: CreateOntologyChangeSet
  property_count: 18
  slug: collate-create-ontology-change-set
- name: CreateOntologyConcept
  property_count: 20
  slug: collate-create-ontology-concept
- name: CreateOntologyProperty
  property_count: 26
  slug: collate-create-ontology-property
- name: CreateOntology
  property_count: 16
  slug: collate-create-ontology
- name: CreatePage
  property_count: 15
  slug: collate-create-page
- name: CreatePersona
  property_count: 13
  slug: collate-create-persona
- name: CreatePipeline
  property_count: 19
  slug: collate-create-pipeline
- name: CreatePipelineService
  property_count: 15
  slug: collate-create-pipeline-service
- name: CreatePolicy
  property_count: 13
  slug: collate-create-policy
- name: CreatePost
  property_count: 1
  slug: collate-create-post
- name: CreatePromptTemplate
  property_count: 15
  slug: collate-create-prompt-template
- name: CreateQuery
  property_count: 22
  slug: collate-create-query
- name: CreateRelationshipType
  property_count: 24
  slug: collate-create-relationship-type
- name: CreateRole
  property_count: 11
  slug: collate-create-role
- name: CreateSearchIndex
  property_count: 15
  slug: collate-create-search-index
- name: CreateSearchService
  property_count: 14
  slug: collate-create-search-service
- name: CreateSecurityService
  property_count: 13
  slug: collate-create-security-service
- name: CreateSpreadsheet
  property_count: 21
  slug: collate-create-spreadsheet
- name: CreateStorageService
  property_count: 14
  slug: collate-create-storage-service
- name: CreateStoredProcedure
  property_count: 15
  slug: collate-create-stored-procedure
- name: CreateTable
  property_count: 24
  slug: collate-create-table
- name: CreateTag
  property_count: 19
  slug: collate-create-tag
- name: CreateTask
  property_count: 14
  slug: collate-create-task
- name: CreateTeam
  property_count: 21
  slug: collate-create-team
- name: CreateTestCaseResolutionStatus
  property_count: 4
  slug: collate-create-test-case-resolution-status
- name: CreateTestCase
  property_count: 17
  slug: collate-create-test-case
- name: CreateTestDefinition
  property_count: 19
  slug: collate-create-test-definition
- name: CreateTestSuite
  property_count: 13
  slug: collate-create-test-suite
- name: CreateThread
  property_count: 8
  slug: collate-create-thread
- name: CreateTopic
  property_count: 22
  slug: collate-create-topic
- name: CreateType
  property_count: 13
  slug: collate-create-type
- name: CreateUser
  property_count: 26
  slug: collate-create-user
- name: CreateWorkflowDefinition
  property_count: 15
  slug: collate-create-workflow-definition
- name: CreateWorksheet
  property_count: 20
  slug: collate-create-worksheet
- name: CsvImportResult
  property_count: 7
  slug: collate-csv-import-result
- name: CSVExportResponse
  property_count: 2
  slug: collate-csvexport-response
- name: CustomProperty
  property_count: 5
  slug: collate-custom-property
- name: DailyCount
  property_count: 2
  slug: collate-daily-count
- name: DashboardDataModelList
  property_count: 5
  slug: collate-dashboard-data-model-list
- name: DashboardDataModel
  property_count: 38
  slug: collate-dashboard-data-model
- name: DashboardList
  property_count: 5
  slug: collate-dashboard-list
- name: Dashboard
  property_count: 38
  slug: collate-dashboard
- name: DashboardServiceList
  property_count: 5
  slug: collate-dashboard-service-list
- name: DashboardService
  property_count: 37
  slug: collate-dashboard-service
- name: DataContractList
  property_count: 5
  slug: collate-data-contract-list
- name: DataContractResult
  property_count: 11
  slug: collate-data-contract-result
- name: DataContract
  property_count: 50
  slug: collate-data-contract
- name: DataModelColumnList
  property_count: 5
  slug: collate-data-model-column-list
- name: DataModel
  property_count: 12
  slug: collate-data-model
- name: DataProduct
  property_count: 40
  slug: collate-data-product
- name: DataQualityDimensionList
  property_count: 6
  slug: collate-data-quality-dimension-list
- name: DataQualityDimension
  property_count: 32
  slug: collate-data-quality-dimension
- name: DataQualityReport
  property_count: 2
  slug: collate-data-quality-report
- name: DatabaseList
  property_count: 5
  slug: collate-database-list
- name: DatabaseSchemaList
  property_count: 5
  slug: collate-database-schema-list
- name: DatabaseSchema
  property_count: 38
  slug: collate-database-schema
- name: Database
  property_count: 39
  slug: collate-database
- name: DatabaseServiceList
  property_count: 5
  slug: collate-database-service-list
- name: DatabaseService
  property_count: 37
  slug: collate-database-service
- name: DeleteOntologyResource
  property_count: 4
  slug: collate-delete-ontology-resource
- name: DirectoryList
  property_count: 5
  slug: collate-directory-list
- name: Directory
  property_count: 41
  slug: collate-directory
- name: DocumentList
  property_count: 5
  slug: collate-document-list
- name: Document
  property_count: 34
  slug: collate-document
- name: DriveServiceList
  property_count: 5
  slug: collate-drive-service-list
- name: DriveService
  property_count: 37
  slug: collate-drive-service
- name: EmailTemplate
  property_count: 2
  slug: collate-email-template
- name: EntityHistory
  property_count: 2
  slug: collate-entity-history
- name: EntityLineage
  property_count: 4
  slug: collate-entity-lineage
- name: EntityReference
  property_count: 9
  slug: collate-entity-reference
- name: EntityUsage
  property_count: 2
  slug: collate-entity-usage
- name: EventSubscriptionDiagnosticInfo
  property_count: 10
  slug: collate-event-subscription-diagnostic-info
- name: EventSubscription
  property_count: 44
  slug: collate-event-subscription
- name: ExportQuery
  property_count: 0
  slug: collate-export-query
- name: FileList
  property_count: 5
  slug: collate-file-list
- name: File
  property_count: 50
  slug: collate-file
- name: FolderList
  property_count: 5
  slug: collate-folder-list
- name: ForkAIGovernanceFrameworkRequest
  property_count: 2
  slug: collate-fork-aigovernance-framework-request
- name: FormDataContentDisposition
  property_count: 8
  slug: collate-form-data-content-disposition
- name: FoundContext
  property_count: 3
  slug: collate-found-context
- name: Glossary
  property_count: 37
  slug: collate-glossary
- name: GlossaryTerm
  property_count: 43
  slug: collate-glossary-term
- name: HydrateLineageRequest
  property_count: 3
  slug: collate-hydrate-lineage-request
- name: IngestionPipelineList
  property_count: 5
  slug: collate-ingestion-pipeline-list
- name: IngestionPipeline
  property_count: 45
  slug: collate-ingestion-pipeline
- name: InstallOntologyPack
  property_count: 3
  slug: collate-install-ontology-pack
- name: InstantiateOntologyPattern
  property_count: 8
  slug: collate-instantiate-ontology-pattern
- name: IntakeChecksResponse
  property_count: 1
  slug: collate-intake-checks-response
- name: IntakeFormList
  property_count: 5
  slug: collate-intake-form-list
- name: IntakeForm
  property_count: 36
  slug: collate-intake-form
- name: JsonPatch
  property_count: 0
  slug: collate-json-patch
- name: LearningResourceList
  property_count: 5
  slug: collate-learning-resource-list
- name: LearningResource
  property_count: 39
  slug: collate-learning-resource
- name: LineageDetails
  property_count: 11
  slug: collate-lineage-details
- name: LineagePaginationInfo
  property_count: 6
  slug: collate-lineage-pagination-info
- name: LLMModelList
  property_count: 5
  slug: collate-llmmodel-list
- name: LLMModel
  property_count: 51
  slug: collate-llmmodel
- name: LLMServiceList
  property_count: 5
  slug: collate-llmservice-list
- name: LLMService
  property_count: 38
  slug: collate-llmservice
- name: McpExecutionList
  property_count: 5
  slug: collate-mcp-execution-list
- name: McpExecution
  property_count: 23
  slug: collate-mcp-execution
- name: McpServerList
  property_count: 5
  slug: collate-mcp-server-list
- name: McpServer
  property_count: 51
  slug: collate-mcp-server
- name: McpServiceList
  property_count: 5
  slug: collate-mcp-service-list
- name: McpService
  property_count: 37
  slug: collate-mcp-service
- name: MessagingService
  property_count: 37
  slug: collate-messaging-service
- name: MetadataServiceList
  property_count: 5
  slug: collate-metadata-service-list
- name: MetadataService
  property_count: 37
  slug: collate-metadata-service
- name: MetricGroupList
  property_count: 6
  slug: collate-metric-group-list
- name: MetricGroup
  property_count: 34
  slug: collate-metric-group
- name: Metric
  property_count: 43
  slug: collate-metric
- name: MetricsList
  property_count: 5
  slug: collate-metrics-list
- name: MlModelList
  property_count: 5
  slug: collate-ml-model-list
- name: MlModel
  property_count: 41
  slug: collate-ml-model
- name: MlModelServiceList
  property_count: 5
  slug: collate-ml-model-service-list
- name: MlModelService
  property_count: 37
  slug: collate-ml-model-service
- name: NativeOntologyDataGraphPageRequest
  property_count: 2
  slug: collate-native-ontology-data-graph-page-request
- name: NotificationTemplateList
  property_count: 5
  slug: collate-notification-template-list
- name: NotificationTemplateRenderRequest
  property_count: 4
  slug: collate-notification-template-render-request
- name: NotificationTemplate
  property_count: 35
  slug: collate-notification-template
- name: NotificationTemplateSendRequest
  property_count: 2
  slug: collate-notification-template-send-request
- name: ODCSDataContract
  property_count: 23
  slug: collate-odcsdata-contract
- name: OntologyBulkRequest
  property_count: 9
  slug: collate-ontology-bulk-request
- name: OntologyChangeSetCommand
  property_count: 1
  slug: collate-ontology-change-set-command
- name: OntologyConceptQuery
  property_count: 6
  slug: collate-ontology-concept-query
- name: OntologyDomainDraftRequest
  property_count: 6
  slug: collate-ontology-domain-draft-request
- name: OntologyInferenceExplanationRequest
  property_count: 2
  slug: collate-ontology-inference-explanation-request
- name: OntologyRelationshipSuggestionRequest
  property_count: 6
  slug: collate-ontology-relationship-suggestion-request
- name: OpenLineageBatchRequest
  property_count: 1
  slug: collate-open-lineage-batch-request
- name: OpenLineageResponse
  property_count: 5
  slug: collate-open-lineage-response
- name: OpenLineageRunEvent
  property_count: 8
  slug: collate-open-lineage-run-event
- name: OrphanCleanupResponse
  property_count: 2
  slug: collate-orphan-cleanup-response
- name: OverrideChangeRequest
  property_count: 2
  slug: collate-override-change-request
- name: PageList
  property_count: 5
  slug: collate-page-list
- name: Page
  property_count: 43
  slug: collate-page
- name: PermissionDebugInfo
  property_count: 5
  slug: collate-permission-debug-info
- name: PermissionEvaluationDebugInfo
  property_count: 8
  slug: collate-permission-evaluation-debug-info
- name: PersonaContextDefinition
  property_count: 7
  slug: collate-persona-context-definition
- name: PersonaList
  property_count: 5
  slug: collate-persona-list
- name: Persona
  property_count: 36
  slug: collate-persona
- name: PersonalAccessTokenList
  property_count: 5
  slug: collate-personal-access-token-list
- name: PersonalAccessToken
  property_count: 6
  slug: collate-personal-access-token
- name: PipelineMetrics
  property_count: 10
  slug: collate-pipeline-metrics
- name: PipelineObservability
  property_count: 8
  slug: collate-pipeline-observability
- name: Pipeline
  property_count: 42
  slug: collate-pipeline
- name: PipelineServiceList
  property_count: 5
  slug: collate-pipeline-service-list
- name: PipelineService
  property_count: 37
  slug: collate-pipeline-service
- name: PipelineStatus
  property_count: 8
  slug: collate-pipeline-status
- name: PolicyList
  property_count: 5
  slug: collate-policy-list
- name: Policy
  property_count: 40
  slug: collate-policy
- name: PostList
  property_count: 5
  slug: collate-post-list
- name: PreviewNativeOntologyImport
  property_count: 3
  slug: collate-preview-native-ontology-import
- name: PreviewSearchRequest
  property_count: 14
  slug: collate-preview-search-request
- name: ProgressUpdate
  property_count: 10
  slug: collate-progress-update
- name: PromptTemplateList
  property_count: 5
  slug: collate-prompt-template-list
- name: PromptTemplate
  property_count: 41
  slug: collate-prompt-template
- name: QueryCostRecord
  property_count: 10
  slug: collate-query-cost-record
- name: QueryList
  property_count: 5
  slug: collate-query-list
- name: Query
  property_count: 43
  slug: collate-query
- name: RdfReindexFailuresResponse
  property_count: 4
  slug: collate-rdf-reindex-failures-response
- name: RecognizerFeedback
  property_count: 13
  slug: collate-recognizer-feedback
- name: ReindexFailuresResponse
  property_count: 4
  slug: collate-reindex-failures-response
- name: ReportList
  property_count: 5
  slug: collate-report-list
- name: Report
  property_count: 32
  slug: collate-report
- name: ResolveTask
  property_count: 5
  slug: collate-resolve-task
- name: ResourcePermissionList
  property_count: 5
  slug: collate-resource-permission-list
- name: Response
  property_count: 17
  slug: collate-response
- name: RestoreEntity
  property_count: 1
  slug: collate-restore-entity
- name: ResultList
  property_count: 5
  slug: collate-result-list
- name: RoleList
  property_count: 5
  slug: collate-role-list
- name: Role
  property_count: 38
  slug: collate-role
- name: ScimGroup
  property_count: 7
  slug: collate-scim-group
- name: ScimPatchOp
  property_count: 2
  slug: collate-scim-patch-op
- name: ScimUser
  property_count: 14
  slug: collate-scim-user
- name: SearchIndexFieldList
  property_count: 6
  slug: collate-search-index-field-list
- name: SearchIndexList
  property_count: 5
  slug: collate-search-index-list
- name: SearchIndex
  property_count: 37
  slug: collate-search-index
- name: SearchLineageResult
  property_count: 4
  slug: collate-search-lineage-result
- name: SearchServiceList
  property_count: 5
  slug: collate-search-service-list
- name: SearchService
  property_count: 37
  slug: collate-search-service
- name: SearchStatsResponse
  property_count: 12
  slug: collate-search-stats-response
- name: SecurityServiceList
  property_count: 5
  slug: collate-security-service-list
- name: SecurityService
  property_count: 37
  slug: collate-security-service
- name: ServicesOverview
  property_count: 6
  slug: collate-services-overview
- name: SparqlQuery
  property_count: 6
  slug: collate-sparql-query
- name: SpreadsheetList
  property_count: 5
  slug: collate-spreadsheet-list
- name: Spreadsheet
  property_count: 44
  slug: collate-spreadsheet
- name: StorageServiceList
  property_count: 5
  slug: collate-storage-service-list
- name: StorageService
  property_count: 37
  slug: collate-storage-service
- name: StoredProcedureList
  property_count: 5
  slug: collate-stored-procedure-list
- name: StoredProcedure
  property_count: 40
  slug: collate-stored-procedure
- name: SubscriptionDestination
  property_count: 10
  slug: collate-subscription-destination
- name: SubscriptionStatus
  property_count: 7
  slug: collate-subscription-status
- name: Suggest
  property_count: 3
  slug: collate-suggest
- name: TableProfilerConfig
  property_count: 10
  slug: collate-table-profiler-config
- name: Table
  property_count: 59
  slug: collate-table
- name: Tag
  property_count: 41
  slug: collate-tag
- name: TaskCount
  property_count: 6
  slug: collate-task-count
- name: TaskFormSchemaList
  property_count: 5
  slug: collate-task-form-schema-list
- name: TaskFormSchema
  property_count: 42
  slug: collate-task-form-schema
- name: TaskList
  property_count: 5
  slug: collate-task-list
- name: Task
  property_count: 60
  slug: collate-task
- name: TeamList
  property_count: 5
  slug: collate-team-list
- name: Team
  property_count: 47
  slug: collate-team
- name: TemplateValidationResponse
  property_count: 4
  slug: collate-template-validation-response
- name: TestCaseDimensionResultList
  property_count: 5
  slug: collate-test-case-dimension-result-list
- name: TestCaseResolutionStatusResultList
  property_count: 5
  slug: collate-test-case-resolution-status-result-list
- name: TestCaseResolutionStatus
  property_count: 10
  slug: collate-test-case-resolution-status
- name: TestCaseResult
  property_count: 17
  slug: collate-test-case-result
- name: TestCase
  property_count: 50
  slug: collate-test-case
- name: TestConnectionResult
  property_count: 3
  slug: collate-test-connection-result
- name: TestDefinitionList
  property_count: 5
  slug: collate-test-definition-list
- name: TestDefinition
  property_count: 43
  slug: collate-test-definition
- name: TestSuite_2
  property_count: 46
  slug: collate-test-suite-2
- name: TestSuiteList
  property_count: 5
  slug: collate-test-suite-list
- name: TestSuite
  property_count: 45
  slug: collate-test-suite
- name: TestSummary
  property_count: 6
  slug: collate-test-summary
- name: ThreadCountList
  property_count: 5
  slug: collate-thread-count-list
- name: ThreadList
  property_count: 5
  slug: collate-thread-list
- name: Thread
  property_count: 26
  slug: collate-thread
- name: TopicList
  property_count: 5
  slug: collate-topic-list
- name: TopicSchemaFieldList
  property_count: 6
  slug: collate-topic-schema-field-list
- name: Topic
  property_count: 44
  slug: collate-topic
- name: TranslationResponse
  property_count: 2
  slug: collate-translation-response
- name: TypeList
  property_count: 5
  slug: collate-type-list
- name: Type
  property_count: 36
  slug: collate-type
- name: UpdateOntologyChangeSet
  property_count: 3
  slug: collate-update-ontology-change-set
- name: UpdateOntologyConceptBinding
  property_count: 2
  slug: collate-update-ontology-concept-binding
- name: UserList
  property_count: 5
  slug: collate-user-list
- name: User
  property_count: 53
  slug: collate-user
- name: VectorSearchRequest
  property_count: 6
  slug: collate-vector-search-request
- name: VectorSearchResponse
  property_count: 4
  slug: collate-vector-search-response
- name: VoteRequest
  property_count: 1
  slug: collate-vote-request
- name: WithdrawChangeRequest
  property_count: 2
  slug: collate-withdraw-change-request
- name: WorkflowDefinitionList
  property_count: 5
  slug: collate-workflow-definition-list
- name: WorkflowDefinition
  property_count: 38
  slug: collate-workflow-definition
- name: WorkflowInstanceResultList
  property_count: 5
  slug: collate-workflow-instance-result-list
- name: WorkflowInstance
  property_count: 8
  slug: collate-workflow-instance
- name: WorkflowInstanceStateResultList
  property_count: 5
  slug: collate-workflow-instance-state-result-list
- name: WorkflowInstanceState
  property_count: 8
  slug: collate-workflow-instance-state
- name: WorksheetColumnList
  property_count: 6
  slug: collate-worksheet-column-list
- name: WorksheetList
  property_count: 5
  slug: collate-worksheet-list
- name: Worksheet
  property_count: 42
  slug: collate-worksheet
jsonld:
- class_count: 120
  name: Collate Context
  property_count: 478
  slug: collate-context
layout: provider
mcp_servers:
- description: OpenMetadata (the product Collate commercializes) ships a hosted, remote MCP (Model Context Protocol) server. The public sandbox exposes it at https://sandbox.open-metadata.org/mcp and advertises a fu
  name: Collate MCP Server
  slug: openmetadata
modified: '2026-07-18'
name: Collate
nav: Providers
network: true
overview: 'Collate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 127 APIs, including Activity Stream API, Agent Executions API, AI Applications API, and 124 more. Tagged areas include Company, Data, Metadata, Data Catalog, and Data Governance.


  The Collate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Collate''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, signup flow, and 36 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Collate API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 6
    warn: 13
  slug: collate-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 56.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.76
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 35.6
    contract_quality: 70.9
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 99.2
      total: 128
    mcp: first-party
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
    score: 61.1
screenshot: https://apis.io/screenshots/collate/collate-2026-07-25T210043.png
security:
- kind: authentication
  name: Collate Authentication
  slug: collate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Collate Domain Security
  slug: collate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Collate Vulnerability Disclosure
  slug: collate-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: collate-create-and-list-api-collections
  slug: collate-create-and-list-api-collections
  url: https://artifacts.apis.io/collate/skills/collate-create-and-list-api-collections.md
- name: collate-create-and-retrieve-storage-service
  slug: collate-create-and-retrieve-storage-service
  url: https://artifacts.apis.io/collate/skills/collate-create-and-retrieve-storage-service.md
- name: collate-create-api-endpoint
  slug: collate-create-api-endpoint
  url: https://artifacts.apis.io/collate/skills/collate-create-api-endpoint.md
- name: collate-create-schema-add-follower-get-config
  slug: collate-create-schema-add-follower-get-config
  url: https://artifacts.apis.io/collate/skills/collate-create-schema-add-follower-get-config.md
- name: collate-create-table-with-sample-data
  slug: collate-create-table-with-sample-data
  url: https://artifacts.apis.io/collate/skills/collate-create-table-with-sample-data.md
slug: collate
tags:
- Company
- Data
- Metadata
- Data Catalog
- Data Governance
- Data Discovery
- Data Quality
- Data Lineage
- Open Source
website: https://collate.com/
---
