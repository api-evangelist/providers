---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: Dovetailapp Agentic Access
  operation_count: 111
  slug: dovetailapp-agentic-access
  summary_line: 111 operations · 65 acting
api_count: 1
apis:
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Authentication API from Dovetailapp — 1 operation(s) for authentication.
  name: Dovetailapp Authentication API
  phrasing_intents:
  - id: getV1TokenInfo
    intent: Check my API token and workspace
    question: Which workspace does my current API token belong to?
  phrasing_ops: 1
  slug: dovetailapp-authentication-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Channels API from Dovetailapp — 8 operation(s) for channels.
  name: Dovetailapp Channels API
  phrasing_intents:
  - id: postV1Channels
    intent: Create a channel
    question: How do I set up a channel to analyze app reviews?
  - id: getV1Channels
    intent: List channels
    question: Which channels exist in my workspace?
  - id: postV1ChannelsData
    intent: Send a data point to a channel
    question: How do I send an app review to a channel for AI analysis?
  - id: getV1ChannelsDataByDatumId
    intent: Get a channel data point
    question: What did a specific data point in my channel say?
  - id: postV1ChannelsTopic
    intent: Create a topic in a channel
    question: How do I add a topic to a channel so AI can classify new data?
  - id: patchV1ChannelsTopicByTopicId
    intent: Rename or redescribe a channel topic
    question: Can I rename a topic in a channel?
  - id: deleteV1ChannelsTopicByTopicId
    intent: Delete a channel topic
    question: Can I delete a topic from a channel?
  - id: patchV1ChannelsByChannelId
    intent: Rename or redescribe a channel
    question: Can I rename a channel?
  phrasing_ops: 12
  slug: dovetailapp-channels-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Contacts API from Dovetailapp — 2 operation(s) for contacts.
  name: Dovetailapp Contacts API
  phrasing_intents:
  - id: getV1Contacts
    intent: List contacts
    question: Who are the people in my contacts database?
  - id: postV1Contacts
    intent: Create a contact
    question: How do I add a new interview participant to the contacts database?
  - id: getV1ContactsByContactId
    intent: Get a contact
    question: What details are stored for one contact?
  - id: patchV1ContactsByContactId
    intent: Update a contact
    question: Can I change a contact's email address?
  - id: deleteV1ContactsByContactId
    intent: Delete a contact
    question: How do I remove a participant from the contacts database?
  phrasing_ops: 5
  slug: dovetailapp-contacts-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Data API from Dovetailapp — 4 operation(s) for data.
  name: Dovetailapp Data API
  phrasing_intents:
  - id: getV1Data
    intent: List research data entries
    question: How do I list all the interview transcripts and survey responses in my workspace?
  - id: postV1Data
    intent: Create a research data entry
    question: How do I add a new interview transcript as research data?
  - id: postV1DataImportFile
    intent: Import a file as research data
    question: How do I import a recorded interview or support ticket file as research data?
  - id: getV1DataByDataId
    intent: Get a research data entry
    question: How do I look up one research data entry by ID?
  - id: patchV1DataByDataId
    intent: Update a research data entry
    question: How do I rename a research data entry or change its custom fields?
  - id: deleteV1DataByDataId
    intent: Delete research data
    question: How do I delete a research data entry?
  - id: getV1DataByDataIdExportByType
    intent: Export a research data entry's content
    question: How do I get the full transcript text of a research data entry?
  phrasing_ops: 7
  slug: dovetailapp-data-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Datasets API from Dovetailapp — 1 operation(s) for datasets.
  name: Dovetailapp Datasets API
  phrasing_intents:
  - id: postV1DatasetByDatasetIdData
    intent: Send a data point to a dataset
    question: How do I push a new data point into a dataset without a channel?
  phrasing_ops: 1
  slug: dovetailapp-datasets-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The DocComments API from Dovetailapp — 4 operation(s) for doccomments.
  name: Dovetailapp Doc Comments API
  phrasing_intents:
  - id: getV1DocsByDocIdComments
    intent: List comments on a research doc
    question: What comments have been left on a research report?
  - id: postV1DocsByDocIdComments
    intent: Comment on a research doc
    question: How do I leave a comment on a research report?
  - id: postV1DocsByDocIdCommentsResolve
    intent: Resolve a comment thread on a doc
    question: How do I mark a discussion on a research doc as resolved?
  - id: postV1DocsByDocIdCommentsUnresolve
    intent: Unresolve a comment thread on a doc
    question: How do I reopen a comment thread on a research doc?
  - id: getV1DocsByDocIdCommentsByCommentId
    intent: Get one comment on a research doc
    question: What does a specific comment on a research report say?
  - id: patchV1DocsByDocIdCommentsByCommentId
    intent: Edit a comment on a research doc
    question: How do I edit a comment I left on a research report?
  - id: deleteV1DocsByDocIdCommentsByCommentId
    intent: Delete a comment on a research doc
    question: How do I delete a comment I left on a research report?
  phrasing_ops: 7
  slug: dovetailapp-doccomments-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Docs API from Dovetailapp — 5 operation(s) for docs.
  name: Dovetailapp Docs API
  phrasing_intents:
  - id: getV1Docs
    intent: List research docs in the workspace
    question: Which research reports and deliverables exist across my whole workspace?
  - id: postV1Docs
    intent: Create a research report doc
    question: How do I create a new research report doc with Markdown content?
  - id: postV1DocsImportFile
    intent: Import a file as a doc
    question: How do I import a PDF or video file as a new doc?
  - id: getV1DocsUserByUserId
    intent: List a user's personal docs (deprecated)
    question: Which docs were created by a specific user?
  - id: getV1DocsByDocId
    intent: Get a research doc's metadata
    question: What title, folder and cover image does a particular doc have?
  - id: deleteV1DocsByDocId
    intent: Delete a research doc
    question: How do I delete a research report doc?
  - id: patchV1DocsByDocId
    intent: Rename or move a research doc
    question: How do I rename a research report doc?
  - id: getV1DocsByDocIdExportByType
    intent: Export a doc's content
    question: How do I get the full text of a research doc?
  phrasing_ops: 8
  slug: dovetailapp-docs-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Fields API from Dovetailapp — 2 operation(s) for fields.
  name: Dovetailapp Fields API
  phrasing_intents:
  - id: getV1Fields
    intent: List fields in a project or field group
    question: What fields are defined for a project's data or doc set?
  - id: postV1Fields
    intent: Create a field in a project or field group
    question: How do I add a new field to a project?
  - id: getV1FieldsByFieldId
    intent: Get a field by id
    question: What type and options does a specific field have?
  - id: patchV1FieldsByFieldId
    intent: Update a field
    question: Can I rename an existing field?
  - id: deleteV1FieldsByFieldId
    intent: Delete a field (soft delete)
    question: How do I remove a field from a project?
  phrasing_ops: 5
  slug: dovetailapp-fields-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Files API from Dovetailapp — 3 operation(s) for files.
  name: Dovetailapp Files API
  phrasing_intents:
  - id: postV1Files
    intent: Upload a file for embedding
    question: How do I upload a file to attach to a doc or data entry?
  - id: getV1FilesByFileId
    intent: Check a file's processing status
    question: Has my uploaded file finished processing?
  - id: getV1FilesByFileIdDownload
    intent: Get a download URL for a file
    question: How do I download the content of an uploaded file?
  phrasing_ops: 3
  slug: dovetailapp-files-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The FilesV2 API from Dovetailapp — 4 operation(s) for filesv2.
  name: Dovetailapp Files V2 API
  phrasing_intents:
  - id: postV2FilesLargeUpload
    intent: Start a large file upload
    question: How do I upload a file larger than 5 GB?
  - id: postV2FilesUpload
    intent: Start a single-PUT file upload
    question: How do I upload a file up to 5 GB in one request?
  - id: postV2FilesByFileIdLargeUploadComplete
    intent: Finalize a large file upload
    question: How do I finish a multipart upload once all parts are uploaded?
  - id: postV2FilesByFileIdUploadComplete
    intent: Finalize a single-PUT file upload
    question: How do I confirm a single-PUT upload succeeded?
  phrasing_ops: 4
  slug: dovetailapp-filesv2-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Folders API from Dovetailapp — 3 operation(s) for folders.
  name: Dovetailapp Folders API
  phrasing_intents:
  - id: getV1Folders
    intent: List folders in the workspace
    question: What folders exist in my workspace?
  - id: postV1Folders
    intent: Create a folder
    question: How do I create a folder to organize my projects?
  - id: getV1FoldersByFolderId
    intent: Get a folder's details
    question: What is the parent folder of a given folder?
  - id: patchV1FoldersByFolderId
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: deleteV1FoldersByFolderId
    intent: Delete a folder
    question: How do I delete a folder and move it to the trash?
  - id: getV1FoldersByFolderIdContents
    intent: List what's inside a folder
    question: What projects, docs and folders are inside a given folder?
  phrasing_ops: 6
  slug: dovetailapp-folders-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Highlights API from Dovetailapp — 3 operation(s) for highlights.
  name: Dovetailapp Highlights API
  phrasing_intents:
  - id: getV1Highlights
    intent: List highlights across the workspace
    question: How do I pull all highlights from my Dovetail workspace?
  - id: postV1Highlights
    intent: Highlight a passage in a transcript
    question: How do I mark a passage in an audio or video transcript as a highlight?
  - id: getV1HighlightsByHighlightId
    intent: Get one highlight
    question: What text and time range does a specific highlight contain?
  - id: postV1HighlightsByHighlightIdTags
    intent: Tag a highlight
    question: How do I label an existing highlight with a tag?
  phrasing_ops: 4
  slug: dovetailapp-highlights-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The InsightComments API from Dovetailapp — 4 operation(s) for insightcomments.
  name: Dovetailapp Insight Comments API
  phrasing_intents:
  - id: getV1InsightsByInsightIdComments
    intent: List comments on an insight
    question: What comments have been left on an insight?
  - id: postV1InsightsByInsightIdComments
    intent: Comment on an insight
    question: How do I leave a comment on an insight?
  - id: postV1InsightsByInsightIdCommentsResolve
    intent: Resolve an insight comment thread
    question: How do I mark an insight comment thread as resolved?
  - id: postV1InsightsByInsightIdCommentsUnresolve
    intent: Unresolve an insight comment thread
    question: How do I reopen a resolved comment thread on an insight?
  - id: getV1InsightsByInsightIdCommentsByCommentId
    intent: Get an insight comment
    question: What did a specific comment on an insight say?
  - id: patchV1InsightsByInsightIdCommentsByCommentId
    intent: Update an insight comment
    question: How do I edit a comment I left on an insight?
  - id: deleteV1InsightsByInsightIdCommentsByCommentId
    intent: Delete an insight comment
    question: How do I delete a comment on an insight?
  phrasing_ops: 7
  slug: dovetailapp-insightcomments-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Insights API from Dovetailapp — 5 operation(s) for insights.
  name: Dovetailapp Insights API
  phrasing_intents:
  - id: getV1Insights
    intent: List research insights (deprecated)
    question: How do I list the research insights I've written in Dovetail?
  - id: postV1Insights
    intent: Create a research insight (deprecated)
    question: How do I create a new research insight through the API?
  - id: postV1InsightsImportFile
    intent: Import a file as an insight (deprecated)
    question: How do I import a PDF or video as a research insight?
  - id: getV1InsightsUserByUserId
    intent: List insights owned by a user (deprecated)
    question: Which insights were created by a specific user?
  - id: getV1InsightsByInsightId
    intent: Get a research insight (deprecated)
    question: How do I fetch one research insight by its ID?
  - id: deleteV1InsightsByInsightId
    intent: Delete a research insight (deprecated)
    question: How do I delete a research insight?
  - id: patchV1InsightsByInsightId
    intent: Update a research insight (deprecated)
    question: How do I rename a research insight?
  - id: getV1InsightsByInsightIdExportByType
    intent: Export an insight's content (deprecated)
    question: How do I get the actual text of a research insight?
  phrasing_ops: 8
  slug: dovetailapp-insights-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Notes API from Dovetailapp — 4 operation(s) for notes.
  name: Dovetailapp Notes API
  phrasing_intents:
  - id: getV1Notes
    intent: List research notes
    question: Which interview transcripts and survey responses are in my workspace?
  - id: postV1Notes
    intent: Create a research note
    question: How do I add a new interview transcript as a note?
  - id: postV1NotesImportFile
    intent: Import a file into a note
    question: How do I import a video file into a note?
  - id: getV1NotesByNoteId
    intent: Get a research note
    question: What project, folder and custom fields belong to one note?
  - id: patchV1NotesByNoteId
    intent: Update a research note
    question: Can I rename a research note or change its custom fields?
  - id: deleteV1NotesByNoteId
    intent: Delete a research note
    question: How do I delete a research note?
  - id: getV1NotesByNoteIdExportByType
    intent: Export a research note's content
    question: How do I get the full text of a research note?
  phrasing_ops: 7
  slug: dovetailapp-notes-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Projects API from Dovetailapp — 8 operation(s) for projects.
  name: Dovetailapp Projects API
  phrasing_intents:
  - id: getV1Projects
    intent: List research projects
    question: Which research projects exist in my workspace?
  - id: postV1Projects
    intent: Create a research project
    question: How do I create a new research project?
  - id: getV1ProjectsTemplates
    intent: List project templates
    question: What project templates are available to reuse?
  - id: getV1ProjectsByProjectId
    intent: Get a research project
    question: What are the details of one project?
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
    intent: Add an insight to a project's context
    question: How do I add an insight doc to a project's AI context?
  phrasing_ops: 12
  slug: dovetailapp-projects-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Search API from Dovetailapp — 1 operation(s) for search.
  name: Dovetailapp Search API
  phrasing_intents:
  - id: postV1Search
    intent: Search highlights, notes and insights
    question: How do I find a quote in a transcript that matches a keyword?
  phrasing_ops: 1
  slug: dovetailapp-search-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The SearchV2 API from Dovetailapp — 1 operation(s) for searchv2.
  name: Dovetailapp Search V2 API
  phrasing_intents:
  - id: postV2Search
    intent: Search the whole workspace
    question: How do I search all of my workspace for a word?
  phrasing_ops: 1
  slug: dovetailapp-searchv2-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Summarize API from Dovetailapp — 1 operation(s) for summarize.
  name: Dovetailapp Summarize API
  phrasing_intents:
  - id: postV1Summarize
    intent: Summarize highlights, notes, insights or themes
    question: Can I get a summary of several highlights or insights together?
  phrasing_ops: 1
  slug: dovetailapp-summarize-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Tags API from Dovetailapp — 3 operation(s) for tags.
  name: Dovetailapp Tags API
  phrasing_intents:
  - id: getV1Tags
    intent: List tags in the workspace
    question: What tags exist across all my projects?
  - id: postV1Tags
    intent: Create a tag
    question: How do I create a new tag for highlighting quotes?
  - id: getV1TagsBoards
    intent: List tag boards
    question: What tag boards are available in my workspace?
  - id: getV1TagsByTagId
    intent: Get a tag
    question: What scope and project does a particular tag belong to?
  phrasing_ops: 4
  slug: dovetailapp-tags-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Transcripts API from Dovetailapp — 3 operation(s) for transcripts.
  name: Dovetailapp Transcripts API
  phrasing_intents:
  - id: putV1TranscriptsByDataId
    intent: Set a live transcript from a Recall download URL
    question: How do I load a Recall async transcript into a data entry?
  - id: postV1TranscriptsByDataIdAudio
    intent: Attach an audio file to a transcript
    question: How do I sync audio playback with a transcript?
  - id: postV1TranscriptsByDataIdUtterance
    intent: Add a finalised utterance to a transcript
    question: How do I add a finished utterance to a transcript?
  phrasing_ops: 3
  slug: dovetailapp-transcripts-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Users API from Dovetailapp — 2 operation(s) for users.
  name: Dovetailapp Users API
  phrasing_intents:
  - id: getV1Users
    intent: List workspace members
    question: Who are the people on my Dovetail workspace?
  - id: getV1UsersByUserId
    intent: Get a workspace member
    question: What role and admin status does a specific workspace member have?
  phrasing_ops: 2
  slug: dovetailapp-users-api
- baseURL: https://dovetail.com/api
  baseurl_source: declared
  description: The Workspace API from Dovetailapp — 2 operation(s) for workspace.
  name: Dovetailapp Workspace API
  phrasing_intents:
  - id: getV1WorkspaceContext
    intent: Get the workspace's AI context
    question: Which insight docs are currently in my workspace's AI context?
  - id: postV1WorkspaceContextDocs
    intent: Add an insight doc to the workspace context
    question: How do I add an insight doc to my workspace's AI context?
  phrasing_ops: 2
  slug: dovetailapp-workspace-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/dovetailapp/capabilities/dovetailapp-capability-edges.yml
  title: Dovetailapp Business Capability Map
  type: CapabilityMap
  url: capabilities/dovetailapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dovetailapp/agentic-access/dovetailapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dovetailapp-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dovetailapp/rate-limits/dovetailapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dovetailapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dovetailapp/plans/dovetailapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dovetailapp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/rules/dovetailapp-rules.yml
  title: ''
  type: Spectral
  url: rules/dovetailapp-rules.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/vocabulary/dovetailapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dovetailapp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/conventions/dovetailapp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dovetailapp-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dovetailapp/authentication/dovetailapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dovetailapp-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dovetailapp/lifecycle/dovetailapp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dovetailapp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/lifecycle/dovetailapp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dovetailapp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/errors/dovetailapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dovetailapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dovetailapp/conformance/dovetailapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dovetailapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dovetailapp/llms/dovetailapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dovetailapp-llms.txt
- group: other
  href: https://artifacts.apis.io/dovetailapp/a2a/dovetailapp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dovetailapp-a2a.yml
- group: other
  href: https://artifacts.apis.io/dovetailapp/hosts/dovetailapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dovetailapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/dovetailapp/vendors/dovetailapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dovetailapp-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dovetail.com/
- group: operate
  title: ''
  type: Support
  url: https://dovetail.com/help/?contact
- group: start
  title: ''
  type: SignUp
  url: https://dovetail.com/auth/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dovetail.com/help/categories/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dovetail.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dovetail.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://dovetail.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dovetail.com/reference/post_v1-dataset-dataset-id-data
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dovetail.com/help/channels/channel-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dovetail.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dovetail
- group: auth
  href: https://artifacts.apis.io/dovetailapp/security/dovetailapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dovetailapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dovetail.com
- group: other
  href: https://artifacts.apis.io/dovetailapp/compliance/dovetailapp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dovetailapp-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.dovetail.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.dovetail.com/.well-known/skills/index.json
created: '2026-10-24'
description: Dovetail is a Customer Intelligence Platform that helps organizations capture, analyze, and act on customer feedback and data. It offers digital twins, AI agents, and integrations to turn raw signals into structured insights, enabling teams to make data‑driven decisions across product, design, research, and marketing. The platform provides APIs for data ingestion and retrieval, supporting seamless connectivity with existing tools and workflows.
finops:
- has_sources: true
  method: derived
  name: Dovetailapp Finops
  primary_unit: subscription
  service_category: ''
  slug: dovetailapp-finops
  template: false
image: https://dovetail.com/media/General_-_Social_Meta.png
layout: provider
modified: '2026-10-24'
name: Dovetailapp
nav: Providers
network: true
overview: 'Dovetailapp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authentication API, Channels API, Contacts API, and 20 more. Tagged areas include Customer Intelligence, Artificial Intelligence, Data Integration, Feedback Analysis, and Product Research.


  The Dovetailapp catalog on APIs.io includes 1 Spectral governance ruleset.


  Dovetailapp''s developer surface includes authentication, support, signup flow, pricing, changelog, engineering blog, API reference, and 25 more developer resources.'
plans:
- name: Dovetailapp Plans Pricing
  plan_count: 2
  slug: dovetailapp-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Dovetailapp Rate Limits
  slug: dovetailapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Dovetailapp API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: dovetailapp-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.93
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.8
    catalog_earned_first_party: 16.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 44.7
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dovetailapp/dovetailapp-2026-11-03T131002.png
security:
- kind: authentication
  name: Dovetailapp Authentication
  slug: dovetailapp-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dovetailapp Domain Security
  slug: dovetailapp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dovetailapp
tags:
- Customer Intelligence
- Artificial Intelligence
- Data Integration
- Feedback Analysis
- Product Research
website: https://dovetail.com
---
