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
    error_semantics: verified
    event_surface_described: verified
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
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 0
  name: Affinda Agentic Access
  operation_count: 141
  slug: affinda-agentic-access
  summary_line: 141 operations · 81 acting
api_count: 5
apis:
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Upload documents (PDF, images, DOCX, XLSX, TXT, HTML) and Affinda returns structured JSON extraction with confidence scores, bounding boxes, and OCR text. Supports invoices, resumes, receipts, contrac
  name: Affinda Documents API
  phrasing_intents:
  - id: getAllDocuments
    intent: List my parsed documents
    question: Which documents have I uploaded for parsing?
  - id: createDocument
    intent: Upload a document for parsing
    question: How do I upload a PDF so Affinda extracts its data?
  - id: getDocument
    intent: Get a parsed document's results
    question: What data did Affinda extract from a document I uploaded?
  - id: updateDocument
    intent: Rename, move or expire a parsed document
    question: Can I change the expiry time of a document?
  - id: deleteDocument
    intent: Delete a parsed document
    question: How do I remove a document from my account?
  - id: getRedactedDocument
    intent: Download a redacted copy of a document
    question: Can I get a redacted version of a document without changing the original?
  phrasing_ops: 6
  slug: affinda-documents-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Manage document type definitions — the model configuration governing how a specific document category (invoice, resume, custom contract) is parsed. Each document type exposes a JSON Schema and optiona
  name: Affinda Document Types API
  phrasing_intents:
  - id: getDocumentTypes
    intent: List document types
    question: Which document types can I extract fields from?
  - id: createDocumentType
    intent: Create a document type
    question: How do I define a new document type for my organization?
  - id: getDocumentType
    intent: Get a document type
    question: What fields does a specific document type extract?
  - id: updateDocumentType
    intent: Update a document type
    question: Can I rename an existing document type?
  - id: deleteDocumentType
    intent: Delete a document type
    question: How do I remove a document type I no longer use?
  - id: jsonSchemaFromDocumentType
    intent: Generate a JSON schema from a document type
    question: Can I turn a document type into a JSON schema?
  - id: pydanticModelsFromDocumentType
    intent: Generate Pydantic models from a document type
    question: Can I generate Python Pydantic models from a document type?
  phrasing_ops: 7
  slug: affinda-document-types-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Workspaces group together related collections, documents, members, and webhook subscriptions. Workspace identifiers scope every document upload, listing, and webhook delivery. Includes per-workspace u
  name: Affinda Workspaces API
  phrasing_intents:
  - id: getAllWorkspaces
    intent: List my workspaces
    question: Which workspaces do I have access to in Affinda?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for a document type?
  - id: getWorkspace
    intent: Get a workspace
    question: What document types and ingest settings does a workspace have?
  - id: updateWorkspace
    intent: Update a workspace
    question: How do I change the visibility of an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  - id: getUsageByWorkspace
    intent: Get a workspace's credit usage
    question: How many credits has a workspace used this month?
  - id: getAllWorkspaceMemberships
    intent: List workspace memberships
    question: Who has access to my workspaces?
  - id: createWorkspaceMembership
    intent: Add a user to a workspace
    question: How do I invite a colleague to a workspace?
  phrasing_ops: 10
  slug: affinda-workspaces-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Manage the top-level organization account — read and update organization details. Organizations contain users, billing, document types, and workspaces. Per-user limit of 3 API keys.
  name: Affinda Organizations API
  phrasing_intents:
  - id: getAllOrganizations
    intent: List all organizations
    question: Which organizations are in my Affinda account?
  - id: getOrganization
    intent: Get an organization's details
    question: What details are stored for one organization?
  phrasing_ops: 2
  slug: affinda-organizations-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  conformant_ops: 1
  description: Manage custom mapping data sources — master-data lists used to match raw extracted values (vendor names, SKUs, categories) to known canonical entities. Upload values via the API and reference the data
  name: Affinda Data Sources API
  phrasing_intents:
  - id: createMappingDataSource
    intent: Create a custom mapping data source
    question: How do I create a custom mapping data source for my schema?
  - id: listMappingDataSources
    intent: List custom mapping data sources
    question: Which custom mapping data sources exist for my organization?
  - id: getMappingDataSource
    intent: Get a custom mapping data source
    question: What schema and values does a specific mapping data source contain?
  - id: deleteMappingDataSource
    intent: Delete a custom mapping data source
    question: How do I remove a custom mapping data source I no longer use?
  - id: listMappingDataSourceValues
    intent: List values in a mapping data source
    question: What values are in a custom mapping data source?
  - id: replaceMappingDataSourceValues
    intent: Replace all values in a mapping data source
    question: How do I overwrite every value in a mapping data source at once?
  - id: addMappingDataSourceValue
    intent: Add a value to a mapping data source
    question: How do I add a single new value to a custom mapping data source?
  - id: getMappingDataSourceValue
    intent: Get a value in a mapping data source
    question: What is stored for a specific value in a mapping data source?
  phrasing_ops: 10
  slug: affinda-data-sources-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Manually create, update, and delete annotations on uploaded documents. Annotations are the field-level extraction objects (value, confidence, bounding box, parent field) and provide the surface for hu
  name: Affinda Annotations API
  phrasing_intents:
  - id: getAllAnnotations
    intent: List annotations on a document
    question: Which annotations have been added to a specific document?
  - id: createAnnotation
    intent: Add an annotation to a document
    question: How do I add an annotation to a document at a specific page?
  - id: getAnnotation
    intent: Get one annotation
    question: What data is stored in a specific annotation?
  - id: updateAnnotation
    intent: Update an annotation's data
    question: Can I change the parsed value of an existing annotation?
  - id: deleteAnnotation
    intent: Delete an annotation
    question: How do I remove an annotation from a document?
  - id: batchCreateAnnotations
    intent: Create a batch of annotations
    question: How do I annotate several text extracts at once?
  - id: batchUpdateAnnotations
    intent: Update a batch of annotations
    question: Can I edit many annotations in a single request?
  - id: batchDeleteAnnotations
    intent: Delete a batch of annotations
    question: How do I remove several annotations at once?
  phrasing_ops: 8
  slug: affinda-annotations-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Track the status and findings of validation rules attached to parsed documents. Validation results record passes, failures, and remediation context for field-level rules and inform the embeddable vali
  name: Affinda Validation Results API
  phrasing_intents:
  - id: getAllValidationResults
    intent: List validation results for a document
    question: Which validation rules failed on a particular document?
  - id: createValidationResult
    intent: Record a validation result for a document
    question: How do I record that a validation rule passed or failed on a document?
  - id: getValidationResult
    intent: Get one validation result
    question: What annotations and message does a specific validation result have?
  - id: updateValidationResult
    intent: Update a validation result
    question: Can I change the message on an existing validation result?
  - id: deleteValidationResult
    intent: Delete a validation result
    question: Can I remove a validation result I recorded by mistake?
  - id: batchCreateValidationResults
    intent: Bulk upload validation results
    question: How do I upload many validation results in one request?
  - id: batchDeleteValidationResults
    intent: Delete many validation results at once
    question: Can I remove several validation results in one request?
  phrasing_ops: 7
  slug: affinda-validation-results-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Tag management for parsed documents. Tags can be arbitrarily attached to documents to support routing, segmentation, search filters, and downstream workflow triggers. Supports batch-add and batch-remo
  name: Affinda Tags API
  phrasing_intents:
  - id: getAllTags
    intent: List document tags
    question: What tags have I created for grouping documents?
  - id: createTag
    intent: Create a document tag
    question: How do I create a new tag to group documents?
  - id: getTag
    intent: Get a document tag
    question: What is the name of a specific tag?
  - id: updateTag
    intent: Rename or move a document tag
    question: Can I rename an existing tag?
  - id: deleteTag
    intent: Delete a document tag
    question: How do I delete a tag I no longer use?
  - id: batchAddTag
    intent: Tag several documents at once
    question: How do I tag a batch of documents with the same tag?
  - id: batchRemoveTag
    intent: Untag several documents at once
    question: How do I remove a tag from many documents in one call?
  phrasing_ops: 7
  slug: affinda-tags-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Retrieve daily credits consumption for the organization across all workspaces and document types. Used for billing reconciliation, budget tracking, and FinOps reporting.
  name: Affinda Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get daily credit usage for an organization
    question: How many credits has my organization used each day?
  phrasing_ops: 1
  slug: affinda-usage-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Resthook-style webhook subscriptions for document parsing events. Create a subscription, receive a probe payload, and call the activation endpoint to confirm the receiver. Affinda delivers events such
  name: Affinda Webhooks API
  phrasing_intents:
  - id: getAllResthookSubscriptions
    intent: List my resthook subscriptions
    question: Which webhook subscriptions have I set up?
  - id: createResthookSubscription
    intent: Subscribe a URL to an event
    question: How do I get notified by webhook when a document is processed?
  - id: getResthookSubscription
    intent: Get a resthook subscription
    question: What event and URL does a given webhook subscription use?
  - id: updateResthookSubscription
    intent: Change a resthook subscription
    question: Can I change the event a webhook subscription listens for?
  - id: deleteResthookSubscription
    intent: Delete a resthook subscription
    question: How do I stop a webhook subscription?
  - id: activateResthookSubscription
    intent: Confirm a webhook subscription
    question: How do I confirm a webhook subscription after receiving the secret?
  phrasing_ops: 6
  slug: affinda-webhooks-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Resume search, job description search, and matching across parsed-document indexes. Score candidates against a job description (or vice versa), retrieve match details, configure search and embed param
  name: Affinda Search and Match API
  phrasing_intents:
  - id: createDocumentFromData
    intent: Create a resume or job description from data
    question: How do I create a resume or job description without uploading a file?
  - id: updateDocumentData
    intent: Update a resume or job description's data
    question: Can I change the data of a resume or job description I already created?
  - id: listOccupationGroups
    intent: List searchable occupation groups
    question: Which occupation groups can I search through?
  - id: createResumeSearch
    intent: Match resumes against a job description
    question: How do I find candidates who match a parsed job description?
  - id: getResumeSearchDetail
    intent: Get detailed resume match scores
    question: Which resume criteria does a candidate match or miss?
  - id: getResumeSearchConfig
    intent: Get the resume search tool config
    question: What fields and weights does my resume search tool use?
  - id: updateResumeSearchConfig
    intent: Change the resume search tool config
    question: Can I change which fields the resume search tool displays?
  - id: createResumeSearchEmbedUrl
    intent: Create a URL to embed the resume search tool
    question: How do I embed the resume search tool on my website?
  phrasing_ops: 24
  slug: affinda-search-match-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Hidden endpoints not intended for public use. These endpoints include Splitting, Extractor, Organization, and Workspace Memberships & Usage functionality.
  name: Affinda Add x-hidden to endpoints API
  phrasing_intents:
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: updateOrganization
    intent: Update an organization's details
    question: How do I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getAllOrganizationMemberships
    intent: List organization memberships
    question: Who are the members of my organization?
  - id: getOrganizationMembership
    intent: Get an organization membership
    question: What role does a specific member hold in my organization?
  - id: updateOrganizationMembership
    intent: Change a member's role in an organization
    question: How do I promote a member to admin in my organization?
  - id: deleteOrganizationMembership
    intent: Remove a member from an organization
    question: How do I remove a member from my organization?
  phrasing_ops: 7
  slug: affinda-add-x-hidden-to-endpoints-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: Deprecated endpoints that are maintained for backward compatibility. These endpoints include Data Point, Collection, and Users functionality that has been superseded by newer APIs.
  name: Affinda Deprecated End Points API
  phrasing_intents:
  - id: getAllCollections
    intent: List document collections
    question: Which document collections exist in my workspace?
  - id: createCollection
    intent: Create a document collection
    question: How do I create a new collection to store extracted fields?
  - id: getCollection
    intent: Get a document collection
    question: What fields and settings does a particular collection have?
  - id: updateCollection
    intent: Update a document collection
    question: Can I change the date format preference of an existing collection?
  - id: deleteCollection
    intent: Delete a document collection
    question: How do I delete a collection I no longer use?
  - id: createDataFieldForCollection
    intent: Add a field and data point to a collection
    question: How do I add a new field to a collection along with a data point?
  - id: getDataFieldForCollection
    intent: Get a collection field linked to a data point
    question: What field is a given data point linked to in a collection?
  - id: updateDataFieldForCollection
    intent: Update a collection field linked to a data point
    question: Can I make a collection field mandatory or change its label?
  phrasing_ops: 31
  slug: affinda-deprecated-end-points-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: The Document API - Extractor API from Affinda — 2 operation(s) for document api - extractor.
  name: Affinda Document API - Extractor API
  phrasing_intents:
  - id: getAllExtractors
    intent: List document extractors
    question: Which custom and off-the-shelf extractors do I have?
  - id: createExtractor
    intent: Create a custom extractor
    question: How do I build a custom extractor for a document type?
  - id: getExtractor
    intent: Get a document extractor
    question: What fields does a particular extractor return?
  - id: updateExtractor
    intent: Update a document extractor
    question: Can I rename an existing extractor?
  - id: deleteExtractor
    intent: Delete a document extractor
    question: How do I remove an extractor I no longer use?
  phrasing_ops: 5
  slug: affinda-document-api-extractor-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: The Document API - Splitting API from Affinda — 3 operation(s) for document api - splitting.
  name: Affinda Document API - Splitting API
  phrasing_intents:
  - id: getAllDocumentSplitters
    intent: List document splitting rules
    question: Which document splitting rules are available to me?
  - id: getDocumentSplitter
    intent: Get one document splitting rule
    question: How do I view the settings of a single document splitter?
  - id: editDocumentPages
    intent: Split, merge, rotate or delete document pages
    question: How do I split a multi-page document into several documents?
  phrasing_ops: 3
  slug: affinda-document-api-splitting-api
- baseURL_template: https://{region}.affinda.com
  baseurl_source: spec_template
  description: The Organization API - Invitation API from Affinda — 3 operation(s) for organization api - invitation.
  name: Affinda Organization API - Invitation API
  phrasing_intents:
  - id: getAllInvitations
    intent: List organization invitations
    question: Which organization invitations have I sent or received?
  - id: createInvitation
    intent: Invite someone to an organization
    question: How do I invite a new person to my organization?
  - id: getInvitation
    intent: Get an organization invitation
    question: What are the details of a specific organization invitation?
  - id: updateInvitation
    intent: Change an organization invitation
    question: Can I change the role on an invitation I already sent?
  - id: deleteInvitation
    intent: Delete an organization invitation
    question: How do I withdraw an invitation I sent?
  - id: getInvitationByToken
    intent: View an organization invitation by token
    question: Can someone who hasn't logged in view an organization invitation?
  - id: respondToInvitation
    intent: Accept or decline an organization invitation
    question: How do I accept or decline an organization invitation?
  phrasing_ops: 7
  slug: affinda-organization-api-invitation-api
arazzos:
- description: Create a workspace and collection, then add a custom data field plus data point to the collection.
  name: Affinda Add a Data Field to a Collection
  slug: affinda-add-collection-data-field-workflow
- description: Create a workspace in an organization and add a user to it as a member.
  name: Affinda Add a Member to a Workspace
  slug: affinda-add-workspace-member-workflow
- description: Create an organization, create a workspace inside it, then read the organization detail back.
  name: Affinda Bootstrap Organization and Workspace
  slug: affinda-bootstrap-organization-workspace-workflow
- description: Read the resume search config, update its weights, then mint a signed embeddable search URL.
  name: Affinda Configure and Embed Resume Search
  slug: affinda-configure-resume-search-embed-workflow
- description: Create an enum-style data point on an extractor and replace its full set of choices.
  name: Affinda Create Enum Data Point and Populate Choices
  slug: affinda-create-data-point-with-choices-workflow
- description: Create a mapping data source, add a value to it, then list its values.
  name: Affinda Create Mapping Data Source and Add a Value
  slug: affinda-create-data-source-and-add-value-workflow
- description: Create a resume document directly from structured data, wait for it, then add it to a search index.
  name: Affinda Create Document from Data and Index It
  slug: affinda-create-document-from-data-and-index-workflow
- description: Create a custom extractor in an organization and add a custom data point to it.
  name: Affinda Create Extractor with a Data Point
  slug: affinda-create-extractor-with-data-point-workflow
- description: Create a Search & Match index, add a document to it, then list the index's documents.
  name: Affinda Create Search Index and Add a Document
  slug: affinda-create-index-and-add-document-workflow
- description: Create a tag in a workspace and batch-apply it to a set of documents.
  name: Affinda Create a Tag and Apply It to Documents
  slug: affinda-create-tag-and-tag-documents-workflow
- description: Create a document type in an organization, then generate a JSON schema and Pydantic models from it.
  name: Affinda Create Document Type and Generate JSON Schema
  slug: affinda-document-type-to-json-schema-workflow
- description: Locate a document by its custom identifier, then move it into a different collection.
  name: Affinda Find a Document and Move It to Another Collection
  slug: affinda-find-and-move-document-workflow
- description: Create an organization invitation, look it up by token, and accept it on the invitee's behalf.
  name: Affinda Invite Organization Member and Respond
  slug: affinda-invite-member-and-respond-workflow
- description: Run a job description search using a resume and fetch the detail for the top matching role.
  name: Affinda Job Description Search and Detail
  slug: affinda-job-description-search-and-detail-workflow
- description: Upload a document, wait for parsing, list its annotations, then batch-correct them.
  name: Affinda Parse and Correct Annotations
  slug: affinda-parse-and-correct-annotations-workflow
- description: Upload a document, wait for parsing, inspect the result, then branch to reject or confirm it.
  name: Affinda Parse and Reject a Document
  slug: affinda-parse-and-reject-document-workflow
- description: Upload a document, wait for parsing, read its annotations, and record a validation result against it.
  name: Affinda Parse and Record a Validation Result
  slug: affinda-parse-and-validate-rule-workflow
- description: Create a workspace, create a collection bound to an extractor, then upload a document into it and parse it.
  name: Affinda Provision Collection and Ingest a Document
  slug: affinda-provision-and-ingest-document-workflow
- description: Create a workspace inside an organization and a collection bound to an extractor within it.
  name: Affinda Provision Workspace and Collection
  slug: affinda-provision-workspace-collection-workflow
- description: Look up a document type, rename it, then regenerate its JSON schema.
  name: Affinda Rename Document Type and Refresh Its Schema
  slug: affinda-rename-document-type-and-refresh-schema-workflow
- description: Run a resume search against an index and fetch the detailed match breakdown for the top result.
  name: Affinda Resume Search and Detail
  slug: affinda-resume-search-and-detail-workflow
- description: Upload a multi-page document, wait for parsing, then split it into separate documents that re-parse.
  name: Affinda Split a Document and Re-parse
  slug: affinda-split-document-and-reparse-workflow
- description: Update the parsed data of a resume document and refresh it in a search index.
  name: Affinda Update Resume Data and Re-index
  slug: affinda-update-resume-data-and-reindex-workflow
- description: Upload a document for parsing, poll until processing completes, then retrieve the parsed data.
  name: Affinda Upload and Parse a Document
  slug: affinda-upload-and-parse-document-workflow
- description: Upload a document by URL, wait for parsing, then confirm it in the validation tool.
  name: Affinda Upload from URL, Parse, and Confirm
  slug: affinda-upload-from-url-and-validate-workflow
- description: Create a resthook subscription for an event and activate it with the received secret.
  name: Affinda Subscribe and Activate a Webhook
  slug: affinda-webhook-subscribe-and-activate-workflow
- description: List an organization's workspaces, then pull a daily credit-consumption report scoped to the first workspace.
  name: Affinda Workspace Usage Report
  slug: affinda-workspace-usage-report-workflow
artifact_total: 182
asyncapis:
- description: ''
  name: Affinda Webhooks
  slug: affinda-webhooks
collections:
- collection_type: postman
  name: Affinda Annotations API
  slug: postman-affinda-annotations-api
- collection_type: postman
  name: Affinda Data Sources API
  slug: postman-affinda-data-sources-api
- collection_type: postman
  name: Affinda Document Splitters API
  slug: postman-affinda-document-splitters-api
- collection_type: postman
  name: Affinda Document Types API
  slug: postman-affinda-document-types-api
- collection_type: postman
  name: Affinda Documents API
  slug: postman-affinda-documents-api
- collection_type: postman
  name: Affinda Extractors API
  slug: postman-affinda-extractors-api
- collection_type: postman
  name: Affinda Invitations API
  slug: postman-affinda-invitations-api
- collection_type: postman
  name: Affinda Organizations API
  slug: postman-affinda-organizations-api
- collection_type: postman
  name: Affinda Search and Match API
  slug: postman-affinda-search-match-api
- collection_type: postman
  name: Affinda Tags API
  slug: postman-affinda-tags-api
- collection_type: postman
  name: Affinda Usage API
  slug: postman-affinda-usage-api
- collection_type: postman
  name: Affinda Validation Results API
  slug: postman-affinda-validation-results-api
- collection_type: postman
  name: Affinda Webhooks API
  slug: postman-affinda-webhooks-api
- collection_type: postman
  name: Affinda Workspaces API
  slug: postman-affinda-workspaces-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints API
  slug: open-affinda-add-x-hidden-to-endpoints-api
- collection_type: open
  name: Affinda Add x-hidden to endpoints Annotations API
  slug: open-affinda-annotations-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Data Sources API
  slug: open-affinda-data-sources-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Deprecated End Points API
  slug: open-affinda-deprecated-end-points-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Document API - Extractor API
  slug: open-affinda-document-api-extractor-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Document API - Splitting API
  slug: open-affinda-document-api-splitting-api
- collection_type: open
  name: Affinda Document Splitters API
  slug: open-affinda-document-splitters-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Document Types API
  slug: open-affinda-document-types-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Documents API
  slug: open-affinda-documents-api
- collection_type: open
  name: Affinda Extractors API
  slug: open-affinda-extractors-api
- collection_type: open
  name: Affinda Invitations API
  slug: open-affinda-invitations-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Organization API - Invitation API
  slug: open-affinda-organization-api-invitation-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Organizations API
  slug: open-affinda-organizations-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Search & Match API
  slug: open-affinda-search-match-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Tags API
  slug: open-affinda-tags-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Usage API
  slug: open-affinda-usage-api
- collection_type: open
  name: Affinda API
  slug: open-affinda-v3
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Validation Results API
  slug: open-affinda-validation-results-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Webhooks API
  slug: open-affinda-webhooks-api
- collection_type: open
  name: Affinda Annotations Add x-hidden to endpoints Workspaces API
  slug: open-affinda-workspaces-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.affinda.com/privacy-and-data-protection-policy
- group: design
  href: https://artifacts.apis.io/affinda/rules/affinda-rules.yml
  title: ''
  type: Spectral
  url: rules/affinda-rules.yml
- group: design
  href: https://artifacts.apis.io/affinda/rules/affinda-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/affinda-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/affinda/vocabulary/affinda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/affinda-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/affinda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/affinda/asyncapi/affinda-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/affinda-webhooks.yml
- group: design
  href: https://artifacts.apis.io/affinda/data-model/affinda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/affinda-data-model.yml
- group: design
  href: https://artifacts.apis.io/affinda/errors/affinda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/affinda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/affinda/conformance/affinda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affinda-conformance.yml
- group: other
  href: https://artifacts.apis.io/affinda/overlays/affinda-add-x-hidden-to-endpoints-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/affinda-add-x-hidden-to-endpoints-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/affinda/llms/affinda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affinda-llms.txt
- group: other
  href: https://artifacts.apis.io/affinda/a2a/affinda-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/affinda-a2a.yml
- group: agent
  href: https://artifacts.apis.io/affinda/mcp/affinda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/affinda-mcp.yml
- group: agent
  href: https://artifacts.apis.io/affinda/well-known/affinda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affinda-well-known.yml
- group: other
  href: https://artifacts.apis.io/affinda/hosts/affinda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/affinda-hosts.yml
- group: build
  href: https://artifacts.apis.io/affinda/integrations/affinda-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/affinda-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/affinda/vendors/affinda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/affinda-vendors.yml
- group: build
  href: https://artifacts.apis.io/affinda/packages/affinda-packages.yml
  title: ''
  type: Packages
  url: packages/affinda-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.affinda.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.affinda.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.affinda.com/team/
- group: company
  title: ''
  type: Website
  url: https://www.affinda.com/
- group: other
  href: https://artifacts.apis.io/affinda/capabilities/affinda-capability-edges.yml
  title: Affinda Business Capability Map
  type: CapabilityMap
  url: capabilities/affinda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/affinda/agentic-access/affinda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affinda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/affinda/security/affinda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/affinda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/affinda/security/affinda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affinda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/affinda/authentication/affinda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affinda-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/affinda/overview
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-add-collection-data-field-workflow.yml
  title: Affinda Add a Data Field to a Collection
  type: Arazzo
  url: arazzo/affinda-add-collection-data-field-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-add-workspace-member-workflow.yml
  title: Affinda Add a Member to a Workspace
  type: Arazzo
  url: arazzo/affinda-add-workspace-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-bootstrap-organization-workspace-workflow.yml
  title: Affinda Bootstrap Organization and Workspace
  type: Arazzo
  url: arazzo/affinda-bootstrap-organization-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-configure-resume-search-embed-workflow.yml
  title: Affinda Configure and Embed Resume Search
  type: Arazzo
  url: arazzo/affinda-configure-resume-search-embed-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-data-point-with-choices-workflow.yml
  title: Affinda Create Enum Data Point and Populate Choices
  type: Arazzo
  url: arazzo/affinda-create-data-point-with-choices-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-data-source-and-add-value-workflow.yml
  title: Affinda Create Mapping Data Source and Add a Value
  type: Arazzo
  url: arazzo/affinda-create-data-source-and-add-value-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-document-from-data-and-index-workflow.yml
  title: Affinda Create Document from Data and Index It
  type: Arazzo
  url: arazzo/affinda-create-document-from-data-and-index-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-extractor-with-data-point-workflow.yml
  title: Affinda Create Extractor with a Data Point
  type: Arazzo
  url: arazzo/affinda-create-extractor-with-data-point-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-index-and-add-document-workflow.yml
  title: Affinda Create Search Index and Add a Document
  type: Arazzo
  url: arazzo/affinda-create-index-and-add-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-create-tag-and-tag-documents-workflow.yml
  title: Affinda Create a Tag and Apply It to Documents
  type: Arazzo
  url: arazzo/affinda-create-tag-and-tag-documents-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-document-type-to-json-schema-workflow.yml
  title: Affinda Create Document Type and Generate JSON Schema
  type: Arazzo
  url: arazzo/affinda-document-type-to-json-schema-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-find-and-move-document-workflow.yml
  title: Affinda Find a Document and Move It to Another Collection
  type: Arazzo
  url: arazzo/affinda-find-and-move-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-invite-member-and-respond-workflow.yml
  title: Affinda Invite Organization Member and Respond
  type: Arazzo
  url: arazzo/affinda-invite-member-and-respond-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-job-description-search-and-detail-workflow.yml
  title: Affinda Job Description Search and Detail
  type: Arazzo
  url: arazzo/affinda-job-description-search-and-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-parse-and-correct-annotations-workflow.yml
  title: Affinda Parse and Correct Annotations
  type: Arazzo
  url: arazzo/affinda-parse-and-correct-annotations-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-parse-and-reject-document-workflow.yml
  title: Affinda Parse and Reject a Document
  type: Arazzo
  url: arazzo/affinda-parse-and-reject-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-parse-and-validate-rule-workflow.yml
  title: Affinda Parse and Record a Validation Result
  type: Arazzo
  url: arazzo/affinda-parse-and-validate-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-provision-and-ingest-document-workflow.yml
  title: Affinda Provision Collection and Ingest a Document
  type: Arazzo
  url: arazzo/affinda-provision-and-ingest-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-provision-workspace-collection-workflow.yml
  title: Affinda Provision Workspace and Collection
  type: Arazzo
  url: arazzo/affinda-provision-workspace-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-rename-document-type-and-refresh-schema-workflow.yml
  title: Affinda Rename Document Type and Refresh Its Schema
  type: Arazzo
  url: arazzo/affinda-rename-document-type-and-refresh-schema-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-resume-search-and-detail-workflow.yml
  title: Affinda Resume Search and Detail
  type: Arazzo
  url: arazzo/affinda-resume-search-and-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-split-document-and-reparse-workflow.yml
  title: Affinda Split a Document and Re-parse
  type: Arazzo
  url: arazzo/affinda-split-document-and-reparse-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-update-resume-data-and-reindex-workflow.yml
  title: Affinda Update Resume Data and Re-index
  type: Arazzo
  url: arazzo/affinda-update-resume-data-and-reindex-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-upload-and-parse-document-workflow.yml
  title: Affinda Upload and Parse a Document
  type: Arazzo
  url: arazzo/affinda-upload-and-parse-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-upload-from-url-and-validate-workflow.yml
  title: Affinda Upload from URL, Parse, and Confirm
  type: Arazzo
  url: arazzo/affinda-upload-from-url-and-validate-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-webhook-subscribe-and-activate-workflow.yml
  title: Affinda Subscribe and Activate a Webhook
  type: Arazzo
  url: arazzo/affinda-webhook-subscribe-and-activate-workflow.yml
- group: design
  href: https://artifacts.apis.io/affinda/arazzo/affinda-workspace-usage-report-workflow.yml
  title: Affinda Workspace Usage Report
  type: Arazzo
  url: arazzo/affinda-workspace-usage-report-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.affinda.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.affinda.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.affinda.com/reference/getting-started
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.affinda.com/static/v3/api_spec.yaml
- group: agent
  title: Affinda Skill File for AI Agents
  type: AgentSkills
  url: https://docs.affinda.com/skill.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.affinda.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.affinda.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.affinda.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.affinda.com/auth/login
- group: start
  title: US Region Login
  type: Login
  url: https://app.us1.affinda.com/auth/login
- group: start
  title: EU Region Login
  type: Login
  url: https://app.eu1.affinda.com/auth/login
- group: auth
  title: ''
  type: Authentication
  url: https://docs.affinda.com/reference/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.affinda.com/reference/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.affinda.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.affinda.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.affinda.com
- group: operate
  title: ''
  type: ContactUs
  url: https://www.affinda.com/contact
- group: auth
  title: ''
  type: Security
  url: https://www.affinda.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/affinda
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/affinda
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/affinda_ai
- group: build
  title: Python SDK (affinda-python)
  type: SDKs
  url: https://github.com/affinda/affinda-python
- group: build
  title: TypeScript / JavaScript SDK (affinda-typescript)
  type: SDKs
  url: https://github.com/affinda/affinda-typescript
- group: build
  title: NPM Package @affinda/affinda
  type: SDKs
  url: https://www.npmjs.com/package/@affinda/affinda
- group: build
  title: PyPI Package affinda
  type: SDKs
  url: https://pypi.org/project/affinda/
- group: build
  title: .NET NuGet Package Affinda.API
  type: SDKs
  url: https://www.nuget.org/packages/Affinda.API
- group: build
  title: Java Maven Artifact com.affinda.api:affinda-api-client
  type: SDKs
  url: https://central.sonatype.com/artifact/com.affinda.api/affinda-api-client
- group: other
  title: ''
  type: Regions
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: commercial
  href: https://artifacts.apis.io/affinda/plans/affinda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affinda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affinda/rate-limits/affinda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affinda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affinda/finops/affinda-finops.yml
  title: ''
  type: FinOps
  url: finops/affinda-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/affinda/skills
created: '2026-05-25T00:00:00.000Z'
description: Affinda is an Intelligent Document Processing (IDP) platform that uses AI to extract structured data from documents — resumes, invoices, receipts, contracts, passports, IDs, and custom document types. The v3 REST API exposes document upload and parsing, document type configuration, workspaces, collections, data sources for master-data matching, validation results, annotations for human-in-the-loop review, webhooks via resthook subscriptions, daily usage reporting, and resume / job-description search and match for recruitment workflows. The platform is deployed across AUS/Global, US, and EU regions for data residency, holds SOC 2 Type II and ISO 27001:2022 certification, and ships official Python, TypeScript, .NET, and Java SDKs alongside a skill.md file for AI coding agents.
examples:
- key_count: 4
  name: Affinda Get Parsed Resume Example
  slug: affinda-get-parsed-resume-example
- key_count: 4
  name: Affinda Resume Search Example
  slug: affinda-resume-search-example
- key_count: 4
  name: Affinda Upload Document Example
  slug: affinda-upload-document-example
- key_count: 4
  name: Affinda Webhook Subscription Example
  slug: affinda-webhook-subscription-example
features:
- Intelligent Document Processing platform with natural-language workflow configuration
- Resume parsing with skills, work experience, education, and language extraction
- Invoice parsing with line items, tax breakdown, supplier matching, and currency normalization
- Receipt parsing for expense automation
- Passport and ID document extraction
- Contract data extraction and clause identification
- Custom document types configured via dashboard or natural language
- Document splitting and classification across multi-document PDFs
- Handwriting / OCR recognition
- Table extraction across complex multi-page tables
- Confidence scoring with bounding box coordinates on every field
- Master-data matching against custom mapping data sources
- Validation rules and embeddable validation UI (Business and Enterprise tiers)
- Resume search and matching against job descriptions with score breakdown
- Job description search against indexed resumes
- Workspace + collection scoping for multi-tenant document orgs
- Resthook-style webhook subscriptions with activation handshake
- Webhook events for document parsed, failed, and validated states
- Daily credits usage reporting at organization and workspace level
- High-priority queue (20 documents/minute) and unlimited low-priority queue
- Multi-region deployment (AUS/Global, US, EU) with data residency
- SOC 2 Type II, ISO 27001:2022, GDPR, and HIPAA (Enterprise) compliance
- On-premise / private-cloud deployment available on Enterprise
- SSO and dedicated environment options on Enterprise
- Free 14-day pay-as-you-go trial with prepaid credits
- Official Python, TypeScript, .NET, and Java client libraries
- skill.md file for AI agents (Claude Code, Cursor) describing the full API surface
finops:
- has_sources: true
  method: derived
  name: Affinda Finops
  primary_unit: ''
  service_category: ''
  slug: affinda-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affinda.png
json_schemas:
- name: AnnotationCreate
  property_count: 10
  slug: affinda-annotation-create
- name: Affinda Annotation
  property_count: 15
  slug: affinda-annotation
- name: AnnotationUpdate
  property_count: 10
  slug: affinda-annotation-update
- name: AnnotationWithValidationResults
  property_count: 17
  slug: affinda-annotation-with-validation-results
- name: ApiUserWithKey
  property_count: 8
  slug: affinda-api-user-with-key
- name: BatchAddTagRequest
  property_count: 2
  slug: affinda-batch-add-tag-request
- name: BatchDeleteAnnotationsResponse
  property_count: 1
  slug: affinda-batch-delete-annotations-response
- name: BatchDeleteValidationResultsRequest
  property_count: 1
  slug: affinda-batch-delete-validation-results-request
- name: BatchRemoveTagRequest
  property_count: 2
  slug: affinda-batch-remove-tag-request
- name: CollectionCreate
  property_count: 14
  slug: affinda-collection-create
- name: Collection
  property_count: 21
  slug: affinda-collection
- name: DataField
  property_count: 3
  slug: affinda-data-field
- name: DataPointChoiceReplaceResponse
  property_count: 4
  slug: affinda-data-point-choice-replace-response
- name: DataPoint
  property_count: 14
  slug: affinda-data-point
- name: DocumentEditRequest
  property_count: 1
  slug: affinda-document-edit-request
- name: DocumentEditResponse
  property_count: 0
  slug: affinda-document-edit-response
- name: Affinda Document
  property_count: 3
  slug: affinda-document
- name: DocumentSplitter
  property_count: 6
  slug: affinda-document-splitter
- name: DocumentTypeCreate
  property_count: 3
  slug: affinda-document-type-create
- name: DocumentType
  property_count: 5
  slug: affinda-document-type
- name: DocumentTypeUpdate
  property_count: 2
  slug: affinda-document-type-update
- name: ExtractorCreate
  property_count: 7
  slug: affinda-extractor-create
- name: Extractor
  property_count: 11
  slug: affinda-extractor
- name: ExtractorUpdate
  property_count: 6
  slug: affinda-extractor-update
- name: InvitationCreate
  property_count: 3
  slug: affinda-invitation-create
- name: InvitationResponse
  property_count: 1
  slug: affinda-invitation-response
- name: Invitation
  property_count: 9
  slug: affinda-invitation
- name: InvitationUpdate
  property_count: 1
  slug: affinda-invitation-update
- name: Affinda Invoice
  property_count: 27
  slug: affinda-invoice
- name: JobDescriptionSearchConfig
  property_count: 30
  slug: affinda-job-description-search-config
- name: JobDescriptionSearchDetail
  property_count: 9
  slug: affinda-job-description-search-detail
- name: MappingDataSourceCreate
  property_count: 7
  slug: affinda-mapping-data-source-create
- name: MappingDataSource
  property_count: 7
  slug: affinda-mapping-data-source
- name: OrganizationCreate
  property_count: 3
  slug: affinda-organization-create
- name: OrganizationMembership
  property_count: 4
  slug: affinda-organization-membership
- name: OrganizationMembershipUpdate
  property_count: 1
  slug: affinda-organization-membership-update
- name: Organization
  property_count: 8
  slug: affinda-organization
- name: OrganizationUpdate
  property_count: 4
  slug: affinda-organization-update
- name: PaginatedResponse
  property_count: 3
  slug: affinda-paginated-response
- name: PydanticModelsResponse
  property_count: 1
  slug: affinda-pydantic-models-response
- name: ResthookSubscriptionCreate
  property_count: 5
  slug: affinda-resthook-subscription-create
- name: ResthookSubscription
  property_count: 9
  slug: affinda-resthook-subscription
- name: ResthookSubscriptionUpdate
  property_count: 4
  slug: affinda-resthook-subscription-update
- name: ResumeData
  property_count: 25
  slug: affinda-resume-data
- name: Affinda Resume
  property_count: 15
  slug: affinda-resume
- name: ResumeSearchConfig
  property_count: 30
  slug: affinda-resume-search-config
- name: ResumeSearchDetail
  property_count: 9
  slug: affinda-resume-search-detail
- name: ResumeSearchParameters
  property_count: 39
  slug: affinda-resume-search-parameters
- name: TagCreate
  property_count: 2
  slug: affinda-tag-create
- name: Tag
  property_count: 4
  slug: affinda-tag
- name: TagUpdate
  property_count: 2
  slug: affinda-tag-update
- name: UsageResponse
  property_count: 6
  slug: affinda-usage-response
- name: ValidationResultCreate
  property_count: 5
  slug: affinda-validation-result-create
- name: ValidationResult
  property_count: 6
  slug: affinda-validation-result
- name: ValidationResultUpdate
  property_count: 5
  slug: affinda-validation-result-update
- name: WorkspaceCreate
  property_count: 8
  slug: affinda-workspace-create
- name: WorkspaceMembershipCreate
  property_count: 2
  slug: affinda-workspace-membership-create
- name: WorkspaceMembership
  property_count: 3
  slug: affinda-workspace-membership
- name: Workspace
  property_count: 14
  slug: affinda-workspace
- name: WorkspaceUpdate
  property_count: 7
  slug: affinda-workspace-update
jsonld:
- class_count: 0
  name: Affinda Context
  property_count: 10
  slug: affinda-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.affinda.com over HTTP.
  name: Affinda MCP Server
  slug: affinda
modified: '2026-05-25'
name: Affinda
nav: Providers
network: true
overview: 'Affinda publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Documents API, Document Types API, Workspaces API, and 13 more. Tagged areas include Artificial Intelligence, Document Processing, Intelligent Document Processing, OCR, and Resume Parsing.


  The Affinda catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Affinda''s developer surface includes authentication, developer portal, documentation, getting-started guide, API reference, pricing, signup flow, and 79 more developer resources.'
plans:
- name: Affinda Plans Pricing
  plan_count: 3
  slug: affinda-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Affinda Rate Limits
  slug: affinda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Affinda — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: affinda-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Affinda API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: affinda-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 16.6
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.87
  coverage:
    artifact_dirs: 42
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 81.9
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.8
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/affinda/affinda-2026-06-20T165616.png
security:
- kind: authentication
  name: Affinda Authentication
  slug: affinda-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Affinda Domain Security
  slug: affinda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Affinda Trust Center
  slug: affinda-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: affinda-manage-tags
  slug: affinda-manage-tags
  url: https://artifacts.apis.io/affinda/skills/affinda-manage-tags.md
- name: affinda-upload-and-retrieve-document
  slug: affinda-upload-and-retrieve-document
  url: https://artifacts.apis.io/affinda/skills/affinda-upload-and-retrieve-document.md
slug: affinda
tags:
- Artificial Intelligence
- Document Processing
- Intelligent Document Processing
- OCR
- Resume Parsing
- Invoice Parsing
- Receipt Parsing
- Document Extraction
- Document Classification
- Document Splitting
- Recruiting
- Banking
- Insurance
- Logistics
- Healthcare
- Government
website: https://www.affinda.com/
---
