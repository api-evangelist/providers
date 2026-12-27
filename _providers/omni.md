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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: AI-powered query generation
  name: Omni AI API
  phrasing_intents:
  - id: getAiBranding
    intent: Get AI Agent branding
    question: What display name and logo does my AI Agent use?
  - id: generateQuery
    intent: Generate a structured query from natural language
    question: Can AI turn my natural language question into a structured query?
  - id: aiPickTopic
    intent: Pick the best topic for a question
    question: Which topic in my model best answers a given question?
  - id: listAIConversations
    intent: List recent AI conversations
    question: What AI conversations have I had recently?
  - id: getConversation
    intent: Get an AI conversation's message history
    question: Can I see the full message history of an AI conversation?
  - id: createAIJob
    intent: Submit an AI job for asynchronous execution
    question: How do I ask a question and get a summarized answer back asynchronously?
  - id: getAIJobStatus
    intent: Check an AI job's status
    question: Has my AI job finished yet?
  - id: cancelAIJob
    intent: Cancel an AI job
    question: Can I stop an AI job that is still running?
  phrasing_ops: 9
  slug: omni-ai-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage organization-level AI credit usage
  name: Omni AI Credit Controls API
  phrasing_intents:
  - id: aiCreditControlsGet
    intent: Get AI credit controls
    question: What are the organization's AI credit controls?
  - id: aiCreditControlsUpdate
    intent: Update AI credit controls
    question: How do I raise the AI shutoff threshold?
  - id: aiCreditControlsUsersList
    intent: List individual user AI credit limits
    question: Which users have individual AI credit limits?
  - id: aiCreditControlsUsersUpdate
    intent: Set individual user AI credit limits
    question: How do I cap a user's AI credits?
  phrasing_ops: 4
  slug: omni-ai-credit-controls-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'AI evaluation: manage prompt sets and runs used to score AI quality against curated prompt suites.'
  name: Omni AI Eval API
  phrasing_intents:
  - id: aiEvalPromptSetsList
    intent: List prompt sets for evaluation
    question: Which prompt sets are available for evaluating my models?
  - id: aiEvalPromptSetsCreate
    intent: Create a prompt set for evaluation
    question: How do I create a prompt set to evaluate a shared model?
  - id: aiEvalPromptSetsGet
    intent: Get a prompt set and its prompts
    question: What prompts are in a particular prompt set?
  - id: aiEvalPromptSetsUpdate
    intent: Update a prompt set
    question: Can I rename a prompt set or change its description?
  - id: aiEvalPromptSetsArchive
    intent: Archive a prompt set
    question: How do I archive a prompt set so it's no longer used for evaluation?
  - id: aiEvalPromptSetsUnarchive
    intent: Restore an archived prompt set
    question: How do I bring back a prompt set I archived?
  - id: aiEvalRunsList
    intent: List evaluation runs for a prompt set
    question: What evaluation runs have been run against a prompt set?
  - id: aiEvalRunsCreate
    intent: Start an evaluation run
    question: How do I kick off a new evaluation run against a prompt set?
  phrasing_ops: 12
  slug: omni-ai-eval-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage AI-generated suggestions for shared models
  name: Omni AI Model Suggestions API
  phrasing_intents:
  - id: listModelSuggestions
    intent: List AI suggestions for a shared model
    question: What AI suggestions has my shared model generated?
  - id: modelSuggestionsDelete
    intent: Delete an AI suggestion
    question: How do I permanently remove an AI suggestion from a model?
  - id: modelSuggestionsRunLatest
    intent: Get the latest suggestion generation run
    question: Is there an AI suggestion generation run in progress right now?
  - id: modelSuggestionsRunGet
    intent: Check a suggestion generation run
    question: Has my suggestion generation run finished yet?
  - id: modelSuggestionsGenerate
    intent: Generate AI suggestions for a model
    question: How do I kick off a new batch of AI suggestions for a shared model?
  - id: modelSuggestionsScheduleEnable
    intent: Schedule daily AI suggestions
    question: Can AI suggestions be generated automatically every day?
  - id: modelSuggestionsScheduleDisable
    intent: Turn off scheduled AI suggestions
    question: How do I stop AI suggestions from running on a schedule?
  - id: modelSuggestionsIgnore
    intent: Dismiss an AI suggestion
    question: How do I dismiss a suggestion I don't want to see?
  phrasing_ops: 9
  slug: omni-ai-model-suggestions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'Manage AI Routines: schedule recurring AI-powered tasks to run automatically on your data.'
  name: Omni AI Routines API
  phrasing_intents:
  - id: aiRoutinesList
    intent: List AI routines
    question: Which AI routines have I set up?
  - id: routineCreate
    intent: Create an AI routine
    question: How do I get an AI routine to email me a report on a schedule?
  - id: routineGet
    intent: Get an AI routine
    question: What is the schedule and most recent run status of an AI routine?
  - id: routineUpdate
    intent: Update an AI routine
    question: How do I change the prompt or schedule of an existing AI routine?
  - id: routineDelete
    intent: Delete an AI routine
    question: How do I delete an AI routine I no longer need?
  - id: triggerAIRoutine
    intent: Run an AI routine now
    question: Can I trigger an AI routine immediately instead of waiting for its schedule?
  phrasing_ops: 6
  slug: omni-ai-routines-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage API tokens (Organization keys, Personal Access Tokens, MCP OAuth grants)
  name: Omni API Tokens API
  phrasing_intents:
  - id: listApiKeys
    intent: List API tokens
    question: Which API tokens exist in my organization?
  - id: getV1ApiKeysById
    intent: Retrieve an API token
    question: How do I look up one API token by ID?
  - id: deleteApiKey
    intent: Permanently delete an API token
    question: How do I permanently revoke an API token?
  - id: updateApiKey
    intent: Enable or disable an API token
    question: How do I disable an API token?
  phrasing_ops: 4
  slug: omni-api-tokens-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage connection environments database connections
  name: Omni Connection environments API
  phrasing_intents:
  - id: createConnectionEnvironments
    intent: Create an environment-specific connection
    question: How do I connect different environments to a base connection?
  - id: updateConnectionEnvironment
    intent: Set user attribute values for an environment connection
    question: How do I make a connection environment use only certain user attribute values?
  - id: deleteConnectionEnvironment
    intent: Delete an environment connection
    question: How do I remove an environment connection?
  phrasing_ops: 3
  slug: omni-connection-environments-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage database connections
  name: Omni Connections API
  phrasing_intents:
  - id: createConnection
    intent: Create a database connection
    question: How do I connect Omni to a new database?
  - id: listConnections
    intent: List database connections
    question: Which database connections are set up in Omni?
  - id: getConnection
    intent: Get a database connection
    question: What credentials and settings does a specific connection have?
  - id: updateConnection
    intent: Update a database connection's credentials
    question: How do I rotate the password on an existing connection?
  - id: deleteConnection
    intent: Archive a database connection
    question: How do I archive a database connection?
  phrasing_ops: 5
  slug: omni-connections-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Unified content retrieval (documents and folders)
  name: Omni Content API
  phrasing_intents:
  - id: getContent
    intent: List documents and folders
    question: What documents and folders are in my Omni instance?
  phrasing_ops: 1
  slug: omni-content-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Export and import dashboards
  name: Omni Content migration API
  phrasing_intents:
  - id: exportDashboard
    intent: Export a dashboard for migration
    question: How do I export a dashboard so I can move it to another Omni instance?
  - id: importDashboard
    intent: Import a dashboard from another instance
    question: How do I import a dashboard I exported from another Omni instance?
  phrasing_ops: 2
  slug: omni-content-migration-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Validate content against models and perform find/replace operations
  name: Omni Content validator API
  phrasing_intents:
  - id: validateContent
    intent: Validate a model's content for broken references
    question: Which fields, views or topics in my model's queries are no longer valid?
  - id: findReplaceContent
    intent: Find and replace views or fields across a model
    question: How do I rename a view and update every reference to it across all documents?
  phrasing_ops: 2
  slug: omni-content-validator-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Download dashboards and tiles as PDF, PNG, XLSX, CSV, or JSON files
  name: Omni Dashboard downloads API
  phrasing_intents:
  - id: initiateDashboardDownload
    intent: Download a dashboard as PDF, PNG or CSV
    question: How do I export a dashboard as a PDF for a client?
  - id: getDashboardDownloadStatus
    intent: Check a dashboard download job
    question: Has my dashboard download finished?
  - id: downloadDashboardFile
    intent: Download a finished dashboard download
    question: Where do I get the file once a dashboard download completes?
  phrasing_ops: 3
  slug: omni-dashboard-downloads-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: The Dashboard filters API from Omni — 1 operation(s) for dashboard filters.
  name: Omni Dashboard filters API
  phrasing_intents:
  - id: getDashboardFilters
    intent: Get a dashboard's filters and controls
    question: What filters and controls are configured on a dashboard?
  - id: updateDashboardFilters
    intent: Update a dashboard's filters and controls
    question: How do I change the filters on a dashboard?
  phrasing_ops: 2
  slug: omni-dashboard-filters-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage dbt configuration for connections
  name: Omni Dbt API
  phrasing_intents:
  - id: getDbtConfiguration
    intent: Get a connection's dbt configuration
    question: What dbt version and branch is a connection configured with?
  - id: updateDbtConfiguration
    intent: Update a connection's dbt configuration
    question: How do I point a connection at a different dbt branch?
  - id: connectionsDbtDelete
    intent: Remove a connection's dbt configuration
    question: How do I unlink a connection from its dbt repository?
  - id: createDbtEnvironment
    intent: Create a dbt environment on a connection
    question: How do I add a new dbt environment to a connection?
  - id: listDbtEnvironments
    intent: List a connection's dbt environments
    question: Which dbt environments are configured on a connection?
  - id: updateDbtEnvironment
    intent: Update a dbt environment on a connection
    question: How do I change the target schema of an existing dbt environment?
  - id: deleteDbtEnvironment
    intent: Delete a dbt environment from a connection
    question: How do I delete a dbt environment from a connection?
  - id: getDbtExposures
    intent: Get dbt exposures for a model
    question: Which dashboards use a particular model, according to dbt?
  phrasing_ops: 9
  slug: omni-dbt-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Favorite and unfavorite documents
  name: Omni Document favorites API
  phrasing_intents:
  - id: favoriteDocument
    intent: Add a document to favorites
    question: How do I favorite a published document for a user?
  - id: unfavoriteDocument
    intent: Remove a document from favorites
    question: How do I unfavorite a document?
  - id: listDocumentFavoriters
    intent: List who favorited a document
    question: Who has favorited a particular published document?
  phrasing_ops: 3
  slug: omni-document-favorites-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Apply and manage labels on documents
  name: Omni Document labels API
  phrasing_intents:
  - id: bulkUpdateDocumentLabels
    intent: Add or remove labels from a document in bulk
    question: How do I tag a document with several labels at once?
  - id: applyLabelToDocument
    intent: Apply a label to a document
    question: How do I tag a document with a label that already exists?
  - id: removeLabelFromDocument
    intent: Remove a label from a document
    question: How do I untag a document by removing one label?
  phrasing_ops: 3
  slug: omni-document-labels-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage document-level access
  name: Omni Document permissions API
  phrasing_intents:
  - id: listDocumentAccessList
    intent: List who has access to a document
    question: Which users and groups have access to a document, including both direct and folder-based grants?
  - id: grantDocumentPermissions
    intent: Grant a role to users or groups on a document
    question: How do I give a group of users a viewer role on a document?
  - id: updateDocumentPermissions
    intent: Change existing document permissions for users or groups
    question: How do I change the role of users already on a document?
  - id: updateDocumentSettings
    intent: Update a document's permission and interactivity settings
    question: How do I stop users from downloading a document's query results?
  - id: getDocumentPermissions
    intent: Get one user's permissions on a document
    question: What permissions does a specific user have on a document?
  - id: revokeDocumentPermissions
    intent: Revoke permissions on a document
    question: How do I revoke access to a document for specific people?
  phrasing_ops: 6
  slug: omni-document-permissions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create, retrieve, and manage documents
  name: Omni Documents API
  phrasing_intents:
  - id: createDocument
    intent: Create a dashboard document
    question: How do I create a new dashboard document from a model?
  - id: listDocuments
    intent: List dashboard documents
    question: Which dashboard documents are in a particular folder?
  - id: moveDocument
    intent: Move a dashboard document to a folder
    question: How do I move a dashboard document into a different folder?
  - id: duplicateDocument
    intent: Duplicate a published dashboard document
    question: How do I make a copy of a published dashboard document?
  - id: documentsUpgradeLayout
    intent: Upgrade a dashboard to the advanced layout
    question: How do I upgrade a dashboard document to the advanced layout?
  - id: transferDocumentOwnership
    intent: Transfer dashboard document ownership
    question: How do I hand over ownership of a dashboard document to another user?
  - id: createDraft
    intent: Create a draft of a dashboard document
    question: How do I create a draft of a dashboard document to edit it without touching the published version?
  - id: archiveDraft
    intent: Archive the current draft of a dashboard document
    question: How do I archive the current draft of a dashboard document?
  phrasing_ops: 15
  slug: omni-documents-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'A draft-based workflow for creating and editing documents: create a document, patch a draft, then publish. Replaces the one-shot `PUT`/`PATCH` v1 document write endpoints.'
  name: Omni Documents v2 API
  phrasing_intents:
  - id: documentsV2Create
    intent: Create a new workbook document
    question: How do I create a brand-new workbook document from a model and publish it live?
  - id: documentsV2Get
    intent: Get a published workbook document
    question: What does a published workbook document look like right now?
  - id: documentsV2PatchDraft
    intent: Create a draft and patch a document
    question: How do I start editing a workbook document by creating a draft and applying changes in one call?
  - id: documentsV2PublishDraft
    intent: Publish a document's main draft
    question: How do I make my latest draft changes the published version of a workbook document?
  - id: documentsV2GetDraft
    intent: Get a draft's state
    question: What does a specific draft of a workbook document contain?
  - id: documentsV2PatchDraftByIdentifier
    intent: Apply a patch to an existing draft
    question: How do I change an existing draft without creating a new one?
  - id: documentsV2UpdateIdentifier
    intent: Rename a published document's identifier
    question: How do I change a published workbook document's URL slug?
  phrasing_ops: 7
  slug: omni-documents-v2-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage folder-level access
  name: Omni Folder permissions API
  phrasing_intents:
  - id: grantFolderPermissions
    intent: Grant a folder to users or groups
    question: How do I share a folder with a group of people?
  - id: updateFolderPermissions
    intent: Change existing folder permissions
    question: Can I change the role of users already in a folder?
  - id: getFolderPermissions
    intent: List who has access to a folder
    question: Which users and groups can access a particular folder?
  - id: revokeFolderPermissions
    intent: Revoke a folder from users or groups
    question: How do I stop people from accessing a folder?
  phrasing_ops: 4
  slug: omni-folder-permissions-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and organize content folders
  name: Omni Folders API
  phrasing_intents:
  - id: createFolder
    intent: Create a folder
    question: How do I create a folder to organize documents?
  - id: listFolders
    intent: List folders in an organization
    question: Which folders does a user have access to in Omni?
  - id: updateFolder
    intent: Rename or re-path a folder
    question: Can I rename a folder or change its path segment?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder that still contains documents?
  phrasing_ops: 4
  slug: omni-folders-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Check status of asynchronous jobs
  name: Omni Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check the status of an asynchronous job
    question: Has my schema refresh job finished?
  phrasing_ops: 1
  slug: omni-jobs-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: 'Manage labels in an organization. Labels can be applied to documents and folders to help organize and categorize content. **Label types:** - **Basic labels**: Can be created and managed by any user - '
  name: Omni Labels API
  phrasing_intents:
  - id: createLabel
    intent: Create a label
    question: How do I create a new label for documents?
  - id: listLabels
    intent: List all labels in the organization
    question: What labels exist in my Omni organization?
  - id: getLabel
    intent: Get a label by name
    question: How do I look up one label's details?
  - id: updateLabel
    intent: Rename or reconfigure a label
    question: Can I rename a label or change its color?
  - id: deleteLabel
    intent: Delete a label
    question: How do I delete a label we no longer use?
  phrasing_ops: 5
  slug: omni-labels-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model branches and merge changes
  name: Omni Model branches API
  phrasing_intents:
  - id: mergeBranch
    intent: Merge a model branch into the shared model
    question: How do I merge a branch into the shared model?
  phrasing_ops: 1
  slug: omni-model-branches-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage git configuration for shared models
  name: Omni Model git configuration API
  phrasing_intents:
  - id: getModelGitConfig
    intent: Get a shared model's git config
    question: What git branch and auth method does a shared model use?
  - id: createModelGitConfig
    intent: Set up git for a shared model
    question: How do I connect a shared model to a git repository?
  - id: updateModelGitConfig
    intent: Change a shared model's git config
    question: How do I change the git branch a shared model pushes to?
  - id: deleteModelGitConfig
    intent: Remove a shared model's git config
    question: How do I disconnect a shared model from git?
  - id: syncModelWithGit
    intent: Sync a model with its git repository
    question: How do I pull the latest changes from git into a shared model?
  - id: commitModelBranch
    intent: Push a model branch to git as a pull request
    question: How do I push a branch's model changes to git and open a pull request?
  phrasing_ops: 6
  slug: omni-model-git-configuration-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and manage data models
  name: Omni Models API
  phrasing_intents:
  - id: createModel
    intent: Create a schema or shared model
    question: How do I create a new schema model from a connection?
  - id: listModels
    intent: List models in a connection
    question: Which models exist in my Omni connection?
  - id: renameModel
    intent: Rename a model
    question: Can I rename a model by its ID?
  - id: getModelAiAgentActions
    intent: List AI agent actions for a model
    question: What sample queries and skills are configured for a model?
  - id: deleteModelBranch
    intent: Delete a branch from a shared model
    question: How do I delete a branch from a shared model?
  - id: refreshSchema
    intent: Refresh a model's schema from the data source
    question: How do I sync a model's schema with the latest changes in the data source?
  - id: resetModelCache
    intent: Reset a model's cache policy
    question: How do I clear the cached data for a model?
  - id: updateModelYaml
    intent: Create or update a model's YAML file
    question: How do I add a new topic or view YAML file to a model?
  phrasing_ops: 14
  slug: omni-models-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Execute workbook queries
  name: Omni Queries API
  phrasing_intents:
  - id: runQuery
    intent: Run a query and return results
    question: How do I run a query against my Omni model and get the results back as an Arrow table?
  - id: waitForQuery
    intent: Wait for running query jobs to finish
    question: My query run timed out with remaining job IDs; how do I fetch the results?
  phrasing_ops: 2
  slug: omni-queries-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage schedule recipients
  name: Omni Schedule recipients API
  phrasing_intents:
  - id: listScheduleRecipients
    intent: List recipients of a schedule
    question: Who is on a scheduled delivery?
  - id: addScheduleRecipients
    intent: Add recipients to a schedule
    question: How do I add new recipients to a scheduled delivery?
  - id: removeScheduleRecipients
    intent: Remove recipients from a schedule
    question: How do I take recipients off a scheduled delivery?
  - id: manageEmailOnlyUser
    intent: Create or update an email-only user
    question: How do I add a recipient who has no Omni account?
  - id: bulkManageEmailOnlyUsers
    intent: Create or update up to 20 email-only users
    question: Can I add many email-only recipients in one request?
  phrasing_ops: 5
  slug: omni-schedule-recipients-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Create and manage scheduled tasks
  name: Omni Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Schedule a dashboard delivery
    question: How do I send a dashboard as a PDF to a Slack channel every day?
  - id: listSchedules
    intent: List scheduled dashboard deliveries
    question: Which scheduled deliveries have failed to send?
  - id: getSchedule
    intent: Get a schedule's details
    question: What recurrence and destinations does a schedule have?
  - id: updateSchedule
    intent: Update a schedule
    question: How do I change the cron schedule of an existing delivery?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I stop a scheduled delivery for good?
  - id: triggerSchedule
    intent: Run a schedule on demand
    question: Can I run a scheduled delivery right now instead of waiting for its cron time?
  - id: pauseSchedule
    intent: Pause a schedule
    question: How do I temporarily stop a scheduled delivery?
  - id: resumeSchedule
    intent: Resume a paused schedule
    question: How do I restart a schedule I paused earlier?
  phrasing_ops: 9
  slug: omni-schedules-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage automated schema refresh schedules for connections
  name: Omni Schema refresh schedules API
  phrasing_intents:
  - id: listSchemaRefreshSchedules
    intent: List a connection's schema refresh schedules
    question: Which cron schedules are set up to refresh my connection's schema?
  - id: createSchemaRefreshSchedule
    intent: Schedule a connection's schema refresh
    question: How do I refresh a connection's schema on a cron schedule?
  - id: getSchemaRefreshSchedule
    intent: Get a schema refresh schedule
    question: What cron and timezone does one schema refresh schedule use?
  - id: updateSchemaRefreshSchedule
    intent: Change a schema refresh schedule
    question: Can I change the cron or timezone of an existing schema refresh?
  - id: deleteSchemaRefreshSchedule
    intent: Delete a schema refresh schedule
    question: How do I stop a scheduled schema refresh?
  phrasing_ops: 5
  slug: omni-schema-refresh-schedules-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Retrieve topic information from models
  name: Omni Topics API
  phrasing_intents:
  - id: getTopic
    intent: Get a topic in a model
    question: How do I read the definition of a topic in an Omni model?
  phrasing_ops: 1
  slug: omni-topics-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage CSV and spreadsheet uploads
  name: Omni Uploads API
  phrasing_intents:
  - id: listUploads
    intent: List CSV and spreadsheet uploads
    question: Which CSV files have I uploaded to Omni?
  - id: uploadCsvFile
    intent: Upload a CSV file to create a data table
    question: How do I load a CSV file so it becomes a new data input table?
  - id: deleteUpload
    intent: Delete a CSV upload
    question: How do I remove a CSV file I uploaded by mistake?
  phrasing_ops: 3
  slug: omni-uploads-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage user attribute definitions
  name: Omni User attributes API
  phrasing_intents:
  - id: listUserAttributes
    intent: List user attributes
    question: What attributes are defined for users in Omni?
  phrasing_ops: 1
  slug: omni-user-attributes-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model and connection role assignments for user groups
  name: Omni User group model roles API
  phrasing_intents:
  - id: assignUserGroupModelRole
    intent: Assign a model role to a user group
    question: How do I let a user group query a model?
  - id: getUserGroupModelRoles
    intent: List a user group's model roles
    question: Which models can a user group query?
  phrasing_ops: 2
  slug: omni-user-group-model-roles-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage user groups
  name: Omni User groups API
  phrasing_intents:
  - id: createUserGroup
    intent: Create a SCIM user group
    question: How do I create a user group for a team?
  - id: listUserGroups
    intent: List SCIM user groups
    question: Which user groups exist in my Omni instance?
  - id: getUserGroup
    intent: Get a SCIM user group
    question: What members are in a particular user group?
  - id: replaceUserGroup
    intent: Replace a SCIM user group
    question: How do I overwrite a group's membership list entirely?
  - id: updateUserGroup
    intent: Patch a SCIM user group
    question: How do I add or remove one member from a group without resending the whole membership?
  - id: deleteUserGroup
    intent: Delete a SCIM user group
    question: How do I remove a user group?
  phrasing_ops: 6
  slug: omni-user-groups-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage model and connection role assignments for users
  name: Omni User model roles API
  phrasing_intents:
  - id: assignUserModelRole
    intent: Assign a user a role on a model
    question: How do I give a user permission to query a model?
  - id: getUserModelRoles
    intent: List a user's model roles
    question: Which models can a given user view or query?
  phrasing_ops: 2
  slug: omni-user-model-roles-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Manage users
  name: Omni Users API
  phrasing_intents:
  - id: listEmailOnlyUsers
    intent: List email-only users
    question: Which users are set up with only an email and no full profile?
  - id: createUser
    intent: Create a standard user
    question: How do I add a new standard user to Omni?
  - id: listUsers
    intent: List standard SCIM users
    question: How do I get the list of standard Omni users?
  - id: getUser
    intent: Retrieve a standard user
    question: How do I look up one standard user by ID?
  - id: replaceUser
    intent: Replace a standard user
    question: How do I overwrite a user's entire profile at once?
  - id: updateUser
    intent: Patch a standard user
    question: How do I deactivate a user without touching their other attributes?
  - id: deleteUser
    intent: Delete a standard user
    question: How do I remove a standard user?
  - id: listEmbeddedUsers
    intent: List embed users
    question: How do I get the list of embed users?
  phrasing_ops: 10
  slug: omni-users-api
- baseURL: https://blobsrus.omniapp.co/api
  baseurl_source: declared
  description: Inspect your own user permissions
  name: Omni Whoami API
  phrasing_intents:
  - id: whoami
    intent: Get my own identity and permissions
    question: Which Omni organization and role am I authenticated as?
  phrasing_ops: 1
  slug: omni-whoami-api
artifact_total: 85
collections:
- collection_type: open
  name: Omni AI API
  slug: open-omni-ai-api
- collection_type: open
  name: Omni AI AI Credit Controls API
  slug: open-omni-ai-credit-controls-api
- collection_type: open
  name: Omni AI AI Eval API
  slug: open-omni-ai-eval-api
- collection_type: open
  name: Omni AI AI Model Suggestions API
  slug: open-omni-ai-model-suggestions-api
- collection_type: open
  name: Omni AI AI Routines API
  slug: open-omni-ai-routines-api
- collection_type: open
  name: Omni AI API Tokens API
  slug: open-omni-api-tokens-api
- collection_type: open
  name: Omni AI Connection environments API
  slug: open-omni-connection-environments-api
- collection_type: open
  name: Omni AI Connections API
  slug: open-omni-connections-api
- collection_type: open
  name: Omni AI Content API
  slug: open-omni-content-api
- collection_type: open
  name: Omni AI Content migration API
  slug: open-omni-content-migration-api
- collection_type: open
  name: Omni AI Content validator API
  slug: open-omni-content-validator-api
- collection_type: open
  name: Omni AI Dashboard downloads API
  slug: open-omni-dashboard-downloads-api
- collection_type: open
  name: Omni AI Dashboard filters API
  slug: open-omni-dashboard-filters-api
- collection_type: open
  name: Omni AI dbt API
  slug: open-omni-dbt-api
- collection_type: open
  name: Omni AI Document favorites API
  slug: open-omni-document-favorites-api
- collection_type: open
  name: Omni AI Document labels API
  slug: open-omni-document-labels-api
- collection_type: open
  name: Omni AI Document permissions API
  slug: open-omni-document-permissions-api
- collection_type: open
  name: Omni AI Documents API
  slug: open-omni-documents-api
- collection_type: open
  name: Omni AI Documents v2 API
  slug: open-omni-documents-v2-api
- collection_type: open
  name: Omni AI Folder permissions API
  slug: open-omni-folder-permissions-api
- collection_type: open
  name: Omni AI Folders API
  slug: open-omni-folders-api
- collection_type: open
  name: Omni AI Jobs API
  slug: open-omni-jobs-api
- collection_type: open
  name: Omni AI Labels API
  slug: open-omni-labels-api
- collection_type: open
  name: Omni AI Model branches API
  slug: open-omni-model-branches-api
- collection_type: open
  name: Omni AI Model git configuration API
  slug: open-omni-model-git-configuration-api
- collection_type: open
  name: Omni AI Models API
  slug: open-omni-models-api
- collection_type: open
  name: Omni AI Queries API
  slug: open-omni-queries-api
- collection_type: open
  name: Omni AI Schedule recipients API
  slug: open-omni-schedule-recipients-api
- collection_type: open
  name: Omni AI Schedules API
  slug: open-omni-schedules-api
- collection_type: open
  name: Omni AI Schema refresh schedules API
  slug: open-omni-schema-refresh-schedules-api
- collection_type: open
  name: Omni AI Topics API
  slug: open-omni-topics-api
- collection_type: open
  name: Omni AI Uploads API
  slug: open-omni-uploads-api
- collection_type: open
  name: Omni AI User attributes API
  slug: open-omni-user-attributes-api
- collection_type: open
  name: Omni AI User group model roles API
  slug: open-omni-user-group-model-roles-api
- collection_type: open
  name: Omni AI User groups API
  slug: open-omni-user-groups-api
- collection_type: open
  name: Omni AI User model roles API
  slug: open-omni-user-model-roles-api
- collection_type: open
  name: Omni AI Users API
  slug: open-omni-users-api
- collection_type: open
  name: Omni AI Who Am I API
  slug: open-omni-who-am-i-api
common:
- group: agent
  href: https://artifacts.apis.io/omni/mcp/omni-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/omni-hosted-mcp.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://omni.co/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/omni/capabilities/omni-capability-edges.yml
  title: Omni Business Capability Map
  type: CapabilityMap
  url: capabilities/omni-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://omni.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.omni.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omni.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omni.co/api/api-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omni.co/getting-started/developers
- group: company
  title: ''
  type: Blog
  url: https://omni.co/blog
- group: operate
  title: ''
  type: Support
  url: https://community.omni.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exploreomni
- group: start
  title: ''
  type: SignUp
  url: https://omni.co/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omni.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omni.co/privacy
- group: agent
  href: https://artifacts.apis.io/omni/llms/omni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omni-llms.txt
- group: build
  href: https://artifacts.apis.io/omni/packages/omni-packages.yml
  title: ''
  type: Packages
  url: packages/omni-packages.yml
- group: build
  href: https://artifacts.apis.io/omni/packages/omni-packages.yml
  title: ''
  type: SDKs
  url: packages/omni-packages.yml
- group: build
  href: https://artifacts.apis.io/omni/cli/omni-cli.yml
  title: ''
  type: CLI
  url: cli/omni-cli.yml
- group: agent
  href: https://artifacts.apis.io/omni/mcp/omni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omni-mcp.yml
- group: agent
  href: https://artifacts.apis.io/omni/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/omni/authentication/omni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omni-authentication.yml
- group: design
  href: https://artifacts.apis.io/omni/conventions/omni-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omni-conventions.yml
- group: design
  href: https://artifacts.apis.io/omni/errors/omni-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omni-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omni/lifecycle/omni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omni-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omniapp.co
- group: operate
  href: https://artifacts.apis.io/omni/changelog/omni-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omni-changelog.yml
- group: design
  href: https://artifacts.apis.io/omni/conformance/omni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omni-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://omni.co/security
- group: design
  href: https://artifacts.apis.io/omni/data-model/omni-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omni-data-model.yml
- group: other
  href: https://artifacts.apis.io/omni/overlays/omni-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/omni-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/omni/sandbox/omni-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/omni-sandbox.yml
- group: design
  href: https://artifacts.apis.io/omni/components/omni-components.yml
  title: ''
  type: Components
  url: components/omni-components.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omni/security/omni-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omni-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://omni.co/security
- group: commercial
  href: https://artifacts.apis.io/omni/terms/omni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omni/privacy/omni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omni/compliance/omni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/omni-compliance.yml
- group: other
  href: https://artifacts.apis.io/omni/eligibility/omni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omni-eligibility.yml
created: '2026-07-17'
description: Omni is an AI-powered business intelligence and embedded analytics platform that turns a governed semantic model into a trusted source of truth for people and AI agents. It connects to warehouses like Snowflake, BigQuery, Databricks and Postgres, layers a git-versioned modeling layer (with dbt integration) on top, and exposes everything through a 187-operation REST API, a first-party CLI, an embed SDK, and a hosted MCP server for natural-language querying from Claude, ChatGPT, Cursor and more. Omni is backed by GV, ICONIQ Capital and Redpoint Ventures.
image: https://omni.co/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at <YOUR-OMNI-INSTANCE> over HTTP; 6 tools listed.
  name: Omni MCP Server
  slug: omni
modified: '2026-10-06'
name: Omni
nav: Providers
network: true
overview: 'Omni publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including AI API, AI Credit Controls API, AI Eval API, and 35 more. Tagged areas include Company, Artificial Intelligence, Analytics, Business Intelligence, and Data.


  The Omni catalog on APIs.io includes 1 Spectral governance ruleset.


  Omni''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 33 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Omni API Rules
  rule_count: 73
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 17
  slug: omni-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.61
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 67.2
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 64.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/omni/omni-2026-08-07T190144.png
security:
- kind: authentication
  name: Omni Authentication
  slug: omni-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Omni Domain Security
  slug: omni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Omni Vulnerability Disclosure
  slug: omni-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Omni Trust Center
  slug: omni-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: Generate and run a query with Omni AI
  slug: omni-ai-generate-query
  url: https://artifacts.apis.io/omni/skills/omni-ai-generate-query.md
- name: Create and manage Omni documents
  slug: omni-manage-documents
  url: https://artifacts.apis.io/omni/skills/omni-manage-documents.md
- name: Run a query against an Omni model
  slug: omni-run-a-query
  url: https://artifacts.apis.io/omni/skills/omni-run-a-query.md
slug: omni
tags:
- Company
- Artificial Intelligence
- Analytics
- Business Intelligence
- Data
- Embedded Analytics
- Semantic Layer
- MCP
website: https://omni.co
---
