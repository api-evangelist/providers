---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 598
  human_in_the_loop: 17
  name: mammoth-io Agentic Access
  operation_count: 1011
  slug: mammoth-io-agentic-access
  summary_line: 1011 operations · 598 acting · 17 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Accept Invite API from mammoth-io — 1 operation(s) for accept invite.
  name: mammoth-io Accept Invite API
  phrasing_intents:
  - id: AcceptInvite
    intent: Accept a workspace invitation
    question: How do I accept an invitation to join a workspace?
  phrasing_ops: 1
  slug: mammoth-io-accept-invite-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Activity Logs API from mammoth-io — 2 operation(s) for activity logs.
  name: mammoth-io Activity Logs API
  phrasing_intents:
  - id: ExportActivityLogs
    intent: Export a workspace's activity logs
    question: How do I export all activity logs from a workspace?
  - id: GetActivityLogs
    intent: Search a workspace's activity logs
    question: Who changed a dataset in my workspace and when?
  phrasing_ops: 2
  slug: mammoth-io-activity-logs-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Admin Home Support API from mammoth-io — 3 operation(s) for admin home support.
  name: mammoth-io Admin Home Support API
  phrasing_intents:
  - id: SupportSearch
    intent: Search workspaces, partners and users
    question: How do I find a workspace by name for support?
  - id: SupportTriage
    intent: List items needing admin attention
    question: What items are flagged as needing your attention on the support home?
  - id: SupportUsageTiles
    intent: Get admin home headline counts
    question: What headline counts show on the admin support home?
  phrasing_ops: 3
  slug: mammoth-io-admin-home-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Agent access API from mammoth-io — 5 operation(s) for agent access.
  name: mammoth-io Agent access API
  phrasing_intents:
  - id: AddAgentRequestToProjectContext
    intent: Keep a thumbs-down comment in the project context
    question: How do I keep a feedback request's comment in the project's agent context?
  - id: ListAgentAccessRequests
    intent: List agent access requests
    question: Which agent access requests have been made in the workspace?
  - id: CreateAgentAccessRequest
    intent: Ask for access or flag an answer
    question: How do I ask a workspace owner for access to a file?
  - id: ListMyAgentAccessRequests
    intent: List my own agent access requests
    question: What agent access requests have I made in a chat?
  - id: ResolveAgentAccessRequest
    intent: Close an agent access request
    question: How do I close an agent access request?
  - id: SaveAgentChart
    intent: Save an answer's chart to my dashboard
    question: How do I save a chart of an answer to my own dashboard?
  phrasing_ops: 6
  slug: mammoth-io-agent-access-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Agent email API from mammoth-io — 1 operation(s) for agent email.
  name: mammoth-io Agent email API
  phrasing_intents:
  - id: OpenAgentEmailTrial
    intent: Open the agent workspace for a stranger's email
    question: How does a stranger get into the workspace the agent made for their email?
  phrasing_ops: 1
  slug: mammoth-io-agent-email-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Agents API from mammoth-io — 105 operation(s) for agents.
  name: mammoth-io Agents API
  slug: mammoth-io-agents-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The AI API from mammoth-io — 117 operation(s) for ai.
  name: mammoth-io AI API
  slug: mammoth-io-ai-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Annotations API from mammoth-io — 3 operation(s) for annotations.
  name: mammoth-io Annotations API
  phrasing_intents:
  - id: AddComment
    intent: Comment on an annotation thread
    question: How do I reply to a comment thread on an annotation?
  - id: ListAnnotations
    intent: List annotations in a project
    question: Which annotations exist on a dataset or workflow in my project?
  - id: CreateAnnotation
    intent: Start an annotation thread on a target
    question: How do I start a comment thread on a dataset or workflow?
  - id: DeleteAnnotation
    intent: Delete an annotation and its comments
    question: How do I delete an annotation thread and everything in it?
  - id: PatchAnnotation
    intent: Resolve or reopen an annotation
    question: How do I mark an annotation as resolved?
  phrasing_ops: 5
  slug: mammoth-io-annotations-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The App Usage API from mammoth-io — 1 operation(s) for app usage.
  name: mammoth-io App Usage API
  phrasing_intents:
  - id: GetAppUsage
    intent: Get app usage and storage for a workspace
    question: How much storage is my workspace using and how much is allowed?
  phrasing_ops: 1
  slug: mammoth-io-app-usage-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Automations API from mammoth-io — 11 operation(s) for automations.
  name: mammoth-io Automations API
  phrasing_intents:
  - id: AddRunFileAnyway
    intent: Add a file skipped as a duplicate
    question: How do I add a file that an automation skipped because it looked like a duplicate?
  - id: GetList
    intent: List automations in a project
    question: Which automations are set up in my project?
  - id: CreateAutomation
    intent: Create an automation
    question: How do I create a new automation with a set of tasks?
  - id: GetAutomation
    intent: Get an automation's details
    question: What tasks and conditions does a specific automation have?
  - id: DeleteAutomation
    intent: Delete an automation and its tasks
    question: How do I delete an automation along with all its tasks?
  - id: UpdateAutomation
    intent: Update an automation
    question: Can I change the tasks or conditions of an existing automation?
  - id: GetAutomationCapabilities
    intent: List what automations can do
    question: Which triggers and actions can I use in an automation?
  - id: GetAutomationRuns
    intent: List an automation's run history
    question: What has an automation run so far?
  phrasing_ops: 14
  slug: mammoth-io-automations-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Batches API from mammoth-io — 3 operation(s) for batches.
  name: mammoth-io Batches API
  phrasing_intents:
  - id: GetBatches
    intent: List a dataset's batches
    question: Which batches have been processed for a dataset?
  - id: CreateBatch
    intent: Create a batch by combining datasets
    question: How do I combine two datasets into a new batch?
  - id: DeleteBatches
    intent: Delete several batches at once
    question: Can I delete multiple batches in one request?
  - id: UpdateBatches
    intent: Update a batch's state
    question: How do I change the state of a batch?
  - id: GetBatch
    intent: Get one batch's details
    question: What is the status of a single batch?
  - id: DeleteBatch
    intent: Delete one batch
    question: How do I delete a single batch?
  - id: GetBatchData
    intent: Download a batch's row data
    question: How do I export the rows of a batch?
  phrasing_ops: 7
  slug: mammoth-io-batches-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Billing Actions Support API from mammoth-io — 6 operation(s) for billing actions support.
  name: mammoth-io Billing Actions Support API
  phrasing_intents:
  - id: SupportCancelSubscription
    intent: Cancel a workspace's subscription
    question: How do I cancel a workspace's subscription now?
  - id: SupportChangePlan
    intent: Change a workspace's plan
    question: How do I move a workspace to a different plan?
  - id: SupportEndTrial
    intent: End a workspace's trial and start billing
    question: How do I end a trial and start charging a workspace?
  - id: SupportRefund
    intent: Refund a workspace's most recent payment
    question: How do I refund a workspace's latest payment?
  - id: SupportRetryPayment
    intent: Retry payment for a past-due workspace
    question: How do I retry a payment that failed on a workspace?
  - id: SupportStartTrial
    intent: Start a Pro trial on a workspace
    question: How do I give an existing workspace a Pro trial?
  phrasing_ops: 6
  slug: mammoth-io-billing-actions-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Browse API from mammoth-io — 4 operation(s) for browse.
  name: mammoth-io Browse API
  phrasing_intents:
  - id: BrowseResources
    intent: Browse all resources in a workspace
    question: How do I discover every dataset, dataview and folder in a workspace?
  - id: BrowseFolderFolders
    intent: Browse resources inside a folder
    question: What datasets and dataviews are inside a specific folder?
  - id: BrowseProjectProjects
    intent: List datasets and dataviews in a project
    question: What datasets and dataviews are directly inside a Mammoth project?
  - id: BrowseWorkspaceWorkspaces
    intent: Browse resources in a workspace
    question: What projects are in a workspace?
  phrasing_ops: 4
  slug: mammoth-io-browse-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Catalog Support API from mammoth-io — 3 operation(s) for catalog support.
  name: mammoth-io Catalog Support API
  phrasing_intents:
  - id: SupportEntitlementRegistry
    intent: List support entitlements
    question: Which support entitlements are available to my account?
  - id: SupportPlansCatalog
    intent: Browse the support plans catalog
    question: What support plans are offered, current and legacy?
  - id: SupportConnectorBucketImpact
    intent: Preview a connector bucket move
    question: How would moving a bucket affect access for a connector?
  phrasing_ops: 3
  slug: mammoth-io-catalog-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Chargebee Plan API from mammoth-io — 1 operation(s) for chargebee plan.
  name: mammoth-io Chargebee Plan API
  phrasing_intents:
  - id: GetChargebeePlan
    intent: Get a workspace's Chargebee plan
    question: Which Chargebee plan is my workspace on?
  phrasing_ops: 1
  slug: mammoth-io-chargebee-plan-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Client Apps API from mammoth-io — 2 operation(s) for client apps.
  name: mammoth-io Client Apps API
  phrasing_intents:
  - id: AppDetails
    intent: Get a client app's details
    question: What name and description does a client app have?
  - id: DeleteApp
    intent: Delete a client app
    question: How do I remove a client app from a workspace?
  - id: UpdateApp
    intent: Update a client app's details
    question: Can I rename or redescribe a client app?
  - id: ListApps
    intent: List a workspace's client apps
    question: Which client apps exist in my workspace?
  - id: CreateApp
    intent: Create a client app
    question: How do I create an API token client app?
  phrasing_ops: 5
  slug: mammoth-io-client-apps-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Collections API from mammoth-io — 17 operation(s) for collections.
  name: mammoth-io Collections API
  phrasing_intents:
  - id: ActiveJob
    intent: Resume an in-flight upload
    question: How do I resume an upload that got interrupted?
  - id: AddDashboards
    intent: Add dashboards to a collection
    question: How do I add dashboards to a collection?
  - id: CollectionActivity
    intent: See who opened a collection and which dashboards
    question: Who opened a collection recently and which dashboards did they open?
  - id: CollectionsForDashboard
    intent: Find collections that hold a dashboard
    question: Which collections contain a given dashboard?
  - id: CollectionsReach
    intent: See how many people each dashboard reaches
    question: How many people outside a dashboard's project does it reach through collections?
  - id: ListCollections
    intent: List collections I can see
    question: Which collections can I see?
  - id: CreateCollection
    intent: Create a collection
    question: How do I create a new collection?
  - id: GetCollection
    intent: Get a collection
    question: What are the details of a collection?
  phrasing_ops: 22
  slug: mammoth-io-collections-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Conditional Format API from mammoth-io — 1 operation(s) for conditional format.
  name: mammoth-io Conditional Format API
  phrasing_intents:
  - id: GetConditionalFormat
    intent: Get a dataview's conditional format
    question: What conditional formatting rule is applied to a dataview?
  - id: CreateConditionalFormat
    intent: Add a conditional format rule to a dataview
    question: How do I apply conditional formatting to a data view?
  - id: DeleteConditionalFormat
    intent: Delete a conditional format rule
    question: How do I remove a conditional format rule from a dataview?
  - id: UpdateConditionalFormat
    intent: Update a conditional format rule
    question: How do I change an existing conditional format rule?
  phrasing_ops: 4
  slug: mammoth-io-conditional-format-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Connections API from mammoth-io — 5 operation(s) for connections.
  name: mammoth-io Connections API
  phrasing_intents:
  - id: GetConnection
    intent: Get a connector connection
    question: How do I look up one connection on a connector?
  - id: AugmentDsConfig
    intent: Augment a connection's data source config
    question: How do I fill dynamic fields in a connection's data source config?
  - id: DeleteConnection
    intent: Delete a connector connection
    question: How do I remove a connection from a connector?
  - id: UpdateConnection
    intent: Update a connector connection
    question: How do I change an existing connection's settings?
  - id: ListConnections
    intent: List a connector's connections
    question: Which connections exist on a connector?
  - id: SaveConnection
    intent: Create a connector connection
    question: How do I create a new connection on a connector?
  - id: GetActiveConnectors
    intent: List connectors with datasets in a workspace
    question: Which connectors have datasets created across all projects in a workspace?
  - id: ListAllConnections
    intent: List all connections in a project
    question: What connections exist across all connector types in a project?
  phrasing_ops: 9
  slug: mammoth-io-connections-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Connector Chat API from mammoth-io — 7 operation(s) for connector chat.
  name: mammoth-io Connector Chat API
  phrasing_intents:
  - id: Chat
    intent: Configure a REST API connection with AI
    question: How do I use the AI assistant to set up a REST API connection?
  - id: GetChatHistory
    intent: Get the AI chat history for a connection
    question: What did the AI assistant say during the chat that created a connection?
  - id: GetSessionMessages
    intent: Get messages from an AI chat session
    question: How do I restore the chat history after an OAuth redirect?
  - id: ListSessions
    intent: List recent AI chat sessions
    question: Which AI chat sessions have I worked on recently?
  - id: OauthCallback
    intent: Complete the OAuth flow for a chat session
    question: What happens after I grant access to my data during a connector chat?
  - id: SubmitColumnSelection
    intent: Submit column selections for a chat session
    question: How do I choose which columns to include in the dataset the AI chat builds?
  - id: SubmitCredentials
    intent: Submit credentials for a chat session
    question: How do I provide API credentials during a connector chat?
  phrasing_ops: 7
  slug: mammoth-io-connector-chat-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Connector drafts API from mammoth-io — 15 operation(s) for connector drafts.
  name: mammoth-io Connector drafts API
  phrasing_intents:
  - id: BrowseConnectorDraftFolderConnectorDrafts
    intent: Browse a folder of a connector draft's source
    question: How do I see the files inside a folder of a connector draft?
  - id: ListConnectorDrafts
    intent: List a project's connector drafts
    question: Which connector drafts exist in my project?
  - id: CreateConnectorDraft
    intent: Start a connector draft
    question: How do I start a new connector draft from a URL?
  - id: GetConnectorDraft
    intent: Get a connector draft
    question: What target columns and sources does a connector draft have?
  - id: DiscardConnectorDraft
    intent: Hide a connector draft
    question: How do I hide a connector draft without deleting it?
  - id: PatchConnectorDraft
    intent: Change a connector draft
    question: How do I rename a connector draft?
  - id: FillConnectorDraftGap
    intent: Fill a connector draft column from a file
    question: How do I fill a missing column in a connector draft from an uploaded file?
  - id: GetConnectorDraftSpec
    intent: Get a connector draft's connector spec
    question: What request and records paths does a connector draft's AI-built connector use?
  phrasing_ops: 18
  slug: mammoth-io-connector-drafts-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Connector Profiles API from mammoth-io — 3 operation(s) for connector profiles.
  name: mammoth-io Connector Profiles API
  phrasing_intents:
  - id: AddConnectorToProfile
    intent: Add a connector to a connector profile
    question: How do I attach a connector to a connector profile?
  - id: ListConnectorProfiles
    intent: List connector profiles
    question: Which connector profiles exist?
  - id: CreateConnectorProfile
    intent: Create a connector profile
    question: How do I create a connector profile?
  - id: UpdateConnectorProfile
    intent: Update a connector profile
    question: How do I rename a connector profile?
  - id: DeleteConnectorProfile
    intent: Delete a connector profile
    question: How do I delete a connector profile?
  phrasing_ops: 5
  slug: mammoth-io-connector-profiles-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Connectors API from mammoth-io — 4 operation(s) for connectors.
  name: mammoth-io Connectors API
  phrasing_intents:
  - id: ListSubscriptionConnectors
    intent: List all connectors
    question: Which connectors are available to my subscription?
  - id: CreateConnector
    intent: Create a connector
    question: How do I add a new connector to my subscription?
  - id: UpdateConnector
    intent: Update a connector
    question: How do I rename or disable an existing connector?
  - id: DeleteConnector
    intent: Delete a connector
    question: How do I remove a connector I no longer use?
  - id: GetConnector
    intent: Get a connector's details
    question: What are the details of a connector in my workspace?
  - id: ListWorkspaceConnectors
    intent: List connectors in a workspace
    question: Which connectors does my workspace provide?
  phrasing_ops: 6
  slug: mammoth-io-connectors-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboard API from mammoth-io — 38 operation(s) for dashboard.
  name: mammoth-io Dashboard API
  phrasing_intents:
  - id: AudienceSummary
    intent: Get a dashboard's audience summary
    question: How many people and views has each of my dashboards had over the last 7 and 30 days?
  - id: ArchiveDashboard
    intent: Archive or unarchive a dashboard
    question: How do I hide a dashboard from the publish library without deleting it?
  - id: BulkWidgetData
    intent: Fetch data for many widgets in one call
    question: Can I load data for all the widgets on a dashboard in a single request?
  - id: BulkWidgetDataByUrl
    intent: Fetch data for many widgets of a published dashboard
    question: How do I load widget data for a published dashboard's token-authenticated view?
  - id: CancelDashboardGeneration
    intent: Cancel a dashboard's in-flight generation
    question: How do I stop a dashboard from being generated or edited while it is still in progress?
  - id: DashboardAction
    intent: Sync, publish or unpublish a dashboard
    question: How do I sync a dashboard's data or publish it to the library?
  - id: GetDashboard
    intent: Get a dashboard's details
    question: What are the details of a specific dashboard by its ID?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I permanently delete a dashboard?
  phrasing_ops: 45
  slug: mammoth-io-dashboard-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboard v3 API from mammoth-io — 57 operation(s) for dashboard v3.
  name: mammoth-io Dashboard v3 API
  phrasing_intents:
  - id: AcceptOwnData
    intent: Accept a proposed version of a dashboard
    question: How do I accept the version of my own data a dashboard proposed?
  - id: AddPages
    intent: Add pages to a dashboard without an LLM turn
    question: Can I add new pages to a dashboard without going through the chat editor?
  - id: AdhocQuery
    intent: Run an ad-hoc query on a dashboard
    question: How do I run an ad-hoc query against a dashboard's source?
  - id: AppendFigure
    intent: Append an authored figure to a dashboard page
    question: Can I land an explore card on a dashboard page without an LLM round trip?
  - id: ApplyContextReview
    intent: Commit a reviewed context change set
    question: How do I commit the changes a reviewer proposed for my dashboard?
  - id: ApplyTemplate
    intent: Apply a template to a dataset
    question: Can I apply a dashboard template to a different dataset?
  - id: DashboardV3ChatHistory
    intent: Get a dashboard's chat transcript
    question: Where is the editor's chat history for a dashboard?
  - id: ChatEdit
    intent: Make one chat-edit turn on a dashboard
    question: How do I make one language-to-controls edit on a dashboard?
  phrasing_ops: 60
  slug: mammoth-io-dashboard-v3-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboard v3 Q&A API from mammoth-io — 11 operation(s) for dashboard v3 q&a.
  name: mammoth-io Dashboard v3 Q&A API
  phrasing_intents:
  - id: DashboardV3AddComment
    intent: Comment on a Q&A session
    question: How do I comment on a shared Q&A session?
  - id: Ask
    intent: Ask a question in a Q&A session
    question: How do I ask a question in a Q&A session asynchronously?
  - id: DashboardV3ListSessions
    intent: List Q&A sessions on a dashboard
    question: Which Q&A sessions exist on a dashboard?
  - id: CreateSession
    intent: Start a Q&A session
    question: How do I start a new Q&A session on a dashboard?
  - id: DeleteComment
    intent: Delete a Q&A comment
    question: How do I delete a comment from a Q&A session?
  - id: GetSession
    intent: Read a Q&A session
    question: How do I replay a Q&A session with its baked answers?
  - id: DashboardV3DeleteSession
    intent: Delete a Q&A session
    question: How do I delete a Q&A session I started?
  - id: ForkSession
    intent: Copy a shared Q&A session privately
    question: How do I make a private copy of a shared Q&A session?
  phrasing_ops: 14
  slug: mammoth-io-dashboard-v3-q-a-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboard v3 Surfaces API from mammoth-io — 32 operation(s) for dashboard v3 surfaces.
  name: mammoth-io Dashboard v3 Surfaces API
  phrasing_intents:
  - id: AssessPbix
    intent: Preview a Power BI file before importing
    question: How many pages and visuals does my Power BI report have before I import it?
  - id: AssessTwb
    intent: Preview a Tableau workbook before importing
    question: How many worksheets and dashboards does my Tableau workbook have?
  - id: AttachmentAssess
    intent: Preview an attached workbook before importing
    question: Can I preview a workbook I attached to a chat before importing it?
  - id: AttachmentIntent
    intent: Map an attached workbook onto a view
    question: Which fields and visuals in my attached workbook match my view's columns?
  - id: CreateAttachment
    intent: Attach a workbook to chat
    question: How do I attach a Power BI or Tableau workbook to a chat?
  - id: ListContexts
    intent: List the workspace's contexts
    question: What contexts exist in my workspace?
  - id: CreateContext
    intent: Create a context
    question: How do I create a new context?
  - id: ListCustomStyles
    intent: List the workspace's custom styles
    question: What custom styles have I saved?
  phrasing_ops: 50
  slug: mammoth-io-dashboard-v3-surfaces-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboard v3 Template Admin API from mammoth-io — 14 operation(s) for dashboard v3 template admin.
  name: mammoth-io Dashboard v3 Template Admin API
  phrasing_intents:
  - id: DashboardV3AdminAudit
    intent: Re-run the catalog gate checks
    question: What has drifted in the curated template catalog since the last audit?
  - id: DashboardV3AdminCatalog
    intent: List curated templates with their condition
    question: Which curated templates are broken or draft, and what is wrong with each?
  - id: DashboardV3AdminDataPreview
    intent: Preview the data a template opens on
    question: What data does this curated template open on?
  - id: DashboardV3AdminPutThumbnail
    intent: Upload or replace a template's picture
    question: How do I add a thumbnail image to a curated template?
  - id: DashboardV3AdminDeleteThumbnail
    intent: Remove a template's picture
    question: How do I take the picture off a curated template?
  - id: DashboardV3AdminDiscardImport
    intent: Undo a template import
    question: How do I undo an import that landed a draft template by mistake?
  - id: DashboardV3AdminEditRow
    intent: Edit a curated template's filing
    question: How do I retag, rename or reorder a curated template?
  - id: DashboardV3AdminExportBundle
    intent: Download a template as a file
    question: How do I download a curated template as a file?
  phrasing_ops: 16
  slug: mammoth-io-dashboard-v3-template-admin-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboards v3 · embed API from mammoth-io — 8 operation(s) for dashboards v3 · embed.
  name: mammoth-io Dashboards v3 · embed API
  phrasing_intents:
  - id: EmbedUsageSummary
    intent: Count embed origins per dashboard
    question: How many distinct origins loaded each board in my workspace in the last 90 days?
  - id: RotateEmbedSecret
    intent: Rotate the workspace embed secret
    question: Where do I get the plaintext embed secret after rotating it?
  - id: SetEmbedLifetime
    intent: Set how long embed sessions last
    question: How long can an embed viewer session stay open?
  - id: GetEmbedConfig
    intent: Read a board's embed settings
    question: What embed settings are saved for this board?
  - id: PutEmbedConfig
    intent: Save a board's embed settings
    question: How do I allow only certain origins to embed a board?
  - id: GetEmbedUsage
    intent: See where a board has been loaded
    question: Which origins have loaded this board recently?
  - id: PreviewToken
    intent: Mint a preview token for the embed simulator
    question: How can an editor preview a board under a given scope without seeing the secret?
  - id: RevokeOrigin
    intent: Revoke one embedding origin
    question: How do I stop one origin from embedding a board?
  phrasing_ops: 9
  slug: mammoth-io-dashboards-v3-embed-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dashboards v3 · live charts API from mammoth-io — 7 operation(s) for dashboards v3 · live charts.
  name: mammoth-io Dashboards v3 · live charts API
  phrasing_intents:
  - id: GetStartScreen
    intent: List charts on the Ask start screen
    question: Which live charts are on my Ask start screen?
  - id: ArrangeStartScreen
    intent: Reorder the Ask start screen charts
    question: How do I change the order of charts on my Ask start screen?
  - id: GetLiveChart
    intent: Read a live chart's state and embed
    question: Is my live chart public or private?
  - id: ChangeAudience
    intent: Change who can see a live chart
    question: Can I make a live chart public so anyone can see it?
  - id: ListLiveCharts
    intent: List charts made live from a chat
    question: Which charts did I make live from a chat session?
  - id: CreateLiveChart
    intent: Make a chat chart live
    question: How do I turn a chat chart into a live chart?
  - id: GetSavedLiveCharts
    intent: List my saved live charts
    question: Which live charts have I saved in this workspace?
  - id: GetUsage
    intent: See where a live chart is used
    question: Which sites have embedded my live chart?
  phrasing_ops: 11
  slug: mammoth-io-dashboards-v3-live-charts-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The DatasetInterpretation API from mammoth-io — 2 operation(s) for datasetinterpretation.
  name: mammoth-io Dataset Interpretation API
  phrasing_intents:
  - id: ConfirmDatasetInterpretation
    intent: Apply a confirmed interpretation to a dataset
    question: How do I finalize a dataset interpretation and reshape the full file?
  - id: PreviewDatasetInterpretation
    intent: Preview how a dataset would be interpreted
    question: Can I see what a dataset would look like after an interpretation before applying it?
  phrasing_ops: 2
  slug: mammoth-io-datasetinterpretation-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Datasets API from mammoth-io — 10 operation(s) for datasets.
  name: mammoth-io Datasets API
  phrasing_intents:
  - id: GetDatasetDefinitions
    intent: List the terms defined on a dataset
    question: What do the terms mean in a dataset?
  - id: AddDatasetDefinition
    intent: Save a term definition on a dataset
    question: How do I define a term's meaning for a dataset?
  - id: GetDatasets
    intent: List a project's datasets
    question: Which datasets exist in my project?
  - id: CreateDatasets
    intent: Create a dataset
    question: How do I create a new dataset in a project?
  - id: DeleteDatasets
    intent: Delete several datasets at once
    question: Can I delete multiple datasets and their data in one call?
  - id: UpdateDatasets
    intent: Rename several datasets
    question: Can I rename multiple datasets in one request?
  - id: GetDataset
    intent: Get a dataset's details
    question: What are the details of one dataset?
  - id: DeleteDataset
    intent: Delete a dataset
    question: How do I delete one dataset and its data?
  phrasing_ops: 16
  slug: mammoth-io-datasets-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Datasets from PDF API from mammoth-io — 1 operation(s) for datasets from pdf.
  name: mammoth-io Datasets from PDF API
  phrasing_intents:
  - id: CreateDatasetFromPdf
    intent: Create datasets from selected tables of a PDF
    question: How do I turn selected tables from a PDF into datasets?
  phrasing_ops: 1
  slug: mammoth-io-datasets-from-pdf-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview analysis API from mammoth-io — 2 operation(s) for dataview analysis.
  name: mammoth-io Dataview analysis API
  phrasing_intents:
  - id: GetAnalysis
    intent: Analyze a dataview pipeline for safe drops
    question: Which steps in my dataview pipeline can I drop without changing the result?
  - id: OptimizePipeline
    intent: Optimize a dataview pipeline
    question: How do I apply the safe findings to reorder or discard steps in a dataview?
  phrasing_ops: 2
  slug: mammoth-io-dataview-analysis-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview Draft Mode API from mammoth-io — 1 operation(s) for dataview draft mode.
  name: mammoth-io Dataview Draft Mode API
  phrasing_intents:
  - id: ExecutePipelineDraftCommand
    intent: Enter, exit or submit a dataview draft
    question: How do I put a dataview into draft mode?
  phrasing_ops: 1
  slug: mammoth-io-dataview-draft-mode-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline API from mammoth-io — 2 operation(s) for dataview pipeline.
  name: mammoth-io Dataview pipeline API
  phrasing_intents:
  - id: GetPipeline
    intent: Get a dataview pipeline's steps and stats
    question: What steps make up a dataview pipeline and how many records does it process?
  - id: EditPipeline
    intent: Edit or bulk operate on a dataview pipeline
    question: How do I reorder the steps of a dataview pipeline?
  - id: RerunFromSequence
    intent: Rerun a dataview pipeline from a step
    question: Can I restart a dataview pipeline from a specific task sequence number?
  phrasing_ops: 3
  slug: mammoth-io-dataview-pipeline-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Checkpoint API from mammoth-io — 1 operation(s) for dataview pipeline checkpoint.
  name: mammoth-io Dataview pipeline Checkpoint API
  phrasing_intents:
  - id: GetPipelineCheckpoint
    intent: Get a dataview pipeline checkpoint
    question: What is stored in a checkpoint of a dataview pipeline?
  - id: DeleteCheckpoint
    intent: Delete a dataview pipeline checkpoint
    question: Can I delete a checkpoint from a dataview pipeline?
  - id: EditPatches
    intent: Edit or approve a dataview pipeline checkpoint
    question: Can I rename or change the type of a dataview checkpoint?
  phrasing_ops: 3
  slug: mammoth-io-dataview-pipeline-checkpoint-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline checkpoints API from mammoth-io — 1 operation(s) for dataview pipeline checkpoints.
  name: mammoth-io Dataview pipeline checkpoints API
  phrasing_intents:
  - id: GetPipelineCheckpoints
    intent: List checkpoints in a dataview pipeline
    question: What checkpoints exist in my dataview pipeline?
  - id: AddCheckpoint
    intent: Add a checkpoint to a dataview pipeline
    question: How do I pause a dataview pipeline at a task and confirm the data?
  phrasing_ops: 2
  slug: mammoth-io-dataview-pipeline-checkpoints-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline data check API from mammoth-io — 1 operation(s) for dataview pipeline data check.
  name: mammoth-io Dataview pipeline data check API
  phrasing_intents:
  - id: GetPipelineDataCheck
    intent: Get a dataview pipeline data check
    question: What does a specific data check in my dataview pipeline return?
  - id: DeleteDataCheck
    intent: Delete a dataview pipeline data check
    question: Can I delete a data check from my dataview pipeline?
  - id: EditDatacheck
    intent: Edit a dataview pipeline data check
    question: Can I change the configuration of a data check in my dataview pipeline?
  phrasing_ops: 3
  slug: mammoth-io-dataview-pipeline-data-check-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline data checks API from mammoth-io — 1 operation(s) for dataview pipeline data checks.
  name: mammoth-io Dataview pipeline data checks API
  phrasing_intents:
  - id: GetPipelineDataChecks
    intent: List data checks in a dataview pipeline
    question: What data quality checks are in my dataview pipeline?
  - id: AddDataCheck
    intent: Add a data quality check to a dataview pipeline
    question: How do I add a new data quality check to my dataview pipeline?
  phrasing_ops: 2
  slug: mammoth-io-dataview-pipeline-data-checks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Export API from mammoth-io — 2 operation(s) for dataview pipeline export.
  name: mammoth-io Dataview pipeline Export API
  phrasing_intents:
  - id: GetPipelineExport
    intent: Get a dataview pipeline export
    question: What are the details of a saved dataview export?
  - id: DeleteExport
    intent: Delete a dataview pipeline export
    question: How do I delete a dataview export?
  - id: EditExport
    intent: Edit a dataview pipeline export
    question: Can I change the parameters of a dataview export?
  - id: ListExportRuns
    intent: List runs of a dataview export
    question: Did a dataview export run succeed recently?
  phrasing_ops: 4
  slug: mammoth-io-dataview-pipeline-export-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Exports API from mammoth-io — 2 operation(s) for dataview pipeline exports.
  name: mammoth-io Dataview pipeline Exports API
  phrasing_intents:
  - id: GetPipelineExports
    intent: List exports in a dataview pipeline
    question: Which exports have been run in my dataview pipeline?
  - id: AddExport
    intent: Add an export step to a dataview pipeline
    question: How do I add a new export step to a dataview pipeline?
  - id: GetExportsTiming
    intent: See what triggers a dataview's exports
    question: What kicks off each export in my dataview pipeline?
  phrasing_ops: 3
  slug: mammoth-io-dataview-pipeline-exports-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Items API from mammoth-io — 1 operation(s) for dataview pipeline items.
  name: mammoth-io Dataview pipeline Items API
  phrasing_intents:
  - id: GetPipelineItems
    intent: List items in a dataview pipeline
    question: What tasks and exports are in a dataview's pipeline?
  phrasing_ops: 1
  slug: mammoth-io-dataview-pipeline-items-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Task API from mammoth-io — 1 operation(s) for dataview pipeline task.
  name: mammoth-io Dataview pipeline Task API
  phrasing_intents:
  - id: GetPipelineTask
    intent: Get a dataview pipeline task
    question: What are the details of one task in my dataview pipeline?
  - id: DeleteTask
    intent: Delete a dataview pipeline task
    question: How do I remove a task from my dataview pipeline?
  - id: EditTask
    intent: Edit a dataview pipeline task
    question: How do I change the parameters or status of a dataview task?
  phrasing_ops: 3
  slug: mammoth-io-dataview-pipeline-task-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Task preview API from mammoth-io — 2 operation(s) for dataview pipeline task preview.
  name: mammoth-io Dataview pipeline Task preview API
  phrasing_intents:
  - id: CancelTaskPreview
    intent: Cancel a running task preview
    question: How do I stop a preview of a task I just started on a dataview?
  - id: GetTaskPreview
    intent: Preview a task before adding it to a dataview
    question: Can I see a sample of the rows a new task would return before adding it to a dataview?
  phrasing_ops: 2
  slug: mammoth-io-dataview-pipeline-task-preview-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline Tasks API from mammoth-io — 1 operation(s) for dataview pipeline tasks.
  name: mammoth-io Dataview pipeline Tasks API
  phrasing_intents:
  - id: GetPipelineTasks
    intent: List tasks in a dataview pipeline
    question: What tasks are in my dataview's pipeline?
  - id: AddTask
    intent: Add a task to a data view's pipeline
    question: How do I add a transformation step to a data view pipeline?
  phrasing_ops: 2
  slug: mammoth-io-dataview-pipeline-tasks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataview pipeline triggers API from mammoth-io — 1 operation(s) for dataview pipeline triggers.
  name: mammoth-io Dataview pipeline triggers API
  phrasing_intents:
  - id: ListPipelineTriggers
    intent: List a dataview's pipeline triggers
    question: Which export triggers are set up on a dataview pipeline?
  phrasing_ops: 1
  slug: mammoth-io-dataview-pipeline-triggers-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Dataviews API from mammoth-io — 20 operation(s) for dataviews.
  name: mammoth-io Dataviews API
  phrasing_intents:
  - id: CompareDataviews
    intent: Compare two dataviews for data differences
    question: How do I check whether two dataviews hold the same data?
  - id: ListDataviews
    intent: List dataviews in a dataset
    question: Which dataviews exist in my dataset?
  - id: AddDataview
    intent: Create or duplicate a dataview
    question: How do I create a new dataview in a dataset?
  - id: DeleteMultipleDataviews
    intent: Delete several dataviews at once
    question: How do I delete multiple dataviews in one request?
  - id: GetExportableConfig
    intent: Get a dataview's full pipeline config
    question: How do I export the full pipeline config of a dataview?
  - id: ApplyExportableConfig
    intent: Apply a dataview's pipeline config
    question: How do I apply a copied pipeline config to a dataview?
  - id: GetDataviewInformationIndividual
    intent: Get a dataview's metadata and status
    question: What is the row count and status of a dataview?
  - id: DeleteDataview
    intent: Delete a dataview
    question: How do I delete a single dataview?
  phrasing_ops: 27
  slug: mammoth-io-dataviews-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Deals Support API from mammoth-io — 6 operation(s) for deals support.
  name: mammoth-io Deals Support API
  phrasing_intents:
  - id: SupportDealMoveToPartner
    intent: Move a direct deal under a partner
    question: How do I move a direct deal under a partner?
  - id: SupportDealCancelMoveToPartner
    intent: Cancel a scheduled deal move
    question: Can I cancel a deal move I scheduled under a partner?
  - id: SupportListDeals
    intent: List deals
    question: Which deals are in the support system?
  - id: SupportCreateDeal
    intent: Create a deal
    question: How do I create a new deal for a customer?
  - id: SupportDealActivity
    intent: View a deal's activity feed
    question: What has happened on a deal over time?
  - id: SupportGetDeal
    intent: Get a deal
    question: What price and status does a deal have?
  - id: SupportUpdateDeal
    intent: Update a deal
    question: Can I change the price or billing interval of an existing deal?
  - id: SupportDealOptIn
    intent: Opt a deal back into catalog changes
    question: How do I release a deal's opt-in pins so it follows the base plan again?
  phrasing_ops: 9
  slug: mammoth-io-deals-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Deauthorization API from mammoth-io — 1 operation(s) for deauthorization.
  name: mammoth-io Deauthorization API
  phrasing_intents:
  - id: DeleteUserData
    intent: Delete a user's data from an integration
    question: How do I delete a user's data from an integration after a deauthorization?
  phrasing_ops: 1
  slug: mammoth-io-deauthorization-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Derivatives API from mammoth-io — 3 operation(s) for derivatives.
  name: mammoth-io Derivatives API
  phrasing_intents:
  - id: ListDerivatives
    intent: List a dataview's derivatives
    question: What metrics, pivots and funnels are attached to a dataview?
  - id: CreateDerivative
    intent: Create a metric, pivot or funnel
    question: How do I create a new metric on a dataview?
  - id: DeleteDerivative
    intent: Delete a derivative
    question: How do I remove a metric or funnel from a dataview?
  - id: EditDerivative
    intent: Edit a derivative's parameters or display
    question: Can I change the condition of a metric after creating it?
  - id: FetchDerivativeData
    intent: Fetch computed derivative data
    question: How do I get the computed values of a metric?
  phrasing_ops: 5
  slug: mammoth-io-derivatives-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Downloads API from mammoth-io — 2 operation(s) for downloads.
  name: mammoth-io Downloads API
  phrasing_intents:
  - id: CreateDownload
    intent: Download several datasets as one file
    question: How do I download a folder and its datasets as one zip file?
  - id: PlanDownload
    intent: Preview what a multi-dataset download would contain
    question: How many files would a download of several datasets produce?
  phrasing_ops: 2
  slug: mammoth-io-downloads-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The DsConfig API from mammoth-io — 2 operation(s) for dsconfig.
  name: mammoth-io Ds Config API
  phrasing_intents:
  - id: GetDsConfig
    intent: Get a data source config
    question: What does a particular data source config on my connection contain?
  - id: DeleteDsConfig
    intent: Delete a data source config
    question: How do I remove one data source config from a connection?
  - id: UpdateDsConfigs
    intent: Update a data source config
    question: Can I change the query or refresh action of a data source config?
  - id: ListDsConfigs
    intent: List data source configs on a connection
    question: Which data source configs exist on a connection?
  - id: ValidateAndGetDsConfig
    intent: Validate a data source config and get sample data
    question: Can I test a data source config and see sample data before saving it?
  - id: DeleteDsConfigs
    intent: Delete several data source configs
    question: Can I delete multiple data source configs at once?
  phrasing_ops: 6
  slug: mammoth-io-dsconfig-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Email exports API from mammoth-io — 1 operation(s) for email exports.
  name: mammoth-io Email exports API
  phrasing_intents:
  - id: GetEmailFile
    intent: Download a large email export file
    question: Where do I download the file from an email export that was too big to attach?
  phrasing_ops: 1
  slug: mammoth-io-email-exports-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Exports API from mammoth-io — 2 operation(s) for exports.
  name: mammoth-io Exports API
  phrasing_intents:
  - id: Read
    intent: List hosts custom destinations may send to
    question: Which hosts can my custom destinations send data to?
  - id: Update
    intent: Set the hosts custom destinations may send to
    question: How do I restrict custom destinations to only approved hosts?
  - id: Suggest
    intent: Suggest REST export settings from API docs
    question: Can I auto-suggest REST export settings from my API docs?
  phrasing_ops: 3
  slug: mammoth-io-exports-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The External key API from mammoth-io — 1 operation(s) for external key.
  name: mammoth-io External key API
  phrasing_intents:
  - id: GetExternalKey
    intent: Get an external key
    question: How do I look up an external key in a workspace?
  - id: DeleteExternalKey
    intent: Delete an external key
    question: How do I remove an external key from a workspace?
  phrasing_ops: 2
  slug: mammoth-io-external-key-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The External keys API from mammoth-io — 1 operation(s) for external keys.
  name: mammoth-io External keys API
  phrasing_intents:
  - id: GetKeysByWorkspaceId
    intent: List external keys for a workspace
    question: Which external keys have I added to a workspace?
  - id: AddExternalKey
    intent: Add an external key to a workspace
    question: How do I add my own OpenAI key so Mammoth can call it?
  phrasing_ops: 2
  slug: mammoth-io-external-keys-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Feature Profiles API from mammoth-io — 3 operation(s) for feature profiles.
  name: mammoth-io Feature Profiles API
  phrasing_intents:
  - id: AddFeatureToProfile
    intent: Add a feature to a feature profile
    question: How do I add a new feature to an existing feature profile?
  - id: ListFeatureProfiles
    intent: List feature profiles
    question: What feature profiles are defined in my subscription?
  - id: CreateFeatureProfile
    intent: Create a feature profile
    question: How do I create a new feature profile with a set of features?
  - id: UpdateFeatureProfile
    intent: Update a feature profile
    question: How do I rename an existing feature profile?
  - id: DeleteFeatureProfile
    intent: Delete a feature profile
    question: How do I delete a feature profile I no longer offer?
  phrasing_ops: 5
  slug: mammoth-io-feature-profiles-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Features API from mammoth-io — 2 operation(s) for features.
  name: mammoth-io Features API
  phrasing_intents:
  - id: ListFeatures
    intent: List subscription features
    question: Which features are defined in the subscription catalog?
  - id: CreateFeature
    intent: Create a subscription feature
    question: How do I add a new feature to the subscription catalog?
  - id: UpdateFeature
    intent: Update a subscription feature
    question: Can I change the price or rollout default of an existing feature?
  - id: DeleteFeature
    intent: Delete a subscription feature
    question: How do I remove a feature from the subscription catalog?
  phrasing_ops: 4
  slug: mammoth-io-features-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The FileDataSettings API from mammoth-io — 2 operation(s) for filedatasettings.
  name: mammoth-io File Data Settings API
  phrasing_intents:
  - id: GetFileSettings
    intent: Get a dataset's file settings
    question: What delimiter, header and skip count are set on my dataset?
  - id: UpdateFileSettings
    intent: Update a dataset's file settings
    question: How do I change the delimiter and quote character on a dataset?
  - id: UndoFileSettings
    intent: Revert a dataset's file settings
    question: Can I undo the file settings I just changed on a dataset?
  - id: GetUnstructuredRows
    intent: List rows that failed to parse
    question: Which lines of my uploaded file didn't fit the dataset schema?
  - id: PatchUnstructuredRows
    intent: Resolve unstructured rows
    question: How do I fix the rows that failed to parse into my dataset?
  phrasing_ops: 5
  slug: mammoth-io-filedatasettings-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Files API from mammoth-io — 2 operation(s) for files.
  name: mammoth-io Files API
  phrasing_intents:
  - id: ListFiles
    intent: List files in a project
    question: Which files exist in a project?
  - id: CreateFileDataset
    intent: Upload files to create a dataset
    question: How do I upload a folder of files to create a dataset?
  - id: DeleteFiles
    intent: Delete files from a project
    question: Can I delete several files from a project at once?
  - id: GetFileDetails
    intent: Get a file's details
    question: What status and details does a file have?
  - id: DeleteFile
    intent: Delete one file
    question: How do I delete a single file?
  - id: UpdateFileConfigs
    intent: Update a file's configurations
    question: How do I change how a file is processed?
  phrasing_ops: 6
  slug: mammoth-io-files-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Folders API from mammoth-io — 3 operation(s) for folders.
  name: mammoth-io Folders API
  phrasing_intents:
  - id: ListFolders
    intent: List folders in a project
    question: What folders exist in a project?
  - id: CreateFolder
    intent: Create a folder
    question: How do I create a folder in a project?
  - id: DeleteFolders
    intent: Bulk delete folders
    question: Can I delete several folders at once?
  - id: UpdateFolderResources
    intent: Move resources into or out of folders
    question: How do I move datasets into a folder?
  - id: GetFolder
    intent: Get a folder's details
    question: What are the details of a folder?
  - id: DeleteFolder
    intent: Delete a folder and its files
    question: Does deleting a folder also delete the files inside it?
  - id: UpdateFolderDetails
    intent: Rename or update a folder
    question: How do I rename a folder?
  - id: TrashFolder
    intent: Trash a folder's contents and delete the folder
    question: What happens to the datasets inside a folder when I trash it?
  phrasing_ops: 8
  slug: mammoth-io-folders-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Generate AI data API from mammoth-io — 2 operation(s) for generate ai data.
  name: mammoth-io Generate AI data API
  phrasing_intents:
  - id: GetValidationInfo
    intent: Check AI data generation limits
    question: What limits apply to my LLM key when generating AI data?
  - id: Preview
    intent: Preview synthetic AI data for a dataview
    question: Can I generate sample synthetic data for one pipeline sequence of a dataview?
  - id: AiSuggestions
    intent: Get AI suggestions for a dataview
    question: Can AI suggest extractions or conditional filters for my data?
  phrasing_ops: 3
  slug: mammoth-io-generate-ai-data-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Generate Profile API from mammoth-io — 1 operation(s) for generate profile.
  name: mammoth-io Generate Profile API
  phrasing_intents:
  - id: GenerateProfile
    intent: Generate or update a dataset profile
    question: How do I profile a dataview with AI?
  phrasing_ops: 1
  slug: mammoth-io-generate-profile-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Home API from mammoth-io — 1 operation(s) for home.
  name: mammoth-io Home API
  phrasing_intents:
  - id: GetHomeSummary
    intent: Get a home usage snapshot
    question: What is my app usage snapshot for the home surface?
  phrasing_ops: 1
  slug: mammoth-io-home-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Jobs API from mammoth-io — 3 operation(s) for jobs.
  name: mammoth-io Jobs API
  phrasing_intents:
  - id: GetJob
    intent: Check the result of a long-running job
    question: Has my long-running task finished yet?
  - id: GetJobs
    intent: Track several long-running jobs
    question: Can I check the status of many long-running jobs at once?
  - id: StreamJob
    intent: Stream a job until it completes
    question: Can I stream a job's progress until it finishes?
  phrasing_ops: 3
  slug: mammoth-io-jobs-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The LLM API from mammoth-io — 1 operation(s) for llm.
  name: mammoth-io LLM API
  phrasing_intents:
  - id: RunLlmTask
    intent: Run an LLM task in a workspace
    question: How do I trigger an LLM-powered task in a workspace?
  phrasing_ops: 1
  slug: mammoth-io-llm-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Mammoth User Events API from mammoth-io — 1 operation(s) for mammoth user events.
  name: mammoth-io Mammoth User Events API
  phrasing_intents:
  - id: Create
    intent: Post a Mammoth user event
    question: How do I send a user event from my integrator into a workspace?
  phrasing_ops: 1
  slug: mammoth-io-mammoth-user-events-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The MultiSheetInterpretation API from mammoth-io — 2 operation(s) for multisheetinterpretation.
  name: mammoth-io Multi Sheet Interpretation API
  phrasing_intents:
  - id: PreviewMultiSheetInterpretation
    intent: Preview how a sheet will be read before extracting
    question: How do I see what Mammoth would read from a sheet before creating datasets?
  - id: CreateDatasetsFromMultiSheetFile
    intent: Create datasets from accepted sheet reads
    question: How do I turn the accepted sheet reads into datasets?
  phrasing_ops: 2
  slug: mammoth-io-multisheetinterpretation-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Notifications API from mammoth-io — 2 operation(s) for notifications.
  name: mammoth-io Notifications API
  phrasing_intents:
  - id: DeleteNotification
    intent: Delete one notification
    question: How do I delete a single notification by its ID?
  - id: EditNotification
    intent: Edit one notification
    question: Can I mark a single notification as read or dismissed?
  - id: GetAllNotifications
    intent: List notifications
    question: What notifications do I have across my workspaces?
  - id: DeleteNotifications
    intent: Delete notifications in bulk
    question: How do I clear out old notifications from a workspace?
  - id: EditNotifications
    intent: Mark many notifications read
    question: Can I mark a batch of notifications as read at once?
  phrasing_ops: 5
  slug: mammoth-io-notifications-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The OAuth Client API from mammoth-io — 2 operation(s) for oauth client.
  name: mammoth-io OAuth Client API
  phrasing_intents:
  - id: DeleteOauthClient
    intent: Delete an OAuth client registration
    question: How do I delete an OAuth client registration and revoke all its tokens?
  - id: RevokeOauthGrant
    intent: Disconnect a third-party OAuth client
    question: How do I disconnect my own connection to an OAuth client?
  phrasing_ops: 2
  slug: mammoth-io-oauth-client-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The OAuth Clients API from mammoth-io — 1 operation(s) for oauth clients.
  name: mammoth-io OAuth Clients API
  phrasing_intents:
  - id: ListOauthClients
    intent: List OAuth clients registered in a workspace
    question: Which OAuth clients are registered in my workspace?
  - id: CreateOauthClient
    intent: Register a third-party OAuth client
    question: How do I register a third-party app as an OAuth client?
  phrasing_ops: 2
  slug: mammoth-io-oauth-clients-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The OAuth Consent API from mammoth-io — 9 operation(s) for oauth consent.
  name: mammoth-io OAuth Consent API
  phrasing_intents:
  - id: AuthorizeRedirect
    intent: Start the OAuth consent flow
    question: Where do I send a user to give consent for my app?
  - id: ApproveDevice
    intent: Approve a CLI device sign-in
    question: How do I approve a device sign-in from the CLI?
  - id: Authorize
    intent: Approve OAuth consent and return a code
    question: How do I approve an OAuth consent screen and get a one-time code back?
  - id: Deny
    intent: Deny OAuth consent
    question: How do I deny an OAuth consent screen and send the user back with access denied?
  - id: DenyDevice
    intent: Deny a CLI device sign-in
    question: How do I deny a device sign-in from the CLI?
  - id: GetConsentInfo
    intent: Get the data for the OAuth consent screen
    question: What does the OAuth consent screen show for a given client and redirect?
  - id: GetDeviceInfo
    intent: Get the data for the device sign-in screen
    question: What does the device sign-in screen show for a given user code?
  - id: ListConnectedApps
    intent: List connected apps
    question: Which apps have I connected to my account?
  phrasing_ops: 9
  slug: mammoth-io-oauth-consent-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Owner user control settings API from mammoth-io — 1 operation(s) for owner user control settings.
  name: mammoth-io Owner user control settings API
  phrasing_intents:
  - id: ListUsersOfWorkspaces
    intent: List all workspace owners
    question: Which users are owners of my workspaces?
  - id: TransferOwnerships
    intent: Transfer workspace ownership
    question: How do I hand over ownership of a workspace to someone else?
  phrasing_ops: 2
  slug: mammoth-io-owner-user-control-settings-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Parameters API from mammoth-io — 10 operation(s) for parameters.
  name: mammoth-io Parameters API
  phrasing_intents:
  - id: ListGroups
    intent: List parameter groups
    question: Which parameter groups exist in my workspace?
  - id: CreateGroup
    intent: Create a parameter group
    question: How do I group parameters together?
  - id: ListParameters
    intent: List parameters
    question: What parameters are defined in my workspace?
  - id: CreateParameter
    intent: Create a parameter
    question: How do I add a new parameter to a workspace?
  - id: DeleteGroup
    intent: Delete a parameter group
    question: Can I delete a parameter group?
  - id: UpdateGroup
    intent: Rename or recolor a parameter group
    question: How do I rename an existing parameter group?
  - id: GetParameterDetail
    intent: Get a parameter's detail and history
    question: What is the current value of a parameter and where is it used?
  - id: DeleteParameter
    intent: Delete a parameter
    question: How do I delete a parameter?
  phrasing_ops: 15
  slug: mammoth-io-parameters-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Partners Support API from mammoth-io — 10 operation(s) for partners support.
  name: mammoth-io Partners Support API
  phrasing_intents:
  - id: SupportDetachClient
    intent: Schedule a partner client's move to direct billing
    question: How do I move a partner's client workspace to direct billing?
  - id: SupportCancelDetachClient
    intent: Cancel a scheduled client move to direct billing
    question: Can I cancel a client cutover I scheduled to direct billing?
  - id: SupportChargePartnerInvoices
    intent: Charge a partner's open invoices
    question: Can I recover a partner's incomplete subscription by charging their open invoices?
  - id: SupportListPartners
    intent: List partners
    question: Which partners are set up in the partner portal?
  - id: SupportCreatePartner
    intent: Create a partner
    question: How do I add a new partner to the partner portal?
  - id: SupportDeletePartnerClient
    intent: Delete a partner's client workspace
    question: Can I remove a client workspace from a partner's account?
  - id: SupportGetPartner
    intent: Get a partner
    question: What details are stored for one partner?
  - id: SupportUpdatePartner
    intent: Update a partner
    question: Can I change a partner's contact email or billing method?
  phrasing_ops: 13
  slug: mammoth-io-partners-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Pipeline Versioning API from mammoth-io — 2 operation(s) for pipeline versioning.
  name: mammoth-io Pipeline Versioning API
  phrasing_intents:
  - id: GetPipelineVersions
    intent: List a dataview's data pipeline versions
    question: Which saved versions of my dataview's data pipeline exist?
  - id: GetPipelineVersion
    intent: Get one dataview pipeline version
    question: How do I retrieve a single saved version of a data pipeline?
  - id: ApplyPipelineVersion
    intent: Restore a data pipeline to a saved version
    question: How do I roll a data pipeline back to an earlier saved version?
  - id: DeletePipelineVersion
    intent: Delete a data pipeline version
    question: How do I delete an old saved version of a data pipeline?
  - id: EditPipelineVersion
    intent: Rename or annotate a pipeline version
    question: Can I rename an existing data pipeline version?
  phrasing_ops: 5
  slug: mammoth-io-pipeline-versioning-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Preferences API from mammoth-io — 1 operation(s) for preferences.
  name: mammoth-io Preferences API
  phrasing_intents:
  - id: GetUserPreferences
    intent: Get my user preferences
    question: What preferences are saved for my user?
  - id: UpdateUserPreferences
    intent: Update my user preferences
    question: How do I change my user preferences?
  phrasing_ops: 2
  slug: mammoth-io-preferences-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Project pipeline checkpoints API from mammoth-io — 1 operation(s) for project pipeline checkpoints.
  name: mammoth-io Project pipeline checkpoints API
  phrasing_intents:
  - id: GetProjectCheckpoints
    intent: List a project's pipeline checkpoints
    question: Which checkpoints have run across all pipelines in my project?
  phrasing_ops: 1
  slug: mammoth-io-project-pipeline-checkpoints-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Project pipeline data checks API from mammoth-io — 1 operation(s) for project pipeline data checks.
  name: mammoth-io Project pipeline data checks API
  phrasing_intents:
  - id: GetProjectDataChecks
    intent: List data checks across a project
    question: Which data checks have failed across my project pipelines?
  phrasing_ops: 1
  slug: mammoth-io-project-pipeline-data-checks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Projects API from mammoth-io — 7 operation(s) for projects.
  name: mammoth-io Projects API
  phrasing_intents:
  - id: AddUserProject
    intent: Add users to a project
    question: How do I add several team members to a project?
  - id: RemoveUserProject
    intent: Remove a user from a project
    question: How do I take a user off a project?
  - id: UpdateUserProject
    intent: Change a user's role on a project
    question: How do I promote a team member to admin on a project?
  - id: GetProject
    intent: List projects in a workspace
    question: Which projects exist in my workspace?
  - id: CreateProject
    intent: Create a project in a workspace
    question: How do I create a new project in a workspace?
  - id: DeleteProjects
    intent: Delete several projects at once
    question: How do I delete multiple projects in a workspace in one request?
  - id: UpdateProjects
    intent: Update many projects with one request
    question: How do I add or remove users across several projects in one request?
  - id: DeleteProject
    intent: Delete a project and its data
    question: How do I delete a project along with its data?
  phrasing_ops: 14
  slug: mammoth-io-projects-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Publish Credentials API from mammoth-io — 1 operation(s) for publish credentials.
  name: mammoth-io Publish Credentials API
  phrasing_intents:
  - id: GetPublishCredentials
    intent: Get publish credentials for a project
    question: What credentials do I need to publish data from a project?
  phrasing_ops: 1
  slug: mammoth-io-publish-credentials-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Publish to DB API from mammoth-io — 1 operation(s) for publish to db.
  name: mammoth-io Publish to DB API
  phrasing_intents:
  - id: CreatePublishToDb
    intent: Publish a view to an external database
    question: How do I push a Mammoth view into an external database?
  - id: UpdatePublishToDb
    intent: Update credentials for a published view
    question: Can I rotate the database credentials for a view I already published?
  phrasing_ops: 2
  slug: mammoth-io-publish-to-db-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The QueryGen API from mammoth-io — 1 operation(s) for querygen.
  name: mammoth-io Query Gen API
  phrasing_intents:
  - id: GetChatStatus
    intent: Check chat generation status
    question: Is my chat generation finished?
  - id: GetQuerySuggestion
    intent: Suggest a query for chat generation
    question: Can I get a suggested query for my chat generation?
  phrasing_ops: 2
  slug: mammoth-io-querygen-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Registration Support API from mammoth-io — 1 operation(s) for registration support.
  name: mammoth-io Registration Support API
  phrasing_intents:
  - id: RegisterUser
    intent: Register a user for support
    question: How do I register a new user with support?
  - id: UpdateUserVerification
    intent: Update a support user's verification
    question: Can I change a support user's verified status later?
  phrasing_ops: 2
  slug: mammoth-io-registration-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Reports API from mammoth-io — 1 operation(s) for reports.
  name: mammoth-io Reports API
  phrasing_intents:
  - id: GetReports
    intent: List reports
    question: What reports have been generated?
  phrasing_ops: 1
  slug: mammoth-io-reports-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Resource Events API from mammoth-io — 1 operation(s) for resource events.
  name: mammoth-io Resource Events API
  phrasing_intents:
  - id: ResourceEventsStream
    intent: Stream real-time resource change events
    question: How do I get real-time notifications when resources in my project change?
  phrasing_ops: 1
  slug: mammoth-io-resource-events-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Resources v2 API from mammoth-io — 5 operation(s) for resources v2.
  name: mammoth-io Resources v2 API
  phrasing_intents:
  - id: BulkGetResources
    intent: Fetch several resources by ID
    question: How do I fetch multiple resources in one request by their IDs?
  - id: GetResource
    intent: Get a single resource by type and ID
    question: How do I fetch one resource's full properties by its type and ID?
  - id: GetResourceAncestors
    intent: Get a resource's folder path
    question: How do I resolve a resource's folder path from just its ID?
  - id: ListResources
    intent: List resources in a project
    question: How do I browse the resources in one project?
  - id: SearchResources
    intent: Search resources across a workspace
    question: How do I search all resources across every project in a workspace?
  phrasing_ops: 5
  slug: mammoth-io-resources-v2-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Sample Flow API from mammoth-io — 1 operation(s) for sample flow.
  name: mammoth-io Sample Flow API
  phrasing_intents:
  - id: CreateSampleFlow
    intent: Import a sample CSV into a project
    question: How do I load the sample CSV into a project?
  phrasing_ops: 1
  slug: mammoth-io-sample-flow-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Schedules API from mammoth-io — 2 operation(s) for schedules.
  name: mammoth-io Schedules API
  phrasing_intents:
  - id: ListSchedules
    intent: List a project's schedules
    question: What recurring schedules are set up for a project?
  - id: CreateSchedule
    intent: Create a recurring schedule
    question: How do I set up a recurring schedule for a project?
  - id: GetSchedule
    intent: Get a schedule
    question: What are the details of a schedule in my Mämmoth project?
  - id: DeleteSchedule
    intent: Delete a schedule
    question: How do I remove a recurring schedule?
  - id: PatchSchedule
    intent: Update a schedule
    question: Can I change the recurrence rule of an existing schedule?
  phrasing_ops: 5
  slug: mammoth-io-schedules-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Self API from mammoth-io — 7 operation(s) for self.
  name: mammoth-io Self API
  phrasing_intents:
  - id: UploadProfilePic
    intent: Upload a profile picture
    question: How do I set my profile photo?
  - id: DeleteAvatar
    intent: Remove my profile picture
    question: How do I remove my profile photo?
  - id: GetUserDetails
    intent: Get my user details
    question: What are my own user details?
  - id: DeleteSelf
    intent: Delete my own account
    question: How do I delete my own account?
  - id: UpdateUser
    intent: Update my user details
    question: How do I change my own user details?
  - id: AddAgentEmailAddress
    intent: Email a link to another agent email address
    question: How do I add another email address to my agent?
  - id: ConfirmAgentEmailLink
    intent: Link an agent email address with a code
    question: How do I confirm an agent email link code?
  - id: GetAgentEmailProfile
    intent: List my linked agent email addresses
    question: Which email addresses am I answering mail from?
  phrasing_ops: 11
  slug: mammoth-io-self-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Self-Serve Subscription Plans API from mammoth-io — 1 operation(s) for self-serve subscription plans.
  name: mammoth-io Self-Serve Subscription Plans API
  phrasing_intents:
  - id: ListSelfServePlans
    intent: List self-serve subscription plans
    question: Which subscription plans can customers sign up for on their own?
  phrasing_ops: 1
  slug: mammoth-io-self-serve-subscription-plans-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Shopify Privacy Webhooks API from mammoth-io — 3 operation(s) for shopify privacy webhooks.
  name: mammoth-io Shopify Privacy Webhooks API
  phrasing_intents:
  - id: ShopifyCustomerRedact
    intent: Delete a customer's Shopify orders
    question: How do I delete a customer's order data from the system?
  - id: ShopifyDataRequest
    intent: Get a customer's Shopify data
    question: How do I get a customer's order data for a GDPR request?
  - id: ShopifyShopRedact
    intent: Delete a shop's Shopify data
    question: How do I delete all data for a Shopify shop?
  phrasing_ops: 3
  slug: mammoth-io-shopify-privacy-webhooks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Snippets API from mammoth-io — 5 operation(s) for snippets.
  name: mammoth-io Snippets API
  phrasing_intents:
  - id: ListSnippets
    intent: List code snippets in a workspace
    question: Which code snippets are saved in my workspace?
  - id: CreateSnippet
    intent: Create a code snippet
    question: How do I save a reusable SQL snippet in a workspace?
  - id: GetSnippetDetail
    intent: Get a snippet's code and dependencies
    question: What code and dependencies does a snippet have?
  - id: DeleteSnippet
    intent: Delete a snippet
    question: How do I delete a snippet I no longer use?
  - id: UpdateSnippet
    intent: Update a snippet's code or name
    question: How do I change the code inside an existing snippet?
  - id: DuplicateSnippet
    intent: Copy a snippet
    question: How do I make a copy of an existing snippet?
  - id: GetSnippetDependencies
    intent: List pipelines that depend on a snippet
    question: Which pipelines use a particular snippet?
  - id: RerunSnippet
    intent: Rerun pipelines that depend on a snippet
    question: How do I re-run stale pipelines that use a snippet?
  phrasing_ops: 8
  slug: mammoth-io-snippets-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Split Segments API from mammoth-io — 1 operation(s) for split segments.
  name: mammoth-io Split Segments API
  phrasing_intents:
  - id: GetSegments
    intent: List split segments and features
    question: Which feature flags are split across segments in my workspace?
  - id: UpdateSegments
    intent: Update split segments
    question: How do I change the segments a feature is split across?
  phrasing_ops: 2
  slug: mammoth-io-split-segments-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The SQL Generation API from mammoth-io — 4 operation(s) for sql generation.
  name: mammoth-io SQL Generation API
  phrasing_intents:
  - id: GenerateCondition
    intent: Generate a WHERE condition from a natural language intent
    question: How do I generate a SQL WHERE condition from a natural language description?
  - id: GenerateExpression
    intent: Generate a SQL expression from a natural language intent
    question: How do I turn a natural language metric description into a SQL expression?
  - id: GenerateSql
    intent: Generate a full SQL query from a natural language intent
    question: How do I generate a complete SQL query from a natural language description?
  - id: RetentionCondition
    intent: Generate or test a retention policy WHERE clause
    question: How do I generate a retention condition to delete old rows?
  phrasing_ops: 4
  slug: mammoth-io-sql-generation-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Storage API from mammoth-io — 1 operation(s) for storage.
  name: mammoth-io Storage API
  phrasing_intents:
  - id: GetStorageBreakdown
    intent: Get a workspace's storage usage by dataset
    question: How much storage is each dataset in my workspace using?
  phrasing_ops: 1
  slug: mammoth-io-storage-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Stripe Subscriptions API from mammoth-io — 20 operation(s) for stripe subscriptions.
  name: mammoth-io Stripe Subscriptions API
  phrasing_intents:
  - id: CancelHeldChange
    intent: Cancel a plan change waiting for payment
    question: How do I void the invoice of a plan change that's waiting for payment?
  - id: CancelWorkspaceSubscription
    intent: Cancel a workspace subscription
    question: How do I cancel a workspace's subscription in Stripe?
  - id: CreateCheckoutUrl
    intent: Create a checkout URL for a workspace subscription
    question: How do I send a workspace owner to Stripe to pay for their subscription?
  - id: CreateCustomerPortalUrl
    intent: Create a customer portal URL for a workspace
    question: How do I give a workspace owner a link to manage their subscription?
  - id: GetWorkspaceSubscription
    intent: Get a workspace's subscription details
    question: What plan and billing cycle is a workspace subscribed to?
  - id: CreateWorkspaceSubscription
    intent: Subscribe a workspace to a plan
    question: How do I subscribe a workspace to a paid plan?
  - id: DeletePaymentMethod
    intent: Remove a payment method from a workspace
    question: How do I remove a saved card from a workspace?
  - id: EndTrialAndStartSubscription
    intent: End a trial and start billing immediately
    question: How do I end a workspace's trial early and start billing?
  phrasing_ops: 21
  slug: mammoth-io-stripe-subscriptions-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Stripe Webhooks API from mammoth-io — 1 operation(s) for stripe webhooks.
  name: mammoth-io Stripe Webhooks API
  phrasing_intents:
  - id: HandleStripeWebhook
    intent: Receive and process Stripe webhook events
    question: How does Mammoth process Stripe payment events sent to its webhook endpoint?
  phrasing_ops: 1
  slug: mammoth-io-stripe-webhooks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Subscription API from mammoth-io — 4 operation(s) for subscription.
  name: mammoth-io Subscription API
  phrasing_intents:
  - id: FetchHostedPage
    intent: Get a hosted subscription page
    question: How do I get the hosted checkout page for a plan?
  - id: GetInvoice
    intent: Get a subscription invoice
    question: What plan was charged on a specific invoice?
  - id: GetWkspSubscriptionDetail
    intent: Get a workspace's subscription details
    question: Which Chargebee plan is my workspace on?
  - id: UpdateSubscriptionDetail
    intent: Update a workspace's subscription
    question: How do I change the plan on a workspace's subscription?
  - id: ListInvoices
    intent: List a workspace's subscription invoices
    question: What invoices have been issued for my workspace?
  phrasing_ops: 5
  slug: mammoth-io-subscription-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Subscription Plans API from mammoth-io — 8 operation(s) for subscription plans.
  name: mammoth-io Subscription Plans API
  phrasing_intents:
  - id: ArchivePlan
    intent: Archive a subscription plan
    question: How do I retire a subscription plan so new customers can't pick it?
  - id: UpdateStorageOption
    intent: Change the price of a plan's storage option
    question: How do I raise the monthly price of a storage size on a plan?
  - id: ArchiveStorageOption
    intent: Retire a plan's storage option
    question: How do I stop a storage size being offered on a plan?
  - id: ListSubscriptionPlans
    intent: List subscription plans
    question: What subscription plans are available?
  - id: CreatePlan
    intent: Create a subscription plan
    question: How do I create a new subscription plan with a trial?
  - id: ListStorageOptions
    intent: List a plan's storage options
    question: What storage sizes are offered on a plan?
  - id: CreateStorageOption
    intent: Add a storage size to a plan
    question: How do I add a 2TB storage option to a plan?
  - id: GetPlan
    intent: Get a subscription plan
    question: What are the details of a subscription plan?
  phrasing_ops: 13
  slug: mammoth-io-subscription-plans-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Subscriptions Support API from mammoth-io — 2 operation(s) for subscriptions support.
  name: mammoth-io Subscriptions Support API
  phrasing_intents:
  - id: GetSubscriptionDetail
    intent: Get a workspace's SMS subscription details
    question: What subscription plan is a workspace on?
  - id: RegisterSubscription
    intent: Create an SMS subscription for a workspace
    question: How do I associate a workspace with a Chargebee subscription?
  - id: UpdateSubscription
    intent: Update a workspace's SMS subscription
    question: Can I change the plan a workspace is on?
  - id: GetPlans
    intent: List SMS plans and resources
    question: Which SMS plans are available?
  phrasing_ops: 4
  slug: mammoth-io-subscriptions-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The System API from mammoth-io — 1 operation(s) for system.
  name: mammoth-io System API
  phrasing_intents:
  - id: HealthCheck
    intent: Check service health
    question: Is the Mammoth service up?
  phrasing_ops: 1
  slug: mammoth-io-system-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Tool claims API from mammoth-io — 2 operation(s) for tool claims.
  name: mammoth-io Tool claims API
  phrasing_intents:
  - id: GetToolClaim
    intent: Look up an Open tables link
    question: What does an Open tables link open?
  - id: StartToolClaim
    intent: Open an Open tables link as a new user
    question: How do I open an Open tables link when I don't have an account?
  - id: RedeemToolClaim
    intent: Add Open tables to a project
    question: How do I add the tables from an Open tables link to a project?
  phrasing_ops: 3
  slug: mammoth-io-tool-claims-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Trash API from mammoth-io — 2 operation(s) for trash.
  name: mammoth-io Trash API
  phrasing_intents:
  - id: BulkRestore
    intent: Restore items from trash
    question: How do I bring datasets and views back from trash?
  - id: ListTrash
    intent: List items in trash
    question: Which datasets and views are in trash?
  - id: BulkTrash
    intent: Move items to trash
    question: How do I send datasets and views to trash?
  phrasing_ops: 3
  slug: mammoth-io-trash-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Unsubscribe Messaging API from mammoth-io — 1 operation(s) for unsubscribe messaging.
  name: mammoth-io Unsubscribe Messaging API
  phrasing_intents:
  - id: UnsubscribeMessaging
    intent: Unsubscribe from messaging
    question: How do I unsubscribe a user from messaging using a token?
  phrasing_ops: 1
  slug: mammoth-io-unsubscribe-messaging-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Users Identity Support API from mammoth-io — 2 operation(s) for users identity support.
  name: mammoth-io Users Identity Support API
  phrasing_intents:
  - id: SupportGetIdentity
    intent: Get a user's identity and roles
    question: Which workspaces is a given user a member of?
  - id: SupportListIdentities
    intent: List users with workspace counts
    question: Which users have the most workspaces?
  phrasing_ops: 2
  slug: mammoth-io-users-identity-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Users Support API from mammoth-io — 4 operation(s) for users support.
  name: mammoth-io Users Support API
  phrasing_intents:
  - id: GetUserList
    intent: List users in a workspace
    question: Who are the users in my support workspace?
  - id: AddUserToWorkspace
    intent: Add a user to a workspace
    question: How do I invite a new support agent to my workspace?
  - id: TransferUserRoles
    intent: Transfer workspace ownership
    question: How do I hand over ownership of a workspace to another user?
  - id: SupportCancelWorkspaceInvite
    intent: Cancel a pending workspace invite
    question: How do I revoke an invite I sent to a support agent?
  - id: RemoveWorkspaceUser
    intent: Remove a user from a workspace
    question: How do I remove a support agent from a workspace?
  - id: SupportResendWorkspaceInvite
    intent: Resend a pending workspace invite
    question: How do I resend an invite to someone who never accepted it?
  phrasing_ops: 6
  slug: mammoth-io-users-support-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Webhooks API from mammoth-io — 3 operation(s) for webhooks.
  name: mammoth-io Webhooks API
  phrasing_intents:
  - id: ListWebhooks
    intent: List a project's webhooks
    question: Which webhooks are set up on my project?
  - id: CreateAWebhook
    intent: Create a webhook
    question: How do I register a new webhook for my dataset?
  - id: GetWebhookDetails
    intent: Get a webhook's details
    question: What URL and mode does a specific webhook use?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: UpdateWebhookConfigurations
    intent: Update a webhook's configuration
    question: How do I change the URL or mode of an existing webhook?
  - id: AddDataToWebhookUsingGetMethod
    intent: Send data to a webhook via GET
    question: Can I POST data to a webhook using a GET request?
  - id: AddDataToWebhook
    intent: Send data to a webhook
    question: How do I POST data to a webhook?
  phrasing_ops: 7
  slug: mammoth-io-webhooks-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Workflow AI API from mammoth-io — 1 operation(s) for workflow ai.
  name: mammoth-io Workflow AI API
  phrasing_intents:
  - id: GenerateCheckExpression
    intent: Generate a data quality check expression
    question: How do I turn a data quality rule into a DuckDB SQL expression?
  phrasing_ops: 1
  slug: mammoth-io-workflow-ai-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Workflow Templates API from mammoth-io — 10 operation(s) for workflow templates.
  name: mammoth-io Workflow Templates API
  phrasing_intents:
  - id: BuildCatalogTemplate
    intent: Build a workflow from a template
    question: How do I turn a workflow template into a real workflow for my project?
  - id: FitCatalogTemplate
    intent: Match a template's roles to columns
    question: How do I map the roles in a workflow template to the actual columns in my data?
  - id: GetCatalogSampleResult
    intent: Preview a template's result on its sample
    question: What does a workflow template produce when run on its sample data?
  - id: GetCatalogTemplate
    intent: Get a workflow template
    question: What does a specific workflow template contain?
  - id: ImportCatalogSamples
    intent: Import a template's sample tables
    question: How do I load the sample tables a workflow template needs?
  - id: ListCatalog
    intent: List workflow templates in a project
    question: Which workflow templates exist in my project?
  - id: PreviewCatalogTemplate
    intent: Preview a template on my data rows
    question: How would a workflow template transform my actual data rows?
  - id: RankCatalogTables
    intent: Rank tables for a template's input
    question: Which tables are best for a given input in a workflow template?
  phrasing_ops: 13
  slug: mammoth-io-workflow-templates-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Workflows API from mammoth-io — 20 operation(s) for workflows.
  name: mammoth-io Workflows API
  phrasing_intents:
  - id: AddSkeletonBlock
    intent: Add an unconfigured block to a workflow
    question: How do I add a blank source, dataset or export block to a workflow?
  - id: AttachDataset
    intent: Attach an existing dataset to a workflow
    question: How do I make an existing dataset part of a workflow?
  - id: CancelWorkflowSaveStep
    intent: Cancel one step of a running Save
    question: How do I stop just one step of a Save that is already running?
  - id: CleanupGhostWorkflows
    intent: Soft-delete empty draft workflows
    question: How do I clean up draft workflows with no configured content?
  - id: ListWorkflows
    intent: List workflows in a project
    question: What workflows exist in a project?
  - id: CreateWorkflow
    intent: Create a workflow in a project
    question: How do I create a new workflow in a project?
  - id: GetWorkflow
    intent: Get a workflow by ID
    question: How do I fetch one workflow's details by its ID?
  - id: DeleteWorkflow
    intent: Soft-delete a workflow
    question: How do I delete a workflow that still has unsaved changes?
  phrasing_ops: 23
  slug: mammoth-io-workflows-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Workspaces API from mammoth-io — 11 operation(s) for workspaces.
  name: mammoth-io Workspaces API
  phrasing_intents:
  - id: RunLlmTask
    intent: Trigger an LLM task in a workspace
    question: How do I run a large language model task in my workspace?
  - id: AddConnectorAddon
    intent: Add a connector addon to a workspace
    question: How do I add a connector addon to my workspace?
  - id: RemoveConnectorAddon
    intent: Remove a connector addon from a workspace
    question: How do I remove a connector addon from my workspace?
  - id: AddStorageAddon
    intent: Add storage to a workspace
    question: How do I add more storage to my workspace?
  - id: RemoveStorageAddon
    intent: Remove storage from a workspace
    question: How do I shrink a workspace's storage allocation?
  - id: GetUsersInWorkspace
    intent: List users in a workspace
    question: Who are the members of my workspace?
  - id: AddUserInWorkspace
    intent: Invite users to a workspace
    question: How do I invite new people to my workspace?
  - id: RemoveUserFromWorkspace
    intent: Remove users or invites from a workspace
    question: How do I remove someone from my workspace?
  phrasing_ops: 21
  slug: mammoth-io-workspaces-api
- baseURL: https://app.mammoth.io/api/v2
  baseurl_source: declared
  description: The Workspaces Support API from mammoth-io — 17 operation(s) for workspaces support.
  name: mammoth-io Workspaces Support API
  phrasing_intents:
  - id: SupportWorkspaceArchiveInfo
    intent: Check a workspace's cold archive eligibility
    question: Can I archive this workspace to cold storage, and what would cancel billing first?
  - id: SupportWorkspaceArchive
    intent: Archive a workspace to cold storage
    question: How do I move a workspace's data to S3 cold storage?
  - id: CancelWorkspaceDeletion
    intent: Cancel a workspace's scheduled deletion
    question: How do I undo a workspace deletion that was scheduled?
  - id: SupportWorkspaceChargebeeCancelled
    intent: Confirm old Chargebee subscription is cancelled
    question: How do I confirm that a workspace's old Chargebee subscription has been cancelled?
  - id: ListWorkspaces
    intent: List workspaces
    question: Which workspaces are on my account?
  - id: CreateWorkspaces
    intent: Create a new workspace
    question: How do I create a new workspace for a customer?
  - id: GetWorkspaceDetail
    intent: Get a workspace's details
    question: What are the details of a workspace?
  - id: DeleteWorkspace
    intent: Delete a workspace
    question: How do I permanently remove a workspace?
  phrasing_ops: 22
  slug: mammoth-io-workspaces-support-api
artifact_total: 191
common:
- group: other
  href: https://artifacts.apis.io/mammoth-io/capabilities/mammoth-io-capability-edges.yml
  title: mammoth-io Business Capability Map
  type: CapabilityMap
  url: capabilities/mammoth-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mammoth-io/agentic-access/mammoth-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mammoth-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mammoth-io/plans/mammoth-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mammoth-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/rules/mammoth-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mammoth-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/json-ld/mammoth-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mammoth-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mammoth-io/vocabulary/mammoth-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mammoth-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mammoth-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/data-model/mammoth-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mammoth-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mammoth-io/cli/mammoth-io-cli.yml
  title: ''
  type: CLI
  url: cli/mammoth-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mammoth-io/changelog/mammoth-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mammoth-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/conventions/mammoth-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mammoth-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/conventions/mammoth-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mammoth-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mammoth-io/authentication/mammoth-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mammoth-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/errors/mammoth-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mammoth-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mammoth-io/conformance/mammoth-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mammoth-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mammoth-io/llms/mammoth-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mammoth-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mammoth-io/mcp/mammoth-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mammoth-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mammoth-io/mcp/mammoth-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mammoth-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mammoth-io/well-known/mammoth-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mammoth-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mammoth-io/well-known/mammoth-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mammoth-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mammoth-io/hosts/mammoth-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mammoth-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mammoth-io/vendors/mammoth-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mammoth-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mammoth-io/packages/mammoth-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mammoth-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mammoth-io/packages/mammoth-io-packages.yml
  title: ''
  type: Packages
  url: packages/mammoth-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mammoth.io/product/dashboards/trust/
- group: auth
  title: ''
  type: Security
  url: https://mammoth.io/product/security/
- group: start
  title: ''
  type: Login
  url: https://mammoth.io/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mammoth.io/learn/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://mammoth.io/changelog/
- group: auth
  href: https://artifacts.apis.io/mammoth-io/security/mammoth-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mammoth-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mammoth-io/security/mammoth-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mammoth-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mammoth.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mammoth.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mammoth.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mammoth.io/
- group: operate
  title: ''
  type: Support
  url: https://mammoth.io/support/
- group: company
  title: ''
  type: Blog
  url: https://mammoth.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mammoth.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mammoth.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mammoth.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/mammoth-io/terms/mammoth-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mammoth-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mammoth-io/privacy/mammoth-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mammoth-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mammoth-io/compliance/mammoth-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mammoth-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/mammoth-io/eligibility/mammoth-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mammoth-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mammoth-io/ai-preferences/mammoth-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mammoth-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mammoth-io/data-license/mammoth-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mammoth-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mammoth.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mammoth.io/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mammoth.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mammoth.io/.well-known/skills/index.json
created: '2026-10-30'
description: Mammoth Analytics provides a data preparation, automation, and dashboard platform that enables businesses to clean, combine, and visualize data from spreadsheets, apps, and databases. Their AI‑driven tools let users build dashboards by describing desired outcomes, automating pipelines, and scheduling reports. The service offers free and paid plans, supports connectors for popular data sources, and emphasizes security with SOC 2 Type II, ISO 27001, HIPAA, and GDPR compliance.
finops:
- has_sources: true
  method: derived
  name: mammoth-io Finops
  primary_unit: ''
  service_category: ''
  slug: mammoth-io-finops
  template: true
image: https://mammoth.io/favicon.ico
json_schemas:
- name: AcceptInviteSchema
  property_count: 1
  slug: mammoth-io-accept-invite-schema
- name: ActionResult
  property_count: 2
  slug: mammoth-io-action-result
- name: ActivityFiltersSchema
  property_count: 16
  slug: mammoth-io-activity-filters-schema
- name: AddCommentRequest
  property_count: 1
  slug: mammoth-io-add-comment-request
- name: AgentChatRequest
  property_count: 13
  slug: mammoth-io-agent-chat-request
- name: AgentRequestItem
  property_count: 17
  slug: mammoth-io-agent-request-item
- name: AgentSessionSummary
  property_count: 27
  slug: mammoth-io-agent-session-summary
- name: AgentSettings
  property_count: 13
  slug: mammoth-io-agent-settings
- name: ChatHistoryResponse
  property_count: 3
  slug: mammoth-io-ai-connector-chat-schema-chat-history-response
- name: AnnotationCommentResponse
  property_count: 5
  slug: mammoth-io-annotation-comment-response
- name: AnnotationResponse
  property_count: 10
  slug: mammoth-io-annotation-response
- name: AppUsageSchema
  property_count: 1
  slug: mammoth-io-app-usage-schema
- name: AutomationCreationSchema
  property_count: 5
  slug: mammoth-io-automation-creation-schema
- name: BatchDetails
  property_count: 1
  slug: mammoth-io-batch-details
- name: BatchesList
  property_count: 7
  slug: mammoth-io-batches-list
- name: BatchesPatchRequest
  property_count: 1
  slug: mammoth-io-batches-patch-request
- name: BatchesPostRequest
  property_count: 7
  slug: mammoth-io-batches-post-request
- name: BlockAnswer
  property_count: 16
  slug: mammoth-io-block-answer
- name: BriefPatch
  property_count: 14
  slug: mammoth-io-brief-patch
- name: CancelOutcome
  property_count: 4
  slug: mammoth-io-cancel-outcome
- name: ChangePlanData
  property_count: 3
  slug: mammoth-io-change-plan-data
- name: ChargebeeMoved
  property_count: 2
  slug: mammoth-io-chargebee-moved
- name: ClientAppCreate
  property_count: 3
  slug: mammoth-io-client-app-create
- name: ClientAppPostResponse
  property_count: 7
  slug: mammoth-io-client-app-post-response
- name: ClientAppSchema
  property_count: 8
  slug: mammoth-io-client-app-schema
- name: ClientAppsList
  property_count: 1
  slug: mammoth-io-client-apps-list
- name: CollectionActivityOut
  property_count: 5
  slug: mammoth-io-collection-activity-out
- name: CollectionDetail
  property_count: 18
  slug: mammoth-io-collection-detail
- name: CollectionJobResponse
  property_count: 5
  slug: mammoth-io-collection-job-response
- name: ColumnSelectionSubmission
  property_count: 2
  slug: mammoth-io-column-selection-submission
- name: CondFormattingPatchRequest
  property_count: 1
  slug: mammoth-io-cond-formatting-patch-request
- name: ConnectionPatchRequest
  property_count: 1
  slug: mammoth-io-connection-patch-request
- name: ConnectionTestResultSchema
  property_count: 3
  slug: mammoth-io-connection-test-result-schema
- name: ConnectorBucketImpact
  property_count: 7
  slug: mammoth-io-connector-bucket-impact
- name: ConnectorChatRequest
  property_count: 3
  slug: mammoth-io-connector-chat-request
- name: CreateAgentRequest
  property_count: 8
  slug: mammoth-io-create-agent-request
- name: CreateAnnotationRequest
  property_count: 3
  slug: mammoth-io-create-annotation-request
- name: DatasetsList
  property_count: 4
  slug: mammoth-io-datasets-list
- name: DataviewInfo
  property_count: 23
  slug: mammoth-io-dataview-info
- name: EmailUpdateSettingsBody
  property_count: 8
  slug: mammoth-io-email-update-settings-body
- name: EmailUpdatesOut
  property_count: 5
  slug: mammoth-io-email-updates-out
- name: EntitlementRegistry
  property_count: 3
  slug: mammoth-io-entitlement-registry
- name: GetConnectionSchema
  property_count: 2
  slug: mammoth-io-get-connection-schema
- name: GetPlanSchema
  property_count: 1
  slug: mammoth-io-get-plan-schema
- name: HighlightEntry
  property_count: 3
  slug: mammoth-io-highlight-entry
- name: ListConnectionsSchema
  property_count: 1
  slug: mammoth-io-list-connections-schema
- name: OauthTokenExchangeResponse
  property_count: 3
  slug: mammoth-io-oauth-token-exchange-response
- name: ObjectJobSchema
  property_count: 3
  slug: mammoth-io-object-job-schema
- name: OpenCodeBody
  property_count: 1
  slug: mammoth-io-open-code-body
- name: PatchAnnotationRequest
  property_count: 1
  slug: mammoth-io-patch-annotation-request
- name: PatchRequest
  property_count: 1
  slug: mammoth-io-patch-request
- name: PlansCatalog
  property_count: 10
  slug: mammoth-io-plans-catalog
- name: ResolveAgentRequest
  property_count: 1
  slug: mammoth-io-resolve-agent-request
- name: SaveChartRequest
  property_count: 4
  slug: mammoth-io-save-chart-request
- name: SaveChartResponse
  property_count: 1
  slug: mammoth-io-save-chart-response
- name: SearchResults
  property_count: 1
  slug: mammoth-io-search-results
- name: SessionSummary
  property_count: 5
  slug: mammoth-io-session-summary
- name: StartTrialData
  property_count: 1
  slug: mammoth-io-start-trial-data
- name: TodayView
  property_count: 23
  slug: mammoth-io-today-view
- name: ToolClaimStart
  property_count: 2
  slug: mammoth-io-tool-claim-start
- name: TriageItems
  property_count: 1
  slug: mammoth-io-triage-items
- name: TrialStarted
  property_count: 2
  slug: mammoth-io-trial-started
- name: UpdateCollectionPayload
  property_count: 6
  slug: mammoth-io-update-collection-payload
- name: UpdatePlanRequestSchema
  property_count: 22
  slug: mammoth-io-update-plan-request-schema
- name: UsageTiles
  property_count: 1
  slug: mammoth-io-usage-tiles
- name: WorkspaceCreate
  property_count: 21
  slug: mammoth-io-workspace-create
jsonld:
- class_count: 120
  name: Mammoth Io Context
  property_count: 376
  slug: mammoth-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.mammoth.io.
  name: mammoth-io MCP Server
  slug: mammoth-io-mcp-yml
modified: '2026-10-30'
name: mammoth-io
nav: Providers
network: true
overview: 'mammoth-io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 114 APIs, including Accept Invite API, Activity Logs API, Admin Home Support API, and 111 more. Tagged areas include Company, Data, Analytics, Automation, and Dashboards.


  The mammoth-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mammoth-io''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, support, and 43 more developer resources.'
plans:
- name: mammoth-io Plans Pricing
  plan_count: 1
  slug: mammoth-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: mammoth-io Rate Limits
  slug: mammoth-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: mammoth-io API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: mammoth-io-rules
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.5
  coverage:
    artifact_dirs: 48
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 68.7
    developer_ergonomics: 78.4
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 114
    mcp: first-party
    skills: unknown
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mammoth-io/mammoth-io-2026-11-03T135309.png
security:
- kind: authentication
  name: mammoth-io Authentication
  slug: mammoth-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: mammoth-io Domain Security
  slug: mammoth-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mammoth-io Vulnerability Disclosure
  slug: mammoth-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agent-chat
  slug: mammoth-io-agent-chat
  url: https://artifacts.apis.io/mammoth-io/skills/mammoth-io-agent-chat.md
slug: mammoth-io
tags:
- Company
- Data
- Analytics
- Automation
- Dashboards
- Artificial Intelligence
website: https://mammoth.io/
---
