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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Process Street Agentic Access
  operation_count: 150
  slug: process-street-agentic-access
  summary_line: 150 operations · 87 acting
api_count: 1
apis:
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: An attachment is a file uploaded to a task within a workflow run. Use these endpoints to list, upload, and delete task-level attachments.
  name: Process Street Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List task-level attachments
    question: Which files have been attached to a workflow task?
  - id: uploadAttachment
    intent: Attach a file to a workflow task
    question: How do I attach a file to a task in a workflow run?
  - id: deleteAttachment
    intent: Delete a task-level attachment
    question: How do I remove a file attached to a workflow task?
  phrasing_ops: 3
  slug: process-street-attachments-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A comment is a discussion message on a task within a workflow run. Use these endpoints to create, list, update, and delete comments.
  name: Process Street Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on a workflow run
    question: Which comments have been left on a workflow run?
  - id: createComment
    intent: Comment on a task in a workflow run
    question: How do I leave a comment on a task inside a workflow run?
  - id: getComment
    intent: Get a comment
    question: What does a specific comment say?
  - id: updateComment
    intent: Edit a comment's text
    question: Can I edit the text of a comment I already posted?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 5
  slug: process-street-comments-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: An incoming webhook triggers data set row creation or updates from external systems. Use these endpoints to create, view, update, and delete incoming webhooks for a data set.
  name: Process Street Data Set Incoming Webhooks API
  phrasing_intents:
  - id: listDataSetIncomingWebhooks
    intent: List incoming webhooks for a data set
    question: Which incoming webhooks are set up on a data set?
  - id: createDataSetIncomingWebhook
    intent: Create an incoming webhook for a data set
    question: How do I get data from an external system into a data set?
  - id: getDataSetIncomingWebhook
    intent: Get an incoming webhook for a data set
    question: What are the settings of one incoming webhook?
  - id: updateDataSetIncomingWebhook
    intent: Update an incoming webhook for a data set
    question: How do I disable an existing incoming webhook?
  - id: deleteDataSetIncomingWebhook
    intent: Delete an incoming webhook for a data set
    question: How do I stop a webhook from syncing data without deleting the URL?
  phrasing_ops: 5
  slug: process-street-data-set-incoming-webhooks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A file upload is a two-step upload for large files. Create one to get an upload URL and a `fileUploadId`, send the file's bytes to that URL, then attach the upload to a target (form field value, attac
  name: Process Street File Uploads API
  phrasing_intents:
  - id: createFileUpload
    intent: Get a URL to upload a file
    question: How do I upload a large file to Process Street without sending it through the API?
  phrasing_ops: 1
  slug: process-street-file-uploads-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A folder organizes workflows, pages, and other templates within your organization. Use these endpoints to create and manage folders.
  name: Process Street Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in my organization
    question: Which folders exist in my organization?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder?
  - id: updateFolder
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete an empty folder
    question: How do I delete a folder?
  - id: getFolderPermissions
    intent: Get a folder's permissions
    question: Who has access to a folder?
  - id: updateFolderPermissions
    intent: Replace a folder's permissions
    question: How do I set who has access to a folder?
  phrasing_ops: 6
  slug: process-street-folders-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A form field value is the data entered into a form field within a workflow run. Use these endpoints to read and update form field values for a specific workflow run.
  name: Process Street Form Field Values API
  phrasing_intents:
  - id: listFormFieldValuesByTask
    intent: List form field values in a task
    question: What did a user fill in on a specific task in a workflow run?
  - id: listFormFieldValues
    intent: List form field values across a workflow run
    question: What values were filled in across all tasks of a workflow run?
  - id: batchUpdateFormFieldValues
    intent: Update several form field values at once
    question: Can I update many form field values in a workflow run in one request?
  - id: uploadFormFieldValue
    intent: Upload files to a form field
    question: How do I attach a file to a file form field in a workflow run?
  - id: deleteFormFieldAllFiles
    intent: Delete all files from a form field
    question: How do I clear every file from a file form field?
  - id: deleteFormFieldFileById
    intent: Delete one file from a form field
    question: How do I remove a single file from a multi-file form field?
  phrasing_ops: 6
  slug: process-street-form-field-values-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A form field is a data-collection element defined on a workflow template. Use these endpoints to inspect the form fields and their available options on a workflow.
  name: Process Street Form Fields API
  phrasing_intents:
  - id: listFormFields
    intent: List form fields in a workflow
    question: What form fields does a workflow contain?
  - id: listFormFieldOptions
    intent: List options for a form field
    question: What options are available for a form field?
  phrasing_ops: 2
  slug: process-street-form-fields-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: My Work is your personal task inbox — a consolidated view of all tasks and checklist items assigned to you across all workflows. Use these endpoints to list, search, and manage your assigned work item
  name: Process Street My Work API
  phrasing_intents:
  - id: listMyWorkItems
    intent: List my assigned work items
    question: What tasks and checklists are assigned to me?
  - id: searchMyWorkItems
    intent: Search my work items with filters
    question: How do I find all my tasks assigned to a specific workflow?
  - id: snoozeMyWorkItem
    intent: Snooze a work item
    question: How do I snooze a task until a future date?
  - id: unsnoozeMyWorkItem
    intent: Remove a snooze from a work item
    question: How do I bring a snoozed task back to my list?
  - id: getMyWorkStats
    intent: Get my work item counts
    question: How many of my tasks are overdue?
  phrasing_ops: 5
  slug: process-street-my-work-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A one-off task is a standalone task that can optionally be linked to a workflow run. Use these endpoints to create, view, and manage one-off tasks.
  name: Process Street One-Off Tasks API
  phrasing_intents:
  - id: createOneOffTask
    intent: Create a one-off task
    question: How do I create a one-off task that is due on a certain date?
  - id: getOneOffTask
    intent: Get a one-off task
    question: Who is assigned to a one-off task and what subtasks does it have?
  - id: updateOneOffTask
    intent: Update a one-off task
    question: How do I change the due date of an existing one-off task?
  - id: deleteOneOffTask
    intent: Delete a one-off task
    question: How do I permanently delete a one-off task?
  - id: completeOneOffTask
    intent: Mark a one-off task as completed
    question: How do I mark a one-off task as done?
  - id: uncompleteOneOffTask
    intent: Mark a one-off task as not completed
    question: How do I undo a completed one-off task?
  phrasing_ops: 6
  slug: process-street-one-off-tasks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A page revision is a versioned snapshot of a page's content. Use these endpoints to list, inspect, and manage revisions.
  name: Process Street Page Revisions API
  phrasing_intents:
  - id: listPageRevisions
    intent: List a page's revisions
    question: What revisions exist for a page?
  - id: createPageRevision
    intent: Start a draft revision of a page
    question: How do I start a new draft revision of a page?
  - id: getPageRevision
    intent: Get a page revision
    question: How do I fetch one revision of a page?
  - id: updatePageRevision
    intent: Update a draft page revision
    question: Can I edit a draft revision of a page?
  - id: deletePageRevision
    intent: Delete a draft page revision
    question: How do I discard a draft revision of a page?
  - id: getPageRevisionMarkdown
    intent: Export a page revision as Markdown
    question: How do I export a page revision as Markdown?
  - id: publishPageRevision
    intent: Publish a draft page revision
    question: How do I publish a draft revision of a page?
  phrasing_ops: 7
  slug: process-street-page-revisions-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A page widget is a content element (text, image, video, file, embed, cross-link, or table) on a page revision. Use these endpoints to create and manage widgets on draft revisions.
  name: Process Street Page Widgets API
  phrasing_intents:
  - id: getPageRevisionWidget
    intent: Get a widget on a page revision
    question: How do I read the settings of one widget on a page at a particular revision?
  - id: updatePageRevisionWidget
    intent: Update a widget on a page revision
    question: How do I change a widget's label on a page at a revision?
  - id: deletePageRevisionWidget
    intent: Delete a widget from a page revision
    question: How do I remove a widget from a page's draft revision?
  - id: listPageRevisionWidgets
    intent: List widgets on a page revision
    question: What widgets are on a draft page revision, in order?
  - id: createPageRevisionWidget
    intent: Add a widget to a page revision
    question: How do I add a new widget to a draft page revision?
  - id: uploadPageRevisionWidgetFile
    intent: Upload a file to an image or file widget
    question: How do I upload an image file to an image widget on a draft page revision?
  phrasing_ops: 6
  slug: process-street-page-widgets-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A page is a document template for sharing information. Use these endpoints to create and manage pages.
  name: Process Street Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages in a folder
    question: Which pages are in a particular folder?
  - id: createPage
    intent: Create a page in a folder
    question: How do I create a new page inside a folder?
  - id: getPage
    intent: Get a page
    question: What are the details of a specific page?
  - id: updatePage
    intent: Update a page's name and folder
    question: How do I move an existing page to a different folder?
  - id: deletePage
    intent: Delete a page
    question: How do I delete a page?
  - id: getPageMarkdown
    intent: Export a page's content as Markdown
    question: Can I download a page's content as Markdown?
  - id: getPagePermissions
    intent: Get a page's permissions
    question: Who has access to a page?
  - id: updatePagePermissions
    intent: Set a page's permissions
    question: How do I change who can view a page?
  phrasing_ops: 9
  slug: process-street-pages-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A scheduled workflow is a recurring schedule that automatically creates workflow runs. Use these endpoints to list scheduled workflows and their recurrence rules.
  name: Process Street Scheduled Workflows API
  phrasing_intents:
  - id: listScheduledWorkflows
    intent: List scheduled workflows
    question: Which workflows are scheduled to run next?
  - id: createScheduledWorkflow
    intent: Schedule a workflow to run on a recurring schedule
    question: How do I have a workflow run again on a recurring schedule?
  - id: getScheduledWorkflow
    intent: Get a scheduled workflow
    question: When does a particular scheduled workflow run next?
  - id: updateScheduledWorkflow
    intent: Update a scheduled workflow
    question: Can I change the start date of a scheduled workflow?
  - id: deleteScheduledWorkflow
    intent: Delete a scheduled workflow
    question: How do I stop a scheduled workflow and unschedule its future runs?
  phrasing_ops: 5
  slug: process-street-scheduled-workflows-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A task is a step within a workflow run. Tasks can be checked off, assigned to users, and may contain form fields for collecting data. Use these endpoints to view and update tasks within a workflow run
  name: Process Street Tasks API
  phrasing_intents:
  - id: listApprovals
    intent: List approvals in a workflow run
    question: Which approvals have been given or rejected in a workflow run?
  - id: upsertApproval
    intent: Approve or reject a task
    question: How do I approve a task in a workflow run?
  - id: assignTask
    intent: Assign a user to a task
    question: How do I assign a teammate to a task in a workflow run?
  - id: unassignTask
    intent: Unassign a user from a task
    question: How do I take a teammate off a task in a workflow run?
  - id: getTask
    intent: Get a task in a workflow run
    question: What are the details of one task in a workflow run?
  - id: updateTask
    intent: Complete or change a task's due date
    question: How do I mark a task as complete in a workflow run?
  - id: listTasks
    intent: List tasks assigned to a user
    question: Which tasks are assigned to a particular user?
  - id: listTasksByWorkflowRun
    intent: List all tasks in a workflow run
    question: What tasks are in a particular workflow run?
  phrasing_ops: 9
  slug: process-street-tasks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: These endpoints let you list the users in your organization.
  name: Process Street Users API
  phrasing_intents:
  - id: listUsers
    intent: List all users
    question: Who are all the users in my account?
  phrasing_ops: 1
  slug: process-street-users-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: Helper endpoints for testing authentication and checking rate limits.
  name: Process Street Utilities API
  phrasing_intents:
  - id: testAuth
    intent: Test my API key
    question: Is my Process Street API key working?
  phrasing_ops: 1
  slug: process-street-utilities-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A webhook delivers real-time notifications to your application when events occur in Process Street. Use these endpoints to create and manage webhook subscriptions.
  name: Process Street Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are my organization subscribed to?
  - id: createWebhook
    intent: Subscribe a URL to workflow events
    question: How do I send workflow events to my own server?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What URL and triggers does a particular webhook use?
  - id: updateWebhook
    intent: Replace a webhook subscription
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: process-street-webhooks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow due date rule defines how the checklist-level due date is calculated for workflow runs — either relative to the run's start date or derived from a Date form field value. Use these endpoints
  name: Process Street Workflow Due Date Rules API
  phrasing_intents:
  - id: getChecklistDueDateRule
    intent: Get a workflow's checklist due date rule
    question: What due date rule is set on a workflow revision?
  - id: setChecklistDueDateRule
    intent: Set a workflow's checklist due date rule
    question: How do I set a due date rule on a workflow revision?
  phrasing_ops: 2
  slug: process-street-workflow-due-date-rules-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: An incoming webhook triggers workflow runs from external systems. Use these endpoints to create, view, update, and delete incoming webhooks for a workflow.
  name: Process Street Workflow Incoming Webhooks API
  phrasing_intents:
  - id: listWorkflowIncomingWebhooks
    intent: List incoming webhooks for a workflow
    question: What incoming webhooks are set up on a workflow?
  - id: createWorkflowIncomingWebhook
    intent: Create an incoming webhook for a workflow
    question: How do I get a JSON payload from an app into a workflow run?
  - id: getWorkflowIncomingWebhook
    intent: Get an incoming webhook
    question: What are the settings of a specific incoming webhook?
  - id: updateWorkflowIncomingWebhook
    intent: Update an incoming webhook
    question: How do I rename an existing incoming webhook?
  - id: deleteWorkflowIncomingWebhook
    intent: Delete an incoming webhook
    question: How do I remove an incoming webhook from a workflow?
  phrasing_ops: 5
  slug: process-street-workflow-incoming-webhooks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: Workflow logic rules are conditional rules that control the visibility of tasks and form fields within a workflow revision. Use these endpoints to create, view, and manage logic rules.
  name: Process Street Workflow Logic Rules API
  phrasing_intents:
  - id: listWorkflowRevisionLogicRules
    intent: List a workflow revision's conditional logic rules
    question: Which conditional logic rules are on a workflow revision?
  - id: createWorkflowRevisionLogicRule
    intent: Add a conditional logic rule to a workflow revision
    question: How do I show a task when a checkbox is checked?
  - id: getWorkflowRevisionLogicRule
    intent: Get one conditional logic rule
    question: What condition and action does a specific logic rule use?
  - id: updateWorkflowRevisionLogicRule
    intent: Update a conditional logic rule
    question: How do I change the condition of an existing logic rule?
  - id: deleteWorkflowRevisionLogicRule
    intent: Delete a conditional logic rule from a draft revision
    question: Can I remove a conditional logic rule from a draft workflow revision?
  phrasing_ops: 5
  slug: process-street-workflow-logic-rules-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow revision is a versioned snapshot of a workflow's structure. Use these endpoints to list, inspect, and manage revisions.
  name: Process Street Workflow Revisions API
  phrasing_intents:
  - id: listWorkflowRevisions
    intent: List a workflow's revisions
    question: What revisions exist for a workflow?
  - id: createWorkflowRevision
    intent: Start a new draft revision
    question: How do I start editing a new draft of a workflow?
  - id: getWorkflowRevision
    intent: Get a workflow revision
    question: What does a specific workflow revision contain?
  - id: updateWorkflowRevision
    intent: Update a draft workflow revision
    question: How do I edit a draft workflow revision?
  - id: deleteWorkflowRevision
    intent: Delete a draft workflow revision
    question: How do I discard a draft workflow revision?
  - id: publishWorkflowRevision
    intent: Publish a workflow revision
    question: How do I publish a draft workflow revision?
  - id: listWorkflowRevisionVariables
    intent: List variables available in a workflow revision
    question: Which merge tag variables can I use in a workflow revision?
  phrasing_ops: 7
  slug: process-street-workflow-revisions-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow run is an active instance of a workflow. Each run tracks its own progress, assignees, and form field values as it moves through the process. Use these endpoints to create, update, and manag
  name: Process Street Workflow Runs API
  phrasing_intents:
  - id: assignWorkflowRun
    intent: Assign a user to a workflow run
    question: How do I assign a teammate to a workflow run?
  - id: unassignWorkflowRun
    intent: Unassign a user from a workflow run
    question: Can I remove someone from a workflow run?
  - id: listWorkflowRunAssignees
    intent: List assignees on a workflow run
    question: Who is assigned to a workflow run?
  - id: searchWorkflowRuns
    intent: Search workflow runs
    question: How do I find a workflow run by name?
  - id: createWorkflowRun
    intent: Create a workflow run
    question: How do I start a new workflow run for a workflow?
  - id: getWorkflowRun
    intent: Get a workflow run
    question: What is the status of a workflow run?
  - id: updateWorkflowRun
    intent: Update a workflow run
    question: How do I change the due date of a workflow run?
  - id: deleteWorkflowRun
    intent: Delete a workflow run
    question: How do I delete a workflow run?
  phrasing_ops: 10
  slug: process-street-workflow-runs-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow task assignment rule assigns a task template on a draft workflow revision to a specific user (static) or derives assignees from a source such as the workflow run initiator, a Members form f
  name: Process Street Workflow Task Assignment Rules API
  phrasing_intents:
  - id: getWorkflowRevisionTaskAssignmentRules
    intent: Get a task's assignment rules
    question: Who is a task assigned to on a workflow revision?
  - id: updateWorkflowRevisionTaskAssignmentRules
    intent: Set a task's assignment rules
    question: How do I assign a checklist task to the initiator?
  phrasing_ops: 2
  slug: process-street-workflow-task-assignment-rules-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A task due date rule defines how an individual task's due date is calculated within a workflow run — relative to the run's start/due date, a form field value, or another task. Use these endpoints to s
  name: Process Street Workflow Task Due Date Rules API
  phrasing_intents:
  - id: getTaskDueDateRule
    intent: Get a task's due date rule
    question: What due date rule is set on a workflow task?
  - id: setTaskDueDateRule
    intent: Set a task's due date rule
    question: How do I set a task's due date to a number of days after another task?
  phrasing_ops: 2
  slug: process-street-workflow-task-due-date-rules-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: 'A workflow task is a task template within a workflow revision. Use these endpoints to create, view, update, and delete task templates on draft revisions. > 💡 Notes for MCP clients: > - Don''t prefix ta'
  name: Process Street Workflow Tasks API
  phrasing_intents:
  - id: listWorkflowRevisionTasks
    intent: List tasks in a workflow revision
    question: What tasks are in a particular revision of my workflow?
  - id: createWorkflowRevisionTask
    intent: Add a task to a workflow revision
    question: How do I add a new task to a draft workflow revision?
  - id: getWorkflowRevisionTask
    intent: Get a task in a workflow revision
    question: What are the details of one task in a workflow revision?
  - id: updateWorkflowRevisionTask
    intent: Update a task in a workflow revision
    question: How do I change the due date offset of a task in a workflow revision?
  - id: deleteWorkflowRevisionTask
    intent: Delete a task from a workflow revision
    question: How do I remove a task from a draft workflow revision?
  - id: getWorkflowRevisionTaskPermissionRules
    intent: Get a task's permission rules
    question: Who is allowed to see or edit a task in a workflow revision?
  - id: updateWorkflowRevisionTaskPermissionRules
    intent: Set a task's permission rules
    question: How do I change who can edit a task in a workflow revision?
  - id: getWorkflowRevisionTaskConfig
    intent: Get a task's configuration
    question: What prompt and output mapping does an AI task use?
  phrasing_ops: 9
  slug: process-street-workflow-tasks-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow widget is a form field or content element on a task within a workflow revision. Use these endpoints to create and manage widgets on draft revisions.
  name: Process Street Workflow Widgets API
  phrasing_intents:
  - id: listWorkflowRevisionTaskWidgets
    intent: List widgets on a workflow revision task
    question: What widgets are on a task in a workflow revision?
  - id: createWorkflowRevisionTaskWidget
    intent: Add a widget to a task in a workflow revision
    question: Can I add a widget to a task in a workflow I'm still editing?
  - id: getWorkflowRevisionTaskWidget
    intent: Get a widget on a workflow revision task
    question: What type and content does a specific widget on a task have?
  - id: updateWorkflowRevisionTaskWidget
    intent: Update a widget on a workflow revision task
    question: How do I change the text of a widget on a task in a draft workflow revision?
  - id: deleteWorkflowRevisionTaskWidget
    intent: Delete a widget from a workflow revision task
    question: How do I remove a widget from a task in a draft workflow revision?
  - id: uploadWorkflowRevisionTaskWidgetFile
    intent: Upload a file to an image or file widget
    question: How do I attach an image to an image widget on a task in a draft workflow revision?
  phrasing_ops: 6
  slug: process-street-workflow-widgets-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A workflow is a reusable process template that defines the structure, tasks, and form fields for a repeatable process. Use these endpoints to browse and inspect your organization's workflows.
  name: Process Street Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List active workflows
    question: Which workflows exist in my organization?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: getWorkflow
    intent: Get a workflow
    question: What are the details of one workflow?
  - id: updateWorkflow
    intent: Update a workflow
    question: How do I rename or move an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: listWorkflowTasks
    intent: List tasks in a workflow
    question: What tasks are in a workflow?
  - id: duplicateWorkflow
    intent: Copy a workflow
    question: How do I make a copy of a workflow?
  - id: getWorkflowPermissions
    intent: Get a workflow's permissions
    question: Who has access to a workflow?
  phrasing_ops: 9
  slug: process-street-workflows-api
- baseURL: https://public-api.process.st/api/v1.1
  baseurl_source: declared
  description: A data set is a structured collection of records that can be linked to workflow form fields. Use these endpoints to manage data sets and their records.
  name: Process Street Datasets API
  phrasing_intents:
  - id: listDataSets
    intent: List data sets
    question: What data sets exist in my account?
  - id: createDataSet
    intent: Create a data set
    question: How do I create a new data set with columns?
  - id: getDataSet
    intent: Get a data set
    question: What columns does a particular data set have?
  - id: updateDataSet
    intent: Update a data set's columns
    question: How do I change the columns of an existing data set?
  - id: deleteDataSet
    intent: Delete a data set
    question: Can I delete a data set and all its records?
  - id: importDataSetRecords
    intent: Import records into a data set
    question: How do I bulk import CSV rows into a data set?
  - id: listDataSetRecords
    intent: List records in a data set
    question: What records are in a data set?
  - id: createDataSetRecord
    intent: Add a record to a data set
    question: How do I add a row of data to a data set?
  phrasing_ops: 11
  slug: process-street-datasets-api
artifact_total: 69
asyncapis:
- description: ''
  name: Process Street Webhooks
  slug: process-street-webhooks
collections:
- collection_type: open
  name: Process Street Public Attachments API
  slug: open-process-street-attachments-api
- collection_type: open
  name: Process Street Public Attachments Comments API
  slug: open-process-street-comments-api
- collection_type: open
  name: Process Street Public Attachments Data Set Incoming Webhooks API
  slug: open-process-street-data-set-incoming-webhooks-api
- collection_type: open
  name: Process Street Public Attachments Data Sets API
  slug: open-process-street-data-sets-api
- collection_type: open
  name: Process Street Public Attachments File Uploads API
  slug: open-process-street-file-uploads-api
- collection_type: open
  name: Process Street Public Attachments Folders API
  slug: open-process-street-folders-api
- collection_type: open
  name: Process Street Public Attachments Form Field Values API
  slug: open-process-street-form-field-values-api
- collection_type: open
  name: Process Street Public Attachments Form Fields API
  slug: open-process-street-form-fields-api
- collection_type: open
  name: Process Street Public Attachments My Work API
  slug: open-process-street-my-work-api
- collection_type: open
  name: Process Street Public Attachments One-Off Tasks API
  slug: open-process-street-one-off-tasks-api
- collection_type: open
  name: Process Street Public Attachments Page Revisions API
  slug: open-process-street-page-revisions-api
- collection_type: open
  name: Process Street Public Attachments Page Widgets API
  slug: open-process-street-page-widgets-api
- collection_type: open
  name: Process Street Public Attachments Pages API
  slug: open-process-street-pages-api
- collection_type: open
  name: Process Street Public Attachments Scheduled Workflows API
  slug: open-process-street-scheduled-workflows-api
- collection_type: open
  name: Process Street Public Attachments Tasks API
  slug: open-process-street-tasks-api
- collection_type: open
  name: Process Street Public Attachments Users API
  slug: open-process-street-users-api
- collection_type: open
  name: Process Street Public Attachments Utilities API
  slug: open-process-street-utilities-api
- collection_type: open
  name: Process Street Public Attachments Webhooks API
  slug: open-process-street-webhooks-api
- collection_type: open
  name: Process Street Public Attachments Workflow Due Date Rules API
  slug: open-process-street-workflow-due-date-rules-api
- collection_type: open
  name: Process Street Public Attachments Workflow Incoming Webhooks API
  slug: open-process-street-workflow-incoming-webhooks-api
- collection_type: open
  name: Process Street Public Attachments Workflow Logic Rules API
  slug: open-process-street-workflow-logic-rules-api
- collection_type: open
  name: Process Street Public Attachments Workflow Revisions API
  slug: open-process-street-workflow-revisions-api
- collection_type: open
  name: Process Street Public Attachments Workflow Runs API
  slug: open-process-street-workflow-runs-api
- collection_type: open
  name: Process Street Public Attachments Workflow Task Assignment Rules API
  slug: open-process-street-workflow-task-assignment-rules-api
- collection_type: open
  name: Process Street Public Attachments Workflow Task Due Date Rules API
  slug: open-process-street-workflow-task-due-date-rules-api
- collection_type: open
  name: Process Street Public Attachments Workflow Tasks API
  slug: open-process-street-workflow-tasks-api
- collection_type: open
  name: Process Street Public Attachments Workflow Widgets API
  slug: open-process-street-workflow-widgets-api
- collection_type: open
  name: Process Street Public Attachments Workflows API
  slug: open-process-street-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/process-street/plans/process-street-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/process-street-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/process-street/capabilities/process-street-capability-edges.yml
  title: Process Street Business Capability Map
  type: CapabilityMap
  url: capabilities/process-street-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/process-street/overlays/process-street-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/process-street-public-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/process-street/security/process-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/process-street-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/process-street/security/process-street-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/process-street-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.process.st/responsible-disclosure/
- group: auth
  title: ''
  type: Compliance
  url: https://www.process.st/security/
- group: company
  title: ''
  type: Website
  url: https://www.process.st/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://public-api.process.st/api/v1.1/docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.process.st/help/
- group: docs
  title: ''
  type: APIReference
  url: https://public-api.process.st/api/v1.1/docs/index.html
- group: agent
  href: https://artifacts.apis.io/process-street/mcp/process-street-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/process-street-mcp.yml
- group: auth
  href: https://artifacts.apis.io/process-street/authentication/process-street-authentication.yml
  title: ''
  type: Authentication
  url: authentication/process-street-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.process.st/
- group: company
  title: ''
  type: Blog
  url: https://www.process.st/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.process.st/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.process.st/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.process.st/organizations/create
- group: start
  title: ''
  type: Login
  url: https://app.process.st/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.process.st/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.process.st/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/process-street
- group: agent
  href: https://artifacts.apis.io/process-street/llms/process-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/process-street-llms.txt
- group: build
  href: https://artifacts.apis.io/process-street/packages/process-street-packages.yml
  title: ''
  type: Packages
  url: packages/process-street-packages.yml
- group: auth
  href: https://artifacts.apis.io/process-street/security/process-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/process-street-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/process-street/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/process-street/compliance/process-street-compliance.yml
  title: ''
  type: Attestations
  url: compliance/process-street-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/process-street/ps-skills
created: '2026-07-17'
description: Process Street is a no-code workflow and process management platform for building, running, and automating recurring team processes as workflows (reusable templates) and workflow runs (checklists). Its REST Public API is organized around resource-oriented URLs, accepts and returns JSON, and covers workflows, workflow runs, tasks, form fields and values, pages, folders, data sets, users, one-off tasks, scheduled workflows, comments, attachments, outgoing webhooks, and incoming (data set + workflow) webhooks. Authentication is via an X-API-KEY header; results paginate through an opaque cursor with HATEOAS next links; and a hosted Model Context Protocol (MCP) server exposes most endpoints as tools for AI agents.
finops:
- has_sources: true
  method: derived
  name: Process Street Finops
  primary_unit: ''
  service_category: ''
  slug: process-street-finops
  template: true
image: https://www.process.st/wp-content/uploads/2020/09/process-street-logo.png
layout: provider
mcp_servers:
- description: Official hosted Model Context Protocol server that lets AI assistants and other MCP clients access Process Street workflows, workflow runs, tasks, users, and data sets. The endpoint (https://mcp.proce
  name: Process Street MCP Server
  slug: process-street
modified: '2026-07-20'
name: Process Street
nav: Providers
network: true
overview: 'Process Street publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Attachments API, Comments API, Data Set Incoming Webhooks API, and 25 more. Tagged areas include Company, Productivity, Workflows, Workflow Automation, and Process Management.


  The Process Street catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Process Street''s developer surface includes documentation, API reference, authentication, engineering blog, support, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Process Street Plans Pricing
  plan_count: 3
  slug: process-street-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Process Street API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 11
  slug: process-street-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.48
  coverage:
    artifact_dirs: 33
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 24.2
    contract_quality: 68.8
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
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
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/process-street/process-street-2026-08-17T081341.png
security:
- kind: authentication
  name: Process Street Authentication
  slug: process-street-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Process Street Domain Security
  slug: process-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Process Street Vulnerability Disclosure
  slug: process-street-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Process Street Trust Center
  slug: process-street-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: Complete tasks and fill form fields on a workflow run
  slug: process-street-complete-run-tasks
  url: https://artifacts.apis.io/process-street/skills/process-street-complete-run-tasks.md
- name: Run a Process Street workflow
  slug: process-street-run-a-workflow
  url: https://artifacts.apis.io/process-street/skills/process-street-run-a-workflow.md
- name: Subscribe to Process Street events with a webhook
  slug: process-street-subscribe-events
  url: https://artifacts.apis.io/process-street/skills/process-street-subscribe-events.md
slug: process-street
tags:
- Company
- Productivity
- Workflows
- Workflow Automation
- Process Management
- No-Code
- Business Process
- Task Management
- Software-as-a-Service
- MCP
website: https://www.process.st/
---
