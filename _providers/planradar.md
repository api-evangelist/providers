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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 40.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create and manage approval requests for documents, plans, and tickets
  name: PlanRadar Approval Requests V2 API
  phrasing_intents:
  - id: postApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsNodes
    intent: Request approval for the current versions of nodes
    question: How do I get the latest versions of several nodes approved?
  - id: postApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsVersion
    intent: Request approval for one version
    question: Can I request approval for a single version of a file?
  - id: postApiV2ByCustomerIdProjectsByProjectIdApprovalRequests
    intent: Create an approval request
    question: How do I create an approval request for a ticket?
  - id: getApiV2ByCustomerIdProjectsByProjectIdApprovalRequests
    intent: List approval requests
    question: Which approval requests exist in a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsSidebarEntries
    intent: Get approval request menu items
    question: What approval request menu items appear in the sidebar?
  - id: getApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsById
    intent: Get one approval request
    question: How do I look up a single approval request?
  - id: putApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsById
    intent: Update an approval request
    question: Can I edit an existing approval request?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsById
    intent: Delete an approval request
    question: How do I delete an approval request?
  phrasing_ops: 17
  slug: planradar-approval-requests-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create and manage reusable approval workflow templates
  name: PlanRadar Approval Workflows V2 API
  phrasing_intents:
  - id: postApiV2ByCustomerIdApprovalWorkflows
    intent: Create an approval workflow
    question: How do I add a new approval workflow to a customer?
  - id: getApiV2ByCustomerIdApprovalWorkflows
    intent: List approval workflows
    question: Which approval workflows are set up for a customer?
  - id: getApiV2ByCustomerIdApprovalWorkflowsById
    intent: Get one approval workflow
    question: What steps and settings does a specific approval workflow have?
  - id: putApiV2ByCustomerIdApprovalWorkflowsById
    intent: Edit an approval workflow
    question: How do I change the steps of an existing approval workflow?
  - id: deleteApiV2ByCustomerIdApprovalWorkflowsById
    intent: Delete an approval workflow
    question: How do I remove an approval workflow a customer no longer uses?
  - id: getApiV2ByCustomerIdApprovalWorkflowsReviewers
    intent: List reviewers for approval workflows
    question: Who are the potential reviewers for a customer's approval workflows?
  phrasing_ops: 6
  slug: planradar-approval-workflows-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create PlanRadar Components/Plans
  name: PlanRadar Components-Plans API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdComponents
    intent: List components in a project
    question: What components are defined in a PlanRadar project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdComponents
    intent: Create a component and plan
    question: How do I add a new layer to a project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdComponentsById
    intent: Get one component
    question: What is the name and parent of a specific component?
  - id: putApiV1ByCustomerIdProjectsByProjectIdComponentsById
    intent: Rename or re-parent a component
    question: How do I rename a component?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdComponentsById
    intent: Delete a component and its plans
    question: How do I delete a component along with all its plans?
  - id: postApiV1ByCustomerIdProjectsByProjectIdComponentsByIdDeletePlanRevisions
    intent: Delete all plan revisions of a component
    question: How do I remove every version of a component's plan?
  - id: postApiV1ByCustomerIdProjectsByProjectIdComponentsByIdDeleteBimModelRevisions
    intent: Delete all BIM model revisions of a component
    question: How do I remove every version of a component's BIM model?
  - id: getApiV1ByCustomerIdProjectsByProjectIdComponentsByComponentIdPlans
    intent: List a component's plans
    question: Which plans belong to a specific component?
  phrasing_ops: 11
  slug: planradar-components-plans-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create PlanRadar Components/Plans
  name: PlanRadar Components V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsProjectComponents
    intent: List components in a project
    question: What components are in a PlanRadar project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsById
    intent: Get one project component
    question: How do I fetch a single component from a project?
  phrasing_ops: 2
  slug: planradar-components-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: 'Document Management System: browse, manage and copy DMS nodes, ticket attachments and form-field attachments'
  name: PlanRadar DMS API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdDmsNodes
    intent: List files and folders in a project
    question: How do I see all the documents and folders in a PlanRadar project?
  - id: postApiV2ByCustomerIdProjectsByProjectIdDmsNodes
    intent: Create a folder or upload a file
    question: How do I create a folder in a project?
  - id: patchApiV2ByCustomerIdProjectsByProjectIdDmsNodes
    intent: Move or rename many files and folders
    question: How do I move several files to a different folder at once?
  - id: postApiV2ByCustomerIdProjectsByProjectIdDmsNodesTicketAttachmentsByTicketUuid
    intent: Attach a file to a ticket
    question: How do I attach a document to a site inspection ticket?
  - id: postApiV2ByCustomerIdProjectsByProjectIdDmsNodesFormFieldAttachmentsByTicketUuid
    intent: Attach a file to a form field
    question: How do I attach a file to a form field on a ticket?
  - id: patchApiV2ByCustomerIdProjectsByProjectIdDmsNodesFormFieldAttachmentsById
    intent: Rename or recaption a form field attachment
    question: How do I rename a file attached to a form field?
  - id: getApiV2ByCustomerIdProjectsByProjectIdDmsNodesTicketAttachments
    intent: List a project's ticket attachments
    question: Which files are attached to tickets in a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdDmsNodesFormFieldAttachments
    intent: List a project's form field attachments
    question: Which files are attached to form fields in a project?
  phrasing_ops: 44
  slug: planradar-dms-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage your documents in PlanRadar, adding documents to a ticket is covered in the 'Tickets' section
  name: PlanRadar Documents API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdDocuments
    intent: List documents in a project
    question: Which documents are stored in a PlanRadar project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdDocuments
    intent: Upload a document to a project
    question: How do I upload a PDF or DWG into a project?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdDocumentsByDocumentUuid
    intent: Delete a document
    question: How do I remove a document from a project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdDocumentsByDocumentUuid
    intent: Get one document in a project
    question: Can I fetch a single document by its ID?
  - id: putApiV1ByCustomerIdProjectsByProjectIdDocumentsByDocumentUuid
    intent: Rename or update a document
    question: How do I rename a document in a project?
  phrasing_ops: 5
  slug: planradar-documents-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Export tickets as Excel or PDF files
  name: PlanRadar Export API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsExportXls
    intent: Export project tickets as Excel (GET)
    question: Can I export all tickets on a project to Excel with a GET request?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsExportXls
    intent: Export project tickets as Excel (POST)
    question: Can I POST a filter and export tickets as Excel?
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsExportPdf
    intent: Export all tickets as a PDF
    question: What does the default ticket PDF export include?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsExportPdf
    intent: Export tickets as a PDF with a POST body
    question: Can I POST a custom filter for tickets instead of passing it as a query?
  - id: getApiByCustomerIdCheckIfFinishedByUuid
    intent: Check whether an export job is ready
    question: Has my asynchronous export finished?
  phrasing_ops: 5
  slug: planradar-export-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read and manage ticket filters
  name: PlanRadar Filters V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdFilters
    intent: List a project's filters
    question: What filters are saved on a project?
  - id: postApiV2ByCustomerIdProjectsByProjectIdFilters
    intent: Create a project filter
    question: How do I save a new filter on a project?
  - id: postApiV2ByCustomerIdProjectsByProjectIdFiltersCheckNameDuplication
    intent: Check a filter name for duplicates
    question: Is a filter name already taken in a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdFiltersById
    intent: Get one project filter
    question: How do I fetch a single filter by its ID?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdFiltersById
    intent: Delete a project filter
    question: How do I remove a filter from a project?
  - id: putApiV2ByCustomerIdProjectsByProjectIdFiltersById
    intent: Update a project filter
    question: How do I change an existing filter on a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdFiltersFilterableFields
    intent: List fields a project can be filtered on
    question: Which fields can I filter tickets or DMS on?
  - id: getApiV2ByCustomerIdProjectsByProjectIdFiltersListOptions
    intent: List filter option values for a field
    question: What values can a filter field take?
  phrasing_ops: 8
  slug: planradar-filters-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get your PlanRadar forms
  name: PlanRadar Forms API
  phrasing_intents:
  - id: getApiV1ByCustomerIdTicketTypesByTicketTypeId
    intent: Get one ticket type
    question: What settings does one specific ticket type have?
  - id: putApiV1ByCustomerIdTicketTypesByTicketTypeId
    intent: Update a ticket type
    question: How do I rename a ticket type or change its settings?
  - id: deleteApiV1ByCustomerIdTicketTypesByTicketTypeId
    intent: Delete a ticket type
    question: How do I remove a ticket type I no longer use?
  - id: postApiV1ByCustomerIdTicketTypes
    intent: Create a ticket type
    question: How do I add a new ticket type to a customer?
  - id: getApiV1ByCustomerIdTicketTypes
    intent: List a customer's ticket types
    question: What ticket types exist in my customer account?
  phrasing_ops: 5
  slug: planradar-forms-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage forms assigned to projects
  name: PlanRadar Forms / Project API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketTypesProject
    intent: List ticket types assigned to a project
    question: Which ticket types are assigned to a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketTypesProject
    intent: Assign a ticket type to a project
    question: How do I assign a new ticket type to a project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketTypesProjectByTicketTypeProjectId
    intent: Get one project ticket type
    question: What form and list settings does one ticket type have in a project?
  - id: patchApiV1ByCustomerIdProjectsByProjectIdTicketTypesProjectByTicketTypeProjectId
    intent: Update a project ticket type
    question: Can I change the form settings of a ticket type on a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketTypesProjectByTicketTypeProjectId
    intent: Create a project ticket type
    question: How do I create a new ticket type link on a project?
  - id: putApiV1ByCustomerIdProjectsByProjectIdTicketTypesProjectByTicketTypeProjectId
    intent: Replace a project ticket type
    question: Can I replace a ticket type on a project with a different one?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdTicketTypesProjectByTicketTypeProjectId
    intent: Remove a ticket type from a project
    question: What happens to tickets when I remove a ticket type from a project?
  phrasing_ops: 7
  slug: planradar-forms-project-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get your PlanRadar forms
  name: PlanRadar Forms V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketTypesTicketTypeProject
    intent: List a project's forms
    question: What forms are set up on a PlanRadar project?
  phrasing_ops: 1
  slug: planradar-forms-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Gantt V2 API from PlanRadar — 7 operation(s) for gantt v2.
  name: PlanRadar Gantt V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdGanttTasks
    intent: List phases and tasks in a project
    question: What phases and tasks are in a project?
  - id: postApiV2ByCustomerIdProjectsByProjectIdGanttTasks
    intent: Create a phase or task
    question: How do I add a new phase or task to a project?
  - id: putApiV2ByCustomerIdProjectsByProjectIdGanttTasksById
    intent: Update a phase or task
    question: How do I change the details of an existing phase or task?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdGanttTasksById
    intent: Delete a phase or task
    question: How do I remove a phase or task from a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdGanttTasksById
    intent: Get a phase or task
    question: What are the details of one phase or task?
  - id: postApiV2ByCustomerIdProjectsByProjectIdGanttTasksByIdClone
    intent: Clone a phase or task
    question: How do I duplicate a phase or task?
  - id: postApiV2ByCustomerIdProjectsByProjectIdGanttTasksAttachTicket
    intent: Attach tickets to a phase or task
    question: How do I link a ticket to a phase or task?
  - id: postApiV2ByCustomerIdProjectsByProjectIdGanttTasksImport
    intent: Import Gantt tasks from a file
    question: How do I import Gantt tasks from an Excel or CSV file?
  phrasing_ops: 10
  slug: planradar-gantt-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Groups V2 API from PlanRadar — 2 operation(s) for groups v2.
  name: PlanRadar Groups V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdGroups
    intent: List groups
    question: Which groups exist in my customer account?
  - id: postApiV2ByCustomerIdGroups
    intent: Create a group
    question: How do I create a new group for a customer?
  - id: getApiV2ByCustomerIdGroupsById
    intent: Show a group
    question: Who is the leader of a specific group?
  - id: patchApiV2ByCustomerIdGroupsById
    intent: Update a group
    question: How do I rename a group or change its leader?
  - id: deleteApiV2ByCustomerIdGroupsById
    intent: Delete a group
    question: How do I remove a group from a customer?
  phrasing_ops: 5
  slug: planradar-groups-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Attach images to tickets
  name: PlanRadar Images API
  phrasing_intents:
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketImagesByImageUuid
    intent: Attach an image to a ticket from base64
    question: How do I upload a photo to a ticket using a base64-encoded file?
  - id: putApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketImagesByImageUuid
    intent: Update an image caption on a ticket
    question: How do I change the caption on a photo attached to a ticket?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketImagesByImageUuid
    intent: Delete an image from a ticket
    question: How do I remove a photo from a ticket?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketImagesByImageUuidCreateMultipart
    intent: Attach an image to a ticket with multipart upload
    question: How do I upload a large photo to a ticket using multipart upload?
  phrasing_ops: 4
  slug: planradar-images-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Invitation V1 API from PlanRadar — 2 operation(s) for invitation v1.
  name: PlanRadar Invitation V1 API
  phrasing_intents:
  - id: getApiV1ByCustomerIdInvitationsByUserId
    intent: Resend an invitation to a user
    question: How do I resend an invitation to someone who already received one?
  - id: deleteApiV1ByCustomerIdInvitationsByUserId
    intent: Delete an invitation
    question: How do I remove an invitation I sent by mistake?
  - id: postApiV1ByCustomerIdInvitations
    intent: Invite a user to a customer account
    question: How do I invite a new user to a customer account?
  phrasing_ops: 3
  slug: planradar-invitation-v1-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Invitations API from PlanRadar — 6 operation(s) for invitations.
  name: PlanRadar Invitations API
  phrasing_intents:
  - id: deleteApiByCustomerIdInvitationsById
    intent: Delete a customer invitation
    question: How do I cancel an invitation sent to a user on my customer account?
  - id: putApiByCustomerIdInvitationsByIdResendInvitation
    intent: Resend a customer invitation
    question: How do I send an invitation to a user again after it expired?
  - id: getApiByCustomerIdInvitationsSearch
    intent: Search a customer's invitations
    question: Which invitations have been sent to a customer?
  - id: postApiByCustomerIdInvitationsAccept
    intent: Accept an invitation
    question: How do I accept an invitation to a customer's account?
  - id: getApiByCustomerIdInvitationsCountPendingInvitations
    intent: Count pending invitations
    question: How many invitations are still pending for a customer?
  - id: postApi:customerIdInvitations
    intent: Invite a user to a customer
    question: How do I invite a new user to a customer's account?
  phrasing_ops: 6
  slug: planradar-invitations-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the lists that you defined in your account
  name: PlanRadar List API
  phrasing_intents:
  - id: postApiV1ByCustomerIdLists
    intent: Create a list
    question: How do I create a new list with entries?
  - id: getApiV1ByCustomerIdLists
    intent: List a customer's lists
    question: What lists has a customer created?
  - id: getApiV1ByCustomerIdListsById
    intent: Get one list
    question: How do I fetch a single list by its ID?
  - id: putApiV1ByCustomerIdListsById
    intent: Replace a list
    question: How do I overwrite a list's name and entries?
  - id: patchApiV1ByCustomerIdListsById
    intent: Update a list's name or entries
    question: How do I change just the name of a list?
  - id: deleteApiV1ByCustomerIdListsById
    intent: Delete a list
    question: How do I delete a list?
  phrasing_ops: 6
  slug: planradar-list-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the lists that you defined in your account
  name: PlanRadar List V2 API
  phrasing_intents:
  - id: putApiV2ByCustomerIdListsById
    intent: Update a checklist list
    question: How do I rename or reorder items in a checklist list?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketTypesLists
    intent: List a project's checklist lists
    question: What lists are attached to the ticket types of a project?
  phrasing_ops: 2
  slug: planradar-list-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Login API from PlanRadar — 1 operation(s) for login.
  name: PlanRadar Login API
  phrasing_intents:
  - id: getExtendSession
    intent: Extend the current user session
    question: How do I keep my PlanRadar session alive without logging in again?
  phrasing_ops: 1
  slug: planradar-login-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage all your account related notifications
  name: PlanRadar Notifications API
  phrasing_intents:
  - id: getApiV2ByCustomerIdNotificationsByType
    intent: List a customer's notifications
    question: How do I see all new notifications for a customer?
  - id: postApiV2ByCustomerIdNotificationsByTypeMarkAsRead
    intent: Mark all notifications of a type as read
    question: How do I mark all tickets notifications as read?
  - id: getApiV2ByCustomerIdNotificationsCheckNew
    intent: Count unread notifications
    question: How many unread notifications does a customer have?
  - id: postApiV2ByCustomerIdNotificationsByNotificationIdToggleRead
    intent: Toggle one notification's read state
    question: How do I mark a single notification as read or unread?
  phrasing_ops: 4
  slug: planradar-notifications-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Load/Manage plans
  name: PlanRadar Plans V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdPlansById
    intent: Get one plan on a component
    question: How do I read a single plan attached to a component?
  - id: putApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdPlansById
    intent: Update one plan on a component
    question: How do I edit an existing plan on a component?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdPlans
    intent: List plans on a component
    question: What plans exist for a component?
  - id: putApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdPlansByIdSkipApprovalRequest
    intent: Skip the approval request for a plan
    question: How do I skip the approval request for a plan?
  phrasing_ops: 4
  slug: planradar-plans-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage project reports in your account
  name: PlanRadar Project Reports API
  phrasing_intents:
  - id: postApiV1ByCustomerIdProjectsByProjectIdSiteReports
    intent: Create a site report
    question: How do I file a site report on a project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdSiteReports
    intent: List a project's site reports
    question: What site reports have been filed on a project?
  - id: putApiV1ByCustomerIdProjectsByProjectIdSiteReportsByUuid
    intent: Update a site report
    question: Can I edit the details of a site report?
  - id: getApiV1ByCustomerIdProjectsByProjectIdSiteReportsByUuid
    intent: Get a site report
    question: How do I view one site report by its ID?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdSiteReportsByUuid
    intent: Delete a site report
    question: How do I delete a site report?
  - id: postApiV1ByCustomerIdProjectsByProjectIdSiteReportsBySiteReportUuidImage
    intent: Attach an image to a site report
    question: How do I add a photo to a site report?
  - id: putApiV1ByCustomerIdProjectsByProjectIdSiteReportsBySiteReportUuidImageByImageUuid
    intent: Update an image caption on a site report
    question: Can I change the caption on a photo in a site report?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdSiteReportsBySiteReportUuidImageByImageUuid
    intent: Delete an image from a site report
    question: How do I remove a photo from a site report?
  phrasing_ops: 13
  slug: planradar-project-reports-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage project report templates
  name: PlanRadar Project Reports Templates API
  phrasing_intents:
  - id: postApiV1ByCustomerIdSiteReportTemplates
    intent: Create a site report template
    question: How do I upload a PDF form file and title to make a site report template?
  - id: getApiV1ByCustomerIdSiteReportTemplates
    intent: List a customer's report templates
    question: Which report templates does my customer have?
  - id: putApiV1ByCustomerIdSiteReportTemplatesByUuid
    intent: Update a site report template
    question: How do I change the title or visibility of a report template?
  - id: getApiV1ByCustomerIdSiteReportTemplatesByUuid
    intent: Get a site report template
    question: What does a particular site report template look like?
  - id: deleteApiV1ByCustomerIdSiteReportTemplatesByUuid
    intent: Delete a site report template
    question: How do I delete a report template I no longer use?
  - id: getApiV1ByCustomerIdSiteReportTemplatesByUuidClone
    intent: Clone a site report template
    question: How do I make a duplicate of an existing report template?
  phrasing_ops: 6
  slug: planradar-project-reports-templates-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read your projects, add or remove members to the project
  name: PlanRadar Projects API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdMemberships
    intent: List members of a project
    question: Who is a member of a specific project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdProjectGroups
    intent: List groups in a project
    question: Which groups are in a project?
  - id: getApiV1ByCustomerIdProjectsByProjectIdUsers
    intent: List users in a project
    question: Who are the users on a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdAddMemberToProject
    intent: Add users to a project
    question: How do I assign a user to a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdRemoveMemberFromProject
    intent: Remove a user from a project
    question: How do I take a user off a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdAddGroupToProject
    intent: Add groups to a project
    question: How do I add a group to a project?
  - id: putApiV1ByCustomerIdProjectsByProjectIdUpdateProjectMemberRole
    intent: Change a user's role in a project
    question: How do I change a user's role in a project?
  - id: getApiV1ByCustomerIdProjects
    intent: List a customer's projects
    question: What projects does my customer have?
  phrasing_ops: 16
  slug: planradar-projects-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read your projects
  name: PlanRadar Projects V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdProjectGroups
    intent: List the groups on a project
    question: Which groups are assigned to a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdMemberships
    intent: List a project's members and permissions
    question: Who has access to a project and with what permissions?
  - id: getApiV2ByCustomerIdProjectsMyProjects
    intent: List all projects
    question: What projects does the logged-in user have access to?
  - id: getApiV2ByCustomerIdProjects
    intent: List projects with search and sort
    question: How do I find projects by name?
  phrasing_ops: 4
  slug: planradar-projects-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get all the report templates of your account in order to be able to export tickets with them
  name: PlanRadar Report Templates V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdReportTemplates
    intent: List a customer's report templates
    question: What report templates does a customer have?
  phrasing_ops: 1
  slug: planradar-report-templates-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the roles that you have defined in your account
  name: PlanRadar Roles API
  phrasing_intents:
  - id: getApiV1ByCustomerIdRoles
    intent: List roles for a customer
    question: What roles exist for my customer?
  phrasing_ops: 1
  slug: planradar-roles-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage roles defined in your account
  name: PlanRadar Roles V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdRoles
    intent: List roles for a customer account
    question: What roles are defined for a customer account?
  phrasing_ops: 1
  slug: planradar-roles-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage site view runs, points, and attachments
  name: PlanRadar Site View API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewRuns
    intent: List Site View runs for a component
    question: What Site View runs have been captured for a component?
  - id: postApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewRuns
    intent: Create a Site View run
    question: How do I start a new Site View run for a component?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewRunsById
    intent: Get one Site View run
    question: What is the status of a specific Site View run?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewRunsById
    intent: Delete a Site View run
    question: How do I delete a Site View run?
  - id: putApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewRunsById
    intent: Update a Site View run
    question: How do I update an existing Site View run?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewPoints
    intent: List Site View points for a component
    question: Where are the Site View points captured for a component?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewPointsById
    intent: Get one Site View point
    question: What is the position of a single Site View point?
  - id: getApiV2ByCustomerIdProjectsByProjectIdComponentsByComponentIdSiteViewPointsByPointIdPointHistory
    intent: Get Site View point history
    question: What changes have been made to a Site View point over time?
  phrasing_ops: 17
  slug: planradar-site-view-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Steps V2 API from PlanRadar — 2 operation(s) for steps v2.
  name: PlanRadar Steps V2 API
  phrasing_intents:
  - id: postApiV2ByCustomerIdProjectsByProjectIdApprovalRequestsByApprovalRequestIdSteps
    intent: Add a step to a completed approval request
    question: Can I add a step to an approval request that has already been completed?
  - id: putApiV2ByCustomerIdApprovalWorkflowsByApprovalWorkflowIdStepsByStepIdUpdateWorkflowStep
    intent: Update a step in a global approval workflow
    question: How do I change the details of a step in a global approval workflow?
  phrasing_ops: 2
  slug: planradar-steps-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: New APIs to manage all ticket related attachments (Audio, Video, Images, Documents)
  name: PlanRadar Ticket Attachments API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachments
    intent: List attachments on a ticket
    question: What images, videos and documents are attached to a site inspection ticket?
  - id: postApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachments
    intent: Upload an attachment to a ticket
    question: How do I attach a photo or document to a site inspection ticket?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachmentsByAttachmentId
    intent: Get one ticket attachment
    question: Can I download a single photo or document attached to a ticket?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachmentsByAttachmentId
    intent: Delete a ticket attachment
    question: How do I remove one photo or document from a ticket?
  - id: putApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachmentsByAttachmentId
    intent: Update a ticket attachment
    question: Can I rename or relabel an attachment already on a ticket?
  - id: postApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachmentsBatchDelete
    intent: Delete several ticket attachments at once
    question: Can I remove multiple photos from a ticket in one request?
  - id: postApiV2ByCustomerIdProjectsByProjectIdTicketsByTicketUuidAttachmentsBatchExport
    intent: Export several ticket attachments at once
    question: Can I download all the photos attached to a ticket in one go?
  phrasing_ops: 7
  slug: planradar-ticket-attachments-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Ticket Imports API from PlanRadar — 1 operation(s) for ticket imports.
  name: PlanRadar Ticket Imports API
  phrasing_intents:
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketImports
    intent: Import tickets from a file into a project
    question: How do I import a CSV of tickets into a PlanRadar project?
  phrasing_ops: 1
  slug: planradar-ticket-imports-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: All operations on PlanRadar tickets
  name: PlanRadar Tickets API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsLoad
    intent: Load all tickets in a project
    question: How do I load every ticket in a project at once?
  - id: putApiV1ByCustomerIdProjectsByProjectIdTicketsMultiUpdate
    intent: Update many tickets matching a filter
    question: Can I bulk update tickets that match a filter?
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsByUuid
    intent: Get one ticket by UUID
    question: How do I look up a single ticket by its UUID?
  - id: putApiV1ByCustomerIdProjectsByProjectIdTicketsByUuid
    intent: Update one ticket
    question: How do I edit a single ticket's fields?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdTicketsByUuid
    intent: Delete one ticket
    question: How do I delete a single ticket?
  - id: getApiV1ByCustomerIdProjectsByProjectIdTickets
    intent: List tickets with children in one page
    question: How do I list tickets with their children in a single response?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTickets
    intent: Create a ticket
    question: How do I create a new ticket in a project?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsByUuidComment
    intent: Comment on a ticket
    question: How do I add a comment to a ticket?
  phrasing_ops: 10
  slug: planradar-tickets-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: All operations on PlanRadar tickets
  name: PlanRadar Tickets V2 API
  phrasing_intents:
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsJournals
    intent: Export all ticket journals in a project
    question: How do I sync every journal entry from all tickets in a project at once?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTickets
    intent: List tickets in a project
    question: How do I list every ticket in a project for an ERP sync?
  - id: postApiV2ByCustomerIdProjectsByProjectIdTickets
    intent: Create a ticket
    question: How do I create a new defect or issue ticket in a project?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsTicketsPosition
    intent: Get ticket positions in a project
    question: How do I get the position of every ticket in a project?
  - id: postApiV2ByCustomerIdProjectsByProjectIdTicketsExportXls
    intent: Export filtered tickets as Excel
    question: How do I export tickets from a project as an Excel file?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsByUuidSingleTicketExport
    intent: Export one ticket as Excel
    question: How do I export a single ticket as an Excel file?
  - id: getApiV2ByCustomerIdProjectsByProjectIdTicketsByUuid
    intent: Get a ticket
    question: How do I read the details of one ticket by its UUID?
  - id: deleteApiV2ByCustomerIdProjectsByProjectIdTicketsByUuid
    intent: Delete a ticket
    question: How do I delete a single ticket by its UUID?
  phrasing_ops: 25
  slug: planradar-tickets-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage all users in your account
  name: PlanRadar Users V1 API
  phrasing_intents:
  - id: getApiV1ByCustomerIdUsers
    intent: List a customer's users
    question: Which users has my customer created?
  - id: postApiV1ByCustomerIdUsers
    intent: Create a user
    question: How do I add a new user to my customer account?
  - id: getApiV1ByCustomerIdUsersByUserId
    intent: Get a customer user
    question: What are the details of one user in my customer account?
  - id: deleteApiV1ByCustomerIdUsersByUserId
    intent: Delete a customer user
    question: How do I remove a user from my customer account?
  - id: putApiV1ByCustomerIdUsersByUserId
    intent: Update a customer user
    question: How do I change a user's name or email in my customer account?
  - id: putApiV1ByCustomerIdUsersDowngradeUserToSubcontractor
    intent: Downgrade a user to subcontractor
    question: How do I change a user's role to subcontractor?
  - id: postApiV1ByCustomerIdUsersActivateUser
    intent: Reactivate a deactivated user
    question: How do I reactivate a user who was deactivated?
  - id: getApiV1ByCustomerIdUsersExportUsersXls
    intent: Export a customer's users to Excel
    question: Can I download all my customer's users as an Excel file?
  phrasing_ops: 8
  slug: planradar-users-v1-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The videos API from PlanRadar — 3 operation(s) for videos.
  name: PlanRadar Videos API
  phrasing_intents:
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketVideosList
    intent: List videos on a ticket
    question: Which videos have been attached to a site inspection ticket?
  - id: putApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketVideosByVideoUuid
    intent: Update a ticket video's caption
    question: How do I change the caption on a video attached to a ticket?
  - id: deleteApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketVideosByVideoUuid
    intent: Delete a video from a ticket
    question: How do I remove a video from a site inspection ticket?
  - id: getApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketVideosByVideoUuid
    intent: Get one ticket video
    question: What is the caption and duration of a single video on a ticket?
  - id: postApiV1ByCustomerIdProjectsByProjectIdTicketsByTicketUuidTicketVideos
    intent: Attach a video to a ticket
    question: How do I attach a video to a site inspection ticket?
  phrasing_ops: 5
  slug: planradar-videos-api
artifact_total: 83
asyncapis:
- description: ''
  name: Planradar Webhooks
  slug: planradar-webhooks
collections:
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 API
  slug: open-planradar-approval-requests-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Approval Workflows V2 API
  slug: open-planradar-approval-workflows-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Components-Plans API
  slug: open-planradar-components-plans-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Components V2 API
  slug: open-planradar-components-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 DMS API
  slug: open-planradar-dms-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Documents API
  slug: open-planradar-documents-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Export API
  slug: open-planradar-export-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Filters V2 API
  slug: open-planradar-filters-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms API
  slug: open-planradar-forms-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms / Project API
  slug: open-planradar-forms-project-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms V2 API
  slug: open-planradar-forms-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Gantt V2 API
  slug: open-planradar-gantt-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Groups V2 API
  slug: open-planradar-groups-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Images API
  slug: open-planradar-images-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Invitation V1 API
  slug: open-planradar-invitation-v1-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Invitations API
  slug: open-planradar-invitations-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 List API
  slug: open-planradar-list-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 List V2 API
  slug: open-planradar-list-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Login API
  slug: open-planradar-login-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Notifications API
  slug: open-planradar-notifications-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Plans V2 API
  slug: open-planradar-plans-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Project Reports API
  slug: open-planradar-project-reports-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Project Reports Templates API
  slug: open-planradar-project-reports-templates-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Projects API
  slug: open-planradar-projects-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Projects V2 API
  slug: open-planradar-projects-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Report Templates V2 API
  slug: open-planradar-report-templates-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Roles API
  slug: open-planradar-roles-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Roles V2 API
  slug: open-planradar-roles-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Site View API
  slug: open-planradar-site-view-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Steps V2 API
  slug: open-planradar-steps-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Ticket Attachments API
  slug: open-planradar-ticket-attachments-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Ticket Imports API
  slug: open-planradar-ticket-imports-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Tickets API
  slug: open-planradar-tickets-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Tickets V2 API
  slug: open-planradar-tickets-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Users V1 API
  slug: open-planradar-users-v1-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 videos API
  slug: open-planradar-videos-api
common:
- group: commercial
  href: https://artifacts.apis.io/planradar/plans/planradar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planradar-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/planradar/capabilities/planradar-capability-edges.yml
  title: PlanRadar Business Capability Map
  type: CapabilityMap
  url: capabilities/planradar-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/planradar/security/planradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planradar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/planradar/authentication/planradar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planradar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.planradar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.planradar.com/hc/en-gb/categories/15480406372381
- group: docs
  title: ''
  type: Documentation
  url: https://help.planradar.com/hc/en-gb/articles/15480453097373-Open-API-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.planradar.com/api-docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.planradar.com/quick-start-guides/welcome/
- group: operate
  title: ''
  type: Support
  url: https://help.planradar.com/hc
- group: company
  title: ''
  type: Blog
  url: https://www.planradar.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planradar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.planradar.com/registration/
- group: start
  title: ''
  type: Login
  url: https://planradar.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planradar.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planradar.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.planradar.com/connect/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.planradar.com/hc/en-gb/articles/28730384282653
- group: design
  href: https://artifacts.apis.io/planradar/errors/planradar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planradar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planradar/conventions/planradar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planradar-conventions.yml
- group: design
  href: https://artifacts.apis.io/planradar/data-model/planradar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planradar-data-model.yml
- group: agent
  href: https://artifacts.apis.io/planradar/mcp/planradar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/planradar-mcp.yml
- group: design
  href: https://artifacts.apis.io/planradar/conformance/planradar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planradar-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.planradar.com/data-security-and-privacy-at-planradar/
- group: auth
  href: https://artifacts.apis.io/planradar/security/planradar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planradar-trust-center.yml
- group: design
  href: https://artifacts.apis.io/planradar/lifecycle/planradar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planradar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planradar/asyncapi/planradar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/planradar-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/planradar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/planradar/llms/planradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planradar-llms.txt
- group: other
  href: https://artifacts.apis.io/planradar/overlays/planradar-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/planradar-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/planradar/changelog/planradar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/planradar-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/planradar/terms/planradar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planradar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planradar/eligibility/planradar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planradar-eligibility.yml
- group: other
  href: https://artifacts.apis.io/planradar/privacy/planradar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planradar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planradar/compliance/planradar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/planradar-compliance.yml
created: '2026-07-17'
description: PlanRadar is a SaaS platform for construction and real estate documentation, defect and task management, and site inspections, used by builders, owners, facility managers, architects and engineers in more than 75 countries. Its secure REST Open API (v1 and v2) lets Pro and Enterprise customers read and manage projects, tickets, documents, DMS nodes, forms, plans, roles, approval requests and workflows, and Site View captures, generate asynchronous Excel and PDF exports, and subscribe to event webhooks. PlanRadar Connect, built on Workato, layers 200+ no-code integrations on top of the API for tools such as SharePoint, Power BI, Salesforce, Procore, SAP, Jira and Slack.
finops:
- has_sources: true
  method: derived
  name: PlanRadar Finops
  primary_unit: user
  service_category: ''
  slug: planradar-finops
  template: false
image: https://www.planradar.com/wp-content/themes/planradar/images/favicon_192.png
layout: provider
modified: '2026-07-20'
name: PlanRadar
nav: Providers
network: true
overview: 'PlanRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Approval Requests V2 API, Approval Workflows V2 API, Components-Plans API, and 33 more. Tagged areas include Company, Construction, Real Estate, Project Management, and Documentation.


  The PlanRadar catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PlanRadar''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: PlanRadar Plans Pricing
  plan_count: 4
  slug: planradar-plans-pricing
- name: PlanRadar Price Estimates
  plan_count: 0
  slug: planradar-price-estimates
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: PlanRadar API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 13
  slug: planradar-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.53
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 46.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 55.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/planradar/planradar-2026-08-17T081300.png
security:
- kind: authentication
  name: PlanRadar Authentication
  slug: planradar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PlanRadar Domain Security
  slug: planradar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: PlanRadar Trust Center
  slug: planradar-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Raise a PlanRadar document approval request
  slug: planradar-approval-request
  url: https://artifacts.apis.io/planradar/skills/planradar-approval-request.md
- name: Create a PlanRadar ticket with a document
  slug: planradar-create-ticket
  url: https://artifacts.apis.io/planradar/skills/planradar-create-ticket.md
- name: Export PlanRadar project tickets to Excel or PDF
  slug: planradar-export-tickets
  url: https://artifacts.apis.io/planradar/skills/planradar-export-tickets.md
slug: planradar
tags:
- Company
- Construction
- Real Estate
- Project Management
- Documentation
- Defect Management
- Field Service Management
- Facility Management
- BIM
- Software-as-a-Service
website: https://www.planradar.com/
---
