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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 189
  human_in_the_loop: 0
  name: Pipedrive Agentic Access
  operation_count: 360
  slug: pipedrive-agentic-access
  summary_line: 360 operations · 189 acting
api_count: 3
apis:
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: 'Activities are appointments/tasks/events on a calendar that can be associated with a deal, a lead, a person and an organization. Activities can be of different type (such as call, meeting, lunch or a '
  name: Pipedrive Activities API
  phrasing_intents:
  - id: getActivities
    intent: List activities
    question: What calls, meetings and tasks are scheduled on my calendar?
  - id: addActivity
    intent: Add a calendar activity
    question: How do I schedule a call or meeting on a contact's calendar?
  - id: deleteActivity
    intent: Delete an activity
    question: How do I remove a scheduled meeting from the calendar?
  - id: getActivity
    intent: Get an activity
    question: What are the details of one activity?
  - id: updateActivity
    intent: Update an activity
    question: Can I reschedule an existing activity?
  phrasing_ops: 5
  slug: pipedrive-activities-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Activity fields represent different fields that an activity has.
  name: Pipedrive ActivityFields API
  phrasing_intents:
  - id: getActivityFields
    intent: List activity fields
    question: What activity fields are available for tasks and events?
  - id: getActivityField
    intent: Get one activity field
    question: How do I see the metadata for a single activity field?
  phrasing_ops: 2
  slug: pipedrive-activityfields-api
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: Beta endpoints are endpoints that may have changes without a regular 60-90 day notice period.
  name: Pipedrive Beta API
  phrasing_intents:
  - id: getProjectFields
    intent: List project custom fields
    question: What custom fields exist on projects in my company?
  - id: addProjectField
    intent: Create a project custom field
    question: How do I add a custom field to projects?
  - id: getProjectField
    intent: Get one project field
    question: What type and options does a specific project field have?
  - id: updateProjectField
    intent: Update a project custom field
    question: Can I rename a project field or change its visibility?
  - id: deleteProjectField
    intent: Delete a project custom field
    question: How do I remove a custom field from projects?
  - id: addProjectFieldOptions
    intent: Add options to a project field
    question: How do I add new options to an enum or set project field?
  - id: deleteProjectFieldOptions
    intent: Remove options from a project field
    question: How do I delete options from a project field?
  - id: updateProjectFieldOptions
    intent: Update options on a project field
    question: Can I rename or reorder the options of a project field?
  phrasing_ops: 24
  slug: pipedrive-beta-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Billing is responsible for handling your subscriptions, payments, plans and add-ons.
  name: Pipedrive Billing API
  phrasing_intents:
  - id: getCompanyAddons
    intent: List billing add-ons for a company
    question: Which billing add-ons are available to my company?
  phrasing_ops: 1
  slug: pipedrive-billing-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Channels API allows you to integrate your existing messaging channels into Pipedrive through [Messaging app extension](https://pipedrive.readme.io/docs/messaging-app-extension). It enables you to mana
  name: Pipedrive Channels API
  phrasing_intents:
  - id: addChannel
    intent: Add a messaging channel
    question: How do I connect my messaging platform's channel to Pipedrive?
  - id: deleteChannel
    intent: Delete a messaging channel
    question: How do I disconnect a messaging channel from Pipedrive?
  - id: receiveMessage
    intent: Receive an incoming message
    question: How do I import an incoming message from my messaging platform?
  - id: deleteConversation
    intent: Delete a conversation
    question: How do I delete a conversation from a messaging channel?
  phrasing_ops: 4
  slug: pipedrive-channels-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Supported currencies which can be used to represent the monetary value of a deal, or a value of any monetary type custom field. The `Currency.code` field must be used to point to a currency. `Currency
  name: Pipedrive Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List supported currencies
    question: Which currencies can I use for deals and custom fields?
  phrasing_ops: 1
  slug: pipedrive-currencies-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Deal fields represent the near-complete schema for a deal in the context of the company of the authorized user. Each company can have a different schema for their deals, with various custom fields. In
  name: Pipedrive DealFields API
  phrasing_intents:
  - id: getDealFields
    intent: List deal custom fields
    question: What custom fields are defined on deal records?
  - id: addDealField
    intent: Add a deal custom field
    question: How do I add a custom field to deal records?
  - id: deleteDealFields
    intent: Delete several deal fields at once
    question: Can I delete multiple deal fields in one request?
  - id: getDealField
    intent: Get one deal field
    question: What type and options does a specific deal field have?
  - id: deleteDealField
    intent: Delete one deal field
    question: How do I delete a single custom field from deals?
  - id: updateDealField
    intent: Update a deal field
    question: Can I rename an existing deal field?
  - id: getDealFieldsByFieldCode
    intent: Get a deal field by its field code
    question: What are the details of the deal field with a given field code?
  - id: patchDealFieldsByFieldCode
    intent: Update a custom deal field's settings
    question: Can I change the description of a custom deal field by its field code?
  phrasing_ops: 12
  slug: pipedrive-dealfields-api
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: Deal installments are scheduled payment entries attached to a deal, enabling split payment arrangements.
  name: Pipedrive DealInstallments API
  phrasing_intents:
  - id: getInstallments
    intent: List installments on deals
    question: Which installments are attached to a list of deals?
  - id: postInstallment
    intent: Add an installment to a deal
    question: How do I split a deal into installments?
  - id: updateInstallment
    intent: Edit an installment on a deal
    question: Can I change the amount or billing date of an installment?
  - id: deleteInstallment
    intent: Remove an installment from a deal
    question: Can I delete an installment I already added to a deal?
  phrasing_ops: 4
  slug: pipedrive-dealinstallments-api
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: Deal products are goods or services attached to a deal. Each deal product links a product to a deal with configurable quantity, pricing, and discounts, and contributes to the total value of the deal.
  name: Pipedrive DealProducts API
  phrasing_intents:
  - id: getDealsProducts
    intent: Get products attached to several deals
    question: Which products are attached to a batch of deals?
  - id: getDealProducts
    intent: List products on one deal
    question: What products are attached to a specific deal?
  - id: addDealProduct
    intent: Add a product to a deal
    question: How do I add a product to a deal with a quantity and price?
  - id: deleteManyDealProducts
    intent: Remove several products from a deal
    question: How do I remove multiple products from a deal?
  - id: updateDealProduct
    intent: Update a product on a deal
    question: Can I change the quantity or price of a product on a deal?
  - id: deleteDealProduct
    intent: Remove one product from a deal
    question: How do I detach a single product from a deal?
  - id: addManyDealProducts
    intent: Add several products to a deal
    question: Can I add multiple products to a deal in one request?
  phrasing_ops: 7
  slug: pipedrive-dealproducts-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Deals represent ongoing, lost or won sales to an organization or to a person. Each deal has a monetary value and must be placed in a stage. Deals can be owned by a user, and followed by one or many us
  name: Pipedrive Deals API
  phrasing_intents:
  - id: getArchivedDeals
    intent: List archived deals
    question: Which deals have been archived in Pipedrive?
  - id: getDealsSummary
    intent: Summarize open and won deals
    question: What is the total value of my open and won deals?
  - id: getArchivedDealsSummary
    intent: Summarize archived deals
    question: What does the summary of my archived deals look like?
  - id: getDealsTimeline
    intent: Chart open and won deals over time
    question: How have my won deals trended over the last quarter?
  - id: getArchivedDealsTimeline
    intent: Get an archived deals timeline
    question: How many won deals did I close in each month of last year?
  - id: getDealChangelog
    intent: List changes made to a deal
    question: What has changed on a deal over time?
  - id: duplicateDeal
    intent: Duplicate a deal
    question: Can I make a copy of a deal to start a new deal?
  - id: getDealFiles
    intent: List files attached to a deal
    question: Which files are attached to a deal?
  phrasing_ops: 32
  slug: pipedrive-deals-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Files are documents of any kind (images, spreadsheets, text files, etc.) that are uploaded to Pipedrive, and usually associated with a particular deal, person, organization, product, note or activity.
  name: Pipedrive Files API
  phrasing_intents:
  - id: getFiles
    intent: List uploaded files
    question: Which files have been uploaded to Pipedrive?
  - id: addFile
    intent: Upload a file to an item
    question: How do I upload a document and attach it to a deal?
  - id: addFileAndLinkIt
    intent: Create a remote file linked to an item
    question: Can I create a Google Drive file and link it to a deal?
  - id: linkFileToItem
    intent: Link an existing remote file to an item
    question: How do I link a Google Drive file I already have to a deal?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file I no longer need?
  - id: getFile
    intent: Get a file's details
    question: What are the details of a specific uploaded file?
  - id: updateFile
    intent: Rename or redescribe a file
    question: Can I rename an uploaded file?
  - id: downloadFile
    intent: Download a file
    question: How do I download an uploaded file?
  phrasing_ops: 8
  slug: pipedrive-files-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Each filter is essentially a set of data validation conditions. A filter of the same kind can be applied when fetching a list of deals, leads, persons, organizations or products in the context of a pi
  name: Pipedrive Filters API
  phrasing_intents:
  - id: deleteFilters
    intent: Delete several filters at once
    question: Can I remove multiple saved filters in one request?
  - id: getFilters
    intent: List all saved filters
    question: What saved filters do I have in Pipedrive?
  - id: addFilter
    intent: Create a saved filter
    question: How do I save a list of deals that match certain conditions?
  - id: getFilterHelpers
    intent: List filter condition helpers
    question: What condition helpers are available when building filters?
  - id: deleteFilter
    intent: Delete one saved filter
    question: How do I remove a single saved filter?
  - id: getFilter
    intent: Get one saved filter
    question: What conditions does a specific saved filter use?
  - id: updateFilter
    intent: Update a saved filter
    question: How do I change the conditions of an existing filter?
  phrasing_ops: 7
  slug: pipedrive-filters-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Goals help your team meet your sales targets. There are three types of goals - company, team and user.
  name: Pipedrive Goals API
  phrasing_intents:
  - id: addGoal
    intent: Create a sales goal
    question: How do I set a company goal that tracks deals started or closed?
  - id: getGoals
    intent: Find goals
    question: Which goals are active right now?
  - id: updateGoal
    intent: Update a goal
    question: Can I change the target or duration of an existing goal?
  - id: deleteGoal
    intent: Delete a goal
    question: How do I remove a goal I no longer need?
  - id: getGoalResult
    intent: Get a goal's progress
    question: How far along is a goal toward its target?
  phrasing_ops: 5
  slug: pipedrive-goals-api
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: Ordered reference objects, pointing to either deals, persons, organizations, leads, products, files or mail attachments.
  name: Pipedrive ItemSearch API
  phrasing_intents:
  - id: searchItem
    intent: Search across deals, persons, organizations and other items
    question: How do I search for a company name across deals and organizations in one query?
  - id: searchItemByField
    intent: Search a field's values in one item type
    question: How do I autocomplete a custom field value for deals?
  phrasing_ops: 2
  slug: pipedrive-itemsearch-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: 'Lead labels allow you to visually categorize your leads. There are three default lead labels: hot, cold, and warm, but you can add as many new custom labels as you want.'
  name: Pipedrive LeadLabels API
  phrasing_intents:
  - id: getLeadLabels
    intent: List lead labels
    question: What lead labels exist in my pipeline?
  - id: addLeadLabel
    intent: Create a lead label
    question: How do I add a custom label to my leads?
  - id: updateLeadLabel
    intent: Rename or recolor a lead label
    question: Can I change the name of an existing lead label?
  - id: deleteLeadLabel
    intent: Delete a lead label
    question: How do I remove a lead label I no longer use?
  phrasing_ops: 4
  slug: pipedrive-leadlabels-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: 'Leads are potential deals stored in Leads Inbox before they are archived or converted to a deal. Each lead needs to be named (using the `title` field) and be linked to a person or an organization. In '
  name: Pipedrive Leads API
  phrasing_intents:
  - id: getLeads
    intent: List active leads
    question: Which leads are still open and not archived?
  - id: addLead
    intent: Create a lead
    question: How do I add a new lead from my integration?
  - id: getArchivedLeads
    intent: List archived leads
    question: What leads have been archived?
  - id: getLead
    intent: Get a lead
    question: What are the details of one lead?
  - id: updateLead
    intent: Update a lead
    question: Can I change a lead's value or owner?
  - id: deleteLead
    intent: Delete a lead
    question: How do I permanently remove a lead?
  - id: getLeadUsers
    intent: List users who can access a lead
    question: Who has access to a particular lead?
  - id: searchLeads
    intent: Search leads
    question: How do I find leads by title or notes?
  phrasing_ops: 10
  slug: pipedrive-leads-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Legacy teams allow you to form groups of users withing the organization for more efficient management. Previously Legacy Teams were called Teams and occupied the `v1/teams*` path. They're being deprec
  name: Pipedrive LegacyTeams API
  phrasing_intents:
  - id: getTeams
    intent: List legacy teams
    question: Which legacy teams exist in my company?
  - id: addTeam
    intent: Create a legacy team
    question: How do I create a new team for a manager?
  - id: getTeam
    intent: Get a legacy team
    question: Who is the manager of a particular legacy team?
  - id: updateTeam
    intent: Update a legacy team
    question: How do I change the manager of an existing team?
  - id: getTeamUsers
    intent: List users in a legacy team
    question: Which users belong to a given legacy team?
  - id: addTeamUser
    intent: Add users to a legacy team
    question: How do I add several users to an existing team?
  - id: deleteTeamUser
    intent: Remove users from a legacy team
    question: How do I take users off a legacy team?
  - id: getUserTeams
    intent: List the teams a user belongs to
    question: Which legacy teams is a given user a member of?
  phrasing_ops: 8
  slug: pipedrive-legacyteams-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Mailbox was designed to be the email control hub inside Pipedrive. Pipedrive supports all major providers (including Gmail, Outlook and also custom IMAP/SMTP). There are 2 options for syncing user ema
  name: Pipedrive Mailbox API
  phrasing_intents:
  - id: getMailMessage
    intent: Get one email message
    question: How do I read a single email message from the mailbox?
  - id: getMailThreads
    intent: List email threads in a folder
    question: Which emails are in my inbox or sent folder?
  - id: deleteMailThread
    intent: Delete an email thread
    question: How do I delete an email thread?
  - id: getMailThread
    intent: Get one email thread
    question: How do I open a single email thread?
  - id: updateMailThreadDetails
    intent: Update an email thread
    question: How do I mark an email thread as read or unread?
  - id: getMailThreadMessages
    intent: List the messages in an email thread
    question: What messages are in a particular email thread?
  phrasing_ops: 6
  slug: pipedrive-mailbox-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Meetings API allows integrating video calling apps into Pipedrive through [Video Calling App extension](https://pipedrive.readme.io/docs/video-calling-app-extension). It enables you to manage and inte
  name: Pipedrive Meetings API
  phrasing_intents:
  - id: saveUserProviderLink
    intent: Link a user to a video calling app
    question: How does a video calling app link a user to the installed integration?
  - id: deleteUserProviderLink
    intent: Unlink a user from a video calling app
    question: How does a video calling app unlink a user from the installed integration?
  phrasing_ops: 2
  slug: pipedrive-meetings-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Note fields represent different fields that a note has.
  name: Pipedrive NoteFields API
  phrasing_intents:
  - id: getNoteFields
    intent: List note fields
    question: What note fields exist in my account?
  phrasing_ops: 1
  slug: pipedrive-notefields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: 'Notes are pieces of textual (HTML-formatted) information that can be attached to deals, persons and organizations. Notes are usually displayed in the UI in chronological order – newest first – and in '
  name: Pipedrive Notes API
  phrasing_intents:
  - id: getNotes
    intent: List notes on a deal, person or lead
    question: How do I see all notes left on a deal?
  - id: addNote
    intent: Add a note to a deal, person or lead
    question: How do I add a note to a deal?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  - id: getNote
    intent: Get one note
    question: What does a specific note say?
  - id: updateNote
    intent: Edit a note's content or attachment
    question: How do I change the text of an existing note?
  - id: getNoteComments
    intent: List comments on a note
    question: What comments have been left on a note?
  - id: addNoteComment
    intent: Comment on a note
    question: How do I reply to a note?
  - id: getComment
    intent: Get a single comment on a note
    question: How do I fetch one specific comment on a note?
  phrasing_ops: 10
  slug: pipedrive-notes-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Organization relationships represent how different organizations are related to each other. The relationship can be hierarchical (parent-child companies) or lateral as defined by the `type` field - ei
  name: Pipedrive OrganizationRelationships API
  phrasing_intents:
  - id: getOrganizationRelationships
    intent: List an organization's relationships
    question: Which parent and related companies are linked to an organization?
  - id: addOrganizationRelationship
    intent: Create an organization relationship
    question: How do I link two companies as parent and child?
  - id: deleteOrganizationRelationship
    intent: Delete an organization relationship
    question: How do I unlink two companies by removing their relationship?
  - id: getOrganizationRelationship
    intent: Get one organization relationship
    question: What type is a specific organization relationship?
  - id: updateOrganizationRelationship
    intent: Update an organization relationship
    question: How do I change the type of an existing organization relationship?
  phrasing_ops: 5
  slug: pipedrive-organizationrelationships-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Organizations are companies and other kinds of organizations you are making deals with. Persons can be associated with organizations so that each organization can contain one or more persons.
  name: Pipedrive Organizations API
  phrasing_intents:
  - id: getOrganizationChangelog
    intent: List changes to an organization's fields
    question: What field values on an organization have changed recently?
  - id: getOrganizationFiles
    intent: List files attached to an organization
    question: Which files are attached to a company record?
  - id: getOrganizationUpdates
    intent: List activity updates on an organization
    question: What activity has happened on an organization record?
  - id: getOrganizationFollowers
    intent: List followers of an organization
    question: Who is following a company record?
  - id: addOrganizationFollower
    intent: Follow an organization
    question: How do I follow a company so I get updates?
  - id: deleteOrganizationFollower
    intent: Unfollow an organization
    question: How do I stop following a company?
  - id: getOrganizationMailMessages
    intent: List emails sent to an organization
    question: Which emails have been sent to a company record?
  - id: mergeOrganizations
    intent: Merge two organizations
    question: How do I merge two companies into one?
  phrasing_ops: 16
  slug: pipedrive-organizations-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Person fields represent the near-complete schema for a person in the context of the company of the authorized user. Each company can have a different schema for their persons, with various custom fiel
  name: Pipedrive PersonFields API
  phrasing_intents:
  - id: getPersonFields
    intent: List person custom fields
    question: What custom fields are defined on person records?
  - id: addPersonField
    intent: Add a person custom field
    question: How do I add a new custom field to person records?
  - id: deletePersonFields
    intent: Delete several person fields at once
    question: Can I delete multiple person fields in one request?
  - id: getPersonField
    intent: Get one person field
    question: What type and options does a specific person field have?
  - id: deletePersonField
    intent: Delete one person field
    question: How do I delete a single person field?
  - id: updatePersonField
    intent: Update a person field
    question: How do I rename an existing person field?
  - id: getPersonFieldsByFieldCode
    intent: Get a person field
    question: How do I see the settings of one person field?
  - id: patchPersonFieldsByFieldCode
    intent: Update a person custom field's settings
    question: How do I change where a custom person field shows up in the Pipedrive web UI?
  phrasing_ops: 12
  slug: pipedrive-personfields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Persons are your contacts, the customers you are doing deals with. Each person can belong to an organization. Persons should not be confused with users.
  name: Pipedrive Persons API
  phrasing_intents:
  - id: getPersonChangelog
    intent: List field change history for a person
    question: How do I see what fields changed on a person over time?
  - id: getPersonFiles
    intent: List files attached to a person
    question: Which files are attached to a person?
  - id: getPersonUpdates
    intent: List activity updates about a person
    question: How do I see the activity feed for a person?
  - id: getPersonFollowers
    intent: List followers of a person
    question: Who is following a given person?
  - id: addPersonFollower
    intent: Follow a person
    question: How do I follow a person so I get updates?
  - id: deletePersonFollower
    intent: Unfollow a person
    question: How do I unfollow a person?
  - id: getPersonMailMessages
    intent: List emails sent to or from a person
    question: Which emails are associated with a person?
  - id: mergePersons
    intent: Merge two persons into one
    question: How do I merge a duplicate person into another person?
  phrasing_ops: 20
  slug: pipedrive-persons-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Pipelines are essentially ordered collections of stages.
  name: Pipedrive Pipelines API
  phrasing_intents:
  - id: getPipelineConversionStatistics
    intent: Get conversion rates for a pipeline
    question: What is the stage-to-stage conversion rate for a pipeline over a period?
  - id: getPipelineDeals
    intent: List deals in a pipeline (deprecated)
    question: How do I list deals in a pipeline using the older pipeline-deals endpoint?
  - id: getPipelineMovementStatistics
    intent: Get deal movement statistics for a pipeline
    question: How many deals moved stages in a pipeline over a period?
  - id: getPipelines
    intent: List all pipelines
    question: What pipelines exist in my account?
  - id: addPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline?
  - id: getPipeline
    intent: Get one pipeline
    question: What are the details of a specific pipeline?
  - id: updatePipeline
    intent: Update a pipeline
    question: How do I rename an existing pipeline?
  phrasing_ops: 8
  slug: pipedrive-pipelines-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Products are the goods or services you are dealing with. Each product can have N different price points - firstly, each product can have a price in N different currencies, and secondly, each product c
  name: Pipedrive Products API
  phrasing_intents:
  - id: getProductDeals
    intent: List deals that include a product
    question: Which deals have a particular product attached to them?
  - id: getProductFiles
    intent: List files attached to a product
    question: What files are attached to a product?
  - id: getProductFollowers
    intent: List users following a product
    question: Who is following a product?
  - id: addProductFollower
    intent: Follow a product
    question: How do I follow a product so I get notified of changes?
  - id: deleteProductFollower
    intent: Unfollow a product
    question: How do I stop following a product?
  - id: getProductUsers
    intent: List users permitted to access a product
    question: Which users are allowed to see a product?
  - id: getProducts
    intent: List all products
    question: What products are in my inventory?
  - id: addProduct
    intent: Add a product to the inventory
    question: How do I add a new product to my inventory?
  phrasing_ops: 22
  slug: pipedrive-products-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Project boards are used to organize projects into different phases. Each board contains phases that define the workflow for projects.
  name: Pipedrive ProjectBoards API
  phrasing_intents:
  - id: getProjectsBoards
    intent: List project boards (v1)
    question: Which project boards exist in my account?
  - id: getProjectsBoard
    intent: Get a project board (v1)
    question: What are the details of one project board?
  - id: getBoards
    intent: List active project boards
    question: Which project boards are still active?
  - id: addProjectBoard
    intent: Create a project board
    question: How do I create a new project board?
  - id: getBoardsById
    intent: Get details of a project board
    question: How do I look up the details of a single project board by its ID in Pipedrive?
  - id: updateProjectBoard
    intent: Update a project board
    question: Can I rename an existing project board?
  - id: deleteProjectBoard
    intent: Delete a project board
    question: How do I delete a project board?
  phrasing_ops: 7
  slug: pipedrive-projectboards-api
- baseURL: https://api.pipedrive.com/api/v2
  baseurl_source: spec
  description: Project fields represent the schema for a project in the context of the company of the authorized user. Each company can have a different schema for their projects, with various custom fields.
  name: Pipedrive ProjectFields API
  phrasing_intents:
  - id: getProjectFields
    intent: List project custom fields
    question: What custom fields exist on projects in my company?
  - id: addProjectField
    intent: Create a project custom field
    question: How do I add a new custom field to projects?
  - id: getProjectField
    intent: Get one project custom field
    question: What type and options does a specific project field have?
  - id: updateProjectField
    intent: Update a project custom field
    question: Can I rename a project custom field or change its visibility?
  - id: deleteProjectField
    intent: Delete a project custom field
    question: How do I remove a custom field from projects?
  - id: addProjectFieldOptions
    intent: Add options to an enum or set project field
    question: How do I add new options to a project enum field?
  - id: deleteProjectFieldOptions
    intent: Remove options from a project field
    question: How do I delete options from an enum project field?
  - id: updateProjectFieldOptions
    intent: Update options on a project field
    question: Can I rename or reorder the options of a project enum field?
  phrasing_ops: 8
  slug: pipedrive-projectfields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Projects represent ongoing, completed or canceled projects attached to an organization, person or to deals. Each project has an owner and must be placed in a phase. Each project consists of standard d
  name: Pipedrive Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects
    question: Which projects are on my board right now?
  - id: addProject
    intent: Add a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project
    question: What are the details of a specific project?
  - id: updateProject
    intent: Replace a project's details
    question: How do I overwrite a project's title and dates?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: patchProjectsById
    intent: Update a project's fields
    question: Can I change just a project's status or owner without resending everything?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project?
  - id: getProjectPlan
    intent: Get a project's plan
    question: What tasks and activities are in a project's plan?
  phrasing_ops: 17
  slug: pipedrive-projects-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Recent changes across all item types in Pipedrive (deals, persons, etc).
  name: Pipedrive Recents API
  phrasing_intents:
  - id: getRecents
    intent: List recent changes across items
    question: What changed in Pipedrive recently?
  phrasing_ops: 1
  slug: pipedrive-recents-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Roles are a part of the Visibility groups’ feature that allow the admin user to categorize other users and dictate what items they will be allowed access to see.
  name: Pipedrive Roles API
  phrasing_intents:
  - id: getRoles
    intent: List all roles
    question: What roles exist in my company?
  - id: addRole
    intent: Create a role
    question: How do I create a new role for visibility groups?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: getRole
    intent: Get a role
    question: What are the details of one role?
  - id: updateRole
    intent: Change a role's name or parent
    question: Can I rename a role or change its parent?
  - id: deleteRoleAssignment
    intent: Remove a user from a role
    question: How do I take a user off a role?
  - id: getRoleAssignments
    intent: List users assigned to a role
    question: Who is assigned to a particular role?
  - id: addRoleAssignment
    intent: Assign a user to a role
    question: How do I give a user a role?
  phrasing_ops: 12
  slug: pipedrive-roles-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: 'Stage is a logical component of a pipeline, and essentially a bucket that can hold a number of deals. In the context of the pipeline a stage belongs to, it has an order number which defines the order '
  name: Pipedrive Stages API
  phrasing_intents:
  - id: getStageDeals
    intent: List deals in a stage
    question: Which deals are sitting in a particular pipeline stage?
  - id: getStages
    intent: List pipeline stages
    question: What stages exist in my pipelines?
  - id: addStage
    intent: Add a stage to a pipeline
    question: How do I add a new stage to a pipeline?
  - id: deleteStage
    intent: Delete a stage
    question: How do I delete a stage from a pipeline?
  - id: getStage
    intent: Get one stage
    question: What are the details of a single stage?
  - id: updateStage
    intent: Update a stage
    question: Can I change the deal probability of an existing stage?
  phrasing_ops: 6
  slug: pipedrive-stages-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Tasks represent actions that need to be completed and must be associated with a project. Tasks have an optional due date, can be assigned to a user and can have subtasks.
  name: Pipedrive Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: Which tasks are assigned to a given user?
  - id: addTask
    intent: Create a task
    question: How do I create a new task for a project?
  - id: getTask
    intent: Get a task
    question: What are the details of one task?
  - id: updateTask
    intent: Replace a task's details
    question: How do I overwrite a task's title and due date?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  - id: patchTasksById
    intent: Update a task
    question: Can I mark a task done without replacing it?
  phrasing_ops: 6
  slug: pipedrive-tasks-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Manage user connections.
  name: Pipedrive UserConnections API
  phrasing_intents:
  - id: getUserConnections
    intent: List connections for the authorized user
    question: Which connections are set up for the user I'm authenticated as?
  phrasing_ops: 1
  slug: pipedrive-userconnections-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: 'Users are people with access to your Pipedrive account. A user may belong to one or many Pipedrive accounts, so deleting a user from one Pipedrive account will not remove the user from the data store '
  name: Pipedrive Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users in the company
    question: Which users are set up in our company?
  - id: addUser
    intent: Add a new company user
    question: How do I add a new person to our company?
  - id: findUsersByName
    intent: Find users by name
    question: Who is a user whose name matches a term?
  - id: getCurrentUser
    intent: Get the current user's data
    question: What company data is attached to the user I'm signed in as?
  - id: getUser
    intent: Get one user's details
    question: What are the details of a specific user?
  - id: updateUser
    intent: Activate or deactivate a user
    question: How do I deactivate a user who left?
  - id: getUserFollowers
    intent: List who follows a user
    question: Who is following a particular user?
  - id: getUserPermissions
    intent: List a user's aggregated permissions
    question: What permissions does a user have across all their permission sets?
  phrasing_ops: 10
  slug: pipedrive-users-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: See <a href="https://pipedrive.readme.io/docs/guide-for-webhooks-v2?ref=api_reference" target="_blank" rel="noopener noreferrer">the guide for Webhooks</a> for more information.
  name: Pipedrive Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List all webhooks
    question: Which webhooks are currently set up for my company?
  - id: addWebhook
    intent: Create a webhook
    question: How do I get notified when a deal is created?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 3
  slug: pipedrive-webhooks-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: spec
  description: Using OAuth 2.0 is necessary for developing apps that are available in the Pipedrive Marketplace. Authorization via OAuth 2.0 is a well-known and stable way to get fine-grained access to an API. To re
  name: Pipedrive OAUTH API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth app installation authorization
    question: How do I send a user to the Pipedrive authorization page?
  - id: get-tokens
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: refresh-tokens
    intent: Refresh an expired access token
    question: How do I get a new access token once the old one expires?
  phrasing_ops: 3
  slug: pipedrive-oauth-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Activity types represent different kinds of activities that can be stored. Each activity type is presented to the user with an icon and a name. Additionally, a color can be defined (not implemented in
  name: Pipedrive Activity Types API
  phrasing_intents:
  - id: getActivityTypes
    intent: List activity types
    question: What activity types are available for scheduling activities?
  - id: addActivityType
    intent: Add an activity type
    question: How do I add a new activity type like a follow-up call?
  - id: deleteActivityType
    intent: Delete an activity type
    question: How do I remove an activity type?
  - id: updateActivityType
    intent: Update an activity type
    question: Can I change the icon or color of an existing activity type?
  phrasing_ops: 4
  slug: pipedrive-activity-types-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Call logs describe the outcome of a phone call managed by an integrated provider. Since these logs are also considered activities, they can be associated with a deal or a lead, a person and/or an orga
  name: Pipedrive Call Logs API
  phrasing_intents:
  - id: addCallLog
    intent: Log a phone call
    question: How do I record a phone call made to a number?
  - id: getUserCallLogs
    intent: List all my call logs
    question: How do I see all the phone call logs assigned to me in Pipedrive?
  - id: deleteCallLog
    intent: Delete a call log
    question: How do I delete a call log?
  - id: getCallLog
    intent: Get a call log
    question: What were the details of a specific call log?
  - id: addCallLogAudioFile
    intent: Attach an audio recording to a call log
    question: How do I attach a recording to a call log?
  phrasing_ops: 5
  slug: pipedrive-call-logs-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Lead fields represent the near-complete schema for a lead in the context of the company of the authorized user. Each company can have a different schema for their leads, with various custom fields. In
  name: Pipedrive Lead Fields API
  phrasing_intents:
  - id: getLeadFields
    intent: List lead fields
    question: What custom fields are on leads in my account?
  phrasing_ops: 1
  slug: pipedrive-lead-fields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: 'A lead source indicates where your lead came from. Currently, these are the possible lead sources: `Manually created`, `Deal`, `Web forms`, `Prospector`, `Leadbooster`, `Live chat`, `Import`, `Website'
  name: Pipedrive Lead Sources API
  phrasing_intents:
  - id: getLeadSources
    intent: List lead sources
    question: What lead sources are available for leads?
  phrasing_ops: 1
  slug: pipedrive-lead-sources-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: 'Organization fields represent the near-complete schema for an organization in the context of the company of the authorized user. Each company can have a different schema for their organizations, with '
  name: Pipedrive Organization Fields API
  phrasing_intents:
  - id: getOrganizationFields
    intent: List organization custom fields
    question: What custom fields are defined on my organization?
  - id: addOrganizationField
    intent: Add an organization custom field
    question: How do I add a new custom field to my organization?
  - id: deleteOrganizationFields
    intent: Delete several organization fields at once
    question: Can I delete multiple organization fields in one call?
  - id: getOrganizationField
    intent: Get one organization field
    question: What type and options does a particular organization field have?
  - id: deleteOrganizationField
    intent: Delete one organization field
    question: How do I delete a single organization field?
  - id: updateOrganizationField
    intent: Update a company field
    question: How do I rename a custom field on organization records?
  - id: getOrganizationFieldsByFieldCode
    intent: Look up a company field
    question: How do I check the settings of a custom field on organizations?
  - id: patchOrganizationFieldsByFieldCode
    intent: Update a company field
    question: Can I make a company field required or hide it from new orgs?
  phrasing_ops: 12
  slug: pipedrive-organization-fields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: 'Permission sets define what users in the account can do: which actions they are allowed to perform and which features they can access. Permission sets are app-specific, where apps are large parts of f'
  name: Pipedrive Permission Sets API
  phrasing_intents:
  - id: getPermissionSets
    intent: List permission sets
    question: Which permission sets exist in my account?
  - id: getPermissionSet
    intent: Get a permission set
    question: What does a particular permission set allow?
  - id: getPermissionSetAssignments
    intent: List who has a permission set
    question: Which users have a given permission set assigned?
  phrasing_ops: 3
  slug: pipedrive-permission-sets-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Product fields represent the near-complete schema for a product in the context of the company of the authorized user. Each company can have a different schema for their products, with various custom f
  name: Pipedrive Product Fields API
  phrasing_intents:
  - id: deleteProductFields
    intent: Delete several product fields at once
    question: Can I delete multiple product fields in one call?
  - id: getProductFields
    intent: List product fields
    question: What custom fields exist on product records?
  - id: addProductField
    intent: Add a product field
    question: How do I add a custom field to products?
  - id: deleteProductField
    intent: Delete one product field
    question: How do I delete a single product field?
  - id: getProductField
    intent: Get one product field
    question: What type and options does a product field have?
  - id: updateProductField
    intent: Update a product field
    question: How do I rename a product field?
  - id: getProductFieldsByFieldCode
    intent: Get a product field by field code
    question: Can I look up a product field using its field code?
  - id: patchProductFieldsByFieldCode
    intent: Update a product custom field by its field code
    question: Can I change the display name of a product custom field using its field code?
  phrasing_ops: 12
  slug: pipedrive-product-fields-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Project phases represent the stages within a project board. Each phase belongs to a board and defines a step in the project workflow.
  name: Pipedrive Project Phases API
  phrasing_intents:
  - id: getProjectsPhases
    intent: List project phases on a board (v1)
    question: What project phases exist on a board in the v1 API?
  - id: getProjectsPhase
    intent: Get a project phase (v1)
    question: How do I look up one project phase by ID in the v1 API?
  - id: getPhases
    intent: List project phases on a board (v2)
    question: Which project phases are on a board in the v2 API?
  - id: addProjectPhase
    intent: Add a project phase to a board
    question: How do I add a new phase to a project board?
  - id: getPhasesById
    intent: Get a project phase (v2)
    question: How do I fetch a project phase by ID in the v2 API?
  - id: updateProjectPhase
    intent: Update a project phase
    question: How do I rename a project phase?
  - id: deleteProjectPhase
    intent: Delete a project phase
    question: How do I delete a project phase from a board?
  phrasing_ops: 7
  slug: pipedrive-project-phases-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: Project templates allow you to have reusable and dynamic structure to simplify creation of a project. Project template can contain information about activities, tasks and groups that will be used when
  name: Pipedrive Project Templates API
  phrasing_intents:
  - id: getProjectTemplates
    intent: List project templates
    question: Which project templates are available to create new projects from?
  - id: getProjectTemplate
    intent: Get a project template
    question: What fields does a particular project template contain?
  phrasing_ops: 2
  slug: pipedrive-project-templates-api
- baseURL: https://api.pipedrive.com/v1
  baseurl_source: declared
  description: View user settings.
  name: Pipedrive User Settings API
  phrasing_intents:
  - id: getUserSettings
    intent: List my user settings
    question: What settings are configured for the user I'm authenticated as?
  phrasing_ops: 1
  slug: pipedrive-user-settings-api
artifact_total: 171
asyncapis:
- description: 'AsyncAPI description of the Pipedrive Webhooks v2 surface. Pipedrive delivers webhook notifications as HTTP `POST` requests carrying a JSON body. A webhook subscription is identified by combining two '
  name: Pipedrive Webhooks v2
  slug: pipedrive-webhooks-v2-asyncapi
collections:
- collection_type: postman
  name: Pipedrive API v1 Activities API
  slug: postman-pipedrive-activities-api
- collection_type: postman
  name: Pipedrive API v1 Activities ActivityFields API
  slug: postman-pipedrive-activityfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities ActivityTypes API
  slug: postman-pipedrive-activitytypes-api
- collection_type: postman
  name: Pipedrive API v1 Activities Beta API
  slug: postman-pipedrive-beta-api
- collection_type: postman
  name: Pipedrive API v1 Activities Billing API
  slug: postman-pipedrive-billing-api
- collection_type: postman
  name: Pipedrive API v1 Activities CallLogs API
  slug: postman-pipedrive-calllogs-api
- collection_type: postman
  name: Pipedrive API v1 Activities Channels API
  slug: postman-pipedrive-channels-api
- collection_type: postman
  name: Pipedrive API v1 Activities Currencies API
  slug: postman-pipedrive-currencies-api
- collection_type: postman
  name: Pipedrive API v1 Activities DealFields API
  slug: postman-pipedrive-dealfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities DealInstallments API
  slug: postman-pipedrive-dealinstallments-api
- collection_type: postman
  name: Pipedrive API v1 Activities DealProducts API
  slug: postman-pipedrive-dealproducts-api
- collection_type: postman
  name: Pipedrive API v1 Activities Deals API
  slug: postman-pipedrive-deals-api
- collection_type: postman
  name: Pipedrive API v1 Activities Files API
  slug: postman-pipedrive-files-api
- collection_type: postman
  name: Pipedrive API v1 Activities Filters API
  slug: postman-pipedrive-filters-api
- collection_type: postman
  name: Pipedrive API v1 Activities Goals API
  slug: postman-pipedrive-goals-api
- collection_type: postman
  name: Pipedrive API v1 Activities ItemSearch API
  slug: postman-pipedrive-itemsearch-api
- collection_type: postman
  name: Pipedrive API v1 Activities LeadFields API
  slug: postman-pipedrive-leadfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities LeadLabels API
  slug: postman-pipedrive-leadlabels-api
- collection_type: postman
  name: Pipedrive API v1 Activities Leads API
  slug: postman-pipedrive-leads-api
- collection_type: postman
  name: Pipedrive API v1 Activities LeadSources API
  slug: postman-pipedrive-leadsources-api
- collection_type: postman
  name: Pipedrive API v1 Activities LegacyTeams API
  slug: postman-pipedrive-legacyteams-api
- collection_type: postman
  name: Pipedrive API v1 Activities Mailbox API
  slug: postman-pipedrive-mailbox-api
- collection_type: postman
  name: Pipedrive API v1 Activities Meetings API
  slug: postman-pipedrive-meetings-api
- collection_type: postman
  name: Pipedrive API v1 Activities NoteFields API
  slug: postman-pipedrive-notefields-api
- collection_type: postman
  name: Pipedrive API v1 Activities Notes API
  slug: postman-pipedrive-notes-api
- collection_type: postman
  name: Pipedrive API v1 Activities Oauth API
  slug: postman-pipedrive-oauth-api
- collection_type: postman
  name: Pipedrive API v1 Activities OrganizationFields API
  slug: postman-pipedrive-organizationfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities OrganizationRelationships API
  slug: postman-pipedrive-organizationrelationships-api
- collection_type: postman
  name: Pipedrive API v1 Activities Organizations API
  slug: postman-pipedrive-organizations-api
- collection_type: postman
  name: Pipedrive API v1 Activities PermissionSets API
  slug: postman-pipedrive-permissionsets-api
- collection_type: postman
  name: Pipedrive API v1 Activities PersonFields API
  slug: postman-pipedrive-personfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities Persons API
  slug: postman-pipedrive-persons-api
- collection_type: postman
  name: Pipedrive API v1 Activities Pipelines API
  slug: postman-pipedrive-pipelines-api
- collection_type: postman
  name: Pipedrive API v1 Activities ProductFields API
  slug: postman-pipedrive-productfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities Products API
  slug: postman-pipedrive-products-api
- collection_type: postman
  name: Pipedrive API v1 Activities ProjectBoards API
  slug: postman-pipedrive-projectboards-api
- collection_type: postman
  name: Pipedrive API v1 Activities ProjectFields API
  slug: postman-pipedrive-projectfields-api
- collection_type: postman
  name: Pipedrive API v1 Activities ProjectPhases API
  slug: postman-pipedrive-projectphases-api
- collection_type: postman
  name: Pipedrive API v1 Activities Projects API
  slug: postman-pipedrive-projects-api
- collection_type: postman
  name: Pipedrive API v1 Activities ProjectTemplates API
  slug: postman-pipedrive-projecttemplates-api
- collection_type: postman
  name: Pipedrive API v1 Activities Recents API
  slug: postman-pipedrive-recents-api
- collection_type: postman
  name: Pipedrive API v1 Activities Roles API
  slug: postman-pipedrive-roles-api
- collection_type: postman
  name: Pipedrive API v1 Activities Stages API
  slug: postman-pipedrive-stages-api
- collection_type: postman
  name: Pipedrive API v1 Activities Tasks API
  slug: postman-pipedrive-tasks-api
- collection_type: postman
  name: Pipedrive API v1 Activities UserConnections API
  slug: postman-pipedrive-userconnections-api
- collection_type: postman
  name: Pipedrive API v1 Activities Users API
  slug: postman-pipedrive-users-api
- collection_type: postman
  name: Pipedrive API v1 Activities UserSettings API
  slug: postman-pipedrive-usersettings-api
- collection_type: postman
  name: Pipedrive API v1 Activities Webhooks API
  slug: postman-pipedrive-webhooks-api
- collection_type: open
  name: Pipedrive API v1 Activities API
  slug: open-pipedrive-activities-api
- collection_type: open
  name: Pipedrive API v1 Activities ActivityFields API
  slug: open-pipedrive-activityfields-api
- collection_type: open
  name: Pipedrive API v1 Activities ActivityTypes API
  slug: open-pipedrive-activitytypes-api
- collection_type: open
  name: Pipedrive API v1 Activities Beta API
  slug: open-pipedrive-beta-api
- collection_type: open
  name: Pipedrive API v1 Activities Billing API
  slug: open-pipedrive-billing-api
- collection_type: open
  name: Pipedrive API v1 Activities CallLogs API
  slug: open-pipedrive-calllogs-api
- collection_type: open
  name: Pipedrive API v1 Activities Channels API
  slug: open-pipedrive-channels-api
- collection_type: open
  name: Pipedrive API v1 Activities Currencies API
  slug: open-pipedrive-currencies-api
- collection_type: open
  name: Pipedrive API v1 Activities DealFields API
  slug: open-pipedrive-dealfields-api
- collection_type: open
  name: Pipedrive API v1 Activities DealInstallments API
  slug: open-pipedrive-dealinstallments-api
- collection_type: open
  name: Pipedrive API v1 Activities DealProducts API
  slug: open-pipedrive-dealproducts-api
- collection_type: open
  name: Pipedrive API v1 Activities Deals API
  slug: open-pipedrive-deals-api
- collection_type: open
  name: Pipedrive API v1 Activities Files API
  slug: open-pipedrive-files-api
- collection_type: open
  name: Pipedrive API v1 Activities Filters API
  slug: open-pipedrive-filters-api
- collection_type: open
  name: Pipedrive API v1 Activities Goals API
  slug: open-pipedrive-goals-api
- collection_type: open
  name: Pipedrive API v1 Activities ItemSearch API
  slug: open-pipedrive-itemsearch-api
- collection_type: open
  name: Pipedrive API v1 Activities LeadFields API
  slug: open-pipedrive-leadfields-api
- collection_type: open
  name: Pipedrive API v1 Activities LeadLabels API
  slug: open-pipedrive-leadlabels-api
- collection_type: open
  name: Pipedrive API v1 Activities Leads API
  slug: open-pipedrive-leads-api
- collection_type: open
  name: Pipedrive API v1 Activities LeadSources API
  slug: open-pipedrive-leadsources-api
- collection_type: open
  name: Pipedrive API v1 Activities LegacyTeams API
  slug: open-pipedrive-legacyteams-api
- collection_type: open
  name: Pipedrive API v1 Activities Mailbox API
  slug: open-pipedrive-mailbox-api
- collection_type: open
  name: Pipedrive API v1 Activities Meetings API
  slug: open-pipedrive-meetings-api
- collection_type: open
  name: Pipedrive API v1 Activities NoteFields API
  slug: open-pipedrive-notefields-api
- collection_type: open
  name: Pipedrive API v1 Activities Notes API
  slug: open-pipedrive-notes-api
- collection_type: open
  name: Pipedrive API v1 Activities Oauth API
  slug: open-pipedrive-oauth-api
- collection_type: open
  name: Pipedrive API v1 Activities OrganizationFields API
  slug: open-pipedrive-organizationfields-api
- collection_type: open
  name: Pipedrive API v1 Activities OrganizationRelationships API
  slug: open-pipedrive-organizationrelationships-api
- collection_type: open
  name: Pipedrive API v1 Activities Organizations API
  slug: open-pipedrive-organizations-api
- collection_type: open
  name: Pipedrive API v1 Activities PermissionSets API
  slug: open-pipedrive-permissionsets-api
- collection_type: open
  name: Pipedrive API v1 Activities PersonFields API
  slug: open-pipedrive-personfields-api
- collection_type: open
  name: Pipedrive API v1 Activities Persons API
  slug: open-pipedrive-persons-api
- collection_type: open
  name: Pipedrive API v1 Activities Pipelines API
  slug: open-pipedrive-pipelines-api
- collection_type: open
  name: Pipedrive API v1 Activities ProductFields API
  slug: open-pipedrive-productfields-api
- collection_type: open
  name: Pipedrive API v1 Activities Products API
  slug: open-pipedrive-products-api
- collection_type: open
  name: Pipedrive API v1 Activities ProjectBoards API
  slug: open-pipedrive-projectboards-api
- collection_type: open
  name: Pipedrive API v1 Activities ProjectFields API
  slug: open-pipedrive-projectfields-api
- collection_type: open
  name: Pipedrive API v1 Activities ProjectPhases API
  slug: open-pipedrive-projectphases-api
- collection_type: open
  name: Pipedrive API v1 Activities Projects API
  slug: open-pipedrive-projects-api
- collection_type: open
  name: Pipedrive API v1 Activities ProjectTemplates API
  slug: open-pipedrive-projecttemplates-api
- collection_type: open
  name: Pipedrive API v1 Activities Recents API
  slug: open-pipedrive-recents-api
- collection_type: open
  name: Pipedrive API v1 Activities Roles API
  slug: open-pipedrive-roles-api
- collection_type: open
  name: Pipedrive API v1 Activities Stages API
  slug: open-pipedrive-stages-api
- collection_type: open
  name: Pipedrive API v1 Activities Tasks API
  slug: open-pipedrive-tasks-api
- collection_type: open
  name: Pipedrive API v1 Activities UserConnections API
  slug: open-pipedrive-userconnections-api
- collection_type: open
  name: Pipedrive API v1 Activities Users API
  slug: open-pipedrive-users-api
- collection_type: open
  name: Pipedrive API v1 Activities UserSettings API
  slug: open-pipedrive-usersettings-api
- collection_type: open
  name: Pipedrive API v1
  slug: open-pipedrive-v1
- collection_type: open
  name: Pipedrive API v2
  slug: open-pipedrive-v2
- collection_type: open
  name: Pipedrive API v1 Activities Webhooks API
  slug: open-pipedrive-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/pipedrive/rules/pipedrive-rules.yml
  title: ''
  type: Spectral
  url: rules/pipedrive-rules.yml
- group: design
  href: https://artifacts.apis.io/pipedrive/rules/pipedrive-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pipedrive-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pipedrive/vocabulary/pipedrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipedrive-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipedrive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipedrive/asyncapi/pipedrive-webhooks-v2-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/pipedrive-webhooks-v2-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/pipedrive/errors/pipedrive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipedrive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipedrive/conformance/pipedrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipedrive-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipedrive/overlays/pipedrive-activities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pipedrive-activities-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pipedrive/llms/pipedrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipedrive-llms.txt
- group: agent
  href: https://artifacts.apis.io/pipedrive/well-known/pipedrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipedrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipedrive/hosts/pipedrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipedrive-hosts.yml
- group: build
  href: https://artifacts.apis.io/pipedrive/integrations/pipedrive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pipedrive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pipedrive/vendors/pipedrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipedrive-vendors.yml
- group: build
  href: https://artifacts.apis.io/pipedrive/packages/pipedrive-packages.yml
  title: ''
  type: SDKs
  url: packages/pipedrive-packages.yml
- group: build
  href: https://artifacts.apis.io/pipedrive/packages/pipedrive-packages.yml
  title: ''
  type: Packages
  url: packages/pipedrive-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pipedrive.com/en/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pipedrive.com
- group: other
  href: https://artifacts.apis.io/pipedrive/capabilities/pipedrive-capability-edges.yml
  title: Pipedrive Business Capability Map
  type: CapabilityMap
  url: capabilities/pipedrive-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pipedrive/overview
- group: agent
  href: https://artifacts.apis.io/pipedrive/agentic-access/pipedrive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipedrive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pipedrive/security/pipedrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipedrive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipedrive/authentication/pipedrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipedrive-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipedrive/scopes/pipedrive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pipedrive-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipedrive
- group: company
  title: ''
  type: Website
  url: https://www.pipedrive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pipedrive.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pipedrive.com/docs/api/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pipedrive.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.pipedrive.com/auth/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pipedrive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pipedrive.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://support.pipedrive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipedrive
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pipedrive.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pipedrive.com/en/terms-of-service
- group: auth
  title: ''
  type: Authentication
  url: https://pipedrive.readme.io/docs/core-api-concepts-authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://pipedrive.readme.io/docs/core-api-concepts-rate-limiting
- group: design
  title: ''
  type: Webhooks
  url: https://developers.pipedrive.com/docs/api/v1/Webhooks
- group: commercial
  href: https://artifacts.apis.io/pipedrive/plans/pipedrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipedrive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pipedrive/rate-limits/pipedrive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipedrive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipedrive/finops/pipedrive-finops.yml
  title: ''
  type: FinOps
  url: finops/pipedrive-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.pipedrive.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/pipedrive/terms/pipedrive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipedrive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipedrive/privacy/pipedrive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipedrive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipedrive/eligibility/pipedrive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipedrive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipedrive/ai-preferences/pipedrive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipedrive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipedrive/data-license/pipedrive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipedrive-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipedrive/pipedrive-skills
created: '2026-05-08'
description: Pipedrive is a sales CRM and pipeline management tool focused on small and mid-market teams. The Pipedrive REST API exposes deals, persons, organizations, activities, leads, products, pipelines, stages, mail, calls, files, notes, users, permissions, filters, goals, subscriptions, and webhooks.
features:
- REST API at https://api.pipedrive.com/v1 (and v2 endpoints)
- OAuth 2.0 (Marketplace apps) and API token (custom integrations)
- Five plan tiers — Essential, Advanced, Professional, Power, Enterprise
- Token-based daily budget — 30,000 base tokens × plan multiplier × seats
- Plan multipliers from 1 (Lite) to 7 (Ultimate)
- Token costs - 2 (single GET), 20 (list GET), 10 (PUT), 40 (search)
- Burst per-user limits in 2-second windows
- 429 returned when daily budget is exhausted; resets at server midnight
- Add-ons - LeadBooster, Smart Docs, Web Visitors, Projects, Campaigns
- SDKs in Node.js, PHP, Python, .NET, Ruby
finops:
- has_sources: true
  method: derived
  name: Pipedrive Finops
  primary_unit: add-on
  service_category: ''
  slug: pipedrive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pipedrive.png
layout: provider
modified: '2026-05-30'
name: Pipedrive
nav: Providers
network: true
overview: 'Pipedrive publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Activities API, ActivityFields API, Beta API, and 45 more. Tagged areas include CRM, Sales, Pipeline Management, Software-as-a-Service, and Small Business.


  The Pipedrive catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Pipedrive''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 42 more developer resources.'
plans:
- name: Pipedrive Plans Pricing
  plan_count: 4
  slug: pipedrive-plans-pricing
- name: Pipedrive Price Estimates
  plan_count: 0
  slug: pipedrive-price-estimates
random_paper: 8
rate_limits:
- limit_count: 10
  name: Pipedrive Rate Limits
  slug: pipedrive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Pipedrive — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: pipedrive-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pipedrive API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: pipedrive-rules
scopes:
- name: Pipedrive Scopes
  scope_count: 28
  slug: pipedrive-scopes
  summary_line: 28 scopes · authorizationCode
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.85
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 24.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 48.3
    discoverability: 62.5
    operational_transparency: 54.8
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 68.8
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pipedrive/pipedrive-2026-06-20T191725.png
security:
- kind: authentication
  name: Pipedrive Authentication
  slug: pipedrive-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Pipedrive Domain Security
  slug: pipedrive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: pipedrive-add-organization
  slug: pipedrive-add-organization
  url: https://artifacts.apis.io/pipedrive/skills/pipedrive-add-organization.md
- name: pipedrive-manage-product-followers
  slug: pipedrive-manage-product-followers
  url: https://artifacts.apis.io/pipedrive/skills/pipedrive-manage-product-followers.md
- name: pipedrive-merge-person-and-add-picture
  slug: pipedrive-merge-person-and-add-picture
  url: https://artifacts.apis.io/pipedrive/skills/pipedrive-merge-person-and-add-picture.md
- name: pipedrive-webhooks-create-list-delete
  slug: pipedrive-webhooks-create-list-delete
  url: https://artifacts.apis.io/pipedrive/skills/pipedrive-webhooks-create-list-delete.md
slug: pipedrive
tags:
- CRM
- Sales
- Pipeline Management
- Software-as-a-Service
- Small Business
website: https://www.pipedrive.com/
---
