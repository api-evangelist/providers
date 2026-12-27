---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 188
  human_in_the_loop: 10
  name: ALTR Agentic Access
  operation_count: 375
  slug: altr-agentic-access
  summary_line: 375 operations · 188 acting · 10 human-in-the-loop
api_count: 21
apis:
- description: Tokenizes and detokenizes sensitive data through ALTR's token vault for analytics and transactional workloads, including bring-your-own-key. The public reference endpoint returns HTTP 403 to anonymous
  name: Vaulted Tokenization API
  slug: vaulted-tokenization-api
- description: Manages the keys and tweaks used for ALTR Format-Preserving Encryption (FPE). The reference is served per organization at https://<organization-id>.kma.live.altr.com/v1/docs, so no anonymous machine-r
  name: Key Management API (KMA)
  slug: key-management-api-kma
- description: Official open-source Model Context Protocol server published by ALTR, exposing 156 tools across 13 domains (databases, tags, policies, classification, access management, access requests, audits, audit
  name: ALTR MCP Server
  slug: altr-mcp-server
- baseURL: https://api.live.altr.com/v1/unified-policy/management
  baseurl_source: contract
  description: The access_request API from ALTR — 5 operation(s) for access_request.
  name: ALTR Access Request API
  phrasing_intents:
  - id: createAccessRequest
    intent: Submit an access request
    question: How do I request access to a connection?
  - id: getAccessRequests
    intent: List access requests
    question: Which users have submitted access requests?
  - id: getAccessRequestById
    intent: Get an access request
    question: What are the details of one access request?
  - id: approveAccessRequest
    intent: Approve an access request
    question: How do I approve an access request?
  - id: denyAccessRequest
    intent: Deny an access request
    question: How do I reject an access request?
  - id: cancelAccessRequest
    intent: Cancel an access request
    question: How do I withdraw an access request I submitted?
  phrasing_ops: 6
  slug: altr-access-request-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about administrators
  name: ALTR Administrators API
  phrasing_intents:
  - id: administrators|get-all-administrators
    intent: List administrators in the organization
    question: Who are the administrators in my organization?
  - id: administrators|create-administrator
    intent: Invite a new administrator
    question: How do I add a new administrator to the organization?
  - id: administrators|get-administrator
    intent: Get an administrator
    question: What role and status does a specific administrator have?
  - id: administrators|update-administrator
    intent: Update an administrator
    question: How do I change an administrator's role or unlock their account?
  - id: administrators|resend-token
    intent: Resend an administrator invite
    question: How do I resend the invite email to an administrator who hasn't accepted?
  phrasing_ops: 5
  slug: altr-administrators-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Agent API from ALTR — 2 operation(s) for agent.
  name: ALTR Agent API
  phrasing_intents:
  - id: getAgentsByAgentIdInstances
    intent: List an agent's instances
    question: Which instances of an agent have checked in recently?
  - id: deleteAgentsByAgentIdInstancesByInstanceId
    intent: Delete an agent instance
    question: How do I remove an old agent instance?
  - id: getAgentsByAgentIdInstancesByInstanceId
    intent: Get an agent instance
    question: How do I look up one instance of an agent?
  phrasing_ops: 3
  slug: altr-agent-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Agent Tasks API from ALTR — 2 operation(s) for agent tasks.
  name: ALTR Agent Tasks API
  phrasing_intents:
  - id: getAgentsByAgentIdTasks
    intent: List an agent's tasks
    question: What tasks are configured for a given agent?
  - id: postAgentsByAgentIdTasks
    intent: Create a task for an agent
    question: How do I add a new task to an agent?
  - id: deleteAgentsByAgentIdTasksByTaskId
    intent: Delete an agent task
    question: How do I remove a task from an agent?
  - id: getAgentsByAgentIdTasksByTaskId
    intent: Get an agent task
    question: What configuration does a specific task on an agent have?
  - id: patchAgentsByAgentIdTasksByTaskId
    intent: Update an agent task
    question: Can I change the schedule of an existing agent task?
  phrasing_ops: 5
  slug: altr-agent-tasks-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Agents API from ALTR — 2 operation(s) for agents.
  name: ALTR Agents API
  phrasing_intents:
  - id: getAgents
    intent: List Agents
    question: Which Agents are configured in my organization?
  - id: postAgents
    intent: Create an Agent
    question: How do I create a new Agent?
  - id: deleteAgentsByAgentId
    intent: Delete an Agent
    question: Can I delete an Agent that still has tasks?
  - id: getAgentsByAgentId
    intent: Get an Agent
    question: What type is a particular Agent?
  - id: patchAgentsByAgentId
    intent: Update an Agent
    question: How do I rename an Agent?
  phrasing_ops: 5
  slug: altr-agents-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Alerts API from ALTR — 4 operation(s) for alerts.
  name: ALTR Alerts API
  phrasing_intents:
  - id: getAlerts
    intent: List data access monitoring alerts
    question: What data access alerts have been raised?
  - id: getAlertsByAlertId
    intent: Get a data access alert
    question: What details are in one data access alert?
  - id: patchAlertsByAlertIdAcknowledge
    intent: Acknowledge a data access alert
    question: How do I acknowledge an active data access alert?
  - id: getAlertsByAlertIdComments
    intent: List comments on an alert
    question: What comments have been left on an alert?
  - id: postAlertsByAlertIdComments
    intent: Comment on an alert
    question: How do I add an investigation comment to an alert?
  phrasing_ops: 5
  slug: altr-alerts-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The ALTR Managed Collections API from ALTR — 8 operation(s) for altr managed collections.
  name: ALTR Managed Collections API
  phrasing_intents:
  - id: getCollectionsAltrManagedClassifiers
    intent: List ALTR managed regex classifiers
    question: Which ALTR managed regex classifiers can I import?
  - id: postCollectionsAltrManagedImport
    intent: Import ALTR managed regex classifiers
    question: How do I import the ALTR Managed regex classifiers into my org?
  - id: postCollectionsAltrManagedImportAll
    intent: Import all ALTR managed collections
    question: Can I sync every ALTR managed collection to its latest version at once?
  - id: getCollectionsAltrManagedTimestamp
    intent: Check ALTR managed regex classifier version
    question: When were the ALTR managed regex classifiers last updated?
  - id: getCollectionsAltrManagedTimestamps
    intent: Check version of all ALTR managed collections
    question: Which ALTR managed collections are out of date?
  - id: getCollectionsAltrManagedBySlugClassifiers
    intent: List ALTR managed classifiers for a collection
    question: What classifiers are available for a specific ALTR managed collection?
  - id: postCollectionsAltrManagedBySlugImport
    intent: Import one ALTR managed collection
    question: How do I import only the ALTR managed AWS Comprehend collection?
  - id: getCollectionsAltrManagedBySlugTimestamp
    intent: Check version of one ALTR managed collection
    question: When was a specific ALTR managed collection last updated?
  phrasing_ops: 8
  slug: altr-altr-managed-collections-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about anomalies
  name: ALTR Anomalies API
  phrasing_intents:
  - id: getAnomalies
    intent: List anomalies
    question: Which anomalies are still open?
  - id: getAnomalyDetails
    intent: Get an anomaly's details
    question: What details are stored for a specific anomaly?
  - id: archiveAnomaly
    intent: Archive an anomaly
    question: How do I close an anomaly?
  - id: addAnomalyNote
    intent: Add a note to an anomaly
    question: Can I annotate an anomaly with a note?
  phrasing_ops: 4
  slug: altr-anomalies-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about applications
  name: ALTR Applications API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications are registered in ALTR?
  - id: createApplication
    intent: Create an application
    question: How do I register a new application with ALTR?
  - id: getApplication
    intent: Get an application
    question: What are the details of one application?
  - id: patchApplication
    intent: Update an application
    question: How do I change an application's status or description?
  phrasing_ops: 4
  slug: altr-applications-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Auth API from ALTR — 3 operation(s) for auth.
  name: ALTR Auth API
  phrasing_intents:
  - id: postServicesByServiceUsersByUserIDAuthKeypair
    intent: Generate a keypair for a service user
    question: How do I generate a new RSA keypair for a service user?
  - id: postServicesByServiceUsersByUserIDAuthPassword
    intent: Create a password for a service user
    question: How do I set a password for a service user?
  - id: postServicesByServiceUsersByUseridAuthByAuthByAuthidSetActive
    intent: Set an auth method as active for a user
    question: How do I make a specific keypair or password the active auth method?
  phrasing_ops: 3
  slug: altr-auth-api
- baseURL: https://api.live.altr.com/v1/tag/auto-tagging
  baseurl_source: contract
  description: The Auto Tagging API API from ALTR — 10 operation(s) for auto tagging api.
  name: ALTR Auto Tagging API
  phrasing_intents:
  - id: getRoot
    intent: List auto tagging configurations
    question: Which databases have auto tagging configured?
  - id: putRoot
    intent: Create or update an auto tagging configuration
    question: How do I auto tag columns in a database based on a classification report?
  - id: deleteRoot
    intent: Delete an auto tagging configuration
    question: How do I remove auto tagging from a database?
  - id: getDatabricksDatabaseIdByDatabaseId
    intent: Get a Databricks auto tagging config
    question: What auto tagging settings apply to a Databricks database?
  - id: getDatabricksDatabaseIdByDatabaseIdCatalogNameByCatalogName
    intent: Get a Databricks auto tagging config
    question: What auto tagging rules are set for a Databricks catalog?
  - id: getDatabricksDatabaseIdByDatabaseIdCatalogNameByCatalogNameSchemaNameBySchemaName
    intent: Get a Databricks schema auto tagging config
    question: What auto tagging rules apply to a Databricks schema?
  - id: getDatabricksDatabaseIdByDatabaseIdCatalogNameByCatalogNameSchemaNameBySchemaNameTableNameByTableName
    intent: Get auto tagging config for a Databricks table
    question: What auto tagging rules apply to one specific Databricks table?
  - id: getMappingIdByMappingID
    intent: Get an auto tagging tag mapping
    question: What tag mapping does a given auto tagging mapping ID use?
  phrasing_ops: 12
  slug: altr-auto-tagging-api-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The batch API from ALTR — 3 operation(s) for batch.
  name: ALTR Batch API
  phrasing_intents:
  - id: postBatch
    intent: Tokenize a batch of values
    question: How do I turn a batch of values into tokens?
  - id: putBatch
    intent: Detokenize a batch of tokens
    question: How do I turn a batch of tokens back into their original values?
  - id: putBatchPartial
    intent: Detokenize a batch with partial failures
    question: Can I detokenize a batch and still get the non-tokens back?
  - id: putBatchDelete
    intent: Delete a batch of tokens
    question: How do I remove tokens from the vault in bulk?
  phrasing_ops: 4
  slug: altr-batch-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about data classification
  name: ALTR Classification API
  phrasing_intents:
  - id: startClassification
    intent: Start a classification job on a database
    question: How do I kick off data classification for a database?
  - id: getClassificationList
    intent: List databases with classification info
    question: Which databases have had classification started or completed?
  - id: classificationStatus
    intent: Get classification status of a database
    question: Has classification finished for a database?
  - id: getClassifierTypes
    intent: List classifier types for a database
    question: What classifier types are available for a database?
  - id: getClassifiedColumnsForAllDatabases
    intent: List columns classified as a type across databases
    question: Which columns across all databases were classified as a given type?
  - id: getClassifiedColumnsForSingleDatabase
    intent: List columns classified as a type for one database
    question: Which columns in a single database were classified as a given type?
  phrasing_ops: 6
  slug: altr-classification-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Classification Jobs API from ALTR — 21 operation(s) for classification jobs.
  name: ALTR Classification Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List classification jobs
    question: Which classification jobs have I run?
  - id: patchJobs
    intent: Pause, resume or cancel a classification job
    question: How do I pause a classification job that is still running?
  - id: postJobs
    intent: Create a classification job (deprecated)
    question: How do I create a classification job with the deprecated create endpoint?
  - id: getJobsActive
    intent: List active classification jobs
    question: What classification jobs are still active?
  - id: postJobsDatabricks
    intent: Create a Databricks Google DLP classification job
    question: How do I classify all tables in a connected Databricks workspace?
  - id: getJobsGroups
    intent: List classification report groups
    question: Which classification runs are grouped together by collection and datasource?
  - id: getJobsGroupsByGroupIdRuns
    intent: List a report group's classification runs
    question: When did each classification run in a report group happen?
  - id: postJobsOltp
    intent: Create an agent-based OLTP classification job
    question: How do I classify a database with a classification agent?
  phrasing_ops: 25
  slug: altr-classification-jobs-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Classifiers API from ALTR — 5 operation(s) for classifiers.
  name: ALTR Classifiers API
  phrasing_intents:
  - id: getClassifiers
    intent: List classifiers
    question: Which classifiers are available for data classification?
  - id: postClassifiers
    intent: Create a classifier
    question: How do I create a classifier that matches email addresses with a regex?
  - id: deleteClassifiersByClassifierName
    intent: Delete a classifier
    question: How do I remove a classifier from all its collections?
  - id: getClassifiersByClassifierName
    intent: Get a classifier
    question: What pattern and thresholds does a specific classifier use?
  - id: patchClassifiersByClassifierName
    intent: Update a classifier
    question: How do I change the pattern of an existing classifier?
  - id: patchClassifiersByClassifierNameCollectionsAppend
    intent: Add collections to a classifier
    question: How do I add several collections to a classifier at once?
  - id: patchClassifiersByClassifierNameCollectionsRemove
    intent: Remove collections from a classifier
    question: How do I take a classifier out of several collections?
  - id: getTags
    intent: List the tag vocabulary
    question: What tag keys and values are in use across classifiers?
  phrasing_ops: 8
  slug: altr-classifiers-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Collections API from ALTR — 5 operation(s) for collections.
  name: ALTR Collections API
  phrasing_intents:
  - id: getCollections
    intent: List classifier collections
    question: Which collections of classifiers exist?
  - id: postCollections
    intent: Create a classifier collection
    question: How do I group classifiers into a collection?
  - id: deleteCollectionsByCollectionName
    intent: Delete a classifier collection
    question: How do I delete a collection?
  - id: getCollectionsByCollectionName
    intent: Get a classifier collection
    question: How many classifiers are in a given collection?
  - id: patchCollectionsByCollectionName
    intent: Update a classifier collection
    question: Can I change the description of an existing collection?
  - id: getCollectionsByCollectionNameClassifiers
    intent: List classifiers in a collection
    question: Which classifiers belong to a collection?
  - id: patchCollectionsByCollectionNameClassifiersAppend
    intent: Add classifiers to a collection
    question: How do I add several classifiers to a collection at once?
  - id: patchCollectionsByCollectionNameClassifiersRemove
    intent: Remove classifiers from a collection
    question: How do I take classifiers out of a collection?
  phrasing_ops: 8
  slug: altr-collections-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Comments API from ALTR — 3 operation(s) for comments.
  name: ALTR Comments API
  phrasing_intents:
  - id: getAuditReportsDefinitionsByDefIdInstancesByInstIdComments
    intent: List comments on a report instance
    question: What comments have been left on an audit report instance?
  - id: postAuditReportsDefinitionsByDefIdInstancesByInstIdComments
    intent: Comment on a report instance
    question: How do I add an investigation note to an audit report instance?
  - id: postAuditReportsDefinitionsByDefIdInstancesByInstIdCommentsByIdPin
    intent: Pin a comment on an audit instance
    question: How do I make a comment appear at the top of an audit instance?
  - id: postAuditReportsDefinitionsByDefIdInstancesByInstIdCommentsByIdUnpin
    intent: Unpin a comment from an audit instance
    question: How do I stop a comment from staying pinned on an audit instance?
  phrasing_ops: 4
  slug: altr-comments-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Configuration information for the ALTRNet
  name: ALTR Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get ALTRNet configuration
    question: What configuration is ALTRNet running with?
  phrasing_ops: 1
  slug: altr-configuration-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Control Plane API from ALTR — 1 operation(s) for control plane.
  name: ALTR Control Plane API
  phrasing_intents:
  - id: getAccessTokens
    intent: List access tokens
    question: Which access tokens have I created?
  - id: postAccessTokens
    intent: Create an access token
    question: How do I create a new access token for a data consumer?
  phrasing_ops: 2
  slug: altr-control-plane-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Protected, Governed, Tokenized, and FPE Columns Endpoints
  name: ALTR Data API
  phrasing_intents:
  - id: get-data
    intent: List governed data fields
    question: Which governed, protected, tokenized or FPE columns exist in my data?
  - id: post-data
    intent: Govern, protect, tokenize or FPE a column
    question: How do I protect a column so it can't be read by unauthorized users?
  - id: get-data-dataId
    intent: Get a governed data field
    question: What protection mode is a particular governed column in?
  - id: delete-data-fieldId
    intent: Delete a governed data field
    question: How do I remove a governed column from a table?
  - id: patch-data-fieldId
    intent: Convert or update a governed data field
    question: Can I convert a governed column to tokenized?
  - id: get-data-fieldId-status
    intent: Check scatter progress of a column
    question: How far along is a column's scatter process?
  - id: get-data-fieldId-metadata
    intent: Get metadata for a column (deprecated)
    question: Can I still read all metadata for a governed column?
  - id: delete-data-fieldId-locks
    intent: Remove column locks
    question: How do I unlink a column from its locks?
  phrasing_ops: 10
  slug: altr-data-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Data Classification/Tagging job endpoints
  name: ALTR Data Discovery API
  phrasing_intents:
  - id: startClassification
    intent: Start a classification job on a database
    question: How do I kick off a data discovery job on one of my databases?
  - id: startClassificationMetastore
    intent: Start a classification job on a metastore
    question: Can I run a classification job on a metastore instead of a database?
  - id: listDBs
    intent: List connected databases
    question: Which databases have I connected to ALTR?
  - id: retrieveJobStatusDB
    intent: Check classification job status for a database
    question: Is any data classification running on this database right now?
  - id: retrieveJobStatusOrg
    intent: Check classification job status for my organization
    question: Which classification jobs has my organization run, and when did each type finish?
  - id: retrieveJobSummaryDB
    intent: Summarize successful classifications for a database
    question: What classification types were found in my database?
  - id: retrieveColumnClassificationsDB
    intent: List columns classified by type for a database
    question: Which columns in my database were classified as PII?
  - id: retrieveColumnClassificationsOrg
    intent: List columns classified by type across the organization
    question: What columns across my organization were classified as PII?
  phrasing_ops: 10
  slug: altr-data-discovery-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Access to column info around available masking types
  name: ALTR Data Masking API
  phrasing_intents:
  - id: columnMaskTypes
    intent: Check which masks a column can use
    question: Which masking strategies can I apply to a column?
  - id: columnMaskTypesArray
    intent: Check masking types for several columns
    question: Can I check masking types for a list of columns at once?
  phrasing_ops: 2
  slug: altr-data-masking-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Information around tagged columns
  name: ALTR Data Tagging API
  phrasing_intents:
  - id: retrieveTags
    intent: List data tags
    question: Which data tags are set up for my client?
  - id: retrieveTagsList
    intent: List tag groupings
    question: What tag groupings exist for my client?
  - id: retrieveTagDetails
    intent: Get details of a tag
    question: Which columns are tagged with a given tag?
  - id: deleteTagValue
    intent: Delete a tag
    question: How do I remove a tag from a column?
  - id: retrieveTagGroupDetails
    intent: Get details of a tag grouping
    question: What does a tag grouping contain?
  - id: deleteTagGroup
    intent: Delete a tag grouping and its tags
    question: How do I delete a tag group and all tags inside it?
  - id: retrieveTaggedColumns
    intent: List columns tagged with a tag
    question: Which columns carry a particular tag?
  phrasing_ops: 7
  slug: altr-data-tagging-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about data sources
  name: ALTR Databases API
  phrasing_intents:
  - id: getDatabases
    intent: List connected databases
    question: Which databases have I connected to ALTR?
  - id: createDatabase
    intent: Connect a new database
    question: How do I connect a new database to ALTR?
  - id: getDatabase
    intent: Get a connected database
    question: What are the details of one connected database?
  - id: deleteDatabase
    intent: Disconnect and remove a database
    question: How do I disconnect a database I no longer use?
  - id: updateDatabase
    intent: Update a connected database
    question: Can I change the display name of a connected database?
  - id: getDatabaseStatus
    intent: Check a database's connectivity status
    question: Is my connected database still reachable?
  - id: updateDatabaseStatus
    intent: Trigger a database status sync
    question: Can I force ALTR to recheck a database's status?
  - id: getSnowflakeAccounts
    intent: List my Snowflake accounts
    question: Which Snowflake accounts are linked to my ALTR user?
  phrasing_ops: 11
  slug: altr-databases-api
- baseURL: https://[Hostname provided by ALTR support]/v1/alpha
  baseurl_source: contract
  description: Operations related to applying tag-based governance policies to Databricks
  name: ALTR Databricks Tag Policy API
  phrasing_intents:
  - id: startTagPolicyApplication
    intent: Apply a tag-based policy to Databricks columns
    question: How do I apply a data governance policy to all Databricks columns tagged with a name?
  - id: getTagPolicyApplicationStatus
    intent: Check a tag-based policy application
    question: Has the tag-based policy application finished?
  phrasing_ops: 2
  slug: altr-databricks-tag-policy-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Definitions API from ALTR — 4 operation(s) for definitions.
  name: ALTR Definitions API
  phrasing_intents:
  - id: getAuditReportsDefinitions
    intent: List audit report definitions
    question: Which audit report definitions exist in my organization?
  - id: postAuditReportsDefinitions
    intent: Create an audit report definition
    question: How do I create a scheduled audit report definition?
  - id: deleteAuditReportsDefinitionsByDefinitionId
    intent: Archive an audit report definition
    question: How do I archive a report definition I no longer use?
  - id: getAuditReportsDefinitionsByDefinitionId
    intent: Get an audit report definition
    question: What filters and schedule does a specific report definition have?
  - id: putAuditReportsDefinitionsByDefinitionId
    intent: Update an audit report definition
    question: How do I change the schedule of an existing report definition?
  - id: postAuditReportsDefinitionsByDefinitionIdRestore
    intent: Restore an archived report definition
    question: How do I bring an archived report definition back into use?
  - id: postAuditReportsDefinitionsByDefinitionIdTrigger
    intent: Run an audit report on demand
    question: How do I generate a report instance right now instead of waiting for the schedule?
  phrasing_ops: 7
  slug: altr-definitions-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Instances API from ALTR — 3 operation(s) for instances.
  name: ALTR Instances API
  phrasing_intents:
  - id: getAuditReportsDefinitionsByDefIdInstances
    intent: List generated instances of a report definition
    question: Which generated reports exist for a given audit report definition?
  - id: getAuditReportsDefinitionsByDefIdInstancesByInstId
    intent: Get one generated report instance
    question: What are the details of a single generated report instance?
  - id: getAuditReportsDefinitionsByDefIdInstancesByInstIdDownload
    intent: Download a generated report instance
    question: How do I download the PDF or CSV of a generated report?
  phrasing_ops: 3
  slug: altr-instances-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Integrations API from ALTR — 3 operation(s) for integrations.
  name: ALTR Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List delivery integrations
    question: Which Slack, ServiceNow or PagerDuty integrations are set up for notifications?
  - id: postIntegrations
    intent: Create a delivery integration
    question: How do I send notifications to a Slack channel?
  - id: deleteIntegrationsByIntegrationId
    intent: Delete an integration
    question: How do I remove a delivery integration I no longer use?
  - id: getIntegrationsByIntegrationId
    intent: Get a delivery integration
    question: What are the settings of one integration?
  - id: patchIntegrationsByIntegrationId
    intent: Update an integration
    question: Can I change the name or description of an existing integration?
  - id: postIntegrationsByIntegrationIdTest
    intent: Test a delivery integration
    question: How do I check that an integration actually delivers notifications?
  phrasing_ops: 6
  slug: altr-integrations-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to masking policies
  name: ALTR Maskingpolicies API
  phrasing_intents:
  - id: getMaskingPolicies
    intent: List data masking policies
    question: Which data masking policies are configured in my ALTR account?
  phrasing_ops: 1
  slug: altr-maskingpolicies-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to the currently logged in administrator
  name: ALTR Me API
  phrasing_intents:
  - id: getMe
    intent: Get my user and organization details
    question: Which organizations does my current user belong to?
  - id: postMeLogout
    intent: Log out the current user
    question: How do I sign myself out of the portal?
  - id: updateMyPreferences
    intent: Change my administrator password
    question: How do I change the administrator password I'm using to log in?
  - id: verifyTwoFactorUpdate
    intent: Send a code to change two-factor settings
    question: How do I get a verification code before changing my two-factor authentication type?
  - id: updateTwoFactorType
    intent: Save my new two-factor authentication type
    question: How do I finish switching my two-factor authentication after entering the code?
  - id: me|get-webauthn-credentials
    intent: List my WebAuthn passkey credentials
    question: Which WebAuthn passkeys are registered to my account?
  - id: me|delete-webauthn-credential
    intent: Delete a WebAuthn passkey credential
    question: How do I remove a security key I no longer use?
  - id: me|rename-webauthn-credential
    intent: Rename a WebAuthn passkey credential
    question: How do I change the display name of a registered security key?
  phrasing_ops: 12
  slug: altr-me-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to the currently logged in users metadata and current organizations metadata.
  name: ALTR Metadata API
  phrasing_intents:
  - id: getOrgsMetadata
    intent: Get organization metadata
    question: What metadata properties does my organization have?
  phrasing_ops: 1
  slug: altr-metadata-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about organization
  name: ALTR Organization API
  phrasing_intents:
  - id: patchOrganization
    intent: Update organization contact details
    question: How do I change the phone number on my organization profile?
  - id: getOrganizationPreferences
    intent: Get organization two-factor preferences
    question: Which two-factor methods are enabled for my organization?
  - id: updateOrganizationPreferences
    intent: Update organization two-factor authentication
    question: How do I turn on SMS two-factor for my organization?
  - id: updateOrganizationS3Preferences
    intent: Update organization S3 audit preferences
    question: How do I connect my organization's S3 bucket for audit logging?
  - id: testOrganizationS3Preferences
    intent: Test organization S3 preferences without saving
    question: Can I check my S3 bucket settings before saving them?
  phrasing_ops: 5
  slug: altr-organization-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to the features the organization has
  name: ALTR Plan API
  phrasing_intents:
  - id: getPlan
    intent: List features my organization has access to
    question: Which features does my ALTR organization currently have access to?
  - id: patchPlanUpgrade
    intent: Upgrade a free-tier org to Enterprise
    question: How do I upgrade my free-tier organization to Enterprise?
  - id: postPlanContact
    intent: Request an Enterprise Plus upgrade
    question: Can I request an Enterprise Plus plan upgrade by sending a description?
  phrasing_ops: 3
  slug: altr-plan-api
- baseURL: https://api.live.altr.com/v1/unified-policy/management
  baseurl_source: contract
  description: The policy API from ALTR — 13 operation(s) for policy.
  name: ALTR Policy API
  phrasing_intents:
  - id: createPolicyWithRules
    intent: Create a policy with its rules in one call
    question: Can I attach rules to a policy when I create it in one request?
  - id: getPolicyRulesSupportedMaskingTypes
    intent: List masking types supported by a policy type and database
    question: Which masking types does a column policy support for Snowflake?
  - id: getPolicyReportUrl
    intent: Get a download link for a policy's most recent report
    question: How do I download the latest report for a policy?
  - id: getPolicyReportUrlByPolicyIdByReportId
    intent: Get a download link for a specific policy report
    question: How do I download one particular report that was generated for an access management policy?
  - id: getPolicyByPolicyIdReports
    intent: List all reports for a policy
    question: What reports exist for a given policy?
  - id: createAccessManagementPolicySnowflake
    intent: Create a Snowflake access management policy
    question: How do I create an access management policy for a Snowflake connection?
  - id: createAccessManagementPolicyOltp
    intent: Create an OLTP access management policy
    question: How do I create an access management policy for an OLTP database?
  - id: updateAccessManagementPolicySnowflake
    intent: Update a Snowflake access management policy
    question: How do I change the rules on an existing Snowflake access policy?
  phrasing_ops: 15
  slug: altr-policy-api
- baseURL: https://api.live.altr.com/v1/query-audits
  baseurl_source: contract
  description: The Query Audits API API from ALTR — 2 operation(s) for query audits api.
  name: ALTR Query Audits API
  phrasing_intents:
  - id: getResultsBySearchUuid
    intent: Get the results of a search
    question: How do I fetch the results of a search I started?
  - id: postSearch
    intent: Search query audits
    question: Which queries accessed governed data and who ran them?
  phrasing_ops: 2
  slug: altr-query-audits-api-api
- baseURL: https://api.live.altr.com/v1/dam
  baseurl_source: contract
  description: The Query Dashboard API API from ALTR — 2 operation(s) for query dashboard api.
  name: ALTR Query Dashboard API
  phrasing_intents:
  - id: postSearch
    intent: Search audit queries and count them
    question: How many queries did a user run against Snowflake last month?
  - id: getSearchBySearchUuid
    intent: Get audit search results
    question: Where do I fetch the results of an audit search?
  phrasing_ops: 2
  slug: altr-query-dashboard-api-api
- baseURL: https://api.live.altr.com/v1/rbac
  baseurl_source: contract
  description: The RBAC API API from ALTR — 11 operation(s) for rbac api.
  name: ALTR RBAC API
  phrasing_intents:
  - id: getDatabricks
    intent: List Databricks privileges managed by ALTR
    question: Which Databricks roles and privileges does ALTR manage for my organization?
  - id: putDatabricks
    intent: Set Databricks privileges for a role
    question: How do I grant a Databricks role a set of privileges through ALTR?
  - id: patchDatabricks
    intent: Add or remove references on Databricks privileges
    question: How do I attach a tracking reference to a Databricks privilege?
  - id: getDatabricksDatabaseIdByDatabaseIdPrincipalNameByPrincipalNamePrivilegeByPrivilegeCatalogNameByCatalogName
    intent: Get a Databricks catalog privilege for a principal
    question: What catalog-level privileges does a principal have in Databricks?
  - id: deleteDatabricksDatabaseIdByDatabaseIdPrincipalNameByPrincipalNamePrivilegeByPrivilegeCatalogNameByCatalogName
    intent: Revoke a Databricks catalog privilege for a principal
    question: How do I revoke a principal's catalog-level privileges in Databricks?
  - id: getDatabricksDatabaseIdByDatabaseIdPrincipalNameByPrincipalNamePrivilegeByPrivilegeCatalogNameByCatalogNameSchemaNameBySchemaName
    intent: Get a Databricks schema privilege for a principal
    question: What schema-level privileges does a principal have in Databricks?
  - id: deleteDatabricksDatabaseIdByDatabaseIdPrincipalNameByPrincipalNamePrivilegeByPrivilegeCatalogNameByCatalogNameSchemaNameBySchemaName
    intent: Revoke a Databricks schema privilege for a principal
    question: How do I revoke a principal's schema-level privileges in Databricks?
  - id: getDatabricksDatabaseIdByDatabaseIdPrincipalNameByPrincipalNamePrivilegeByPrivilegeCatalogNameByCatalogNameSchemaNameBySchemaNameTableNameByTableName
    intent: Get a Databricks table privilege for a principal
    question: What table-level privileges does a principal have in Databricks?
  phrasing_ops: 22
  slug: altr-rbac-api-api
- baseURL: https://api.live.altr.com/v1/tag/refresh
  baseurl_source: contract
  description: The Refresh Tag Value Job API from ALTR — 2 operation(s) for refresh tag value job.
  name: ALTR Refresh Tag Value Job API
  phrasing_intents:
  - id: postRoot
    intent: Refresh a tag's allowed values
    question: How do I kick off a job that refreshes the allowed values of a Snowflake tag?
  - id: getStatusByJobReferenceId
    intent: Check a tag value refresh job
    question: Has my tag value refresh job finished?
  phrasing_ops: 2
  slug: altr-refresh-tag-value-job-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Repo Users API from ALTR — 2 operation(s) for repo users.
  name: ALTR Repo Users API
  phrasing_intents:
  - id: getReposByRepoNameUsers
    intent: List users of a repo
    question: Who has access to a particular repo?
  - id: postReposByRepoNameUsers
    intent: Add a user to a repo
    question: How do I grant a user access to a repo?
  - id: deleteReposByRepoNameUsersByUsername
    intent: Remove a user from a repo
    question: How do I revoke a user's access to a repo?
  - id: getReposByRepoNameUsersByUsername
    intent: Get a repo user
    question: What credential provider is a repo user configured with?
  - id: patchReposByRepoNameUsersByUsername
    intent: Update a repo user
    question: Can I rotate a repo user's credential provider?
  phrasing_ops: 5
  slug: altr-repo-users-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Repos API from ALTR — 2 operation(s) for repos.
  name: ALTR Repos API
  phrasing_intents:
  - id: getRepos
    intent: List repos
    question: Which repos are configured in ALTR?
  - id: postRepos
    intent: Create a repo
    question: How do I add a new repo?
  - id: deleteReposByRepoName
    intent: Delete a repo
    question: Can I delete a repo that still has users or bindings?
  - id: getReposByRepoName
    intent: Get a repo
    question: What hostname and port does a repo have?
  - id: patchReposByRepoName
    intent: Update a repo's description
    question: Can I change a repo's description?
  phrasing_ops: 5
  slug: altr-repos-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to row access policy
  name: ALTR Rowaccess API
  phrasing_intents:
  - id: getRowAccessList
    intent: List row-level security policies
    question: Which row-level policies exist across my whole organization?
  - id: rowaccessByDatabaseId
    intent: List row access policies for a database
    question: Which row-level security policies are set on a given database?
  - id: rowAccessHelp
    intent: Report a row access error to support
    question: How do I report a row-level security error to ALTR support?
  - id: getRowAccess
    intent: Get a row policy for a table
    question: What row-level policy protects a specific table?
  - id: upsertRowaccess
    intent: Create or update a row policy
    question: How do I protect a table with a row-level security policy?
  - id: deleteRowAccess
    intent: Delete a row policy
    question: How do I remove a row-level security policy?
  phrasing_ops: 6
  slug: altr-rowaccess-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Rules API from ALTR — 6 operation(s) for rules.
  name: ALTR Rules API
  phrasing_intents:
  - id: postRules
    intent: Create a DAM alerting rule
    question: How do I create a rule that alerts on data access violations?
  - id: getRules
    intent: List DAM alerting rules
    question: Which DAM alerting rules are configured?
  - id: deleteRulesByRuleId
    intent: Delete a DAM alerting rule
    question: How do I permanently remove a DAM alerting rule?
  - id: getRulesByRuleId
    intent: Get a DAM alerting rule
    question: What severity and filter does a particular DAM alerting rule have?
  - id: patchRulesByRuleId
    intent: Update a DAM alerting rule
    question: Can I change the recipients of an existing alerting rule?
  - id: updateBatchRules
    intent: Update several rules in a policy at once
    question: Can I create or update many rules in a policy in one call?
  - id: createRule
    intent: Create a rule in a policy
    question: How do I create a rule that enforces access rate limits in a policy?
  - id: getPolicyByPolicyIdRules
    intent: List a policy's rules
    question: Which rules belong to a given policy?
  phrasing_ops: 11
  slug: altr-rules-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to SCIM
  name: ALTR SCIM API
  phrasing_intents:
  - id: enableScim
    intent: Enable SCIM provisioning for my organization
    question: How do I turn on SCIM provisioning for my organization?
  phrasing_ops: 1
  slug: altr-scim-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Service Users API from ALTR — 3 operation(s) for service users.
  name: ALTR Service Users API
  phrasing_intents:
  - id: getReposByRepoNameServiceusers
    intent: List service users in a repo
    question: Which service users are configured in a particular repo?
  - id: postReposByRepoNameServiceusers
    intent: Create a service user
    question: How do I create a service user that reads credentials from an environment variable?
  - id: deleteReposByRepoNameServiceusersByUsername
    intent: Delete a service user
    question: How do I remove a service user from a repo?
  - id: getReposByRepoNameServiceusersByUsername
    intent: Get a service user
    question: What credential provider is a service user configured with?
  - id: patchReposByRepoNameServiceusersByUsername
    intent: Update a service user
    question: Can I change a service user's credential provider?
  - id: getServiceusers
    intent: List all service users in the org
    question: Which service users exist across my whole organization?
  phrasing_ops: 6
  slug: altr-service-users-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about the setup-guide
  name: ALTR Setup Guide API
  phrasing_intents:
  - id: getSetupGuideStep
    intent: Get the setup guide step
    question: Which step am I on in the setup guide?
  - id: postSetupGuideStepForward
    intent: Move to the next setup guide step
    question: How do I advance the setup guide to the next step?
  - id: postSetupGuideStepBackward
    intent: Go back one step in the setup guide
    question: How do I go back one step in the setup guide?
  - id: putSetupGuideHelp
    intent: Request help on the setup guide
    question: How do I ask for help while going through the setup guide?
  - id: getSetupGuideTrackerStatus
    intent: Check setup guide progress
    question: Have I completed the setup guide?
  phrasing_ops: 5
  slug: altr-setup-guide-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sidecar API from ALTR — 2 operation(s) for sidecar.
  name: ALTR Sidecar API
  phrasing_intents:
  - id: getSidecarsBySidecarIdInstances
    intent: List instances of a sidecar
    question: Which instances of a sidecar have checked in recently?
  - id: deleteSidecarsBySidecarIdInstancesByInstanceId
    intent: Delete a sidecar instance
    question: How do I remove a sidecar instance?
  - id: getSidecarsBySidecarIdInstancesByInstanceId
    intent: Get one sidecar instance
    question: How do I look up a single sidecar instance?
  phrasing_ops: 3
  slug: altr-sidecar-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sidecar Audit API API from ALTR — 2 operation(s) for sidecar audit api.
  name: ALTR Sidecar Audit API
  phrasing_intents:
  - id: postAudits
    intent: Search sidecar query audits
    question: Which queries did a user run through a sidecar in a given time window?
  - id: getAuditsBySearchUuid
    intent: Get sidecar audit search results
    question: How do I fetch the results of a sidecar audit search?
  phrasing_ops: 2
  slug: altr-sidecar-audit-api-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sidecar Listener Port and Repo bindings API from ALTR — 3 operation(s) for sidecar listener port and repo bindings.
  name: ALTR Sidecar Listener Port and Repo bindings API
  phrasing_intents:
  - id: getReposByRepoNameBindings
    intent: List a repo's sidecar bindings
    question: Which sidecars are bound to a given repository?
  - id: getSidecarsBySidecarIdBindings
    intent: List a sidecar's bindings
    question: What repositories are bound to a particular sidecar?
  - id: deleteSidecarsBySidecarIdBindingsPortsByPortReposByRepoName
    intent: Unbind a repo from a sidecar port
    question: How do I unbind a repository from a sidecar listener port?
  - id: getSidecarsBySidecarIdBindingsPortsByPortReposByRepoName
    intent: Get one repo-sidecar binding
    question: Which sidecar is a given repository bound to on a specific port?
  - id: postSidecarsBySidecarIdBindingsPortsByPortReposByRepoName
    intent: Bind a repo to a sidecar port
    question: How do I bind a repository to a sidecar listener port?
  phrasing_ops: 5
  slug: altr-sidecar-listener-port-and-repo-bindings-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sidecar Listeners API from ALTR — 2 operation(s) for sidecar listeners.
  name: ALTR Sidecar Listeners API
  phrasing_intents:
  - id: getSidecarsBySidecarIdPorts
    intent: List a sidecar's listener ports
    question: Which ports is a sidecar listening on?
  - id: postSidecarsBySidecarIdPorts
    intent: Register a sidecar listener port
    question: How do I register a new listener port on a sidecar?
  - id: deleteSidecarsBySidecarIdPortsByPort
    intent: Deregister a sidecar listener port
    question: How do I stop a sidecar from listening on a port?
  phrasing_ops: 3
  slug: altr-sidecar-listeners-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sidecars API from ALTR — 2 operation(s) for sidecars.
  name: ALTR Sidecars API
  phrasing_intents:
  - id: getSidecars
    intent: List sidecars
    question: Which sidecars are configured for my organization?
  - id: postSidecars
    intent: Create a sidecar
    question: How do I add a new sidecar to listen to my database?
  - id: deleteSidecarsBySidecarId
    intent: Delete a sidecar
    question: Why can't I delete a sidecar that still has listeners?
  - id: getSidecarsBySidecarId
    intent: Get a sidecar
    question: What hostname and public keys does a sidecar have?
  - id: patchSidecarsBySidecarId
    intent: Update a sidecar
    question: How do I rename an existing sidecar?
  phrasing_ops: 5
  slug: altr-sidecars-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Sign-Off API from ALTR — 2 operation(s) for sign-off.
  name: ALTR Sign Off API
  phrasing_intents:
  - id: getAuditReportsDefinitionsByDefIdInstancesByInstIdSignOff
    intent: Check my own sign-off on a report
    question: Have I already signed off on this audit report instance?
  - id: postAuditReportsDefinitionsByDefIdInstancesByInstIdSignOff
    intent: Sign off on an audit report instance
    question: How do I approve an audit report instance?
  - id: getAuditReportsDefinitionsByDefIdInstancesByInstIdSignOffs
    intent: List all sign-offs on a report instance
    question: Who else has signed off on an audit report instance?
  phrasing_ops: 3
  slug: altr-sign-off-api
- baseURL: https://api.live.altr.com/v1/snowflake/metadata
  baseurl_source: contract
  description: The Snowflake Metadata API API from ALTR — 13 operation(s) for snowflake metadata api.
  name: ALTR Snowflake Metadata API
  phrasing_intents:
  - id: getByDatabaseIDAccountLocator
    intent: Get a database's account locator
    question: Which Snowflake account locator is my database connected to?
  - id: getByDatabaseIDAccountRegion
    intent: Get a database's account region
    question: In which region is my Snowflake account located?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameTableByTableNameColumnByColumnName
    intent: Get a column in a table
    question: What data type and nullability does a column in a table have?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameTableByTableNameColumns
    intent: List column names in a table
    question: Which columns exist in a table?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameTables
    intent: List table names in a schema
    question: What tables are in a schema?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameTags
    intent: List tag names on a schema
    question: Which tags are applied to a schema?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameViewByViewNameColumnByColumnName
    intent: Get the definition of a column in a view
    question: What are the properties of a column in a Snowflake view?
  - id: getByDatabaseIDDatabaseByDatabaseNameSchemaBySchemaNameViewByViewNameColumns
    intent: List column names in a view
    question: Which columns make up a particular view?
  phrasing_ops: 13
  slug: altr-snowflake-metadata-api-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to Single Sign-On
  name: ALTR SSO API
  phrasing_intents:
  - id: enableSso
    intent: Enable SSO for the organization
    question: How do I turn on SSO for everyone in my organization?
  phrasing_ops: 1
  slug: altr-sso-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Subscriptions API from ALTR — 3 operation(s) for subscriptions.
  name: ALTR Subscriptions API
  phrasing_intents:
  - id: getIntegrationsByIntegrationIdSubscriptions
    intent: List an integration's subscriptions
    question: Which subscriptions are set up on a particular integration?
  - id: postIntegrationsByIntegrationIdSubscriptions
    intent: Create a subscription on an integration
    question: How do I send a specific event type to a Slack or ServiceNow integration?
  - id: deleteIntegrationsByIntegrationIdSubscriptionsBySubscriptionId
    intent: Delete a subscription from an integration
    question: How do I stop an integration from receiving events by removing its subscription?
  - id: getIntegrationsByIntegrationIdSubscriptionsBySubscriptionId
    intent: Get one subscription on an integration
    question: What criteria and status does a specific integration subscription have?
  - id: patchIntegrationsByIntegrationIdSubscriptionsBySubscriptionId
    intent: Update a subscription on an integration
    question: Can I change the criteria of an existing subscription on an integration?
  - id: getSubscriptions
    intent: Search subscriptions across all integrations
    question: Which subscriptions across all integrations are currently enabled?
  phrasing_ops: 6
  slug: altr-subscriptions-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to asynchronously querying system audits
  name: ALTR Systemaudits/query API
  phrasing_intents:
  - id: postQuerySystemaudits
    intent: Start a long-running query over system audits
    question: How do I run a slow query over system audits and wait for the results?
  - id: getQuerySystemaudits
    intent: Get the results of a system audit query
    question: How do I fetch the results of a system audit query I started?
  phrasing_ops: 2
  slug: altr-systemaudits-query-api
- baseURL: https://api.live.altr.com/v1/tag/masking
  baseurl_source: contract
  description: The Tag Masking API API from ALTR — 3 operation(s) for tag masking api.
  name: ALTR Tag Masking API
  phrasing_intents:
  - id: getRoot
    intent: List tag masking rules
    question: Which DLP tag masking rules exist for my databases?
  - id: putRoot
    intent: Create or update tag masking
    question: How do I mask a tag in a database?
  - id: deleteRoot
    intent: Delete tag masking
    question: How do I remove tag masking from a tag?
  - id: getDatabaseByDbIdDatabaseNameByDatabaseNameTagNameByTagNameSchemaNameBySchemaName
    intent: Get tag masking by database and tag
    question: What masking is applied to a tag in a specific database?
  - id: getTagByTagGroupId
    intent: Get a tag masking by tag group ID
    question: How do I look up a tag masking by its tag group ID?
  - id: putTagByTagGroupId
    intent: Create tag masking on a tag group
    question: How do I apply masking to a tag group?
  - id: deleteTagByTagGroupId
    intent: Delete a tag masking rule
    question: How do I remove a DLP tag masking rule?
  phrasing_ops: 7
  slug: altr-tag-masking-api-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations related to tags
  name: ALTR Tags API
  phrasing_intents:
  - id: getListOfTags
    intent: List the organization's tags
    question: What tags are available in my ALTR organization?
  - id: getListOfColumnsInTag
    intent: List the columns assigned to a tag
    question: Which columns are included in a particular tag?
  phrasing_ops: 2
  slug: altr-tags-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Task API from ALTR — 2 operation(s) for task.
  name: ALTR Task API
  phrasing_intents:
  - id: getAgentsByAgentIdTaskTelemetry
    intent: List an agent's task telemetry
    question: How do I see the task telemetry my agent has reported?
  - id: deleteTasksByTaskIdTaskTelemetry
    intent: Delete a task's telemetry
    question: How do I clear telemetry for a task I no longer care about?
  - id: getTasksByTaskIdTaskTelemetry
    intent: Get one task's telemetry
    question: What telemetry was reported for a specific task?
  phrasing_ops: 3
  slug: altr-task-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Tasks API from ALTR — 3 operation(s) for tasks.
  name: ALTR Tasks API
  phrasing_intents:
  - id: postServicesByServiceUsersByUserIDAuthByAuthByAuthidTest
    intent: Test a service user's authentication
    question: How do I test that a service user's Snowflake password still works?
  - id: getServicesByServiceUsersByUseridAuthByAuthtypeByAuthidTestLatest
    intent: Get the latest auth test result
    question: Did the most recent auth test for a user pass?
  - id: getServicesByServiceUsersByUseridAuthByAuthtypeByAuthidTestByTestid
    intent: Get a specific auth test result
    question: Can I see the result of one particular auth test?
  phrasing_ops: 3
  slug: altr-tasks-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Operations about thresholds
  name: ALTR Thresholds API
  phrasing_intents:
  - id: getThresholds
    intent: List anomaly thresholds
    question: What anomaly thresholds are configured in ALTR?
  - id: createThreshold
    intent: Create an anomaly threshold
    question: How do I create a new threshold that blocks access after a rate limit?
  - id: getThresholdDetails
    intent: Get a threshold with expanded details
    question: What access rate and IP range does a specific threshold use?
  - id: putThreshold
    intent: Update a threshold and its relationships
    question: How do I change the access rate and IP range on an existing threshold?
  - id: deleteThreshold
    intent: Delete a threshold
    question: How do I remove a threshold I no longer need?
  - id: thresholdSetEnabled
    intent: Enable or disable a threshold
    question: How do I temporarily turn off a threshold without deleting it?
  - id: updateThresholdDetails
    intent: Rename a threshold or change its action
    question: Can I rename a threshold or change its action from anomaly to block?
  - id: updateThresholdAccessRate
    intent: Change the access rate threshold
    question: How do I raise the number of records a user can access within a time unit before a policy action happens?
  phrasing_ops: 17
  slug: altr-thresholds-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Unsubscribe API from ALTR — 1 operation(s) for unsubscribe.
  name: ALTR Unsubscribe API
  phrasing_intents:
  - id: getUnsubscribe
    intent: Confirm a human click unsubscribe from DAM alerts
    question: How do I confirm a recipient's unsubscribe from DAM alert emails after they click the link in the email?
  - id: postUnsubscribe
    intent: Process a one-click unsubscribe from DAM alerts
    question: How does Gmail or Yahoo one-click unsubscribe work for DAM alert emails?
  phrasing_ops: 2
  slug: altr-unsubscribe-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: The Users API from ALTR — 3 operation(s) for users.
  name: ALTR Users API
  phrasing_intents:
  - id: getServicesByServiceUsers
    intent: List service users for a service
    question: Which service users are registered for a given service type?
  - id: postServicesByServiceUsers
    intent: Register a service user
    question: How do I register a service user for a service like Snowflake?
  - id: getServicesByServiceUsersByUserid
    intent: Get a service user
    question: What hostname and port are set on a service user?
  - id: deleteServicesByServiceUsersByUserid
    intent: Delete a service user
    question: How do I remove a service user from a service?
  - id: patchServicesByServiceUsersByUserid
    intent: Update a service user
    question: Can I rename a service user?
  - id: getUsers
    intent: List service users
    question: Which service users have been set up for third-party access?
  phrasing_ops: 6
  slug: altr-users-api
- baseURL: https://altrnet.live.altr.com/api
  baseurl_source: declared
  description: Access DIS job and third party import information.
  name: ALTR Utility API
  phrasing_intents:
  - id: getJobInfo
    intent: Get information about a DIS job
    question: What does a particular DIS job record contain?
  phrasing_ops: 1
  slug: altr-utility-api
- baseURL: https://{orgID}.vault.live.altr.com/api/v2
  baseurl_source: declared
  description: Operations about ApiKeys
  name: ALTR API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist in my organization?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: getApiKey
    intent: Get an API key
    question: What are the details of one API key?
  - id: patchApiKey
    intent: Update an API key
    question: How do I deactivate an API key?
  phrasing_ops: 4
  slug: altr-api-keys-api
- baseURL: https://{orgID}.vault.live.altr.com/api/v2
  baseurl_source: declared
  description: Operations related to system audits
  name: ALTR system Audits API
  phrasing_intents:
  - id: getSystemAudits
    intent: List system audit notifications
    question: What system audit notifications have been sent to me?
  - id: patchSystemaudits
    intent: Mark system audit notifications as read
    question: How do I mark a system audit as read?
  phrasing_ops: 2
  slug: altr-system-audits-api
- baseURL: https://{orgID}.vault.live.altr.com/api/v2
  baseurl_source: declared
  description: Operations related to user groups
  name: ALTR User Groups API
  phrasing_intents:
  - id: getUserGroups
    intent: List user groups
    question: Which user groups exist in ALTR?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getUserGroup
    intent: Get a user group
    question: What are the details of one user group?
  - id: updateUserGroup
    intent: Update a user group
    question: Can I rename an existing user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 5
  slug: altr-user-groups-api
artifact_total: 151
asyncapis:
- description: ''
  name: Altr Events Webhooks
  slug: altr-events-webhooks
collections:
- collection_type: open
  name: Unified Policy Access Request API
  slug: open-altr-access-request-api
- collection_type: open
  name: ALTR Management Administrators API
  slug: open-altr-administrators-api
- collection_type: open
  name: ALTR Telemetry Agent API
  slug: open-altr-agent-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Agent Tasks API
  slug: open-altr-agent-tasks-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Agents API
  slug: open-altr-agents-api
- collection_type: open
  name: ALTR DAM Alerting Alerts API
  slug: open-altr-alerts-api
- collection_type: open
  name: ALTR Classification Engine ALTR Managed Collections API
  slug: open-altr-altr-managed-collections-api
- collection_type: open
  name: ALTR Management Anomalies API
  slug: open-altr-anomalies-api
- collection_type: open
  name: ALTR Management Apikeys API
  slug: open-altr-apikeys-api
- collection_type: open
  name: ALTR Management Applications API
  slug: open-altr-applications-api
- collection_type: open
  name: Service User Service Auth API
  slug: open-altr-auth-api
- collection_type: open
  name: Auto Tagging Auto Tagging API API
  slug: open-altr-auto-tagging-api-api
- collection_type: open
  name: Critical Tokenization V2 Batch API
  slug: open-altr-batch-api
- collection_type: open
  name: ALTR Management Classification API
  slug: open-altr-classification-api
- collection_type: open
  name: ALTR Classification Engine Classification Jobs API
  slug: open-altr-classification-jobs-api
- collection_type: open
  name: ALTR Classification Engine Classifiers API
  slug: open-altr-classifiers-api
- collection_type: open
  name: ALTR Classification Engine Collections API
  slug: open-altr-collections-api
- collection_type: open
  name: ALTR Audit Report Comments API
  slug: open-altr-comments-api
- collection_type: open
  name: ALTR Management Configuration API
  slug: open-altr-configuration-api
- collection_type: open
  name: Access Tokens Control Plane API
  slug: open-altr-control-plane-api
- collection_type: open
  name: ALTR Management Data API
  slug: open-altr-data-api
- collection_type: open
  name: ALTR Datastore Information Service Data Discovery API
  slug: open-altr-data-discovery-api
- collection_type: open
  name: ALTR Datastore Information Service Data Masking API
  slug: open-altr-data-masking-api
- collection_type: open
  name: ALTR Datastore Information Service Data Tagging API
  slug: open-altr-data-tagging-api
- collection_type: open
  name: ALTR Management Databases API
  slug: open-altr-databases-api
- collection_type: open
  name: ALTR — Tag-based governance policy on Databricks Databricks Tag Policy API
  slug: open-altr-databricks-tag-policy-api
- collection_type: open
  name: ALTR Audit Report Definitions API
  slug: open-altr-definitions-api
- collection_type: open
  name: ALTR Audit Report Instances API
  slug: open-altr-instances-api
- collection_type: open
  name: ALTR Notification Integration Integrations API
  slug: open-altr-integrations-api
- collection_type: open
  name: ALTR Management Maskingpolicies API
  slug: open-altr-maskingpolicies-api
- collection_type: open
  name: ALTR Management Me API
  slug: open-altr-me-api
- collection_type: open
  name: ALTR Management Metadata API
  slug: open-altr-metadata-api
- collection_type: open
  name: ALTR Management Organization API
  slug: open-altr-organization-api
- collection_type: open
  name: ALTR Management Plan API
  slug: open-altr-plan-api
- collection_type: open
  name: Unified Policy API
  slug: open-altr-policy-api
- collection_type: open
  name: Query Audits Query Audits API API
  slug: open-altr-query-audits-api-api
- collection_type: open
  name: Query Dashboard Query Dashboard API API
  slug: open-altr-query-dashboard-api-api
- collection_type: open
  name: RBAC RBAC API API
  slug: open-altr-rbac-api-api
- collection_type: open
  name: Snowflake Tag Value Refresh Refresh Tag Value Job API
  slug: open-altr-refresh-tag-value-job-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Repo Users API
  slug: open-altr-repo-users-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Repos API
  slug: open-altr-repos-api
- collection_type: open
  name: ALTR Management Rowaccess API
  slug: open-altr-rowaccess-api
- collection_type: open
  name: Altr Rules API
  slug: open-altr-rules-api
- collection_type: open
  name: ALTR Management SCIM API
  slug: open-altr-scim-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Service Users API
  slug: open-altr-service-users-api
- collection_type: open
  name: ALTR Management Setup Guide API
  slug: open-altr-setup-guide-api
- collection_type: open
  name: ALTR Telemetry Sidecar API
  slug: open-altr-sidecar-api
- collection_type: open
  name: Sidecar Audit Sidecar Audit API API
  slug: open-altr-sidecar-audit-api-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Sidecar Listener Port and Repo bindings API
  slug: open-altr-sidecar-listener-port-and-repo-bindings-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Sidecar Listeners API
  slug: open-altr-sidecar-listeners-api
- collection_type: open
  name: ALTR Sidecar/Agent Configuration Sidecars API
  slug: open-altr-sidecars-api
- collection_type: open
  name: ALTR Audit Report Sign Off API
  slug: open-altr-sign-off-api
- collection_type: open
  name: Snowflake Metadata Snowflake Metadata API API
  slug: open-altr-snowflake-metadata-api-api
- collection_type: open
  name: ALTR Management SSO API
  slug: open-altr-sso-api
- collection_type: open
  name: ALTR Notification Integration Subscriptions API
  slug: open-altr-subscriptions-api
- collection_type: open
  name: ALTR Management Systemaudits API
  slug: open-altr-systemaudits-api
- collection_type: open
  name: ALTR Management Systemaudits/query API
  slug: open-altr-systemaudits-query-api
- collection_type: open
  name: Tag Masking Tag Masking API API
  slug: open-altr-tag-masking-api-api
- collection_type: open
  name: ALTR Management Tags API
  slug: open-altr-tags-api
- collection_type: open
  name: ALTR Telemetry Task API
  slug: open-altr-task-api
- collection_type: open
  name: Service User Service Tasks API
  slug: open-altr-tasks-api
- collection_type: open
  name: ALTR Management Thresholds API
  slug: open-altr-thresholds-api
- collection_type: open
  name: ALTR DAM Alerting Unsubscribe API
  slug: open-altr-unsubscribe-api
- collection_type: open
  name: ALTR Management Usergroups API
  slug: open-altr-usergroups-api
- collection_type: open
  name: Service User Service Users API
  slug: open-altr-users-api
- collection_type: open
  name: ALTR Datastore Information Service Utility API
  slug: open-altr-utility-api
common:
- group: company
  title: ''
  type: Blog
  url: https://altr.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://altr.com/feed/
- group: commercial
  href: https://artifacts.apis.io/altr/plans/altr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/altr/capabilities/altr-capability-edges.yml
  title: ALTR Business Capability Map
  type: CapabilityMap
  url: capabilities/altr-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/altr/overlays/altr-access-tokens-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altr-access-tokens-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/altrsoftware/altr-mcp-server/issues
- group: auth
  href: https://artifacts.apis.io/altr/security/altr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/altr/security/altr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/altr/agentic-access/altr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altr-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://altr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.altr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.altr.com/account-and-api/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.altr.com/account-and-api/creating-an-altr-account/
- group: operate
  title: ''
  type: Support
  url: https://docs.altr.com/support/
- group: company
  title: ''
  type: Blog
  url: https://altr.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/altrsoftware
- group: commercial
  title: ''
  type: Pricing
  url: https://altr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://altrnet.live.altr.com/api/auth/organization_register
- group: start
  title: ''
  type: Login
  url: https://altrnet.live.altr.com/?source=altr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altr.com/info/altr-solutions-inc-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altr.com/privacy-policy-2/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.altr.com/en/what-s-new.html
- group: build
  href: https://artifacts.apis.io/altr/packages/altr-packages.yml
  title: ''
  type: Packages
  url: packages/altr-packages.yml
- group: build
  href: https://artifacts.apis.io/altr/packages/altr-packages.yml
  title: ''
  type: SDKs
  url: packages/altr-packages.yml
- group: agent
  href: https://artifacts.apis.io/altr/well-known/altr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altr-well-known.yml
- group: agent
  href: https://artifacts.apis.io/altr/mcp/altr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altr-mcp.yml
- group: build
  href: https://artifacts.apis.io/altr/mcp/altr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/altr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/altr/llms/altr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altr-llms.txt
- group: design
  href: https://artifacts.apis.io/altr/conformance/altr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altr-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.altr.com/
- group: design
  href: https://artifacts.apis.io/altr/errors/altr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/altr/lifecycle/altr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altr-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/altr/authentication/altr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altr-authentication.yml
- group: design
  href: https://artifacts.apis.io/altr/conventions/altr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/altr/security/altr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/altr-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.altr.com/
- group: design
  href: https://artifacts.apis.io/altr/asyncapi/altr-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/altr-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/altr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/altr/data-model/altr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altr-data-model.yml
- group: build
  href: https://artifacts.apis.io/altr/cli/altr-cli.yml
  title: ''
  type: CLI
  url: cli/altr-cli.yml
- group: operate
  href: https://artifacts.apis.io/altr/changelog/altr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/altr-changelog.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/altrsoftware
- group: commercial
  href: https://artifacts.apis.io/altr/terms/altr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altr/privacy/altr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altr/eligibility/altr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/altr/data-license/altr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altr-data-license.yml
created: '2026-08-06'
description: ALTR is a unified data security platform that discovers, classifies, masks, tokenizes and monitors sensitive data across Snowflake, Databricks and OLTP databases (PostgreSQL, MySQL, SQL Server, Oracle, MongoDB). The platform combines automated data classification, tag-based and column-based dynamic data masking, role-based access control, access-approval workflows, database activity monitoring with alerting, format-preserving encryption, and both vaulted and PCI-scoped critical tokenization. Everything the console does is exposed through a large public REST surface — a Management API plus purpose-built classification, policy, RBAC, tagging, audit, telemetry and sidecar-configuration services — alongside an official open-source MCP server, a Terraform provider and a Node.js Shield SDK. Founded in 2018 and headquartered in Austin, Texas.
finops:
- has_sources: true
  method: derived
  name: ALTR Finops
  primary_unit: ''
  service_category: ''
  slug: altr-finops
  template: true
image: https://altr.com/wp-content/uploads/2025/05/Home-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at registry.modelcontextprotocol.io; 156 tools listed.
  name: ALTR MCP Server
  slug: altr
modified: '2026-10-06'
name: ALTR
nav: Providers
network: true
overview: 'ALTR publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 69 APIs, including Access Request API, Administrators API, Agent API, and 66 more. Tagged areas include Data Security, Data Governance, Data Masking, Tokenization, and Data Classification.


  The ALTR catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ALTR''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: ALTR Plans Pricing
  plan_count: 0
  slug: altr-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ALTR API Rules
  rule_count: 60
  severity_counts:
    error: 29
    hint: 0
    info: 8
    warn: 23
  slug: altr-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.66
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 86.4
      derived: 0
      marker_coverage: 0.0
      total: 66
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/altr/altr-2026-08-07T161253.png
security:
- kind: authentication
  name: ALTR Authentication
  slug: altr-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ALTR Domain Security
  slug: altr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ALTR Vulnerability Disclosure
  slug: altr-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: ALTR Trust Center
  slug: altr-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
skill_count: 6
skills:
- name: Run a data access request and approval in ALTR
  slug: altr-access-request-approval
  url: https://artifacts.apis.io/altr/skills/altr-access-request-approval.md
- name: Search ALTR audits and produce a compliance audit report
  slug: altr-audit-and-report
  url: https://artifacts.apis.io/altr/skills/altr-audit-and-report.md
- name: Connect a data source and classify it with ALTR
  slug: altr-connect-and-classify
  url: https://artifacts.apis.io/altr/skills/altr-connect-and-classify.md
- name: Apply a tag-based governance policy to Databricks with ALTR
  slug: altr-databricks-pushdown-policy
  url: https://artifacts.apis.io/altr/skills/altr-databricks-pushdown-policy.md
- name: Onboard an OLTP database behind the ALTR sidecar
  slug: altr-oltp-sidecar-onboarding
  url: https://artifacts.apis.io/altr/skills/altr-oltp-sidecar-onboarding.md
- name: Create a tag-based dynamic masking policy in ALTR
  slug: altr-tag-based-masking-policy
  url: https://artifacts.apis.io/altr/skills/altr-tag-based-masking-policy.md
slug: altr
tags:
- Data Security
- Data Governance
- Data Masking
- Tokenization
- Data Classification
- Access Control
- Snowflake
- Databricks
- Format Preserving Encryption
- Database Activity Monitoring
- RBAC
- PII
- Compliance
- Privacy
- MCP
- Agent-Native
website: https://altr.com/
---
