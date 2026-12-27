---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: na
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
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 140
  human_in_the_loop: 4
  name: Clarifeye Agentic Access
  operation_count: 236
  slug: clarifeye-agentic-access
  summary_line: 236 operations · 140 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage AI agent configurations
  name: Clarifeye Agent Settings API
  phrasing_intents:
  - id: listAgentSettings
    intent: List a project's agent settings
    question: What AI agent configurations are set up for my project?
  phrasing_ops: 1
  slug: clarifeye-agent-settings-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Create and interact with AI-powered conversations
  name: Clarifeye Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List playground conversations
    question: Which AI conversations have I created in my project?
  - id: createConversation
    intent: Start a new playground conversation
    question: How do I start a new AI conversation in the playground?
  - id: getConversation
    intent: Get a playground conversation
    question: How do I read the full chat history of a playground conversation?
  - id: archiveConversation
    intent: Archive a playground conversation
    question: How do I archive a playground conversation so it's hidden from the list?
  - id: unarchiveConversation
    intent: Restore an archived playground conversation
    question: How do I bring an archived playground conversation back into the list?
  - id: permanentDeleteConversation
    intent: Permanently delete an archived conversation
    question: How do I permanently delete a conversation that was already archived?
  - id: sendMessage
    intent: Send a message to a playground conversation
    question: How do I send a follow-up message to an AI conversation in the playground?
  - id: pollConversationTurn
    intent: Check a playground conversation's turn status
    question: How do I check whether a playground conversation turn has finished?
  phrasing_ops: 13
  slug: clarifeye-conversations-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage documents within a project
  name: Clarifeye Documents API
  phrasing_intents:
  - id: bulkUploadDocuments
    intent: Upload many documents to a project
    question: How do I upload a batch of documents into a project?
  - id: setDocumentCollection
    intent: Move one document to a collection
    question: How do I move a single document into a collection?
  - id: bulkSetDocumentCollection
    intent: Move many documents to a collection
    question: How do I move up to 200 documents into a collection at once?
  - id: deleteDocument
    intent: Delete a document from a project
    question: How do I delete a document from a project?
  - id: listDocuments
    intent: List a project's documents
    question: Which documents are in my project?
  - id: listDocumentCollections
    intent: List a project's document collections
    question: What document collections exist in my project?
  - id: createDocumentCollection
    intent: Create a document collection
    question: How do I create a new collection to group documents?
  - id: retrieveDocumentCollection
    intent: Get a document collection
    question: What are the details of one document collection?
  phrasing_ops: 21
  slug: clarifeye-documents-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage extraction flows (auto-sync DAGs) — list, run, inspect statistics, update, and publish
  name: Clarifeye Extraction Flows API
  phrasing_intents:
  - id: listExtractionFlows
    intent: List extraction flows in a project
    question: Which extraction flows exist in my project?
  - id: updateExtractionFlow
    intent: Update an extraction flow
    question: How do I switch an extraction flow to manual publish mode?
  - id: runExtractionFlow
    intent: Run an extraction flow
    question: How do I extract data from specific documents with an extraction flow?
  - id: getExtractionFlowStatistics
    intent: Preview cache reuse for an extraction flow
    question: How many nodes would be cached versus recomputed for an extraction flow run?
  - id: publishExtractionFlow
    intent: Publish an extraction flow's results
    question: How do I publish the extracted data of a manual-publish flow to downstream indexes?
  phrasing_ops: 5
  slug: clarifeye-extraction-flows-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Submit feedback on conversation messages
  name: Clarifeye Feedback API
  phrasing_intents:
  - id: listFeedback
    intent: List feedback for a project
    question: How do I see all the feedback users gave in a project?
  - id: submitFeedback
    intent: Submit feedback on a playground message
    question: How do I tell the agent whether a playground response was helpful?
  - id: updateFeedback
    intent: Mark feedback as reviewed or change its text
    question: How do I mark a piece of feedback as reviewed?
  - id: deleteFeedback
    intent: Delete feedback
    question: How do I remove feedback I submitted by mistake?
  - id: getGroupedFeedbacks
    intent: Group feedback by conversation
    question: How do I see all feedback grouped under each playground conversation?
  - id: markConversationReviewed
    intent: Mark all feedback in a conversation as reviewed
    question: How do I mark every feedback on a playground conversation as reviewed?
  - id: getFeedbackCounts
    intent: Count feedback by status
    question: How many feedback items are in each status in a project?
  phrasing_ops: 7
  slug: clarifeye-feedback-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Assign and review structured interview conversations
  name: Clarifeye Interviews API
  phrasing_intents:
  - id: listInterviews
    intent: List interviews in a project
    question: Which interviews have been assigned to me in a project?
  - id: searchInterviewTranscripts
    intent: Search interview transcripts
    question: Can I find a quote in an interview transcript by keyword?
  - id: assignInterviews
    intent: Create and assign interviews to people
    question: How do I send an interview to several people at once?
  - id: listAssignableInterviewUsers
    intent: List users who can be assigned interviews
    question: Who are the project members I can assign interviews to?
  - id: stopInterviewReminders
    intent: Stop automatic reminders on an interview
    question: Can I stop the automatic reminder emails for an interview?
  - id: sendInterviewInvitationNow
    intent: Send a scheduled interview invitation now
    question: Can I send an interview invitation that was scheduled for later, right away?
  - id: listInterviewsFeed
    intent: List the interviews feed
    question: What does the admin interviews feed show for each campaign?
  - id: getInterview
    intent: Retrieve an interview's full content
    question: Can I read the complete transcript of an interview?
  phrasing_ops: 32
  slug: clarifeye-interviews-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage project invitations
  name: Clarifeye Invitations API
  phrasing_intents:
  - id: listInvitations
    intent: List pending and accepted project invitations
    question: Who has been invited to my project and what status do their invitations have?
  - id: inviteUser
    intent: Invite a user to a project
    question: How do I invite a teammate to a project by email?
  - id: bulkInviteUsers
    intent: Invite many users to a project at once
    question: Can I invite up to 100 people to a project in one request?
  - id: updateInvitation
    intent: Change permissions on a pending invitation
    question: Can I change the permissions a pending invitation grants?
  - id: cancelInvitation
    intent: Cancel a pending project invitation
    question: Can I withdraw an invitation before the person accepts it?
  phrasing_ops: 5
  slug: clarifeye-invitations-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage project-scoped notifications for users
  name: Clarifeye Notifications API
  phrasing_intents:
  - id: listProjectNotifications
    intent: List a project's notifications
    question: Which notifications are waiting for me in a project?
  - id: getProjectNotification
    intent: Get one project notification
    question: What does a specific notification in a project say?
  - id: deleteProjectNotification
    intent: Delete one project notification
    question: How do I clear a single notification from a project?
  - id: markNotificationAsRead
    intent: Mark a project notification as read
    question: How do I mark a project notification as read?
  - id: markNotificationAsUnread
    intent: Mark a project notification as unread
    question: How do I make a project notification unread again?
  - id: markAllNotificationsAsRead
    intent: Mark all project notifications as read
    question: How do I clear every unread notification in a project at once?
  - id: deleteReadNotifications
    intent: Delete all read project notifications
    question: How do I clear out all the read notifications from a project?
  phrasing_ops: 7
  slug: clarifeye-notifications-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Inspect pipeline runs queued by extraction flows or other pipeline triggers — list runs and fetch the details/status of a single run
  name: Clarifeye Pipeline Runs API
  phrasing_intents:
  - id: listPipelineRuns
    intent: List a project's pipeline runs
    question: Which extraction pipeline runs have happened in my project?
  - id: getPipelineRun
    intent: Get a pipeline run's status and logs
    question: Has my pipeline run finished, and what did each step report?
  - id: abortPipelineRun
    intent: Abort a pending or running pipeline run
    question: How do I stop a pipeline run that is still running?
  phrasing_ops: 3
  slug: clarifeye-pipeline-runs-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Perform CRUD operations on warehouse tables
  name: Clarifeye Tables API
  phrasing_intents:
  - id: extractorTableRetrieval
    intent: Read rows from an extractor's output table
    question: How do I read the rows an extractor version wrote to a warehouse table?
  phrasing_ops: 1
  slug: clarifeye-tables-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Execute configured AI tools with custom parameters
  name: Clarifeye Tools API
  phrasing_intents:
  - id: listTools
    intent: List tools in a project
    question: Which tools are available in my project?
  - id: getToolParameters
    intent: Get a tool's parameter schema
    question: What parameters does a tool expect when I run it?
  - id: runTool
    intent: Run a tool with parameters
    question: How do I execute a tool with a search query?
  phrasing_ops: 3
  slug: clarifeye-tools-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Manage users within a project
  name: Clarifeye Users API
  phrasing_intents:
  - id: listProjectUsers
    intent: List users with access to a project
    question: Who has access to a project?
  - id: removeUserByEmail
    intent: Remove a user from a project by email
    question: How do I remove someone from a project by their email?
  - id: updateUserPermissions
    intent: Change a user's permissions on a project
    question: How do I change a user's role on a project?
  phrasing_ops: 3
  slug: clarifeye-users-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: 'Knowledge-store artifact catalog — list artifacts, create/edit custom artifacts, manage scope membership, read and publish versions, configure the cohesion guide, and export/import the whole catalog. '
  name: Clarifeye Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List artifacts in the project catalog
    question: Which artifacts are in my project's knowledge catalog?
  - id: createArtifact
    intent: Create a custom artifact
    question: How do I add a custom playbook or design template to the catalog?
  - id: getArtifactCohesionGuide
    intent: Read the artifact cohesion guide
    question: What does the default cohesion guide say for artifacts in my project?
  - id: updateArtifactCohesionGuide
    intent: Update the artifact cohesion guide
    question: Can I customize the cohesion guide for my project's artifacts?
  - id: exportArtifactCatalog
    intent: Export the artifact catalog
    question: How do I export my project's full artifact catalog with version history?
  - id: importArtifactCatalog
    intent: Import an artifact catalog
    question: Can I import a full artifact catalog into a project that already has artifacts?
  - id: getArtifact
    intent: Retrieve an artifact
    question: How do I read the current version of an artifact?
  - id: updateArtifact
    intent: Update a custom artifact's metadata
    question: Can I rename a custom artifact or move it to another group?
  phrasing_ops: 16
  slug: clarifeye-artifacts-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Restrict a downstream pipeline branch to chunks carrying specific tags. Update auto-creates a new version when the filter changes.
  name: Clarifeye Chunk Tag Filter Extractors API
  phrasing_intents:
  - id: listChunkTagFilterExtractors
    intent: List chunk tag filter extractors
    question: Which chunk tag filter extractors exist in my project?
  - id: createChunkTagFilterExtractor
    intent: Create a chunk tag filter extractor
    question: How do I restrict a pipeline branch to chunks tagged with certain values?
  - id: getChunkTagFilterExtractor
    intent: Get a chunk tag filter extractor
    question: What filter does a specific tag filter extractor use?
  - id: updateChunkTagFilterExtractor
    intent: Update a chunk tag filter extractor
    question: How do I change the filter on an existing tag filter extractor?
  - id: deleteChunkTagFilterExtractor
    intent: Delete a chunk tag filter extractor
    question: How do I remove a chunk tag filter extractor?
  phrasing_ops: 5
  slug: clarifeye-chunk-tag-filter-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: The Chunks API from Clarifeye — 1 operation(s) for chunks.
  name: Clarifeye Chunks API
  phrasing_intents:
  - id: getChunkById
    intent: Get a single chunk by id
    question: How do I fetch one chunk row by its id?
  phrasing_ops: 1
  slug: clarifeye-chunks-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Segment parsed documents into chunks for downstream processing. Update auto-creates a new `ChunksExtractorVersion` when version-bearing fields change.
  name: Clarifeye Chunks Extractors API
  phrasing_intents:
  - id: listChunksExtractors
    intent: List document chunk extractors
    question: Which extractors are configured for chunking documents in my project?
  - id: createChunksExtractor
    intent: Create a document chunk extractor
    question: How do I split documents into chunks of a fixed size?
  - id: getChunksExtractor
    intent: Get a document chunk extractor
    question: What settings does a particular chunk extractor use?
  - id: updateChunksExtractor
    intent: Update a document chunk extractor
    question: Can I change the maximum chunk size of an existing extractor?
  - id: deleteChunksExtractor
    intent: Delete a document chunk extractor
    question: How do I remove a chunk extractor I no longer use?
  phrasing_ops: 5
  slug: clarifeye-chunks-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: The Connectors API from Clarifeye — 3 operation(s) for connectors.
  name: Clarifeye Connectors API
  phrasing_intents:
  - id: previewConnectionImport
    intent: Preview what an import would create
    question: How many new documents would a folder import create?
  - id: getConnectionImportPreviewStatus
    intent: Check an import preview task
    question: Has my import preview finished?
  - id: setConnectionFileTypeRules
    intent: Set file-type rules for a connection
    question: How do I only import PDFs from a connection?
  phrasing_ops: 3
  slug: clarifeye-connectors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Reference/example files attached to a design template.
  name: Clarifeye Design System Templates API
  phrasing_intents:
  - id: importLocalDocumentsToDesignTemplate
    intent: Attach conversation files to a design template
    question: How do I add files from a coach conversation to a design template?
  - id: listDesignTemplateFiles
    intent: List a project's design template files
    question: Which reference files are attached to my design templates?
  - id: uploadDesignTemplateFile
    intent: Upload a file to a design template
    question: How do I upload an example file to a design template?
  - id: deleteDesignTemplateFile
    intent: Delete a design template file
    question: How do I remove a reference file from a design template?
  phrasing_ops: 4
  slug: clarifeye-design-system-templates-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Restrict a downstream pipeline branch to documents matching a filter. Update auto-creates a new version when the filter changes.
  name: Clarifeye Document Filter Extractors API
  phrasing_intents:
  - id: listDocumentFilterExtractors
    intent: List document filter extractors
    question: Which document filter extractors exist in my project?
  - id: createDocumentFilterExtractor
    intent: Create a document filter extractor
    question: How do I restrict a pipeline branch to documents matching a filter?
  - id: getDocumentFilterExtractor
    intent: Get a document filter extractor
    question: What filter does a specific document filter extractor use?
  - id: updateDocumentFilterExtractor
    intent: Update a document filter extractor
    question: Can I change the filter of an existing document filter extractor?
  - id: deleteDocumentFilterExtractor
    intent: Delete a document filter extractor
    question: How do I remove a document filter extractor?
  phrasing_ops: 5
  slug: clarifeye-document-filter-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Apply a flat set of metadata tags to each document. Update auto-creates a new version when version-bearing fields change.
  name: Clarifeye Document Tag Extractors API
  phrasing_intents:
  - id: listDocumentTagExtractors
    intent: List document tag extractors
    question: Which metadata tag extractors exist in my project?
  - id: createDocumentTagExtractor
    intent: Create a document tag extractor
    question: How do I tag every document in a project with a flat set of metadata?
  - id: getDocumentTagExtractor
    intent: Get a document tag extractor
    question: What tags and model does a specific document tag extractor use?
  - id: updateDocumentTagExtractor
    intent: Update a document tag extractor
    question: Can I change the tags or LLM model of an existing tag extractor?
  - id: deleteDocumentTagExtractor
    intent: Delete a document tag extractor
    question: How do I remove a document tag extractor and its tag table?
  phrasing_ops: 5
  slug: clarifeye-document-tag-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: The External MCP API from Clarifeye — 9 operation(s) for external mcp.
  name: Clarifeye External MCP API
  phrasing_intents:
  - id: listMcpServers
    intent: List external MCP servers in a knowledge store
    question: Which external MCP servers are connected to my knowledge store?
  - id: createMcpServer
    intent: Register an external MCP server
    question: How do I add an external MCP server to a knowledge store?
  - id: updateMcpServer
    intent: Update an external MCP server
    question: Can I rotate the OAuth client secret on an MCP server?
  - id: deleteMcpServer
    intent: Remove an external MCP server
    question: How do I disconnect an MCP server from a knowledge store?
  - id: syncMcpServerTools
    intent: Re-sync an MCP server's tool catalog
    question: How do I refresh the tools an MCP server exposes?
  - id: mcpServerConnectionStatus
    intent: Check my connection to MCP servers
    question: Is my connection to each enabled MCP server working?
  - id: listUserMcpConnections
    intent: List my external MCP connections
    question: Which external MCP servers have I connected to?
  - id: initiateUserMcpConnection
    intent: Start connecting to an MCP server
    question: How do I connect my account to an external MCP server?
  phrasing_ops: 11
  slug: clarifeye-external-mcp-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Hold objects imported from an external system (rather than extracted by an LLM). Useful for hydrating the warehouse with data produced outside the platform.
  name: Clarifeye Imported Object Extractors API
  phrasing_intents:
  - id: listImportedObjectExtractors
    intent: List imported object extractors
    question: Which imported object extractors exist in my project?
  - id: createImportedObjectExtractor
    intent: Create an imported object extractor
    question: How do I import objects from an external system into a project?
  - id: getImportedObjectExtractor
    intent: Get an imported object extractor
    question: What import mode and Pydantic class does an imported object extractor use?
  - id: updateImportedObjectExtractor
    intent: Update an imported object extractor
    question: How do I change the Pydantic class an imported object extractor uses?
  - id: deleteImportedObjectExtractor
    intent: Delete an imported object extractor
    question: Does deleting an imported object extractor also clean up its table?
  phrasing_ops: 5
  slug: clarifeye-imported-object-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Meetings Clara attends as a bot (Recall.ai) — live transcript, live insights, recording, and calendar scheduling (CLA-1843). Store admins only.
  name: Clarifeye Meetings API
  phrasing_intents:
  - id: listMeetings
    intent: List a store's meetings
    question: Which meetings has Clara joined in my store?
  - id: createMeeting
    intent: Send Clara to a meeting
    question: How do I get Clara to join a Google Meet or Zoom call?
  - id: getMeetingsSummary
    intent: Check meetings status for a store
    question: Is Clara enabled for meetings in my store?
  - id: getMeeting
    intent: Get a meeting
    question: What are the details of one meeting?
  - id: updateMeeting
    intent: Rename, rebrief or relanguage a meeting
    question: Can I change a meeting's title or language after it's scheduled?
  - id: deleteMeeting
    intent: Delete a meeting
    question: How do I remove a meeting and its transcript?
  - id: getMeetingTranscript
    intent: Get a meeting's live or final transcript
    question: How do I read the live transcript of a meeting?
  - id: leaveMeeting
    intent: Ask Clara to leave a meeting
    question: How do I get Clara to leave a meeting early?
  phrasing_ops: 21
  slug: clarifeye-meetings-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Run LLM-based alerts over already-extracted object rows. Update auto-creates a new version when version-bearing fields change.
  name: Clarifeye Object Alerts Extractors API
  phrasing_intents:
  - id: listObjectAlertsExtractors
    intent: List object alerts extractors
    question: Which object alerts extractors exist in my project?
  - id: createObjectAlertsExtractor
    intent: Create an object alerts extractor
    question: How do I run LLM-based alerts over extracted object rows?
  - id: getObjectAlertsExtractor
    intent: Get an object alerts extractor
    question: What instructions and model does a particular object alerts extractor use?
  - id: updateObjectAlertsExtractor
    intent: Update an object alerts extractor
    question: How do I change the instructions of an existing object alerts extractor?
  - id: deleteObjectAlertsExtractor
    intent: Delete an object alerts extractor
    question: Does deleting an object alerts extractor also drop its alerts table?
  phrasing_ops: 5
  slug: clarifeye-object-alerts-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Extract structured data (instances of a Pydantic model) from chunks or blocks of documents. Update auto-creates a new `ObjectExtractorVersion` when version-bearing fields change.
  name: Clarifeye Object Extractors API
  phrasing_intents:
  - id: listObjectExtractors
    intent: List object extractors in a project
    question: Which object extractors exist in my project?
  - id: createObjectExtractor
    intent: Create an object extractor
    question: How do I extract a custom object type from documents in a project?
  - id: getObjectExtractor
    intent: Get an object extractor
    question: What extraction prompt and model does a given object extractor use?
  - id: updateObjectExtractor
    intent: Update an object extractor and create a new version
    question: How do I change the extraction prompt on an object extractor?
  - id: deleteObjectExtractor
    intent: Delete an object extractor
    question: How do I remove an object extractor from a project?
  phrasing_ops: 5
  slug: clarifeye-object-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Superuser management of org-scoped provisioning API keys. Minting and revoking are superuser-only; org admins can list/retrieve/reveal their own org's keys.
  name: Clarifeye Organization API Keys API
  phrasing_intents:
  - id: listOrganizationApiKeys
    intent: List API keys
    question: Which API keys exist for my service accounts?
  - id: createOrganizationApiKey
    intent: Mint an API key for a service account
    question: How do I generate a new API key for a service account?
  - id: getOrganizationApiKey
    intent: Get an API key's metadata
    question: What name and expiry does a given API key have?
  - id: updateOrganizationApiKey
    intent: Rename or re-date an API key
    question: Can I rename an existing API key?
  - id: revokeOrganizationApiKey
    intent: Revoke an API key
    question: How do I stop a leaked API key from authenticating?
  - id: revealOrganizationApiKey
    intent: Download an API key's secret
    question: Where do I get the full secret of an API key?
  phrasing_ops: 6
  slug: clarifeye-organization-api-keys-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Convert source documents to text blocks via the parsing pipeline. Update auto-creates a new `ParsingExtractorVersion` when version-bearing fields change.
  name: Clarifeye Parsing Extractors API
  phrasing_intents:
  - id: listParsingExtractors
    intent: List parsing extractors in a project
    question: Which parsing extractors are configured in my project?
  - id: createParsingExtractor
    intent: Create a parsing extractor
    question: How do I add a new parsing extractor to a project?
  - id: getParsingExtractor
    intent: Get a parsing extractor
    question: What parsing options does a specific extractor use?
  - id: updateParsingExtractor
    intent: Update a parsing extractor (creates a new version)
    question: Can I change the LLM model on an existing extractor?
  - id: deleteParsingExtractor
    intent: Delete a parsing extractor
    question: How do I remove a parsing extractor from a project?
  phrasing_ops: 5
  slug: clarifeye-parsing-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: The Projects API from Clarifeye — 10 operation(s) for projects.
  name: Clarifeye Projects API
  phrasing_intents:
  - id: getHomeSummary
    intent: Get the project home summary
    question: How many documents are in my knowledge store and when was the last one added?
  - id: favouriteProject
    intent: Favourite a knowledge store
    question: How do I mark a knowledge store as a favourite so it shows first in my list?
  - id: unfavouriteProject
    intent: Unfavourite a knowledge store
    question: How do I remove my favourite mark from a knowledge store?
  - id: listKnowledgeChangelog
    intent: List knowledge changelog entries
    question: Who edited the knowledge in my project and when?
  - id: listProjectKnowledge
    intent: List the knowledge artifact catalog
    question: What artifacts are in my knowledge store and what are their purposes?
  - id: libraryTagsObjects
    intent: Get warehouse tags and object schema
    question: What tag hierarchies and object schema does my knowledge store use?
  - id: readWriteMarkdownArtifact
    intent: Read or edit a markdown catalog artifact
    question: How do I edit a markdown artifact in the knowledge catalog?
  - id: readWritePlaybookListArtifact
    intent: Read or edit a playbook list artifact
    question: How do I get a playbook list artifact from the catalog?
  phrasing_ops: 10
  slug: clarifeye-projects-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: The Service Accounts API from Clarifeye — 5 operation(s) for service accounts.
  name: Clarifeye Service Accounts API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my organization?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account that can't log in?
  - id: getServiceAccount
    intent: Get a service account's details
    question: What stores and keys does a service account have?
  - id: updateServiceAccount
    intent: Rename, enable or set limits on a service account
    question: How do I rename a service account?
  - id: listServiceAccountStores
    intent: List stores a service account can access
    question: Which knowledge stores can a service account access?
  - id: addServiceAccountStore
    intent: Give a service account access to a store
    question: How do I let a service account read a knowledge store?
  - id: updateServiceAccountStore
    intent: Change a service account's store permissions
    question: How do I change what a service account is allowed to do on a store?
  - id: removeServiceAccountStore
    intent: Remove a service account's access to a store
    question: How do I revoke a service account's access to a store?
  phrasing_ops: 9
  slug: clarifeye-service-accounts-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Run LLM-based alerts over already-extracted tag rows. Update auto-creates a new version when version-bearing fields change.
  name: Clarifeye Tag Alerts Extractors API
  phrasing_intents:
  - id: listTagAlertsExtractors
    intent: List tag alerts extractors
    question: Which LLM extractors are set up to alert on extracted tags in my project?
  - id: createTagAlertsExtractor
    intent: Create a tag alerts extractor
    question: How do I run LLM alerts over extracted tag rows?
  - id: getTagAlertsExtractor
    intent: Get a tag alerts extractor
    question: What instructions does a particular tag alerts extractor use?
  - id: updateTagAlertsExtractor
    intent: Update a tag alerts extractor
    question: Can I change the LLM model on an existing tag alerts extractor?
  - id: deleteTagAlertsExtractor
    intent: Delete a tag alerts extractor
    question: Does deleting a tag alerts extractor also remove its alerts table?
  phrasing_ops: 5
  slug: clarifeye-tag-alerts-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: Apply hierarchical metadata tags to chunks or documents using an LLM. Update auto-creates a new `TagExtractorVersion` when version-bearing fields change.
  name: Clarifeye Tag Extractors API
  phrasing_intents:
  - id: listTagExtractors
    intent: List tag extractors in a project
    question: Which tag extractors exist in my project?
  - id: createTagExtractor
    intent: Create a tag extractor
    question: How do I create a tag extractor that extracts tags from my documents?
  - id: getTagExtractor
    intent: Retrieve a tag extractor
    question: What tagging tree and prompt does a tag extractor use?
  - id: updateTagExtractor
    intent: Update a tag extractor and create a new version
    question: How do I change the tagging tree of an existing tag extractor?
  - id: deleteTagExtractor
    intent: Delete a tag extractor
    question: How do I delete a tag extractor and its warehouse tables?
  phrasing_ops: 5
  slug: clarifeye-tag-extractors-api
- baseURL: https://eu.app.clarifeye.ai/api/v1
  baseurl_source: declared
  description: 'Pre-create and de-provision org users via an org-scoped API key (`Authorization: Bearer <key>`). The organization is resolved from the key.'
  name: Clarifeye User Provisioning API
  phrasing_intents:
  - id: provisionOrganizationUser
    intent: Pre-create or reactivate an organization user
    question: How do I pre-create a user for my organization so they can log in with SSO?
  - id: deprovisionOrganizationUser
    intent: Remove a user from an organization
    question: How do I remove a user from my organization?
  - id: getProvisioningConfig
    intent: Read the organization's allowed provisioning domains
    question: Which email domains are allowed to be provisioned in my organization?
  - id: setProvisioningConfig
    intent: Set the organization's allowed provisioning domains
    question: How do I restrict provisioning to certain email domains?
  phrasing_ops: 4
  slug: clarifeye-user-provisioning-api
artifact_total: 57
collections:
- collection_type: open
  name: Clarifeye Platform Agent Settings API
  slug: open-clarifeye-agent-settings-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Conversations API
  slug: open-clarifeye-conversations-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Documents API
  slug: open-clarifeye-documents-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Extraction Flows API
  slug: open-clarifeye-extraction-flows-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Feedback API
  slug: open-clarifeye-feedback-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Interviews API
  slug: open-clarifeye-interviews-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Invitations API
  slug: open-clarifeye-invitations-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Notifications API
  slug: open-clarifeye-notifications-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Pipeline Runs API
  slug: open-clarifeye-pipeline-runs-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Signals API
  slug: open-clarifeye-signals-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Tables API
  slug: open-clarifeye-tables-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Tools API
  slug: open-clarifeye-tools-api
- collection_type: open
  name: Clarifeye Platform Agent Settings Users API
  slug: open-clarifeye-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/clarifeye/plans/clarifeye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarifeye-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/clarifeye/capabilities/clarifeye-capability-edges.yml
  title: Clarifeye Business Capability Map
  type: CapabilityMap
  url: capabilities/clarifeye-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/clarifeye/overlays/clarifeye-backoffice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clarifeye-backoffice-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.clarifeye.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.clarifeye.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clarifeye.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clarifeye.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clarifeye.ai/guides/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.clarifeye.ai/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.clarifeye.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.clarifeye.ai/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clarifeye.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://us.app.clarifeye.ai/
- group: start
  title: ''
  type: Login
  url: https://us.app.clarifeye.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clarifeye.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarifeye.ai/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clarifeyeai/
- group: auth
  title: ''
  type: Compliance
  url: https://www.clarifeye.ai/technology
- group: agent
  href: https://artifacts.apis.io/clarifeye/mcp/clarifeye-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clarifeye-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clarifeye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/clarifeye/authentication/clarifeye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarifeye-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clarifeye/scopes/clarifeye-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clarifeye-scopes.yml
- group: agent
  href: https://artifacts.apis.io/clarifeye/well-known/clarifeye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarifeye-well-known.yml
- group: design
  href: https://artifacts.apis.io/clarifeye/errors/clarifeye-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarifeye-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarifeye/conventions/clarifeye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clarifeye-conventions.yml
- group: design
  href: https://artifacts.apis.io/clarifeye/lifecycle/clarifeye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clarifeye-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clarifeye/conformance/clarifeye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarifeye-conformance.yml
- group: design
  href: https://artifacts.apis.io/clarifeye/data-model/clarifeye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarifeye-data-model.yml
- group: agent
  href: https://artifacts.apis.io/clarifeye/llms/clarifeye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarifeye-llms.txt
- group: auth
  href: https://artifacts.apis.io/clarifeye/security/clarifeye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarifeye-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clarifeye/agentic-access/clarifeye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarifeye-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clarifeye/terms/clarifeye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarifeye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarifeye/privacy/clarifeye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarifeye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clarifeye/compliance/clarifeye-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clarifeye-compliance.yml
- group: other
  href: https://artifacts.apis.io/clarifeye/eligibility/clarifeye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarifeye-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clarifeye/ai-preferences/clarifeye-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clarifeye-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clarifeye/data-license/clarifeye-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clarifeye-data-license.yml
created: '2026-07-17'
description: Clarifeye is an AI-native knowledge infrastructure platform that captures the undocumented knowledge locked in people's heads. Its AI interviewer, Clara, runs document-aware interviews with subject-matter experts, surfaces contradictions, and structures the results into versioned, reusable knowledge artifacts — briefs, playbooks, mental maps, and ontologies. That captured knowledge is exposed to AI clients such as Claude, ChatGPT, and Microsoft Copilot through a hosted Model Context Protocol (MCP) server and a REST API, so agents answer grounded in an organization's own logic with references back to source. Clarifeye targets regulated industries where undocumented processes create key-person risk, offers EU and US data localization with PII redaction at ingestion, and is SOC 2 Type II certified. Backed by EQT Ventures.
finops:
- has_sources: true
  method: derived
  name: Clarifeye Finops
  primary_unit: platform fee
  service_category: ''
  slug: clarifeye-finops
  template: false
image: https://www.clarifeye.ai/_astro/og-default.BHhQt8Bo.png
layout: provider
mcp_servers:
- description: Clarifeye publishes a hosted, per-knowledge-store MCP server that exposes an organization's captured knowledge (briefs, playbooks, mental maps, tags, objects) to AI clients (Claude, ChatGPT, Microsoft
  name: Clarifeye MCP Server
  slug: clarifeye
modified: '2026-07-18'
name: Clarifeye
nav: Providers
network: true
overview: 'Clarifeye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Agent Settings API, Conversations API, Documents API, and 29 more. Tagged areas include Company, Artificial Intelligence, Knowledge Management, MCP, and Document Intelligence.


  The Clarifeye catalog on APIs.io includes 1 Spectral governance ruleset.


  Clarifeye''s developer surface includes documentation, API reference, getting-started guide, quickstart, engineering blog, support, pricing, and 30 more developer resources.'
plans:
- name: Clarifeye Plans Pricing
  plan_count: 5
  slug: clarifeye-plans-pricing
- name: Clarifeye Price Estimates
  plan_count: 0
  slug: clarifeye-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Clarifeye API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 11
  slug: clarifeye-rules
scopes:
- name: Clarifeye Scopes
  scope_count: 3
  slug: clarifeye-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 55.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.68
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 66.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/clarifeye/clarifeye-2026-07-25T205502.png
security:
- kind: authentication
  name: Clarifeye Authentication
  slug: clarifeye-authentication
  summary_line: apiKey/http/oauth2 · 2 schemes
- kind: domain-security
  name: Clarifeye Domain Security
  slug: clarifeye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Ingest and manage knowledge-store documents
  slug: clarifeye-manage-documents
  url: https://artifacts.apis.io/clarifeye/skills/clarifeye-manage-documents.md
- name: Discover and run a knowledge-store tool
  slug: clarifeye-run-tool
  url: https://artifacts.apis.io/clarifeye/skills/clarifeye-run-tool.md
- name: Submit and triage knowledge signals
  slug: clarifeye-signals-loop
  url: https://artifacts.apis.io/clarifeye/skills/clarifeye-signals-loop.md
slug: clarifeye
tags:
- Company
- Artificial Intelligence
- Knowledge Management
- MCP
- Document Intelligence
- Agents
- Enterprise AI
- Retrieval
website: https://www.clarifeye.ai/
---
