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
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: Hubflo Agentic Access
  operation_count: 192
  slug: hubflo-agentic-access
  summary_line: 192 operations · 98 acting
api_count: 1
apis:
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The chat_room API from Hubflo — 4 operation(s) for chat_room.
  name: Hubflo Chat Room API
  phrasing_intents:
  - id: getApiV2ChatRoomsByChatRoomIdMessages
    intent: List messages in a chat room
    question: How do I read the messages in a chat room?
  - id: postApiV2ChatRoomsByChatRoomIdMessages
    intent: Post a message in a chat room
    question: How do I post a message in a chat room as a user?
  - id: getApiV2ChatRoomsByChatRoomIdParticipants
    intent: List participants in a chat room
    question: Who is in a given chat room?
  - id: postApiV2ChatRoomsByChatRoomIdParticipants
    intent: Add a participant to a chat room
    question: How do I add a user or contact to a chat room?
  - id: getApiV2ChatRooms
    intent: List chat rooms
    question: What chat rooms exist?
  - id: postApiV2ChatRooms
    intent: Create a chat room
    question: How do I create a chat room?
  - id: getApiV2ChatRoomsById
    intent: Get a chat room
    question: How do I look up one chat room by ID?
  phrasing_ops: 7
  slug: hubflo-chat-room-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The comment API from Hubflo — 2 operation(s) for comment.
  name: Hubflo Comment API
  phrasing_intents:
  - id: postApiV2TasksByTaskIdComments
    intent: Comment on a task
    question: How do I leave a comment on a task?
  - id: getApiV2TasksByTaskIdComments
    intent: List comments on a task
    question: What comments have been left on a task?
  - id: getApiV2TasksByTaskIdCommentsById
    intent: Get one comment on a task
    question: Can I fetch a single comment on a task by its ID?
  phrasing_ops: 3
  slug: hubflo-comment-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The company API from Hubflo — 2 operation(s) for company.
  name: Hubflo Company API
  phrasing_intents:
  - id: getApiV2Companies
    intent: List companies
    question: Which companies are in my Hubflo project?
  - id: postApiV2Companies
    intent: Create a company
    question: How do I add a new company to Hubflo?
  - id: getApiV2CompaniesById
    intent: Get a company
    question: What are the details of one company?
  - id: patchApiV2CompaniesById
    intent: Update a company
    question: How do I change a company's name or website?
  phrasing_ops: 4
  slug: hubflo-company-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The contact API from Hubflo — 4 operation(s) for contact.
  name: Hubflo Contact API
  phrasing_intents:
  - id: getApiV2ContactsByContactIdWorkspaces
    intent: List the workspaces a contact belongs to
    question: Which workspaces is a particular contact assigned to?
  - id: getApiV2ContactsByContactIdWorkspacesById
    intent: Get one workspace of a contact
    question: Can I fetch a single workspace a contact is in?
  - id: getApiV2Contacts
    intent: List contacts
    question: Who are the contacts in Hubflo?
  - id: postApiV2Contacts
    intent: Create a contact
    question: How do I add a new person to Hubflo?
  - id: getApiV2ContactsById
    intent: Get a contact
    question: What details are stored for one contact?
  - id: patchApiV2ContactsById
    intent: Update a contact
    question: How do I change a contact's email or phone number?
  phrasing_ops: 6
  slug: hubflo-contact-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The custom_field API from Hubflo — 2 operation(s) for custom_field.
  name: Hubflo Custom Field API
  phrasing_intents:
  - id: getApiV2CustomFields
    intent: List custom fields
    question: What custom fields are defined in Hubflo?
  - id: postApiV2CustomFields
    intent: Create a custom field
    question: How do I add a new custom field to a resource?
  - id: getApiV2CustomFieldsById
    intent: Get a custom field
    question: What type and options does a particular custom field have?
  - id: patchApiV2CustomFieldsById
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: deleteApiV2CustomFieldsById
    intent: Delete a custom field
    question: How do I remove a custom field?
  phrasing_ops: 5
  slug: hubflo-custom-field-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The custom_field_value API from Hubflo — 1 operation(s) for custom_field_value.
  name: Hubflo Custom Field Value API
  phrasing_intents:
  - id: getApiV2CustomFieldsByCustomFieldIdValues
    intent: List values of a custom field
    question: What values have been recorded for a custom field?
  phrasing_ops: 1
  slug: hubflo-custom-field-value-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The folder API from Hubflo — 1 operation(s) for folder.
  name: Hubflo Folder API
  phrasing_intents:
  - id: getApiV2WorkspacesByWorkspaceIdFoldersByFolderIdAccesses
    intent: List who has access to a folder
    question: Who has access to a folder in my workspace?
  - id: postApiV2WorkspacesByWorkspaceIdFoldersByFolderIdAccesses
    intent: Grant access to a folder
    question: How do I give a user access to a folder?
  - id: deleteApiV2WorkspacesByWorkspaceIdFoldersByFolderIdAccesses
    intent: Revoke access to a folder
    question: How do I revoke someone's access to a folder?
  phrasing_ops: 3
  slug: hubflo-folder-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The form API from Hubflo — 17 operation(s) for form.
  name: Hubflo Form API
  phrasing_intents:
  - id: getApiV2FormsByFormIdAnswers
    intent: List answers to a form
    question: How do I see every answer submitted to a form?
  - id: getApiV2FormsByFormIdAnswersById
    intent: Get one answer to a form
    question: Can I fetch a single answer to a form by its ID?
  - id: getApiV2FormsByFormIdAssignments
    intent: List assignments on a form
    question: Which contacts have been assigned to a form?
  - id: postApiV2FormsByFormIdAssignments
    intent: Assign a contact to a form
    question: How do I send a form to a specific contact?
  - id: getApiV2FormsByFormIdAssignmentsById
    intent: Get one assignment on a form
    question: Can I fetch a single assignment on a form by its ID?
  - id: getApiV2FormsByFormIdItemsByItemIdConditionGroup
    intent: Get a form item's condition group
    question: What condition group governs a single item in a form?
  - id: postApiV2FormsByFormIdItemsByItemIdConditionGroup
    intent: Create a condition group on a form item
    question: How do I set up a condition group for a form item?
  - id: patchApiV2FormsByFormIdItemsByItemIdConditionGroup
    intent: Update a form item's condition group
    question: Can I change the operator of a form item's condition group?
  phrasing_ops: 26
  slug: hubflo-form-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The invoice API from Hubflo — 8 operation(s) for invoice.
  name: Hubflo Invoice API
  phrasing_intents:
  - id: postApiV2InvoicesByInvoiceIdDeliveries
    intent: Send an issued invoice to its recipient
    question: How do I email an issued invoice to the recipient?
  - id: postApiV2InvoicesByInvoiceIdIssuances
    intent: Issue a draft invoice
    question: How do I change a draft invoice to issued?
  - id: postApiV2InvoicesByInvoiceIdPaymentNotice
    intent: Record a payment against an invoice
    question: How do I mark an invoice as paid after a customer pays?
  - id: postApiV2InvoicesByInvoiceIdPaymentUrl
    intent: Create or update an invoice's payment URL
    question: How do I get a payment link for an invoice?
  - id: getApiV2InvoicesByInvoiceIdLineItems
    intent: List an invoice's line items
    question: What line items make up a particular invoice?
  - id: postApiV2InvoicesByInvoiceIdLineItems
    intent: Add a line item to a draft invoice
    question: How do I add a product or service line to a draft invoice?
  - id: getApiV2InvoicesByInvoiceIdLineItemsById
    intent: Get one line item on an invoice
    question: What are the details of a single line item on an invoice?
  - id: patchApiV2InvoicesByInvoiceIdLineItemsById
    intent: Update a line item on a draft invoice
    question: How do I change the quantity or price of an existing invoice line item?
  phrasing_ops: 13
  slug: hubflo-invoice-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The invoicing_profile API from Hubflo — 2 operation(s) for invoicing_profile.
  name: Hubflo Invoicing Profile API
  phrasing_intents:
  - id: postApiV2InvoicingProfilesLogo
    intent: Upload the invoicing profile logo
    question: How do I upload a company logo for my invoices?
  - id: deleteApiV2InvoicingProfilesLogo
    intent: Remove the invoicing profile logo
    question: How do I remove the logo from my invoicing profile?
  - id: patchApiV2InvoicingProfiles
    intent: Update the invoicing profile
    question: How do I change the company name or address on my invoices?
  phrasing_ops: 3
  slug: hubflo-invoicing-profile-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The item API from Hubflo — 1 operation(s) for item.
  name: Hubflo Item API
  phrasing_intents:
  - id: getApiV2Items
    intent: List content items
    question: How do I list content items in a Hubflo library?
  phrasing_ops: 1
  slug: hubflo-item-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The member API from Hubflo — 1 operation(s) for member.
  name: Hubflo Member API
  phrasing_intents:
  - id: getApiV2Members
    intent: List members of my organization
    question: Who are the members of my organization?
  phrasing_ops: 1
  slug: hubflo-member-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The message API from Hubflo — 1 operation(s) for message.
  name: Hubflo Message API
  phrasing_intents:
  - id: getApiV2MessagesByMessageIdFiles
    intent: List files attached to a message
    question: Which files were attached to a message?
  phrasing_ops: 1
  slug: hubflo-message-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The note API from Hubflo — 2 operation(s) for note.
  name: Hubflo Note API
  phrasing_intents:
  - id: getApiV2Notes
    intent: List notes
    question: How do I list notes linked to a project?
  - id: postApiV2Notes
    intent: Create a note
    question: How do I add a note to the library?
  - id: getApiV2NotesById
    intent: Get a note
    question: How do I read one note?
  - id: patchApiV2NotesById
    intent: Update a note
    question: How do I edit an existing note?
  phrasing_ops: 4
  slug: hubflo-note-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The organizations API from Hubflo — 3 operation(s) for organizations.
  name: Hubflo Organizations API
  phrasing_intents:
  - id: postApiV2OrganizationsCover
    intent: Upload an organization cover image
    question: How do I set a cover image for my organization?
  - id: deleteApiV2OrganizationsCover
    intent: Remove the organization cover
    question: How do I clear the cover image from my organization?
  - id: postApiV2OrganizationsLogo
    intent: Upload an organization logo
    question: How do I upload a logo for my organization?
  - id: deleteApiV2OrganizationsLogo
    intent: Remove the organization logo
    question: How do I clear the logo from my organization?
  - id: getApiV2Organizations
    intent: List organizations
    question: Which organizations exist in Hubflo?
  - id: patchApiV2Organizations
    intent: Update the current organization
    question: How do I change my organization's name or website?
  phrasing_ops: 6
  slug: hubflo-organizations-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The ping API from Hubflo — 1 operation(s) for ping.
  name: Hubflo Ping API
  phrasing_intents:
  - id: postApiV2Pings
    intent: Ping the Hubflo server to check auth
    question: How do I test that my Hubflo token is valid?
  phrasing_ops: 1
  slug: hubflo-ping-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The portals API from Hubflo — 1 operation(s) for portals.
  name: Hubflo Portals API
  phrasing_intents:
  - id: patchApiV2Portals
    intent: Update the current portal
    question: How do I change the headline or content of my current portal?
  phrasing_ops: 1
  slug: hubflo-portals-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The project API from Hubflo — 5 operation(s) for project.
  name: Hubflo Project API
  phrasing_intents:
  - id: getApiV2ProjectsByProjectIdContacts
    intent: List a project's contacts
    question: Who are the contacts on a project?
  - id: getApiV2ProjectsByProjectIdSections
    intent: List a project's sections
    question: What sections are in a project?
  - id: postApiV2ProjectsByProjectIdSections
    intent: Create a section from a template
    question: How do I add a section to a project from a template?
  - id: getApiV2ProjectsByProjectIdUsers
    intent: List a project's users
    question: Which users are on a project?
  - id: getApiV2Projects
    intent: List projects
    question: What projects do I have?
  - id: postApiV2Projects
    intent: Create a project
    question: How do I create a new project?
  - id: getApiV2ProjectsById
    intent: Get a project
    question: What are the details of one project?
  - id: patchApiV2ProjectsById
    intent: Update a project
    question: How do I change a project's name or stage?
  phrasing_ops: 8
  slug: hubflo-project-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The project_section API from Hubflo — 3 operation(s) for project_section.
  name: Hubflo Project Section API
  phrasing_intents:
  - id: postApiV2ProjectSectionsTemplatesByTemplateIdTasks
    intent: Create a task in a project section template
    question: How do I add a task to a project section template?
  - id: getApiV2ProjectSectionsTemplates
    intent: List project section templates
    question: What project section templates exist?
  - id: postApiV2ProjectSectionsTemplates
    intent: Create a project section template
    question: How do I create a new project section template?
  - id: getApiV2ProjectSectionsTemplatesById
    intent: Get a project section template
    question: How do I view one section template?
  - id: patchApiV2ProjectSectionsTemplatesById
    intent: Rename a project section template
    question: Can I rename an existing section template?
  phrasing_ops: 5
  slug: hubflo-project-section-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The project_type API from Hubflo — 2 operation(s) for project_type.
  name: Hubflo Project Type API
  phrasing_intents:
  - id: getApiV2ProjectTypesByProjectTypeIdProjectStages
    intent: List the stages of a project type
    question: What stages are defined for a project type?
  - id: postApiV2ProjectTypesByProjectTypeIdProjectStages
    intent: Add a stage to a project type
    question: How do I add a new stage to a project type?
  - id: getApiV2ProjectTypes
    intent: List project types
    question: Which project types exist in Hubflo?
  - id: postApiV2ProjectTypes
    intent: Create a project type
    question: How do I define a new project type?
  phrasing_ops: 4
  slug: hubflo-project-type-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The proposal API from Hubflo — 6 operation(s) for proposal.
  name: Hubflo Proposal API
  phrasing_intents:
  - id: getApiV2ProposalsByProposalIdContacts
    intent: List the contacts on a proposal
    question: Who are the contacts on a proposal?
  - id: postApiV2ProposalsByProposalIdIssuances
    intent: Issue a draft proposal
    question: How do I change a draft proposal's status to issued?
  - id: getApiV2ProposalsByIdMetadata
    intent: Get a proposal's metadata
    question: How many times has a contact viewed a proposal?
  - id: getApiV2ProposalsByProposalIdLineItems
    intent: List the line items on a proposal
    question: What line items are on a proposal?
  - id: postApiV2ProposalsByProposalIdLineItems
    intent: Add a line item to a proposal
    question: How do I add a new line item to an existing draft proposal?
  - id: getApiV2Proposals
    intent: List proposals
    question: Which proposals are in progress?
  - id: postApiV2Proposals
    intent: Create a draft proposal
    question: How do I create a new draft proposal?
  - id: getApiV2ProposalsById
    intent: Get a proposal
    question: What is the status and line items of a specific proposal?
  phrasing_ops: 8
  slug: hubflo-proposal-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The smartdoc API from Hubflo — 5 operation(s) for smartdoc.
  name: Hubflo Smartdoc API
  phrasing_intents:
  - id: getApiV2SealTemplatesBySealTemplateIdParties
    intent: List parties on a smartdoc
    question: Who are the parties on a smartdoc template?
  - id: getApiV2SealTemplatesBySealTemplateIdSubmissionsBySubmissionIdSubmitters
    intent: List submitters of a smartdoc submission
    question: Who submitted a smartdoc submission?
  - id: getApiV2SealTemplatesBySealTemplateIdSubmissions
    intent: List a smartdoc's submissions
    question: Which documents a customer submitted against a smartdoc?
  - id: postApiV2SealTemplatesBySealTemplateIdSubmissions
    intent: Submit a smartdoc
    question: How do I submit a smartdoc for signature?
  - id: getApiV2SealTemplates
    intent: List smartdocs
    question: Which smartdocs are available to me?
  - id: getApiV2SealTemplatesById
    intent: Get a smartdoc
    question: What are the details of one smartdoc?
  phrasing_ops: 6
  slug: hubflo-smartdoc-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The tag API from Hubflo — 2 operation(s) for tag.
  name: Hubflo Tag API
  phrasing_intents:
  - id: getApiV2Tags
    intent: List tags
    question: What tags exist in my organization?
  - id: postApiV2Tags
    intent: Create a tag
    question: How do I create a new tag?
  - id: patchApiV2TagsById
    intent: Update a tag
    question: How do I rename a tag?
  - id: deleteApiV2TagsById
    intent: Delete a tag
    question: How do I delete a tag?
  phrasing_ops: 4
  slug: hubflo-tag-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The task API from Hubflo — 6 operation(s) for task.
  name: Hubflo Task API
  phrasing_intents:
  - id: getApiV2TasksByTaskIdContacts
    intent: List contacts assigned to a task
    question: Who is assigned to a particular task?
  - id: getApiV2TasksByTaskIdFiles
    intent: List files on a task
    question: What files are attached to a task?
  - id: postApiV2TasksByTaskIdFiles
    intent: Attach a file to a task
    question: How do I attach a file to a task?
  - id: getApiV2TasksByTaskIdFilesById
    intent: Get one file on a task
    question: How do I fetch a single file attached to a task?
  - id: patchApiV2TasksByTaskIdFilesById
    intent: Rename a file on a task
    question: Can I rename a file already attached to a task?
  - id: getApiV2TasksByTaskIdUsers
    intent: List users assigned to a task
    question: Which users are assigned to a task?
  - id: getApiV2Tasks
    intent: List tasks
    question: What tasks do I have?
  - id: postApiV2Tasks
    intent: Create a task
    question: How do I create a task?
  phrasing_ops: 10
  slug: hubflo-task-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The task_template API from Hubflo — 5 operation(s) for task_template.
  name: Hubflo Task Template API
  phrasing_intents:
  - id: getApiV2TaskTemplatesByTaskTemplateIdSubtaskTemplates
    intent: List a task template's subtasks
    question: What subtask templates are in a task template?
  - id: postApiV2TaskTemplatesByTaskTemplateIdSubtaskTemplates
    intent: Add a subtask template to a task template
    question: How do I add a subtask to an existing task template?
  - id: getApiV2TaskTemplatesByTaskTemplateIdSubtaskTemplatesById
    intent: Get one subtask template
    question: What are the details of a single subtask template?
  - id: patchApiV2TaskTemplatesByTaskTemplateIdSubtaskTemplatesById
    intent: Update a subtask template
    question: Can I rename or change the kind of a subtask template?
  - id: deleteApiV2TaskTemplatesByTaskTemplateIdSubtaskTemplatesById
    intent: Delete a subtask template
    question: How do I remove a subtask from a task template?
  - id: getApiV2TaskTemplatesByTaskTemplateIdUsers
    intent: List users assigned to a task template
    question: Who are the users assigned to a task template?
  - id: getApiV2TaskTemplates
    intent: List task templates
    question: What task templates exist in my organization?
  - id: postApiV2TaskTemplates
    intent: Create a task template
    question: How do I create a reusable task template?
  phrasing_ops: 11
  slug: hubflo-task-template-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The time_tracking API from Hubflo — 2 operation(s) for time_tracking.
  name: Hubflo Time Tracking API
  phrasing_intents:
  - id: getApiV2TimeTrackings
    intent: List time tracking entries
    question: How do I pull all the time entries tracked in Hubflo?
  - id: postApiV2TimeTrackings
    intent: Record a time tracking entry
    question: How do I log how long I spent on a task?
  - id: getApiV2TimeTrackingsById
    intent: Get one time tracking entry
    question: What are the details of a specific time tracking entry?
  - id: patchApiV2TimeTrackingsById
    intent: Update a time tracking entry
    question: Can I edit an existing time tracking entry?
  phrasing_ops: 4
  slug: hubflo-time-tracking-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The webhook API from Hubflo — 4 operation(s) for webhook.
  name: Hubflo Webhook API
  phrasing_intents:
  - id: postApiV2WebhooksByWebhookTargetIdActivation
    intent: Activate a webhook
    question: How do I turn a disabled webhook back on?
  - id: deleteApiV2WebhooksByWebhookTargetIdActivation
    intent: Deactivate a webhook
    question: How do I stop a webhook from receiving events?
  - id: getApiV2WebhooksByWebhookTargetIdWebhookDeliveries
    intent: Audit a webhook's deliveries
    question: Did my webhook receive the events I sent it?
  - id: postApiV2Webhooks
    intent: Create a webhook
    question: How do I receive notifications at my own URL when an event happens?
  - id: deleteApiV2WebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 5
  slug: hubflo-webhook-api
- baseURL: https://app.hubflo.com/api/v2
  baseurl_source: declared
  description: The workspace API from Hubflo — 24 operation(s) for workspace.
  name: Hubflo Workspace API
  phrasing_intents:
  - id: postApiV2WorkspacesByWorkspaceIdArchive
    intent: Archive a workspace
    question: How do I archive a workspace and its chat room?
  - id: deleteApiV2WorkspacesByWorkspaceIdArchive
    intent: Unarchive a workspace
    question: Can I bring back a workspace I archived?
  - id: getApiV2WorkspacesByWorkspaceIdContacts
    intent: List a workspace's contacts
    question: Who are the contacts in a workspace?
  - id: getApiV2WorkspacesByWorkspaceIdContactsById
    intent: Get a workspace contact
    question: How do I look up one contact in a workspace?
  - id: deleteApiV2WorkspacesByWorkspaceIdContactsById
    intent: Remove a contact from a workspace
    question: How do I remove a contact from a workspace?
  - id: postApiV2WorkspacesByWorkspaceIdDefault
    intent: Make a workspace template the default
    question: How do I set a workspace template as the organization default?
  - id: getApiV2WorkspacesByWorkspaceIdEmbeds
    intent: List a workspace's embeds
    question: Which embeds are in a workspace?
  - id: postApiV2WorkspacesByWorkspaceIdEmbeds
    intent: Create an embed in a workspace
    question: How do I add an embed to a workspace?
  phrasing_ops: 41
  slug: hubflo-workspace-api
artifact_total: 69
asyncapis:
- description: ''
  name: Hubflo Webhooks
  slug: hubflo-webhooks
collections:
- collection_type: open
  name: Hubflo chat_room API
  slug: open-hubflo-chat-room-api
- collection_type: open
  name: Hubflo chat_room comment API
  slug: open-hubflo-comment-api
- collection_type: open
  name: Hubflo chat_room company API
  slug: open-hubflo-company-api
- collection_type: open
  name: Hubflo chat_room contact API
  slug: open-hubflo-contact-api
- collection_type: open
  name: Hubflo chat_room custom_field API
  slug: open-hubflo-custom-field-api
- collection_type: open
  name: Hubflo chat_room custom_field_value API
  slug: open-hubflo-custom-field-value-api
- collection_type: open
  name: Hubflo chat_room folder API
  slug: open-hubflo-folder-api
- collection_type: open
  name: Hubflo chat_room form API
  slug: open-hubflo-form-api
- collection_type: open
  name: Hubflo chat_room invoice API
  slug: open-hubflo-invoice-api
- collection_type: open
  name: Hubflo chat_room invoicing_profile API
  slug: open-hubflo-invoicing-profile-api
- collection_type: open
  name: Hubflo chat_room item API
  slug: open-hubflo-item-api
- collection_type: open
  name: Hubflo chat_room member API
  slug: open-hubflo-member-api
- collection_type: open
  name: Hubflo chat_room message API
  slug: open-hubflo-message-api
- collection_type: open
  name: Hubflo chat_room note API
  slug: open-hubflo-note-api
- collection_type: open
  name: Hubflo chat_room organizations API
  slug: open-hubflo-organizations-api
- collection_type: open
  name: Hubflo chat_room ping API
  slug: open-hubflo-ping-api
- collection_type: open
  name: Hubflo chat_room portals API
  slug: open-hubflo-portals-api
- collection_type: open
  name: Hubflo chat_room project API
  slug: open-hubflo-project-api
- collection_type: open
  name: Hubflo chat_room project_section API
  slug: open-hubflo-project-section-api
- collection_type: open
  name: Hubflo chat_room project_type API
  slug: open-hubflo-project-type-api
- collection_type: open
  name: Hubflo chat_room proposal API
  slug: open-hubflo-proposal-api
- collection_type: open
  name: Hubflo chat_room smartdoc API
  slug: open-hubflo-smartdoc-api
- collection_type: open
  name: Hubflo chat_room tag API
  slug: open-hubflo-tag-api
- collection_type: open
  name: Hubflo chat_room task API
  slug: open-hubflo-task-api
- collection_type: open
  name: Hubflo chat_room task_template API
  slug: open-hubflo-task-template-api
- collection_type: open
  name: Hubflo chat_room time_tracking API
  slug: open-hubflo-time-tracking-api
- collection_type: open
  name: Hubflo chat_room webhook API
  slug: open-hubflo-webhook-api
- collection_type: open
  name: Hubflo chat_room workspace API
  slug: open-hubflo-workspace-api
common:
- group: commercial
  href: https://artifacts.apis.io/hubflo/plans/hubflo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubflo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hubflo/capabilities/hubflo-capability-edges.yml
  title: Hubflo Business Capability Map
  type: CapabilityMap
  url: capabilities/hubflo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hubflo/overlays/hubflo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hubflo-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.hubflo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hubflo.readme.io
- group: docs
  title: ''
  type: Documentation
  url: https://hubflo.readme.io/reference/the-hubflo-api
- group: docs
  title: ''
  type: APIReference
  url: https://hubflo.readme.io/reference/the-hubflo-api
- group: start
  title: ''
  type: GettingStarted
  url: https://hubflo.readme.io/reference/getting-started-1
- group: operate
  title: ''
  type: Support
  url: https://support.hubflo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.hubflo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hubflo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.hubflo.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hubflo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hubflo.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.hubflo.com/integrations
- group: auth
  href: https://artifacts.apis.io/hubflo/authentication/hubflo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubflo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hubflo/conventions/hubflo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubflo-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubflo/errors/hubflo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubflo-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/hubflo/rate-limits/hubflo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubflo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hubflo/lifecycle/hubflo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubflo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hubflo/well-known/hubflo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubflo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hubflo/mcp/hubflo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hubflo-mcp.yml
- group: build
  href: https://artifacts.apis.io/hubflo/packages/hubflo-packages.yml
  title: ''
  type: Packages
  url: packages/hubflo-packages.yml
- group: build
  href: https://artifacts.apis.io/hubflo/packages/hubflo-packages.yml
  title: ''
  type: SDKs
  url: packages/hubflo-packages.yml
- group: design
  href: https://artifacts.apis.io/hubflo/conformance/hubflo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubflo-conformance.yml
- group: design
  href: https://artifacts.apis.io/hubflo/data-model/hubflo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubflo-data-model.yml
- group: design
  href: https://artifacts.apis.io/hubflo/asyncapi/hubflo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hubflo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hubflo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hubflo/llms/hubflo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubflo-llms.txt
- group: auth
  href: https://artifacts.apis.io/hubflo/security/hubflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubflo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hubflo/agentic-access/hubflo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubflo-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/hubflo/privacy/hubflo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubflo-privacy-policy.yml
created: '2026-07-17'
description: Hubflo is a client portal platform for service businesses — consultants, agencies, accountants, and professional-service firms — bringing client onboarding, messaging, document management, e-signatures, forms, proposals, invoicing, tasks, and project collaboration into one branded workspace. Hubflo exposes a REST API (v2) at app.hubflo.com/api/v2 with bearer-token authentication, JSON request/response bodies, UUID resource identifiers, page-based pagination, a 1000 request/minute rate limit, and a native webhook system spanning 29 event types across companies, contacts, workspaces, invoices, forms, tasks, and e-signature submissions. Hubflo also publishes official TypeScript and MCP-server packages and a hosted remote MCP server. Backed by Seedcamp.
finops:
- has_sources: true
  method: derived
  name: Hubflo Finops
  primary_unit: subscription
  service_category: ''
  slug: hubflo-finops
  template: false
image: https://xvxiiiwlonqntbzglrdp.supabase.co/storage/v1/object/public/Assets/hubflo-og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at hubflo.readme.io.
  name: Hubflo MCP Server
  slug: hubflo-mcp-yml
modified: '2026-07-19'
name: Hubflo
nav: Providers
network: true
overview: 'Hubflo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Chat Room API, Comment API, Company API, and 25 more. Tagged areas include Client Portal, Professional Services, CRM, Invoicing, and Project Management.


  The Hubflo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hubflo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Hubflo Plans Pricing
  plan_count: 6
  slug: hubflo-plans-pricing
- name: Hubflo Price Estimates
  plan_count: 0
  slug: hubflo-price-estimates
random_paper: 0
rate_limits:
- limit_count: 1
  name: Hubflo Rate Limits
  slug: hubflo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Hubflo API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: hubflo-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 57.5
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hubflo/hubflo-2026-07-25T221612.png
security:
- kind: authentication
  name: Hubflo Authentication
  slug: hubflo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hubflo Domain Security
  slug: hubflo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create and issue a Hubflo invoice
  slug: hubflo-create-and-issue-invoice
  url: https://artifacts.apis.io/hubflo/skills/hubflo-create-and-issue-invoice.md
- name: Create a company and add a contact in Hubflo
  slug: hubflo-create-company-and-contact
  url: https://artifacts.apis.io/hubflo/skills/hubflo-create-company-and-contact.md
- name: Subscribe to Hubflo webhook events
  slug: hubflo-subscribe-to-webhooks
  url: https://artifacts.apis.io/hubflo/skills/hubflo-subscribe-to-webhooks.md
slug: hubflo
tags:
- Client Portal
- Professional Services
- CRM
- Invoicing
- Project Management
- Document Management
- E-Signature
- Onboarding
- Webhook
- Company
website: https://www.hubflo.com
---
