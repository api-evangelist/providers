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
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: Dovetail Agentic Access
  operation_count: 111
  slug: dovetail-agentic-access
  summary_line: 111 operations · 65 acting
api_count: 1
apis:
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Authentication API from Dovetail — 1 operation(s) for authentication.
  name: Dovetail Authentication API
  phrasing_intents:
  - id: getV1TokenInfo
    intent: Check my API token and workspace
    question: Which workspace does my API token belong to?
  phrasing_ops: 1
  slug: dovetail-authentication-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Channels API from Dovetail — 8 operation(s) for channels.
  name: Dovetail Channels API
  phrasing_intents:
  - id: postV1Channels
    intent: Create an analysis channel
    question: How do I set up a new channel to analyze app reviews or support tickets?
  - id: getV1Channels
    intent: List analysis channels
    question: Which automated feedback analysis channels exist in my workspace?
  - id: postV1ChannelsData
    intent: Send a data point to a channel
    question: How do I send a single app review or support ticket into an analysis channel?
  - id: getV1ChannelsDataByDatumId
    intent: Get one data point
    question: What did a specific data point say, and how was it classified?
  - id: postV1ChannelsTopic
    intent: Create a topic in a channel
    question: How do I add a new topic to an analysis channel?
  - id: patchV1ChannelsTopicByTopicId
    intent: Rename or redescribe a channel topic
    question: Can I rename a topic or change its description?
  - id: deleteV1ChannelsTopicByTopicId
    intent: Delete a channel topic
    question: How do I remove a topic from a channel?
  - id: patchV1ChannelsByChannelId
    intent: Rename a channel or set its context
    question: Can I rename a channel or set its context?
  phrasing_ops: 12
  slug: dovetail-channels-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Contacts API from Dovetail — 2 operation(s) for contacts.
  name: Dovetail Contacts API
  phrasing_intents:
  - id: getV1Contacts
    intent: List contacts
    question: Who are the people in my research contacts database?
  - id: postV1Contacts
    intent: Create a contact
    question: How do I add a new participant to my contacts database?
  - id: getV1ContactsByContactId
    intent: Get a contact
    question: What details are stored for one contact?
  - id: patchV1ContactsByContactId
    intent: Update a contact
    question: Can I change a contact's email or name?
  - id: deleteV1ContactsByContactId
    intent: Delete a contact
    question: How do I remove a participant from my contacts?
  phrasing_ops: 5
  slug: dovetail-contacts-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Data API from Dovetail — 4 operation(s) for data.
  name: Dovetail Data API
  phrasing_intents:
  - id: getV1Data
    intent: List research data entries
    question: How do I list all the interview transcripts and survey responses in my workspace?
  - id: postV1Data
    intent: Create a research data entry
    question: How do I add a new interview transcript as research data?
  - id: postV1DataImportFile
    intent: Import a file as research data
    question: How do I import a PDF or audio file as research data?
  - id: getV1DataByDataId
    intent: Get research data metadata
    question: How do I see the title, project and speakers of one data entry?
  - id: patchV1DataByDataId
    intent: Update research data properties
    question: How do I rename a research data entry or change its custom fields?
  - id: deleteV1DataByDataId
    intent: Delete research data
    question: How do I delete a research data entry?
  - id: getV1DataByDataIdExportByType
    intent: Export research data content
    question: How do I get the full transcript of a research data entry as HTML or Markdown?
  phrasing_ops: 7
  slug: dovetail-data-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Datasets API from Dovetail — 1 operation(s) for datasets.
  name: Dovetail Datasets API
  phrasing_intents:
  - id: postV1DatasetByDatasetIdData
    intent: Send a data point to a dataset
    question: How do I push a data point into a dataset without a channel?
  phrasing_ops: 1
  slug: dovetail-datasets-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The DocComments API from Dovetail — 4 operation(s) for doccomments.
  name: Dovetail Doc Comments API
  phrasing_intents:
  - id: getV1DocsByDocIdComments
    intent: List comments on a document
    question: What comments have been left on a transcript or document?
  - id: postV1DocsByDocIdComments
    intent: Comment on a document
    question: How do I leave a comment on a transcript or document?
  - id: postV1DocsByDocIdCommentsResolve
    intent: Mark a document comment thread as resolved
    question: How do I mark a conversation on a transcript as resolved?
  - id: postV1DocsByDocIdCommentsUnresolve
    intent: Reopen a document comment thread
    question: How do I reopen a comment thread on a transcript?
  - id: getV1DocsByDocIdCommentsByCommentId
    intent: Get one document comment
    question: What does a specific comment on a transcript say?
  - id: patchV1DocsByDocIdCommentsByCommentId
    intent: Edit a document comment
    question: How do I edit a comment I wrote on a transcript?
  - id: deleteV1DocsByDocIdCommentsByCommentId
    intent: Delete a document comment
    question: How do I delete a comment I left on a transcript?
  phrasing_ops: 7
  slug: dovetail-doccomments-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Docs API from Dovetail — 5 operation(s) for docs.
  name: Dovetail Docs API
  phrasing_intents:
  - id: getV1Docs
    intent: List documents in the workspace
    question: Which research documents exist across my whole workspace?
  - id: postV1Docs
    intent: Create a new document
    question: How do I create a blank research document in a project or folder?
  - id: postV1DocsImportFile
    intent: Import a file as a document
    question: How do I turn an uploaded PDF or audio file into a document?
  - id: getV1DocsUserByUserId
    intent: List a user's documents (deprecated)
    question: Which documents were owned by a particular user?
  - id: getV1DocsByDocId
    intent: Get a document's metadata
    question: What are the title, folder and cover image of a specific document?
  - id: deleteV1DocsByDocId
    intent: Delete a document
    question: How do I delete a research document?
  - id: patchV1DocsByDocId
    intent: Update a document's title or folder
    question: Can I rename a document or move it to a different folder?
  - id: getV1DocsByDocIdExportByType
    intent: Export a document's content
    question: How do I get the full text of a document as HTML or Markdown?
  phrasing_ops: 8
  slug: dovetail-docs-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Fields API from Dovetail — 2 operation(s) for fields.
  name: Dovetail Fields API
  phrasing_intents:
  - id: getV1Fields
    intent: List fields in a project or field group
    question: What fields are defined in a project's data or document set?
  - id: postV1Fields
    intent: Create a field in a project or field group
    question: How do I add a new field to a project?
  - id: getV1FieldsByFieldId
    intent: Get a field by id
    question: How do I look up one field's type and options?
  - id: patchV1FieldsByFieldId
    intent: Update a field
    question: How do I rename an existing field?
  - id: deleteV1FieldsByFieldId
    intent: Delete a field (soft delete)
    question: How do I remove a field from a project?
  phrasing_ops: 5
  slug: dovetail-fields-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Files API from Dovetail — 3 operation(s) for files.
  name: Dovetail Files API
  phrasing_intents:
  - id: postV1Files
    intent: Upload a file (deprecated)
    question: How do I upload a file for embedding in a doc or insight?
  - id: getV1FilesByFileId
    intent: Get a file's metadata
    question: Has my uploaded file finished processing?
  - id: getV1FilesByFileIdDownload
    intent: Get a download URL for a file
    question: Can I download a file's content without re-authing?
  phrasing_ops: 3
  slug: dovetail-files-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The FilesV2 API from Dovetail — 4 operation(s) for filesv2.
  name: Dovetail Files V2 API
  phrasing_intents:
  - id: postV2FilesLargeUpload
    intent: Start a multipart upload for large files
    question: How do I upload a file bigger than 5 GB?
  - id: postV2FilesUpload
    intent: Start a single-PUT upload for files up to 5 GB
    question: How do I upload a file under 5 GB?
  - id: postV2FilesByFileIdLargeUploadComplete
    intent: Finalize a multipart large file upload
    question: How do I finish a large multipart upload once all parts are uploaded?
  - id: postV2FilesByFileIdUploadComplete
    intent: Finalize a single-PUT file upload
    question: How do I finish a single-PUT upload after the file body is sent?
  phrasing_ops: 4
  slug: dovetail-filesv2-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Folders API from Dovetail — 3 operation(s) for folders.
  name: Dovetail Folders API
  phrasing_intents:
  - id: getV1Folders
    intent: List folders in the workspace
    question: How do I list all folders in my Dovetail workspace?
  - id: postV1Folders
    intent: Create a folder
    question: How do I create a new folder to organize projects and documents?
  - id: getV1FoldersByFolderId
    intent: Get a folder's details
    question: How do I look up a folder's title and parent folder?
  - id: patchV1FoldersByFolderId
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: deleteV1FoldersByFolderId
    intent: Delete a folder
    question: How do I delete a folder so it goes into the trash?
  - id: getV1FoldersByFolderIdContents
    intent: List what's inside a folder
    question: What projects, docs and child folders are inside a given folder?
  phrasing_ops: 6
  slug: dovetail-folders-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Highlights API from Dovetail — 3 operation(s) for highlights.
  name: Dovetail Highlights API
  phrasing_intents:
  - id: getV1Highlights
    intent: List highlights in the workspace
    question: Which passages or time ranges have been marked as highlights across my workspace?
  - id: postV1Highlights
    intent: Highlight a passage in a transcript
    question: How do I mark a specific time range in an audio or video transcript as a highlight?
  - id: getV1HighlightsByHighlightId
    intent: Get a single highlight
    question: What text and time range does a particular highlight cover?
  - id: postV1HighlightsByHighlightIdTags
    intent: Tag a highlight
    question: How do I label an existing highlight with one or more tags?
  phrasing_ops: 4
  slug: dovetail-highlights-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The InsightComments API from Dovetail — 4 operation(s) for insightcomments.
  name: Dovetail Insight Comments API
  phrasing_intents:
  - id: getV1InsightsByInsightIdComments
    intent: List comments on an insight
    question: What page-level and inline comments have been left on an insight?
  - id: postV1InsightsByInsightIdComments
    intent: Comment on an insight
    question: How do I leave a comment on an insight?
  - id: postV1InsightsByInsightIdCommentsResolve
    intent: Mark an insight's comment thread as resolved
    question: How do I close a conversation on an insight?
  - id: postV1InsightsByInsightIdCommentsUnresolve
    intent: Reopen an insight's comment thread
    question: How do I reopen a resolved conversation on an insight?
  - id: getV1InsightsByInsightIdCommentsByCommentId
    intent: Get an insight comment
    question: What does a specific comment on an insight say?
  - id: patchV1InsightsByInsightIdCommentsByCommentId
    intent: Edit an insight comment
    question: How do I edit a comment I already left on an insight?
  - id: deleteV1InsightsByInsightIdCommentsByCommentId
    intent: Delete an insight comment
    question: Can I delete a comment I left on an insight?
  phrasing_ops: 7
  slug: dovetail-insightcomments-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Insights API from Dovetail — 5 operation(s) for insights.
  name: Dovetail Insights API
  phrasing_intents:
  - id: getV1Insights
    intent: List research insights
    question: Which research insights have been written in my workspace?
  - id: postV1Insights
    intent: Create a research insight
    question: How do I create a new research insight from scratch?
  - id: postV1InsightsImportFile
    intent: Import a file into a research insight
    question: Can I import a PDF or video into a research insight?
  - id: getV1InsightsUserByUserId
    intent: List insights owned by a user
    question: Which insights were created by a particular user?
  - id: getV1InsightsByInsightId
    intent: Get a research insight
    question: What title and cover image does a specific research insight have?
  - id: deleteV1InsightsByInsightId
    intent: Delete a research insight
    question: How do I delete a research insight?
  - id: patchV1InsightsByInsightId
    intent: Update a research insight
    question: Can I change the title or cover image of an existing insight?
  - id: getV1InsightsByInsightIdExportByType
    intent: Export an insight's content
    question: How do I get the actual text content of a research insight?
  phrasing_ops: 8
  slug: dovetail-insights-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Notes API from Dovetail — 4 operation(s) for notes.
  name: Dovetail Notes API
  phrasing_intents:
  - id: getV1Notes
    intent: List research notes
    question: Which interview transcripts and survey responses are in my workspace?
  - id: postV1Notes
    intent: Create a research note
    question: How do I add a new interview transcript as a note?
  - id: postV1NotesImportFile
    intent: Import a file as a note
    question: How do I import a PDF or video into a note?
  - id: getV1NotesByNoteId
    intent: Get a research note
    question: What project and folder is a particular note in?
  - id: patchV1NotesByNoteId
    intent: Update a research note
    question: Can I rename an existing note?
  - id: deleteV1NotesByNoteId
    intent: Delete a research note
    question: How do I remove a note I no longer need?
  - id: getV1NotesByNoteIdExportByType
    intent: Export a research note's content
    question: How do I get the full text of a note?
  phrasing_ops: 7
  slug: dovetail-notes-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Projects API from Dovetail — 8 operation(s) for projects.
  name: Dovetail Projects API
  phrasing_intents:
  - id: getV1Projects
    intent: List research projects
    question: Which research projects exist in my workspace?
  - id: postV1Projects
    intent: Create a research project
    question: How do I create a new research project?
  - id: getV1ProjectsTemplates
    intent: List project templates
    question: What project templates are available in my workspace?
  - id: getV1ProjectsByProjectId
    intent: Get a research project
    question: How do I look up one research project by ID?
  - id: patchV1ProjectsByProjectId
    intent: Rename a research project
    question: Can I rename an existing research project?
  - id: deleteV1ProjectsByProjectId
    intent: Delete a research project
    question: How do I delete a research project?
  - id: getV1ProjectsByProjectIdContext
    intent: Get a project's AI context
    question: Which keywords and insight docs are in a project's AI context?
  - id: postV1ProjectsByProjectIdContextDocs
    intent: Add an insight doc to a project
    question: How do I add an insight doc to a project's AI context?
  phrasing_ops: 12
  slug: dovetail-projects-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Search API from Dovetail — 1 operation(s) for search.
  name: Dovetail Search API
  phrasing_intents:
  - id: postV1Search
    intent: Search content across the workspace
    question: How do I search highlights, notes and insights across my workspace in one query?
  phrasing_ops: 1
  slug: dovetail-search-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The SearchV2 API from Dovetail — 1 operation(s) for searchv2.
  name: Dovetail Search V2 API
  phrasing_intents:
  - id: postV2Search
    intent: Search the whole workspace
    question: How do I search all content types in my workspace at once?
  phrasing_ops: 1
  slug: dovetail-searchv2-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Summarize API from Dovetail — 1 operation(s) for summarize.
  name: Dovetail Summarize API
  phrasing_intents:
  - id: postV1Summarize
    intent: Summarize highlights, notes, insights or themes
    question: Can I get an AI summary of a set of highlights?
  phrasing_ops: 1
  slug: dovetail-summarize-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Tags API from Dovetail — 3 operation(s) for tags.
  name: Dovetail Tags API
  phrasing_intents:
  - id: getV1Tags
    intent: List tags in the workspace
    question: Which tags exist across all my projects?
  - id: postV1Tags
    intent: Create a tag
    question: How do I create a new label like Usability Issue?
  - id: getV1TagsBoards
    intent: List tag boards
    question: What tag boards exist in my workspace?
  - id: getV1TagsByTagId
    intent: Get a tag
    question: What scope and project does a given tag belong to?
  phrasing_ops: 4
  slug: dovetail-tags-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Transcripts API from Dovetail — 3 operation(s) for transcripts.
  name: Dovetail Transcripts API
  phrasing_intents:
  - id: putV1TranscriptsByDataId
    intent: Set a live transcript from a Recall download URL
    question: How do I load a Recall async transcript into a data entry?
  - id: postV1TranscriptsByDataIdAudio
    intent: Attach an uploaded audio file to a transcript
    question: How do I sync an uploaded audio file with a transcript?
  - id: postV1TranscriptsByDataIdUtterance
    intent: Add a finalised utterance to a transcript
    question: How do I add a finished utterance to a transcript?
  phrasing_ops: 3
  slug: dovetail-transcripts-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Users API from Dovetail — 2 operation(s) for users.
  name: Dovetail Users API
  phrasing_intents:
  - id: getV1Users
    intent: List workspace members
    question: Who are the members of my Dovetail workspace?
  - id: getV1UsersByUserId
    intent: Get a workspace member
    question: What role and admin status does a specific team member have?
  phrasing_ops: 2
  slug: dovetail-users-api
- baseURL: https://dovetail.com/api/v1/
  baseurl_source: declared
  description: The Workspace API from Dovetail — 2 operation(s) for workspace.
  name: Dovetail Workspace API
  phrasing_intents:
  - id: getV1WorkspaceContext
    intent: Get the workspace's AI context
    question: Which insight docs are currently in my workspace's AI context?
  - id: postV1WorkspaceContextDocs
    intent: Add an insight to the workspace's AI context
    question: How do I add an insight to my workspace's AI context?
  phrasing_ops: 2
  slug: dovetail-workspace-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/dovetail/capabilities/dovetail-capability-edges.yml
  title: Dovetail Business Capability Map
  type: CapabilityMap
  url: capabilities/dovetail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dovetail/agentic-access/dovetail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dovetail-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dovetail/rules/dovetail-rules.yml
  title: ''
  type: Spectral
  url: rules/dovetail-rules.yml
- group: design
  href: https://artifacts.apis.io/dovetail/vocabulary/dovetail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dovetail-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/dovetail/lifecycle/dovetail-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dovetail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dovetail/conformance/dovetail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dovetail-conformance.yml
- group: other
  href: https://artifacts.apis.io/dovetail/a2a/dovetail-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dovetail-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dovetail/well-known/dovetail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dovetail-well-known.yml
- group: other
  href: https://artifacts.apis.io/dovetail/hosts/dovetail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dovetail-hosts.yml
- group: build
  href: https://artifacts.apis.io/dovetail/integrations/dovetail-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dovetail-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dovetail/vendors/dovetail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dovetail-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/dovetail/plans/dovetail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dovetail-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://dovetail.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://dovetail.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dovetail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dovetail.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dovetail.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dovetail.com/docs/introduction
- group: auth
  href: https://artifacts.apis.io/dovetail/authentication/dovetail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dovetail-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://dovetail.com/signup/
- group: start
  title: ''
  type: Login
  url: https://app.dovetail.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://dovetail.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://docs.dovetail.com/help/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.dovetail.com/help/
- group: company
  title: ''
  type: Blog
  url: https://dovetail.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dovetail.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dovetail.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dovetail.com/changelog/dovetail-api/
- group: operate
  href: https://artifacts.apis.io/dovetail/changelog/dovetail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dovetail-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dovetail.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dovetail.com/
- group: agent
  href: https://artifacts.apis.io/dovetail/mcp/dovetail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dovetail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dovetail/llms/dovetail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dovetail-llms.txt
- group: operate
  href: https://artifacts.apis.io/dovetail/rate-limits/dovetail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dovetail-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dovetail/conventions/dovetail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dovetail-conventions.yml
- group: design
  href: https://artifacts.apis.io/dovetail/errors/dovetail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dovetail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dovetail/data-model/dovetail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dovetail-data-model.yml
- group: design
  href: https://artifacts.apis.io/dovetail/lifecycle/dovetail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dovetail-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dovetail/security/dovetail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dovetail-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dovetail
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dovetail.com/
- group: commercial
  href: https://artifacts.apis.io/dovetail/terms/dovetail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dovetail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dovetail/privacy/dovetail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dovetail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dovetail/compliance/dovetail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dovetail-compliance.yml
- group: other
  href: https://artifacts.apis.io/dovetail/eligibility/dovetail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dovetail-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dovetail/data-license/dovetail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dovetail-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dovetail/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dovetail/conduit
created: '2026-07-17'
description: Dovetail is a customer intelligence platform that aggregates customer feedback from sales calls, support tickets, user-research sessions, surveys and other channels, then uses AI to transcribe, analyze, tag and structure it into a searchable research repository. Teams across product, design, research, customer experience, sales and marketing turn that signal into insights, docs, dashboards and automated agents. The Dovetail Public API (base https://dovetail.com/api/v1) exposes projects, folders, docs, insights, data (notes), highlights, tags, themes, channels, topics, contacts, users, custom fields, files, comments and transcripts, plus Magic Search, Search V2 and Magic Summarize, and an official hosted MCP server for AI agents. Backed by Accel and Felicis.
finops:
- has_sources: true
  method: derived
  name: Dovetail Finops
  primary_unit: user/month
  service_category: ''
  slug: dovetail-finops
  template: false
image: https://dovetail.com/media/Social_Meta1.png
layout: provider
mcp_servers:
- description: Remote MCP server at dovetail.com over HTTP; 9 tools listed.
  name: Dovetail MCP Server
  slug: dovetail
modified: '2026-10-06'
name: Dovetail
nav: Providers
network: true
overview: 'Dovetail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authentication API, Channels API, Contacts API, and 20 more. Tagged areas include Company, Consumer, Customer Research, User Research, and Customer Insights.


  The Dovetail catalog on APIs.io includes 1 Spectral governance ruleset.


  Dovetail''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, pricing, support, and 41 more developer resources.'
plans:
- name: Dovetail Plans Pricing
  plan_count: 2
  slug: dovetail-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Dovetail Rate Limits
  slug: dovetail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Dovetail API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: dovetail-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.11
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.8
    catalog_earned_first_party: 16.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dovetail/dovetail-2026-07-25T212327.png
security:
- kind: authentication
  name: Dovetail Authentication
  slug: dovetail-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Dovetail Domain Security
  slug: dovetail-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dovetail
tags:
- Company
- Consumer
- Customer Research
- User Research
- Customer Insights
- Customer Feedback
- Research Repository
- Analytics
- Artificial Intelligence
- Product Management
- Customer Intelligence
- Feedback
- Research
website: https://dovetail.com/
---
