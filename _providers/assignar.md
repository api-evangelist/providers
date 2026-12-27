---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 0
  name: Assignar Agentic Access
  operation_count: 208
  slug: assignar-agentic-access
  summary_line: 208 operations · 102 acting
api_count: 1
apis:
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Activities API from Assignar — 2 operation(s) for activities.
  name: Assignar Activities API
  phrasing_intents:
  - id: getActivities
    intent: List existing activities
    question: What activities are set up in Assignar?
  - id: newActivity
    intent: Create an activity
    question: How do I add a new activity like travel or meals?
  - id: getActivity
    intent: Retrieve an activity
    question: What are the details of one activity?
  - id: updateActivity
    intent: Update an activity
    question: How do I rename an existing activity?
  - id: deleteActivity
    intent: Delete an activity
    question: How do I remove an activity?
  phrasing_ops: 5
  slug: assignar-activities-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Allocations API from Assignar — 3 operation(s) for allocations.
  name: Assignar Allocations API
  phrasing_intents:
  - id: getAllocations
    intent: List all allocations
    question: What allocations exist across the platform?
  - id: 1de7d87a-ee23-4147-935c-3204ebcf64a9
    intent: Get one allocation
    question: How do I look up a single allocation by its ID?
  - id: 7bce061a-68d2-4346-9df1-34cf668b066d
    intent: Get a user's allocation
    question: Which allocation does a specific user have?
  phrasing_ops: 3
  slug: assignar-allocations-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Allowances API from Assignar — 2 operation(s) for allowances.
  name: Assignar Allowances API
  phrasing_intents:
  - id: getAllowances
    intent: List all allowances
    question: What allowances are available to apply for?
  - id: getAllowance
    intent: Get one allowance
    question: What does a specific allowance cover?
  phrasing_ops: 2
  slug: assignar-allowances-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Asset Attachments API from Assignar — 2 operation(s) for asset attachments.
  name: Assignar Asset Attachments API
  phrasing_intents:
  - id: getAssetAttachments
    intent: List asset attachments
    question: Which asset attachments are registered in Assignar?
  - id: postAssetAttachments
    intent: Create an asset attachment
    question: How do I register a new asset attachment?
  - id: getAssetAttachmentsByAttachmentId
    intent: Get an asset attachment
    question: What are the details of one asset attachment?
  - id: putAssetAttachmentsByAttachmentId
    intent: Update an asset attachment
    question: How do I change the charge rate on an existing asset attachment?
  phrasing_ops: 4
  slug: assignar-asset-attachments-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Asset Classes API from Assignar — 2 operation(s) for asset classes.
  name: Assignar Asset Classes API
  phrasing_intents:
  - id: getAssetClasses
    intent: List asset classes
    question: What asset classes exist in Assignar?
  - id: createAssetClass
    intent: Create an asset class
    question: How do I define a new asset class?
  - id: getAssetClassById
    intent: Get an asset class
    question: What are the details of a specific asset class?
  - id: updateAssetClass
    intent: Update an asset class
    question: How do I rename an existing asset class?
  - id: deleteAssetClass
    intent: Delete an asset class
    question: Is there a soft delete for an asset class?
  phrasing_ops: 5
  slug: assignar-asset-classes-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Assets API from Assignar — 5 operation(s) for assets.
  name: Assignar Assets API
  phrasing_intents:
  - id: getAssetList
    intent: List all assets
    question: Which assets are registered in Assignar?
  - id: createAsset
    intent: Create an asset
    question: How do I add a new vehicle or equipment to Assignar?
  - id: getAssetById
    intent: Get an asset
    question: What details are stored for one asset?
  - id: updateAsset
    intent: Update an asset
    question: How do I change an asset's registration number?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset we no longer track?
  - id: getAssetDocuments
    intent: List documents attached to an asset
    question: Which documents are attached to a specific asset?
  - id: postAssetDocument
    intent: Attach a document to an asset
    question: How do I attach a certificate to an asset?
  - id: getAssetDocument
    intent: Get an asset document
    question: What are the details of one document attached to an asset?
  phrasing_ops: 11
  slug: assignar-assets-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Clients API from Assignar — 7 operation(s) for clients.
  name: Assignar Clients API
  phrasing_intents:
  - id: getClients
    intent: List all clients
    question: Which clients exist in Assignar?
  - id: postClient
    intent: Create a client
    question: How do I add a new client with a name and company?
  - id: getClient
    intent: Retrieve a client
    question: How do I look up one client by ID?
  - id: updateClient
    intent: Update a client
    question: How do I change an existing client's email or phone?
  - id: deleteClient
    intent: Delete a client
    question: How do I delete a client?
  - id: getClientInductions
    intent: List a client's inductions
    question: What induction records exist for a client?
  - id: getClientContacts
    intent: List a client's contacts
    question: Who are the contacts on a client?
  - id: postClientContact
    intent: Add a contact to a client
    question: How do I add a contact to a client?
  phrasing_ops: 12
  slug: assignar-clients-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Contacts API from Assignar — 2 operation(s) for contacts.
  name: Assignar Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List all contacts
    question: Which contacts are stored in Assignar?
  - id: postContact
    intent: Create a contact
    question: How do I add a new person to the contact directory?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's email or phone?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from the directory?
  phrasing_ops: 5
  slug: assignar-contacts-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The DigitalDockets API from Assignar — 2 operation(s) for digitaldockets.
  name: Assignar Digital Dockets API
  phrasing_intents:
  - id: getDigitalDocketList
    intent: List digital dockets
    question: Which digital dockets exist in Assignar?
  - id: getDigitalDocketById
    intent: Get a digital docket
    question: How do I fetch one digital docket by its ID?
  phrasing_ops: 2
  slug: assignar-digitaldockets-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Documents API from Assignar — 2 operation(s) for documents.
  name: Assignar Documents API
  phrasing_intents:
  - id: getDocuments
    intent: List the document catalog
    question: Which document definitions exist for my tenant?
  - id: getDocument
    intent: Retrieve a document definition
    question: What type and settings does a specific document definition have?
  phrasing_ops: 2
  slug: assignar-documents-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Form Results API from Assignar — 2 operation(s) for form results.
  name: Assignar Form Results API
  phrasing_intents:
  - id: getFormResults
    intent: List form results
    question: Which form results have been submitted so far?
  - id: getFormResult
    intent: Retrieve a form result
    question: How do I get the full values of one form result?
  phrasing_ops: 2
  slug: assignar-form-results-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Invoices API from Assignar — 6 operation(s) for invoices.
  name: Assignar Invoices API
  phrasing_intents:
  - id: getChargeCodes
    intent: List charge codes
    question: What charge codes are set up for invoicing?
  - id: newChargeCode
    intent: Create a charge code
    question: How do I add a new charge code for a customer?
  - id: getChargeCode
    intent: Get a charge code
    question: What is the label of a specific charge code?
  - id: updateChargeCode
    intent: Update a charge code
    question: Can I change the label on an existing charge code?
  - id: deleteChargeCode
    intent: Delete a charge code
    question: How do I remove a charge code we no longer use?
  - id: getChargeItems
    intent: List charge items
    question: Which charge items are available for billing?
  - id: newChargeItem
    intent: Create a charge item
    question: How do I add a new charge item with a rate?
  - id: getChargeItem
    intent: Get a charge item
    question: What rate is set on a specific charge item?
  phrasing_ops: 15
  slug: assignar-invoices-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Leave Requests API from Assignar — 5 operation(s) for leave requests.
  name: Assignar Leave Requests API
  phrasing_intents:
  - id: postLeaveRequests
    intent: Submit leave requests for field workers
    question: How do I submit leave requests for several field workers at once?
  - id: getLeaveRequests
    intent: List leave requests
    question: Which leave requests have been submitted across the company?
  - id: getLeaveRequestById
    intent: Get a leave request
    question: What are the dates and status of one leave request?
  - id: putLeaveRequestsByLeaveRequestId
    intent: Update a pending leave request
    question: Can I change the dates on a leave request that is still pending?
  - id: putLeaveRequestsByLeaveRequestIdApprove
    intent: Approve a leave request
    question: How do I approve a leave request so it shows as approved?
  - id: putLeaveRequestsByLeaveRequestIdDecline
    intent: Decline a leave request
    question: How do I decline a leave request and leave a comment?
  - id: putLeaveRequestsByLeaveRequestIdCancel
    intent: Cancel a leave request
    question: How do I cancel a leave request before it starts?
  phrasing_ops: 7
  slug: assignar-leave-requests-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Leave Types API from Assignar — 2 operation(s) for leave types.
  name: Assignar Leave Types API
  phrasing_intents:
  - id: getLeaveTypes
    intent: List leave types
    question: What leave types are configured in Assignar?
  - id: getLeaveTypeById
    intent: Get a leave type
    question: How do I look up one leave type by its ID?
  phrasing_ops: 2
  slug: assignar-leave-types-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Order Templates API from Assignar — 2 operation(s) for order templates.
  name: Assignar Order Templates API
  phrasing_intents:
  - id: getOrderTemplates
    intent: List order templates
    question: What order templates are available to me?
  - id: getOrderTemplate
    intent: Retrieve an order template
    question: How do I fetch one order template by id?
  phrasing_ops: 2
  slug: assignar-order-templates-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Orders API from Assignar — 19 operation(s) for orders.
  name: Assignar Orders API
  phrasing_intents:
  - id: getOrders
    intent: List all orders
    question: Which orders have been created in Assignar?
  - id: newOrder
    intent: Create an order
    question: How do I create a new order for a client?
  - id: getOrder
    intent: Retrieve an order
    question: What are the details of a specific order?
  - id: updateOrder
    intent: Update an order
    question: How do I change the status of an existing order?
  - id: deleteOrder
    intent: Delete an order
    question: How do I delete an order?
  - id: getOrderAttachments
    intent: List attachments on an order
    question: Which files are attached to an order?
  - id: postOrderAttachment
    intent: Attach a file to an order
    question: How do I attach a file to an order?
  - id: deleteOrderAttachments
    intent: Remove an attachment from an order
    question: How do I remove a file from an order?
  phrasing_ops: 30
  slug: assignar-orders-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Projects API from Assignar — 11 operation(s) for projects.
  name: Assignar Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects
    question: Which projects exist in Assignar?
  - id: newProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Retrieve a project
    question: What are the details of a project?
  - id: updateProject
    intent: Update a project
    question: How do I change a project's name or address?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: getProjectPayrateGroup
    intent: Get a project's pay rate group
    question: What pay rate group is assigned to a project?
  - id: getProjectInduction
    intent: Get a project's induction
    question: What induction is set up for a project?
  - id: createProjectTaskGroup
    intent: Assign a task group to a project
    question: How do I assign a task group to a project?
  phrasing_ops: 17
  slug: assignar-projects-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Site Diary API from Assignar — 5 operation(s) for site diary.
  name: Assignar Site Diary API
  phrasing_intents:
  - id: getSiteDiaries
    intent: List site diaries
    question: Which site diaries exist for a given date?
  - id: 3fa60d53-b155-4b63-9b5c-b281b0a4a770
    intent: Get a site diary
    question: Can I view one site diary by its ID?
  - id: 8262a0d4-6d97-4ab5-8531-43117a917ee3
    intent: List charge items on a site diary
    question: Which charge items are on a site diary?
  - id: 8262a0d4-6d97-4ab5-8531-43117917ee3
    intent: List timesheets on a site diary
    question: Which timesheets are on a site diary?
  - id: 52792613-0164-4434-bbc3-a9f9b482d7ca
    intent: Get one timesheet on a site diary
    question: Can I view a single timesheet on a site diary?
  phrasing_ops: 5
  slug: assignar-site-diary-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Skills & Competencies API from Assignar — 8 operation(s) for skills & competencies.
  name: Assignar Skills & Competencies API
  phrasing_intents:
  - id: getSkills
    intent: List all skills
    question: What skills are available for workers to hold?
  - id: newSkill
    intent: Create a skill
    question: How do I add a new skill like Forklift Operator?
  - id: getSkill
    intent: Retrieve a skill
    question: What are the details of a specific skill?
  - id: updateSkillId
    intent: Update a skill
    question: Can I rename an existing skill?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I remove a skill we no longer use?
  - id: getInductions
    intent: List all inductions
    question: Which inductions are set up for workers?
  - id: newInduction
    intent: Create an induction
    question: How do I add a new induction like Site Induction?
  - id: getInduction
    intent: Retrieve an induction
    question: What are the details of a specific induction?
  phrasing_ops: 18
  slug: assignar-skills-competencies-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Suppliers API from Assignar — 2 operation(s) for suppliers.
  name: Assignar Suppliers API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers are already in Assignar?
  - id: newSupplier
    intent: Add a supplier
    question: How do I add a new supplier to Assignar?
  - id: getSupplier
    intent: Retrieve a supplier
    question: What details are stored for one supplier?
  - id: updateSupplierId
    intent: Update a supplier
    question: How do I change a supplier's address or phone number?
  - id: deleteSupplier
    intent: Delete a supplier
    question: How do I remove a supplier we no longer use?
  phrasing_ops: 5
  slug: assignar-suppliers-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Tags API from Assignar — 2 operation(s) for tags.
  name: Assignar Tags API
  phrasing_intents:
  - id: getTags
    intent: List all tags
    question: What tags exist in Assignar?
  - id: newTag
    intent: Create a tag
    question: How do I create a new tag?
  - id: getTagById
    intent: Get a tag
    question: What is the name and color of a tag?
  - id: updateTag
    intent: Update a tag
    question: How do I rename an existing tag?
  phrasing_ops: 4
  slug: assignar-tags-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The TaskGroups API from Assignar — 3 operation(s) for taskgroups.
  name: Assignar Task Groups API
  phrasing_intents:
  - id: getTaskGroups
    intent: List task groups
    question: Which task groups exist in Assignar?
  - id: createTaskGroup
    intent: Create a task group
    question: How do I create a new task group?
  - id: getTaskGroupTasks
    intent: List tasks in a task group
    question: Which tasks belong to a particular task group?
  - id: createTaskGroupTask
    intent: Add a task to a task group
    question: How do I add a task to a task group?
  - id: deleteTaskGroupTask
    intent: Remove a task from a task group
    question: How do I take a task out of a task group?
  phrasing_ops: 5
  slug: assignar-taskgroups-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Tasks API from Assignar — 7 operation(s) for tasks.
  name: Assignar Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List all tasks
    question: What tasks are defined in Assignar?
  - id: postTask
    intent: Create a task
    question: How do I add a new task?
  - id: getTask
    intent: Retrieve a task
    question: How do I look up one task by id?
  - id: updateTask
    intent: Update a task
    question: How do I rename an existing task?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  - id: getTaskSkills
    intent: List skills required for a task
    question: Which skills does a task require?
  - id: createTaskSkill
    intent: Add a skill to a task
    question: How do I attach a skill to a task?
  - id: deleteTaskSkill
    intent: Remove a skill from a task
    question: How do I detach a skill from a task?
  phrasing_ops: 12
  slug: assignar-tasks-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Timesheets API from Assignar — 5 operation(s) for timesheets.
  name: Assignar Timesheets API
  phrasing_intents:
  - id: getTimesheetsExpanded
    intent: List timesheets with full details
    question: Can I get every activity, asset and leave entry on a timesheet in one response?
  - id: getTimesheetExpanded
    intent: Get one timesheet with full details
    question: Can I see a single timesheet with its activity, asset and leave entries in full?
  - id: getCodedWorkerTimes
    intent: List coded timesheets for workers
    question: Which timesheets have been coded for workers?
  - id: getCodedTimesheetWeeklyStatus
    intent: Get weekly status of coded timesheets
    question: What is the weekly status of coded timesheets?
  - id: processTimesheet
    intent: Mark a timesheet as processed
    question: How do I mark a completed timesheet as processed?
  phrasing_ops: 5
  slug: assignar-timesheets-api
- baseURL: https://api.assignar.com/v2
  baseurl_source: declared
  description: The Users API from Assignar — 17 operation(s) for users.
  name: Assignar Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users
    question: Who are all the users in Assignar?
  - id: newUser
    intent: Create a user
    question: How do I add a new worker to Assignar?
  - id: getUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's email or address?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user?
  - id: getUserTypes
    intent: List user types
    question: What user types exist?
  - id: getUserType
    intent: Get a user type
    question: What is the definition of one user type?
  - id: getEmploymentTypes
    intent: List employment types
    question: What employment types are available?
  phrasing_ops: 28
  slug: assignar-users-api
artifact_total: 101
common:
- group: commercial
  href: https://artifacts.apis.io/assignar/plans/assignar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assignar-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://assignar.com/category/articles/feed/
- group: other
  href: https://artifacts.apis.io/assignar/capabilities/assignar-capability-edges.yml
  title: Assignar Business Capability Map
  type: CapabilityMap
  url: capabilities/assignar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assignar/agentic-access/assignar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assignar-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/assignar/rules/assignar-rules.yml
  title: ''
  type: Spectral
  url: rules/assignar-rules.yml
- group: design
  href: https://artifacts.apis.io/assignar/json-ld/assignar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assignar-context.jsonld
- group: design
  href: https://artifacts.apis.io/assignar/vocabulary/assignar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assignar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/assignar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assignar/data-model/assignar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assignar-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.assignar.com/
- group: design
  href: https://artifacts.apis.io/assignar/errors/assignar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assignar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assignar/conformance/assignar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assignar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assignar/llms/assignar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assignar-llms.txt
- group: auth
  href: https://artifacts.apis.io/assignar/well-known/assignar-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assignar-status-security.txt
- group: agent
  href: https://artifacts.apis.io/assignar/well-known/assignar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assignar-well-known.yml
- group: other
  href: https://artifacts.apis.io/assignar/hosts/assignar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assignar-hosts.yml
- group: other
  href: https://artifacts.apis.io/assignar/vendors/assignar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assignar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assignar.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.assignar.com/hc/en-au
- group: auth
  title: ''
  type: Security
  url: https://assignar.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://assignar.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://assignar.com/management/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.assignar.com/hc/en-au/categories/4406587316879-Getting-Started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/assignar
- group: auth
  href: https://artifacts.apis.io/assignar/scopes/assignar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/assignar-scopes.yml
- group: auth
  href: https://artifacts.apis.io/assignar/authentication/assignar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assignar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/assignar/security/assignar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assignar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assignar/security/assignar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assignar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assignar/security/assignar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assignar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assignar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.assignar.com/api-docs/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.assignar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.assignar.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://assignar.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://assignar.com/category/articles/
- group: commercial
  href: https://artifacts.apis.io/assignar/terms/assignar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assignar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assignar/privacy/assignar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assignar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assignar/compliance/assignar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assignar-compliance.yml
- group: other
  href: https://artifacts.apis.io/assignar/eligibility/assignar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assignar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assignar/ai-preferences/assignar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assignar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assignar/data-license/assignar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assignar-data-license.yml
created: '2026-09-26'
description: Assignar provides construction software that gives real‑time visibility and operational control for civil contractors, helping manage crews, equipment, compliance, and project performance. The platform supports pay rates, job costing, scheduling, time tracking, safety, AI‑driven insights, reporting, and integrations, aiming to protect margins from field to bottom line.
finops:
- has_sources: true
  method: derived
  name: Assignar Finops
  primary_unit: ''
  service_category: ''
  slug: assignar-finops
  template: true
image: https://assignar.com/wp-content/uploads/2022/05/2022_Assigner_Homepage_Header_v2.jpg
json_schemas:
- name: Activities
  property_count: 0
  slug: assignar-activities
- name: Activity
  property_count: 17
  slug: assignar-activity
- name: Allocation
  property_count: 9
  slug: assignar-allocation
- name: Allocations
  property_count: 0
  slug: assignar-allocations
- name: AssetAttachment
  property_count: 15
  slug: assignar-asset-attachment
- name: AssetClassDetail
  property_count: 10
  slug: assignar-asset-class-detail
- name: AssetClass
  property_count: 4
  slug: assignar-asset-class
- name: AssetClasses
  property_count: 0
  slug: assignar-asset-classes
- name: Asset
  property_count: 21
  slug: assignar-asset-with-tag-id
- name: Asset
  property_count: 22
  slug: assignar-asset-with-tag-part
- name: ChargeCodeRequest
  property_count: 3
  slug: assignar-charge-code-request
- name: ChargeCodeResponse
  property_count: 6
  slug: assignar-charge-code-response
- name: ChargeCodes
  property_count: 0
  slug: assignar-charge-codes
- name: ChargeItem
  property_count: 4
  slug: assignar-charge-item
- name: ChargeItems
  property_count: 0
  slug: assignar-charge-items
- name: ClientContactCreated
  property_count: 4
  slug: assignar-client-contact-created
- name: ClientContactsPayload
  property_count: 3
  slug: assignar-client-contacts-payload
- name: ClientContactsResponse
  property_count: 0
  slug: assignar-client-contacts-response
- name: Client
  property_count: 19
  slug: assignar-client
- name: Clients
  property_count: 0
  slug: assignar-clients
- name: Competencies
  property_count: 0
  slug: assignar-competencies
- name: Competency
  property_count: 6
  slug: assignar-competency
- name: Contact
  property_count: 18
  slug: assignar-contact
- name: Contacts
  property_count: 0
  slug: assignar-contacts
- name: CreateUpdateAssetAttachmentRequest
  property_count: 12
  slug: assignar-create-update-asset-attachment-request
- name: DigitalDocket
  property_count: 15
  slug: assignar-digital-docket
- name: DigitalDockets
  property_count: 14
  slug: assignar-digital-dockets
- name: Document
  property_count: 7
  slug: assignar-document
- name: Documents
  property_count: 0
  slug: assignar-documents
- name: FormResult
  property_count: 26
  slug: assignar-form-result
- name: Induction
  property_count: 4
  slug: assignar-induction
- name: LeaveRequest
  property_count: 24
  slug: assignar-leave-request
- name: LeaveType
  property_count: 4
  slug: assignar-leave-type
- name: OrderActivity
  property_count: 6
  slug: assignar-order-activity
- name: OrderAttachment
  property_count: 7
  slug: assignar-order-attachment
- name: OrderContactsResponse
  property_count: 0
  slug: assignar-order-contacts-response
- name: Order
  property_count: 26
  slug: assignar-order
- name: OrderTaskChargeItemCreated
  property_count: 11
  slug: assignar-order-task-charge-item-created
- name: OrderTask
  property_count: 6
  slug: assignar-order-task
- name: OrderTemplate
  property_count: 13
  slug: assignar-order-template
- name: OrderTemplates
  property_count: 0
  slug: assignar-order-templates
- name: PayCode
  property_count: 10
  slug: assignar-pay-code
- name: ProjectContactCreated
  property_count: 3
  slug: assignar-project-contact-created
- name: ProjectContactsPayload
  property_count: 2
  slug: assignar-project-contacts-payload
- name: ProjectContactsResponse
  property_count: 0
  slug: assignar-project-contacts-response
- name: ProjectCreateResponse
  property_count: 18
  slug: assignar-project-create-response
- name: ProjectRequest
  property_count: 15
  slug: assignar-project-request
- name: ProjectResponse
  property_count: 26
  slug: assignar-project-response
- name: SiteDiary
  property_count: 23
  slug: assignar-site-diary
- name: SkillCreate
  property_count: 2
  slug: assignar-skill-create
- name: Skill
  property_count: 3
  slug: assignar-skill
- name: SkillUpdate
  property_count: 2
  slug: assignar-skill-update
- name: Supplier
  property_count: 20
  slug: assignar-supplier
- name: SupplierWithTagId
  property_count: 20
  slug: assignar-supplier-with-tag-id
- name: Suppliers
  property_count: 0
  slug: assignar-suppliers
- name: Tag
  property_count: 6
  slug: assignar-tag
- name: Tags
  property_count: 0
  slug: assignar-tags
- name: TaskGroup
  property_count: 2
  slug: assignar-task-group
- name: TaskGroups
  property_count: 0
  slug: assignar-task-groups
- name: Task
  property_count: 12
  slug: assignar-task
- name: Tasks
  property_count: 0
  slug: assignar-tasks
- name: TimesheetExpanded
  property_count: 51
  slug: assignar-timesheet-expanded
- name: User
  property_count: 29
  slug: assignar-user
jsonld:
- class_count: 97
  name: Assignar Context
  property_count: 302
  slug: assignar-context
layout: provider
modified: '2026-10-06'
name: Assignar
nav: Providers
network: true
overview: 'Assignar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Activities API, Allocations API, Allowances API, and 22 more. Tagged areas include Construction, Software, Cloud, and Project Management.


  The Assignar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Assignar''s developer surface includes support, getting-started guide, authentication, documentation, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: Assignar Plans Pricing
  plan_count: 1
  slug: assignar-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Assignar API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 4
  slug: assignar-rules
scopes:
- name: Assignar Scopes
  scope_count: 1
  slug: assignar-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.69
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 25.0
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assignar/assignar-2026-10-11T100603.png
security:
- kind: authentication
  name: Assignar Authentication
  slug: assignar-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Assignar Domain Security
  slug: assignar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Assignar Vulnerability Disclosure
  slug: assignar-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Assignar Trust Center
  slug: assignar-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: assignar-create-and-retrieve-contact
  slug: assignar-create-and-retrieve-contact
  url: https://artifacts.apis.io/assignar/skills/assignar-create-and-retrieve-contact.md
- name: assignar-create-order-with-task
  slug: assignar-create-order-with-task
  url: https://artifacts.apis.io/assignar/skills/assignar-create-order-with-task.md
- name: assignar-create-user-with-skill
  slug: assignar-create-user-with-skill
  url: https://artifacts.apis.io/assignar/skills/assignar-create-user-with-skill.md
slug: assignar
tags:
- Construction
- Software
- Cloud
- Project Management
website: https://assignar.com/
---
