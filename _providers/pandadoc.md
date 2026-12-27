---
access_model:
  confidence: medium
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: PandaDoc Agentic Access
  operation_count: 43
  slug: pandadoc-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for retrieving API request logs useful for debugging and auditing integration activity.
  name: PandaDoc API Logs API
  phrasing_intents:
  - id: listApiLogs
    intent: List API request logs
    question: How do I debug an integration issue by looking at API request logs?
  phrasing_ops: 1
  slug: pandadoc-api-logs-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing the PandaDoc contacts directory, including creating, reading, updating, and deleting contact records.
  name: PandaDoc Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts in the workspace directory
    question: Who are the contacts in my PandaDoc workspace?
  - id: createContact
    intent: Add a new contact to the directory
    question: How do I add a new person to my contacts directory?
  - id: getContact
    intent: Get a contact's details
    question: What company and job title does a particular contact hold?
  - id: updateContact
    intent: Update a contact's details
    question: Can I change a contact's email or job title?
  - id: deleteContact
    intent: Delete a contact from the directory
    question: How do I permanently remove a contact from my directory?
  phrasing_ops: 5
  slug: pandadoc-contacts-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing file attachments associated with a document, including uploading and downloading attachment files.
  name: PandaDoc Document Attachments API
  phrasing_intents:
  - id: listDocumentAttachments
    intent: List a document's attachments
    question: Which files are attached to a document?
  - id: downloadDocumentAttachment
    intent: Download a document attachment
    question: How do I download an attachment from a document?
  phrasing_ops: 2
  slug: pandadoc-document-attachments-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for retrieving and updating field values within a document, such as text fields, checkboxes, signatures, and date fields.
  name: PandaDoc Document Fields API
  phrasing_intents:
  - id: listDocumentFields
    intent: List a document's fields
    question: What fields are defined in a PandaDoc document and what are their types and values?
  - id: updateDocumentFields
    intent: Fill in fields of a draft document
    question: How do I fill in text, checkbox or date fields on a draft document?
  phrasing_ops: 2
  slug: pandadoc-document-fields-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing links between PandaDoc documents and external CRM entities such as contacts, deals, or accounts.
  name: PandaDoc Document Link to CRM API
  phrasing_intents:
  - id: listLinkedObjects
    intent: List documents linked to a CRM object
    question: Which documents are linked to a given Salesforce contact?
  phrasing_ops: 1
  slug: pandadoc-document-link-to-crm-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing recipients within documents, including adding, editing, reassigning, and deleting recipients.
  name: PandaDoc Document Recipients API
  phrasing_intents:
  - id: listDocumentRecipients
    intent: List a document's recipients
    question: Who are the signers on a draft document and in what order?
  - id: addDocumentRecipient
    intent: Add a signer to a draft document
    question: How do I add a new person to sign a draft document?
  - id: updateDocumentRecipient
    intent: Change a recipient's details on a document
    question: Can I change the email or signing order of an existing recipient?
  - id: deleteDocumentRecipient
    intent: Remove a recipient from an unsigned document
    question: Can I remove a recipient before the document is sent?
  phrasing_ops: 4
  slug: pandadoc-document-recipients-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for configuring automatic reminders sent to document recipients who have not yet completed their actions.
  name: PandaDoc Document Reminders API
  phrasing_intents:
  - id: getDocumentAutoReminders
    intent: Get a document's auto-reminder settings
    question: What schedule and message does a document use to remind recipients?
  phrasing_ops: 1
  slug: pandadoc-document-reminders-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for creating, retrieving, sending, and managing the full lifecycle of documents including drafting, sending for signature, downloading, and deleting.
  name: PandaDoc Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents
    question: Which documents have I created in PandaDoc?
  - id: createDocument
    intent: Create a document from a template or file
    question: How do I create a new document from a template?
  - id: getDocumentDetails
    intent: Get a document's status and recipients
    question: What is the current status of a document?
  - id: deleteDocument
    intent: Permanently delete a document
    question: How do I permanently delete a document?
  - id: getDocumentStatus
    intent: Check a document's status
    question: Has a document been sent or signed yet?
  - id: sendDocument
    intent: Send a document for signature
    question: How do I send a draft document to its recipients?
  - id: downloadDocument
    intent: Download a signed document
    question: How do I download the signed PDF of a completed document?
  - id: createDocumentSession
    intent: Create a session for embedded signing
    question: How do I embed a document viewer in my app for a recipient?
  phrasing_ops: 8
  slug: pandadoc-documents-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for organizing documents and templates into folders, including creating, renaming, and listing folder contents.
  name: PandaDoc Folders API
  phrasing_intents:
  - id: listDocumentFolders
    intent: List document folders
    question: What folders are used to organize documents in my workspace?
  - id: createDocumentFolder
    intent: Create a document folder
    question: How do I create a folder to organize documents?
  phrasing_ops: 2
  slug: pandadoc-folders-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for retrieving and managing forms, which are publicly shareable document templates that can be filled and signed without a predefined recipient list.
  name: PandaDoc Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms in the workspace
    question: Which forms have I created in my PandaDoc workspace?
  phrasing_ops: 1
  slug: pandadoc-forms-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing and retrieving details about workspace members, including listing members and generating member API tokens.
  name: PandaDoc Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of the workspace
    question: Which users are members of my PandaDoc workspace?
  - id: getCurrentMember
    intent: Get the authenticated member
    question: Who am I logged in as in PandaDoc?
  - id: getMember
    intent: Get a workspace member
    question: How do I look up a member's details by ID?
  phrasing_ops: 3
  slug: pandadoc-members-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing document templates, including listing available templates, retrieving template details, creating templates from file upload, and deleting templates.
  name: PandaDoc Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List document templates
    question: Which reusable document templates are in my workspace?
  - id: getTemplateDetails
    intent: Get a template's fields and roles
    question: What roles and fields does a template have?
  - id: deleteTemplate
    intent: Delete a document template
    question: How do I permanently delete a template?
  phrasing_ops: 3
  slug: pandadoc-templates-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for querying the log of webhook events that have been dispatched, including filtering by type and delivery status.
  name: PandaDoc Webhook Events API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List webhook events
    question: Which webhook events has PandaDoc dispatched to my endpoint?
  - id: getWebhookEvent
    intent: Get a webhook event
    question: What request body and response did my endpoint receive for one webhook event?
  phrasing_ops: 2
  slug: pandadoc-webhook-events-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing webhook subscriptions that deliver real-time event notifications for document lifecycle and other platform events.
  name: PandaDoc Webhook Subscriptions API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhooks are configured to notify my endpoint?
  - id: createWebhookSubscription
    intent: Subscribe a URL to events
    question: How do I get PandaDoc events delivered to my own endpoint?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What triggers and payload does a specific webhook subscription send?
  - id: updateWebhookSubscription
    intent: Change a webhook subscription
    question: Can I point an existing webhook at a different URL?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop events going to an endpoint I no longer use?
  - id: updateWebhookSubscriptionSharedKey
    intent: Regenerate a webhook shared key
    question: How do I rotate the HMAC key used to sign webhook payloads?
  phrasing_ops: 6
  slug: pandadoc-webhook-subscriptions-api
- baseURL: https://api.pandadoc.com/public/v1
  baseurl_source: declared
  description: Operations for managing organization workspaces, including listing, creating, and deactivating workspaces.
  name: PandaDoc Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List organization workspaces
    question: Which workspaces exist in my organization?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for a team?
  phrasing_ops: 2
  slug: pandadoc-workspaces-api
artifact_total: 128
asyncapis:
- description: The PandaDoc webhook system delivers real-time event notifications to registered subscriber endpoints when document lifecycle and platform events occur. PandaDoc sends HTTP POST requests containing JS
  name: PandaDoc Webhook Events
  slug: pandadoc-webhooks-asyncapi
collections:
- collection_type: postman
  name: PandaDoc REST API Logs API
  slug: postman-pandadoc-api-logs-api
- collection_type: postman
  name: PandaDoc REST API Logs Contacts API
  slug: postman-pandadoc-contacts-api
- collection_type: postman
  name: PandaDoc REST API Logs Document Attachments API
  slug: postman-pandadoc-document-attachments-api
- collection_type: postman
  name: PandaDoc REST API Logs Document Fields API
  slug: postman-pandadoc-document-fields-api
- collection_type: postman
  name: PandaDoc REST API Logs Document Link to CRM API
  slug: postman-pandadoc-document-link-to-crm-api
- collection_type: postman
  name: PandaDoc REST API Logs Document Recipients API
  slug: postman-pandadoc-document-recipients-api
- collection_type: postman
  name: PandaDoc REST API Logs Document Reminders API
  slug: postman-pandadoc-document-reminders-api
- collection_type: postman
  name: PandaDoc REST API Logs Documents API
  slug: postman-pandadoc-documents-api
- collection_type: postman
  name: PandaDoc REST API Logs Folders API
  slug: postman-pandadoc-folders-api
- collection_type: postman
  name: PandaDoc REST API Logs Forms API
  slug: postman-pandadoc-forms-api
- collection_type: postman
  name: PandaDoc REST API Logs Members API
  slug: postman-pandadoc-members-api
- collection_type: postman
  name: PandaDoc REST API Logs Templates API
  slug: postman-pandadoc-templates-api
- collection_type: postman
  name: PandaDoc REST API Logs Webhook Events API
  slug: postman-pandadoc-webhook-events-api
- collection_type: postman
  name: PandaDoc REST API Logs Webhook Subscriptions API
  slug: postman-pandadoc-webhook-subscriptions-api
- collection_type: postman
  name: PandaDoc REST API Logs Workspaces API
  slug: postman-pandadoc-workspaces-api
- collection_type: open
  name: PandaDoc REST API Logs API
  slug: open-pandadoc-api-logs-api
- collection_type: open
  name: PandaDoc REST API Logs Contacts API
  slug: open-pandadoc-contacts-api
- collection_type: open
  name: PandaDoc REST API Logs Document Attachments API
  slug: open-pandadoc-document-attachments-api
- collection_type: open
  name: PandaDoc REST API Logs Document Fields API
  slug: open-pandadoc-document-fields-api
- collection_type: open
  name: PandaDoc REST API Logs Document Link to CRM API
  slug: open-pandadoc-document-link-to-crm-api
- collection_type: open
  name: PandaDoc REST API Logs Document Recipients API
  slug: open-pandadoc-document-recipients-api
- collection_type: open
  name: PandaDoc REST API Logs Document Reminders API
  slug: open-pandadoc-document-reminders-api
- collection_type: open
  name: PandaDoc REST API Logs Documents API
  slug: open-pandadoc-documents-api
- collection_type: open
  name: PandaDoc REST API Logs Folders API
  slug: open-pandadoc-folders-api
- collection_type: open
  name: PandaDoc REST API Logs Forms API
  slug: open-pandadoc-forms-api
- collection_type: open
  name: PandaDoc REST API Logs Members API
  slug: open-pandadoc-members-api
- collection_type: open
  name: PandaDoc REST API
  slug: open-pandadoc-rest-api
- collection_type: open
  name: PandaDoc REST API Logs Templates API
  slug: open-pandadoc-templates-api
- collection_type: open
  name: PandaDoc REST API Logs Webhook Events API
  slug: open-pandadoc-webhook-events-api
- collection_type: open
  name: PandaDoc REST API Logs Webhook Subscriptions API
  slug: open-pandadoc-webhook-subscriptions-api
- collection_type: open
  name: PandaDoc REST API Logs Workspaces API
  slug: open-pandadoc-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/pandadoc/plans/pandadoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pandadoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pandadoc/rate-limits/pandadoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pandadoc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pandadoc/finops/pandadoc-finops.yml
  title: ''
  type: FinOps
  url: finops/pandadoc-finops.yml
- group: other
  href: https://artifacts.apis.io/pandadoc/capabilities/pandadoc-capability-edges.yml
  title: PandaDoc Business Capability Map
  type: CapabilityMap
  url: capabilities/pandadoc-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pandadoc/overview
- group: agent
  href: https://artifacts.apis.io/pandadoc/agentic-access/pandadoc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pandadoc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pandadoc/security/pandadoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandadoc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pandadoc/authentication/pandadoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pandadoc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pandadoc/scopes/pandadoc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pandadoc-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PandaDoc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pandadoc
- group: start
  title: ''
  type: Portal
  url: https://developers.pandadoc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pandadoc.com/docs/getting-started
- group: company
  title: ''
  type: Website
  url: https://www.pandadoc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pandadoc.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.pandadoc.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pandadoc.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pandadoc.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.pandadoc.com/
- group: design
  href: https://artifacts.apis.io/pandadoc/json-ld/pandadoc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pandadoc-context.jsonld
- group: docs
  href: https://artifacts.apis.io/pandadoc/json-schema/pandadoc-document-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/pandadoc-document-schema.json
- group: docs
  href: https://artifacts.apis.io/pandadoc/json-schema/pandadoc-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/pandadoc-webhook-event-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://www.pandadoc.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.pandadoc.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/pandadoc/terms/pandadoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pandadoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pandadoc/privacy/pandadoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pandadoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pandadoc/eligibility/pandadoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pandadoc-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pandadoc/mcp-server-guide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pandadoc/free-business-template-library
created: '2026-03-21'
description: PandaDoc is a document automation platform that enables businesses to create, send, track, and e-sign documents programmatically. Their developer platform provides REST APIs and embedded tools for integrating document generation, e-signature collection, and workflow automation directly into third-party applications.
features:
- 'Free: 60 documents/year, unlimited seats'
- 'Starter at $19/mo: 110 documents/year, audit trail'
- 'Business at $49/seat/mo: unlimited documents, CRM integrations'
- 'Enterprise: CPQ, workflow automation, SSO, API access'
- REST API at api.pandadoc.com
- Default 100 req/min/workspace
- Documents API + Templates API + Contacts API
- OAuth 2.0 + API keys (Bearer)
- Webhooks for document state changes
- Drag-and-drop editor with rich media
- E-signature legally binding (eIDAS, ESIGN)
- Audit trail for all document interactions
- CRM integrations (Salesforce, HubSpot, etc.)
- Approval workflows
- Deal rooms for buyer collaboration
- Smart content for dynamic documents (Enterprise)
finops:
- has_sources: true
  method: generated
  name: PandaDoc Finops
  primary_unit: ''
  service_category: E-Signature / Documents
  slug: pandadoc-finops
  template: false
graphqls:
- description: This GraphQL schema represents the PandaDoc document automation and e-signature platform. PandaDoc provides REST APIs at `https://api.pandadoc.com/public/v1` for creating, sending, tracking, and e-sig
  name: PandaDoc GraphQL Schema
  slug: pandadoc-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pandadoc.png
json_schemas:
- name: ApiLogListResponse
  property_count: 1
  slug: pandadoc-apiloglistresponse
- name: Contact
  property_count: 12
  slug: pandadoc-contact
- name: ContactCreateRequest
  property_count: 6
  slug: pandadoc-contactcreaterequest
- name: ContactListResponse
  property_count: 1
  slug: pandadoc-contactlistresponse
- name: ContactUpdateRequest
  property_count: 6
  slug: pandadoc-contactupdaterequest
- name: PandaDoc Document
  property_count: 17
  slug: pandadoc-document
- name: DocumentAttachment
  property_count: 3
  slug: pandadoc-documentattachment
- name: DocumentAttachmentsResponse
  property_count: 1
  slug: pandadoc-documentattachmentsresponse
- name: DocumentAutoReminderResponse
  property_count: 2
  slug: pandadoc-documentautoreminderresponse
- name: DocumentCreateRequest
  property_count: 9
  slug: pandadoc-documentcreaterequest
- name: DocumentCreateResponse
  property_count: 7
  slug: pandadoc-documentcreateresponse
- name: DocumentDetailsResponse
  property_count: 11
  slug: pandadoc-documentdetailsresponse
- name: DocumentField
  property_count: 5
  slug: pandadoc-documentfield
- name: DocumentFieldsResponse
  property_count: 1
  slug: pandadoc-documentfieldsresponse
- name: DocumentFieldsUpdateRequest
  property_count: 1
  slug: pandadoc-documentfieldsupdaterequest
- name: DocumentListItem
  property_count: 7
  slug: pandadoc-documentlistitem
- name: DocumentListResponse
  property_count: 1
  slug: pandadoc-documentlistresponse
- name: DocumentRecipient
  property_count: 11
  slug: pandadoc-documentrecipient
- name: DocumentRecipientCreateRequest
  property_count: 7
  slug: pandadoc-documentrecipientcreaterequest
- name: DocumentRecipientsResponse
  property_count: 1
  slug: pandadoc-documentrecipientsresponse
- name: DocumentRecipientUpdateRequest
  property_count: 4
  slug: pandadoc-documentrecipientupdaterequest
- name: DocumentSendRequest
  property_count: 4
  slug: pandadoc-documentsendrequest
- name: DocumentSendResponse
  property_count: 3
  slug: pandadoc-documentsendresponse
- name: DocumentSessionCreateRequest
  property_count: 3
  slug: pandadoc-documentsessioncreaterequest
- name: DocumentSessionCreateResponse
  property_count: 1
  slug: pandadoc-documentsessioncreateresponse
- name: DocumentStatus
  property_count: 0
  slug: pandadoc-documentstatus
- name: DocumentStatusResponse
  property_count: 3
  slug: pandadoc-documentstatusresponse
- name: ErrorResponse
  property_count: 2
  slug: pandadoc-errorresponse
- name: Folder
  property_count: 4
  slug: pandadoc-folder
- name: FolderCreateRequest
  property_count: 2
  slug: pandadoc-foldercreaterequest
- name: FolderListResponse
  property_count: 1
  slug: pandadoc-folderlistresponse
- name: FormListItem
  property_count: 4
  slug: pandadoc-formlistitem
- name: FormListResponse
  property_count: 1
  slug: pandadoc-formlistresponse
- name: LinkedObjectsResponse
  property_count: 1
  slug: pandadoc-linkedobjectsresponse
- name: Member
  property_count: 7
  slug: pandadoc-member
- name: MemberListResponse
  property_count: 1
  slug: pandadoc-memberlistresponse
- name: TemplateDetailsResponse
  property_count: 7
  slug: pandadoc-templatedetailsresponse
- name: TemplateListItem
  property_count: 5
  slug: pandadoc-templatelistitem
- name: TemplateListResponse
  property_count: 1
  slug: pandadoc-templatelistresponse
- name: PandaDoc Webhook Event
  property_count: 0
  slug: pandadoc-webhook-event
- name: WebhookEventDetails
  property_count: 11
  slug: pandadoc-webhookeventdetails
- name: WebhookEventListItem
  property_count: 6
  slug: pandadoc-webhookeventlistitem
- name: WebhookEventListResponse
  property_count: 1
  slug: pandadoc-webhookeventlistresponse
- name: WebhookEventTrigger
  property_count: 0
  slug: pandadoc-webhookeventtrigger
- name: WebhookSharedKeyResponse
  property_count: 1
  slug: pandadoc-webhooksharedkeyresponse
- name: WebhookSubscription
  property_count: 9
  slug: pandadoc-webhooksubscription
- name: WebhookSubscriptionCreateRequest
  property_count: 5
  slug: pandadoc-webhooksubscriptioncreaterequest
- name: WebhookSubscriptionListResponse
  property_count: 1
  slug: pandadoc-webhooksubscriptionlistresponse
- name: WebhookSubscriptionUpdateRequest
  property_count: 5
  slug: pandadoc-webhooksubscriptionupdaterequest
- name: Workspace
  property_count: 4
  slug: pandadoc-workspace
- name: WorkspaceCreateRequest
  property_count: 1
  slug: pandadoc-workspacecreaterequest
- name: WorkspaceListResponse
  property_count: 2
  slug: pandadoc-workspacelistresponse
json_structures:
- name: PandaDoc Structure
  property_count: 0
  slug: pandadoc-structure
jsonld:
- class_count: 0
  name: Pandadoc Context
  property_count: 10
  slug: pandadoc-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.pandadoc.com over HTTP.
  name: PandaDoc MCP Server
  slug: pandadoc
modified: '2026-05-19'
name: PandaDoc
nav: Providers
network: true
overview: 'PandaDoc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including API Logs API, Contacts API, Document Attachments API, and 12 more. Tagged areas include Document Automation, E-Signature, Document Management, Document Generation, and Webhook.


  The PandaDoc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  PandaDoc''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 24 more developer resources.'
plans:
- name: PandaDoc Plans Pricing
  plan_count: 4
  slug: pandadoc-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: PandaDoc Rate Limits
  slug: pandadoc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: PandaDoc — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: pandadoc-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PandaDoc — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: pandadoc-jsonschema-spectral-rules
scopes:
- name: PandaDoc Scopes
  scope_count: 2
  slug: pandadoc-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 70.5
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pandadoc/pandadoc-2026-06-20T191334.png
security:
- kind: authentication
  name: PandaDoc Authentication
  slug: pandadoc-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: PandaDoc Domain Security
  slug: pandadoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pandadoc
tags:
- Document Automation
- E-Signature
- Document Management
- Document Generation
- Webhook
website: https://www.pandadoc.com/
---
