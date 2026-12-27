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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Microsoft Word Agentic Access
  operation_count: 46
  slug: microsoft-word-agentic-access
  summary_line: 46 operations · 23 acting
api_count: 21
apis:
- description: Server-side document conversion and automation service for SharePoint. Supports batch conversion of Word documents to PDF, XPS, and other formats without user interaction.
  name: Word Automation Services (SharePoint)
  slug: word-automation-services-sharepoint
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for checking in and out files
  name: Microsoft Word Checkout API
  phrasing_intents:
  - id: checkinDriveItem
    intent: Check in a checked-out Word document
    question: How do I check a Word document back in so others can edit it?
  - id: checkoutDriveItem
    intent: Check out a Word document for editing
    question: How do I check out a Word document so I can edit it and others can't?
  phrasing_ops: 2
  slug: microsoft-word-checkout-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing comments and replies
  name: Microsoft Word Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments in a Word document
    question: What comments have been left on a Word document?
  phrasing_ops: 1
  slug: microsoft-word-comments-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for uploading and downloading file content
  name: Microsoft Word Content API
  phrasing_intents:
  - id: downloadContent
    intent: Download the content of a Word document
    question: How do I download the actual file contents of a Word document in OneDrive?
  - id: uploadContent
    intent: Replace a Word document's content
    question: How do I overwrite the contents of a Word document in OneDrive?
  - id: createUploadSession
    intent: Start a resumable upload session for a Word document
    question: How do I upload a large Word document in chunks?
  phrasing_ops: 3
  slug: microsoft-word-content-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing content controls
  name: Microsoft Word Content Controls API
  phrasing_intents:
  - id: listContentControls
    intent: List content controls in a Word document
    question: Which content controls are in a Word document?
  - id: getContentControl
    intent: Get one content control in a Word document
    question: How do I read a single content control in a Word document?
  phrasing_ops: 2
  slug: microsoft-word-content-controls-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing files and folders in OneDrive and SharePoint
  name: Microsoft Word Drive Items API
  phrasing_intents:
  - id: getDriveItem
    intent: Get a Word document's metadata
    question: How do I look up the metadata of a Word document in OneDrive?
  - id: updateDriveItem
    intent: Rename or move a Word document
    question: How do I rename a Word document in OneDrive?
  - id: deleteDriveItem
    intent: Delete a Word document
    question: How do I delete a Word document from OneDrive?
  - id: listChildren
    intent: List the contents of a folder
    question: What files and folders are inside a OneDrive folder?
  - id: createFolder
    intent: Create a folder in a folder
    question: How do I create a new folder inside a OneDrive folder?
  - id: copyDriveItem
    intent: Copy a Word document to a new folder
    question: How do I copy a Word document into another folder?
  - id: moveDriveItem
    intent: Move a Word document to a new folder
    question: How do I move a Word document to a different folder?
  - id: previewDriveItem
    intent: Preview a Word document
    question: How do I get a temporary preview link for a Word document?
  phrasing_ops: 9
  slug: microsoft-word-drive-items-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing headers and footers
  name: Microsoft Word Headers And Footers API
  phrasing_intents:
  - id: listHeaders
    intent: List header parts in a document
    question: Which header parts are in my Word document?
  - id: listFooters
    intent: List footer parts in a document
    question: Which footer parts are in my Word document?
  phrasing_ops: 2
  slug: microsoft-word-headers-and-footers-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing images in documents
  name: Microsoft Word Images API
  phrasing_intents:
  - id: listImages
    intent: List images embedded in a document
    question: Which images are embedded in my Word document?
  - id: addImage
    intent: Add an image to a document
    question: How do I insert an image into a Word document programmatically?
  phrasing_ops: 2
  slug: microsoft-word-images-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing sharing and permissions on drive items
  name: Microsoft Word Permissions API
  phrasing_intents:
  - id: listPermissions
    intent: List sharing permissions on a Word document
    question: Who currently has access to this Word document and what can they do?
  - id: addPermissions
    intent: Share a Word document with people
    question: How do I give a colleague read or write access to a Word document?
  - id: createSharingLink
    intent: Create a sharing link for a Word document
    question: Can I generate a link so anyone can view a Word document?
  phrasing_ops: 3
  slug: microsoft-word-permissions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for searching files and folders
  name: Microsoft Word Search API
  phrasing_intents:
  - id: searchDriveItems
    intent: Search Word documents in OneDrive
    question: How do I find Word documents in my OneDrive by keyword?
  phrasing_ops: 1
  slug: microsoft-word-search-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing document sections
  name: Microsoft Word Sections API
  phrasing_intents:
  - id: listSections
    intent: List the sections of a Word document
    question: How do I get the section breaks in a Word document?
  phrasing_ops: 1
  slug: microsoft-word-sections-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for retrieving file thumbnails
  name: Microsoft Word Thumbnails API
  phrasing_intents:
  - id: listThumbnails
    intent: Get thumbnail previews of a Word document
    question: Can I get thumbnail previews of a Word document in OneDrive?
  phrasing_ops: 1
  slug: microsoft-word-thumbnails-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing file version history
  name: Microsoft Word Versions API
  phrasing_intents:
  - id: listVersions
    intent: List previous versions of a file
    question: How do I see the older versions of a Word document?
  phrasing_ops: 1
  slug: microsoft-word-versions-api
- description: JavaScript API for building Word add-ins and interacting with Word document content.
  name: Word JavaScript API
  slug: word-javascript-api
- description: .NET SDK for programmatically creating and manipulating Word documents using Open XML format.
  name: Office Open XML SDK
  slug: office-open-xml-sdk
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations on the document body content
  name: Microsoft Word Body API
  phrasing_intents:
  - id: getBody
    intent: Get the main body of a Word document
    question: How do I read the main content of a Word document in an add-in?
  - id: insertText
    intent: Insert plain text into a Word document
    question: How do I insert plain text at the start, end or around a range in a Word document?
  - id: insertHtml
    intent: Insert HTML into a Word document
    question: How do I put raw HTML into a Word document from an add-in?
  - id: searchDocument
    intent: Search text in a Word document
    question: How do I find text in a Word document matching a search string?
  phrasing_ops: 4
  slug: microsoft-word-body-api
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations for creating, opening, and managing Word documents
  name: Microsoft Word Documents API
  phrasing_intents:
  - id: createDocument
    intent: Create a blank Word document
    question: How do I create a new blank Word document for an add-in?
  - id: getDocument
    intent: Get a Word document's properties
    question: What are the properties and metadata of a Word document?
  - id: deleteWordDocument
    intent: Delete a Word document
    question: How do I delete a Word document from the processing store?
  - id: saveDocument
    intent: Save a Word document
    question: How do I save a Word document so it persists in the file format?
  - id: convertDocument
    intent: Convert a Word document to another format
    question: How do I convert a Word document to PDF or HTML?
  phrasing_ops: 5
  slug: microsoft-word-documents-api
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations for managing paragraphs in documents
  name: Microsoft Word Paragraphs API
  phrasing_intents:
  - id: listParagraphs
    intent: List paragraphs in a Word document
    question: What paragraphs are in my Word document?
  - id: addParagraph
    intent: Add a paragraph to a Word document
    question: How do I add a new paragraph to a Word document?
  - id: getParagraph
    intent: Get a paragraph in a Word document
    question: How do I read one paragraph from a Word document?
  - id: deleteParagraph
    intent: Delete a paragraph from a Word document
    question: How do I remove a paragraph from a Word document?
  phrasing_ops: 4
  slug: microsoft-word-paragraphs-api
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations for managing document properties
  name: Microsoft Word Properties API
  phrasing_intents:
  - id: getDocumentProperties
    intent: Get a Word document's properties
    question: Who is the author of a Word document?
  - id: updateDocumentProperties
    intent: Update a Word document's properties
    question: How do I change the author name on a Word document?
  phrasing_ops: 2
  slug: microsoft-word-properties-api
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations for managing document styles
  name: Microsoft Word Styles API
  phrasing_intents:
  - id: listStyles
    intent: List the styles in a Word document
    question: What styles are defined in my Word document?
  phrasing_ops: 1
  slug: microsoft-word-styles-api
- baseURL: https://word.officeapps.live.com/api/v1
  baseurl_source: declared
  description: Operations for creating and managing tables
  name: Microsoft Word Tables API
  phrasing_intents:
  - id: listTables
    intent: List tables in a Word document
    question: Which tables are in my Word document?
  - id: insertTable
    intent: Insert a table into a Word document
    question: How do I insert a table into a Word document?
  phrasing_ops: 2
  slug: microsoft-word-tables-api
arazzos:
- description: Create a blank Word document, insert HTML content into its body, and save it.
  name: Microsoft Word Author Document from HTML
  slug: microsoft-word-author-document-workflow
- description: List the documents in a folder and branch to copy the first item or report an empty folder.
  name: Microsoft Word Browse Folder and Copy Document
  slug: microsoft-word-browse-and-copy-workflow
- description: Insert a heading, add a data table, list the resulting paragraphs, and save the document.
  name: Microsoft Word Build Report Body
  slug: microsoft-word-build-report-body-workflow
- description: Lock a Word document for editing, upload revised content, and check it back in with a comment.
  name: Microsoft Word Checkout Edit and Check In Document
  slug: microsoft-word-checkout-edit-checkin-workflow
- description: Create a Word document with the Open XML SDK, add a paragraph and a table, then convert it to PDF.
  name: Microsoft Word Generate Document and Convert to PDF
  slug: microsoft-word-generate-and-convert-pdf-workflow
- description: Read an Open XML document's structure, update its properties, list its paragraphs, and export it to HTML.
  name: Microsoft Word Inspect Document and Export HTML
  slug: microsoft-word-inspect-and-export-html-workflow
- description: Create a project folder, upload a Word document into it, and invite reviewers with edit access.
  name: Microsoft Word Organize Folder and Invite Reviewers
  slug: microsoft-word-organize-and-invite-workflow
- description: Rename a Word document, move it to a new folder, and list its version history.
  name: Microsoft Word Rename Move and Audit Document
  slug: microsoft-word-rename-move-and-audit-workflow
- description: Open a resumable upload session for a large Word document and confirm the stored item afterward.
  name: Microsoft Word Resumable Upload Session
  slug: microsoft-word-resumable-upload-session-workflow
- description: Search OneDrive for a Word document by name, confirm its metadata, and download its content.
  name: Microsoft Word Search and Download Document
  slug: microsoft-word-search-and-download-workflow
- description: Search a document body for text, update the document properties, and save it.
  name: Microsoft Word Search Body and Tag Document
  slug: microsoft-word-search-and-tag-workflow
- description: Upload a Word document to OneDrive, confirm its metadata, and generate an organization sharing link.
  name: Microsoft Word Upload and Share Document
  slug: microsoft-word-upload-and-share-workflow
artifact_total: 112
collections:
- collection_type: postman
  name: Microsoft Graph Word API
  slug: postman-microsoft-word-graph-api
- collection_type: postman
  name: Microsoft Word JavaScript API
  slug: postman-microsoft-word-javascript-api
- collection_type: postman
  name: Microsoft Word Open XML SDK
  slug: postman-microsoft-word-open-xml-sdk
- collection_type: open
  name: Microsoft Graph Word Body API
  slug: open-microsoft-word-body-api
- collection_type: open
  name: Microsoft Graph Word Body Checkout API
  slug: open-microsoft-word-checkout-api
- collection_type: open
  name: Microsoft Graph Word Body Comments API
  slug: open-microsoft-word-comments-api
- collection_type: open
  name: Microsoft Graph Word Body Content API
  slug: open-microsoft-word-content-api
- collection_type: open
  name: Microsoft Graph Word Body Content Controls API
  slug: open-microsoft-word-content-controls-api
- collection_type: open
  name: Microsoft Graph Word Body Documents API
  slug: open-microsoft-word-documents-api
- collection_type: open
  name: Microsoft Graph Word Body Drive Items API
  slug: open-microsoft-word-drive-items-api
- collection_type: open
  name: Microsoft Graph Word Body Headers And Footers API
  slug: open-microsoft-word-headers-and-footers-api
- collection_type: open
  name: Microsoft Graph Word Body Images API
  slug: open-microsoft-word-images-api
- collection_type: open
  name: Microsoft Graph Word Body Paragraphs API
  slug: open-microsoft-word-paragraphs-api
- collection_type: open
  name: Microsoft Graph Word Body Permissions API
  slug: open-microsoft-word-permissions-api
- collection_type: open
  name: Microsoft Graph Word Body Properties API
  slug: open-microsoft-word-properties-api
- collection_type: open
  name: Microsoft Graph Word Body Search API
  slug: open-microsoft-word-search-api
- collection_type: open
  name: Microsoft Graph Word Body Sections API
  slug: open-microsoft-word-sections-api
- collection_type: open
  name: Microsoft Graph Word Body Styles API
  slug: open-microsoft-word-styles-api
- collection_type: open
  name: Microsoft Graph Word Body Tables API
  slug: open-microsoft-word-tables-api
- collection_type: open
  name: Microsoft Graph Word Body Thumbnails API
  slug: open-microsoft-word-thumbnails-api
- collection_type: open
  name: Microsoft Graph Word Body Versions API
  slug: open-microsoft-word-versions-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: design
  href: https://artifacts.apis.io/microsoft-word/rules/microsoft-word-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-word-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/rules/microsoft-word-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-word-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/rules/microsoft-word-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-word-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/json-ld/microsoft-word-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-word-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-word/vocabulary/microsoft-word-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-word-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: other
  href: https://artifacts.apis.io/microsoft-word/hosts/microsoft-word-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-word-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-word/vendors/microsoft-word-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-word-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: commercial
  href: https://artifacts.apis.io/microsoft-word/plans/microsoft-word-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-word-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-word/rate-limits/microsoft-word-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-word-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-word/finops/microsoft-word-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-word-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OfficeDev/Open-XML-SDK/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/OfficeDev/Open-XML-SDK/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/dotnet/Open-XML-SDK/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dotnet/Open-XML-SDK/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dotnet/Open-XML-SDK/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/OfficeDev/Open-XML-SDK/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/microsoft-word/agentic-access/microsoft-word-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-word-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-word/security/microsoft-word-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-word-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-word/security/microsoft-word-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-word-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-word/authentication/microsoft-word-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-word-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-word/scopes/microsoft-word-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-word-scopes.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-word/security/microsoft-word-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-word-trust-center.yml
- group: build
  href: https://artifacts.apis.io/microsoft-word/packages/microsoft-word-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-word-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-word/well-known/microsoft-word-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-word-well-known.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-word/mcp/microsoft-word-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-word-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-word/llms/microsoft-word-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-word-llms.txt
- group: design
  href: https://artifacts.apis.io/microsoft-word/conformance/microsoft-word-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-word-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/errors/microsoft-word-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-word-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/lifecycle/microsoft-word-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-word-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/microsoft-word/sandbox/microsoft-word-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-word-sandbox.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/conventions/microsoft-word-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-word-conventions.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-word/changelog/microsoft-word-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-word-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-word/cli/microsoft-word-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-word-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/data-model/microsoft-word-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-word-data-model.yml
- group: other
  href: https://artifacts.apis.io/microsoft-word/overlays/microsoft-word-graph-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-word-graph-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/microsoft-word/overlays/microsoft-word-javascript-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-word-javascript-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/microsoft-word/overlays/microsoft-word-open-xml-sdk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-word-open-xml-sdk-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-word/overview
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-author-document-workflow.yml
  title: Microsoft Word Author Document from HTML
  type: Arazzo
  url: arazzo/microsoft-word-author-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-browse-and-copy-workflow.yml
  title: Microsoft Word Browse Folder and Copy Document
  type: Arazzo
  url: arazzo/microsoft-word-browse-and-copy-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-build-report-body-workflow.yml
  title: Microsoft Word Build Report Body
  type: Arazzo
  url: arazzo/microsoft-word-build-report-body-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-checkout-edit-checkin-workflow.yml
  title: Microsoft Word Checkout Edit and Check In Document
  type: Arazzo
  url: arazzo/microsoft-word-checkout-edit-checkin-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-generate-and-convert-pdf-workflow.yml
  title: Microsoft Word Generate Document and Convert to PDF
  type: Arazzo
  url: arazzo/microsoft-word-generate-and-convert-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-inspect-and-export-html-workflow.yml
  title: Microsoft Word Inspect Document and Export HTML
  type: Arazzo
  url: arazzo/microsoft-word-inspect-and-export-html-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-organize-and-invite-workflow.yml
  title: Microsoft Word Organize Folder and Invite Reviewers
  type: Arazzo
  url: arazzo/microsoft-word-organize-and-invite-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-rename-move-and-audit-workflow.yml
  title: Microsoft Word Rename Move and Audit Document
  type: Arazzo
  url: arazzo/microsoft-word-rename-move-and-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-resumable-upload-session-workflow.yml
  title: Microsoft Word Resumable Upload Session
  type: Arazzo
  url: arazzo/microsoft-word-resumable-upload-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-search-and-download-workflow.yml
  title: Microsoft Word Search and Download Document
  type: Arazzo
  url: arazzo/microsoft-word-search-and-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-search-and-tag-workflow.yml
  title: Microsoft Word Search Body and Tag Document
  type: Arazzo
  url: arazzo/microsoft-word-search-and-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/arazzo/microsoft-word-upload-and-share-workflow.yml
  title: Microsoft Word Upload and Share Document
  type: Arazzo
  url: arazzo/microsoft-word-upload-and-share-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-word-online-training
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/graph
- group: start
  title: ''
  type: Console
  url: https://developer.microsoft.com/en-us/graph/graph-explorer
- group: start
  title: ''
  type: Signup
  url: https://developer.microsoft.com/en-us/microsoft-365/dev-program
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/
- group: operate
  title: ''
  type: Support
  url: https://developer.microsoft.com/graph/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.office.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/microsoft-graph
- group: other
  title: ''
  type: X
  url: https://twitter.com/MSGraphDev
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Microsoft365Developer
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/browse/?products=ms-graph
- group: design
  href: https://artifacts.apis.io/microsoft-word/rules/microsoft-word-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-word-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-word/vocabulary/microsoft-word-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-word-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/microsoft-word/terms/microsoft-word-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-word-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-word/privacy/microsoft-word-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-word-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-word/eligibility/microsoft-word-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-word-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-word/ai-preferences/microsoft-word-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-word-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-word/data-license/microsoft-word-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-word-data-license.yml
created: '2024'
description: APIs for Microsoft Word document creation, manipulation, and automation across Microsoft 365 cloud services, Office Add-ins, SharePoint, and Open XML document processing.
examples:
- key_count: 14
  name: Graph Api Drive Item Example
  slug: graph-api-drive-item-example
- key_count: 4
  name: Graph Api Permission Example
  slug: graph-api-permission-example
- key_count: 6
  name: Javascript Api Comment Example
  slug: javascript-api-comment-example
- key_count: 8
  name: Javascript Api Content Control Example
  slug: javascript-api-content-control-example
- key_count: 8
  name: Javascript Api Paragraph Example
  slug: javascript-api-paragraph-example
- key_count: 6
  name: Javascript Api Table Example
  slug: javascript-api-table-example
- key_count: 14
  name: Open Xml Sdk Document Properties Example
  slug: open-xml-sdk-document-properties-example
features:
- description: Programmatically create Word documents from templates or scratch using REST APIs or JavaScript.
  name: Document Creation
- description: Convert Word documents to PDF, HTML, and other formats using server-side automation services.
  name: Document Conversion
- description: Insert, edit, and format text, paragraphs, tables, images, and content controls in Word documents.
  name: Content Manipulation
- description: Track changes, manage comments, co-authoring sessions, and revision history through APIs.
  name: Collaboration
- description: Mail merge, document assembly, and template-based document generation for enterprise workflows.
  name: Template Processing
- description: Access and manipulate Word documents stored in OneDrive, SharePoint, and Microsoft 365 cloud services.
  name: Cloud Storage Integration
- description: Build custom Word add-ins with JavaScript APIs for task panes, content insertion, and document automation.
  name: Add-In Extensibility
- description: Low-level manipulation of Word document structure using the ECMA-376 Open XML standard.
  name: Open XML Processing
finops:
- has_sources: true
  method: generated
  name: Microsoft Word Finops
  primary_unit: seat-month
  service_category: Productivity / Documents
  slug: microsoft-word-finops
  template: false
image: /assets/icons/microsoft-word.png
integrations:
- description: Store, manage, and collaborate on Word documents through SharePoint document libraries and workflows.
  name: Microsoft SharePoint
- description: Access and sync Word documents via OneDrive cloud storage through Microsoft Graph APIs.
  name: Microsoft OneDrive
- description: Collaborate on Word documents directly within Teams channels and chat conversations.
  name: Microsoft Teams
- description: Automate Word document workflows including creation, conversion, and approval routing with Power Automate flows.
  name: Microsoft Power Automate
- description: AI-powered document creation, editing, and summarization through Copilot agents with add-in actions.
  name: Microsoft Copilot
- description: OAuth 2.0 authentication and authorization for secure API access through Microsoft Identity Platform.
  name: Azure Active Directory
json_schemas:
- name: DriveItem
  property_count: 15
  slug: graph-api-drive-item
- name: Permission
  property_count: 4
  slug: graph-api-permission
- name: Comment
  property_count: 6
  slug: javascript-api-comment
- name: ContentControl
  property_count: 8
  slug: javascript-api-content-control
- name: Paragraph
  property_count: 8
  slug: javascript-api-paragraph
- name: Table
  property_count: 6
  slug: javascript-api-table
- name: OpenXmlDocumentProperties
  property_count: 14
  slug: open-xml-sdk-document-properties
json_structures:
- name: Graph Api Drive Item Structure
  property_count: 10
  slug: graph-api-drive-item-structure
- name: Graph Api Permission Structure
  property_count: 3
  slug: graph-api-permission-structure
- name: Javascript Api Comment Structure
  property_count: 6
  slug: javascript-api-comment-structure
- name: Javascript Api Content Control Structure
  property_count: 8
  slug: javascript-api-content-control-structure
- name: Javascript Api Paragraph Structure
  property_count: 8
  slug: javascript-api-paragraph-structure
- name: Javascript Api Table Structure
  property_count: 6
  slug: javascript-api-table-structure
- name: Open Xml Sdk Document Properties Structure
  property_count: 14
  slug: open-xml-sdk-document-properties-structure
jsonld:
- class_count: 65
  name: Microsoft Word Context
  property_count: 123
  slug: microsoft-word-context
- class_count: 11
  name: Microsoft Word Graph Api Context
  property_count: 16
  slug: microsoft-word-graph-api-context
- class_count: 10
  name: Microsoft Word Javascript Api Context
  property_count: 27
  slug: microsoft-word-javascript-api-context
- class_count: 4
  name: Microsoft Word Open Xml Sdk Context
  property_count: 23
  slug: microsoft-word-open-xml-sdk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.svc.cloud.microsoft over HTTP; 3 tools listed.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-06-20'
name: Microsoft Word
nav: Providers
network: true
overview: 'Microsoft Word is listed with 21 APIs on the [APIs.io](https://apis.io/) network, including Checkout API, Comments API, Content API, and 18 more. Tagged areas include Documents, Microsoft 365, Office, Productivity, and Word Processing.


  The Microsoft Word catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Word''s developer surface includes getting-started guide, documentation, authentication, sandbox, changelog, CLI, developer portal, and 73 more developer resources.'
plans:
- name: Microsoft Word Plans Pricing
  plan_count: 7
  slug: microsoft-word-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Microsoft Word Rate Limits
  slug: microsoft-word-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Word — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-word-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Microsoft Word API Rules
  rule_count: 72
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 8
  slug: microsoft-word-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Microsoft Word API Rules
  rule_count: 41
  severity_counts:
    error: 18
    hint: 0
    info: 4
    warn: 19
  slug: microsoft-word-spectral-rules
scopes:
- name: Microsoft Word Scopes
  scope_count: 8
  slug: microsoft-word-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: base
      contribution: 4.33
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.37
  coverage:
    artifact_dirs: 45
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 38.6
    developer_ergonomics: 89.5
    discoverability: 65.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 21
      marker_coverage: 100.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/microsoft-word/microsoft-word-2026-08-07T172841.png
security:
- kind: authentication
  name: Microsoft Word Authentication
  slug: microsoft-word-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Word Domain Security
  slug: microsoft-word-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Word Vulnerability Disclosure
  slug: microsoft-word-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Word Trust Center
  slug: microsoft-word-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, FedRAMP, FIPS 140-2, HIPAA
slug: microsoft-word
tags:
- Documents
- Microsoft 365
- Office
- Productivity
- Word Processing
use_cases:
- description: Generate standardized reports from data sources using templates and API-driven document creation.
  name: Automated Report Generation
- description: Assemble legal documents by merging clauses, terms, and client data into Word templates.
  name: Contract and Legal Document Assembly
- description: Automate review cycles with tracked changes, comments, and approval workflows via APIs.
  name: Document Review Workflows
- description: Process large volumes of Word documents for format conversion, content extraction, or metadata updates.
  name: Bulk Document Processing
- description: Build task pane add-ins that connect Word to CRM, ERP, or other business systems for data insertion.
  name: Custom Business Add-Ins
- description: Ensure regulatory compliance by automating document formatting, metadata tagging, and archiving.
  name: Compliance Document Management
website: https://www.microsoft.com/
---
