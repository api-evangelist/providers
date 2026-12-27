---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 276
  human_in_the_loop: 1
  name: SewerAI Agentic Access
  operation_count: 476
  slug: sewerai-agentic-access
  summary_line: 476 operations · 276 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The account_usage API from SewerAI — 4 operation(s) for account_usage.
  name: SewerAI Account Usage API
  phrasing_intents:
  - id: account_usage_list
    intent: List account usage records
    question: How do I see the usage records for my account?
  - id: account_usage_create
    intent: Create an account usage record
    question: How do I add a new usage record to my account?
  - id: account_usage_get_account_usage
    intent: Get account usage details
    question: What is the current usage of my account?
  - id: account_usage_get_filter_options
    intent: Get filter options for account usage
    question: Which filters can I use to narrow account usage records?
  - id: account_usage_read
    intent: Get an account usage record
    question: How do I read one account usage record by id?
  - id: account_usage_update
    intent: Replace an account usage record
    question: How do I overwrite an existing account usage record?
  - id: account_usage_partial_update
    intent: Update an account usage record
    question: How do I edit just some fields of an account usage record?
  - id: account_usage_delete
    intent: Delete an account usage record
    question: How do I delete an account usage record?
  phrasing_ops: 8
  slug: sewerai-account-usage-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The accounts API from SewerAI — 21 operation(s) for accounts.
  name: SewerAI Accounts API
  phrasing_intents:
  - id: accounts_list
    intent: List accounts
    question: Which accounts exist in my SewerAI tenant?
  - id: accounts_create
    intent: Create an account
    question: How do I create a new account with a display name?
  - id: accounts_files_list
    intent: List files in an account
    question: What files are stored in a given account?
  - id: accounts_files_create
    intent: Create a file in an account
    question: How do I upload a new file to an account?
  - id: accounts_files_attach_files
    intent: Attach files to an account
    question: How do I attach existing files to an account?
  - id: accounts_files_attachments
    intent: List files attached to an account
    question: Which files have been attached to an account?
  - id: accounts_files_batch
    intent: Batch upload files to an account
    question: How do I upload many files to an account in one request?
  - id: accounts_files_reject_match
    intent: Reject a file match in an account
    question: How do I tell an account to reject a file match?
  phrasing_ops: 37
  slug: sewerai-accounts-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The analytics API from SewerAI — 14 operation(s) for analytics.
  name: SewerAI Analytics API
  phrasing_intents:
  - id: analytics_bbuser_list
    intent: List analytics users
    question: Which users have analytics data?
  - id: analytics_dashboards_list
    intent: List analytics dashboards
    question: What dashboards exist for analytics?
  - id: analytics_dashboards_create
    intent: Create an analytics dashboard
    question: How do I create a new analytics dashboard?
  - id: analytics_dashboards_read
    intent: Get an analytics dashboard
    question: How do I read one analytics dashboard?
  - id: analytics_dashboards_update
    intent: Replace an analytics dashboard
    question: How do I overwrite an analytics dashboard's whole definition?
  - id: analytics_dashboards_partial_update
    intent: Rename an analytics dashboard
    question: How do I rename an analytics dashboard?
  - id: analytics_dashboards_delete
    intent: Delete an analytics dashboard
    question: How do I delete an analytics dashboard?
  - id: analytics_downloadhistory_list
    intent: List download history
    question: Which downloads have been recorded?
  phrasing_ops: 30
  slug: sewerai-analytics-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The annotations API from SewerAI — 2 operation(s) for annotations.
  name: SewerAI Annotations API
  phrasing_intents:
  - id: annotations_list
    intent: List annotations for a video
    question: Which annotations have been added to a video so far?
  - id: annotations_create
    intent: Add an annotation to a video frame
    question: How do I add a bounding box annotation to a frame of a video?
  - id: annotations_read
    intent: Get one annotation
    question: What code and box does a specific annotation have?
  - id: annotations_update
    intent: Replace an annotation
    question: How do I overwrite an existing annotation with new values?
  - id: annotations_partial_update
    intent: Edit part of an annotation
    question: Can I change just the code on an annotation without resending everything?
  - id: annotations_delete
    intent: Delete an annotation
    question: How do I remove an annotation from a video?
  phrasing_ops: 6
  slug: sewerai-annotations-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The autocode API from SewerAI — 8 operation(s) for autocode.
  name: SewerAI Autocode API
  phrasing_intents:
  - id: autocode_list
    intent: List Autocode jobs
    question: What Autocode jobs have been run on my account?
  - id: autocode_create
    intent: Create an Autocode job
    question: How do I create a new Autocode job?
  - id: autocode_CombineAutocodes
    intent: Combine Autocode jobs
    question: Can I merge several Autocode jobs into one?
  - id: autocode_QueueReport
    intent: Get the Autocode queue report
    question: What is the current Autocode queue report?
  - id: autocode_Statistics
    intent: Get Autocode statistics
    question: What are the Autocode statistics for my account?
  - id: autocode_read
    intent: Get an Autocode job
    question: How do I read one Autocode job?
  - id: autocode_update
    intent: Replace an Autocode job
    question: Can I overwrite an Autocode job's settings?
  - id: autocode_partial_update
    intent: Update an Autocode job
    question: Can I change just one field of an Autocode job?
  phrasing_ops: 12
  slug: sewerai-autocode-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The canvotation-templates API from SewerAI — 3 operation(s) for canvotation-templates.
  name: SewerAI Canvotation Templates API
  phrasing_intents:
  - id: canvotation-templates_list
    intent: List canvotation templates
    question: What project-related canvotation templates exist?
  - id: canvotation-templates_read
    intent: Get a canvotation template
    question: How do I view one canvotation template?
  - id: canvotation-templates_add_to_project
    intent: Add a canvotation template to a project
    question: How do I add a canvotation template to a project?
  phrasing_ops: 3
  slug: sewerai-canvotation-templates-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The comment API from SewerAI — 2 operation(s) for comment.
  name: SewerAI Comment API
  phrasing_intents:
  - id: comment_list
    intent: List comments on a snippet
    question: What comments have been left on a snippet?
  - id: comment_create
    intent: Add a comment to a note
    question: How do I leave a comment on a note?
  - id: comment_read
    intent: Get a comment
    question: How do I read one comment on a note?
  - id: comment_update
    intent: Replace a comment's text
    question: How do I overwrite a comment's text completely?
  - id: comment_partial_update
    intent: Edit part of a comment
    question: How do I change just the text of a comment?
  - id: comment_delete
    intent: Delete a comment
    question: How do I remove a comment from a snippet?
  phrasing_ops: 6
  slug: sewerai-comment-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The core API from SewerAI — 15 operation(s) for core.
  name: SewerAI Core API
  phrasing_intents:
  - id: core_SAIAnalytics
    intent: Send user data for analytics
    question: How do I send a user's profile to the analytics endpoint?
  - id: core_StatFuncList
    intent: List statistical functions
    question: What statistical functions does the core API expose?
  - id: core_notifications
    intent: List core notifications
    question: What notifications are waiting in the core notification feed?
  - id: core_push_notification
    intent: Send a push notification
    question: How do I send a push notification to a user?
  - id: core_roi
    intent: Calculate ROI for a sewer project
    question: Can I run the Sewerai ROI calculator for a prospect by submitting their email?
  - id: core_set_tos_accepted
    intent: Accept the terms of service
    question: How do I mark the terms of service as accepted for a user?
  - id: core_set_user_hotbuttons
    intent: Set a user's hot buttons
    question: How do I customize the quick actions available to a user?
  - id: core_slack
    intent: Send a message to Slack
    question: How do I post a message to Slack through the core API?
  phrasing_ops: 16
  slug: sewerai-core-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The exports API from SewerAI — 4 operation(s) for exports.
  name: SewerAI Exports API
  phrasing_intents:
  - id: v1_exports_list
    intent: List v1 exports
    question: What v1 exports have been run?
  - id: v1_exports_create
    intent: Create a v1 export
    question: How do I create a v1 export with a name?
  - id: v1_exports_read
    intent: Get a v1 export
    question: How do I look up one v1 export by its ID?
  - id: v1_exports_update
    intent: Update an export job
    question: How do I set a new name on an existing export job?
  - id: v1_exports_partial_update
    intent: Rename a v1 export job
    question: Can I change only the name of a v1 export without resending the rest?
  - id: v1_exports_delete
    intent: Delete a v1 export
    question: How do I delete a v1 export?
  - id: exports_list
    intent: List my export jobs
    question: Which export jobs have I created?
  - id: exports_create
    intent: Create an export
    question: How do I create an export for a project?
  phrasing_ops: 14
  slug: sewerai-exports-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The files API from SewerAI — 5 operation(s) for files.
  name: SewerAI Files API
  phrasing_intents:
  - id: files_list
    intent: List files in a file system
    question: Which files are stored in my file system?
  - id: files_FileOptions
    intent: Get file system options
    question: What options are available for my file system?
  - id: files_read
    intent: Read a file by its ID
    question: How do I read a file using its file ID?
  - id: files_Import
    intent: Import a file into a file system
    question: How do I import a file into my file system?
  - id: files_Read
    intent: Read a file by its ID with a presigned upload
    question: Can I read a file using a presigned upload URL?
  phrasing_ops: 5
  slug: sewerai-files-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The groups API from SewerAI — 2 operation(s) for groups.
  name: SewerAI Groups API
  phrasing_intents:
  - id: groups_list
    intent: List user groups
    question: Which user groups exist in the system?
  - id: groups_create
    intent: Create a user group
    question: How do I create a new user group?
  - id: groups_read
    intent: Get a user group
    question: What are the details of a user group?
  - id: groups_update
    intent: Replace a user group
    question: How do I replace a user group's name and URL?
  - id: groups_partial_update
    intent: Rename a user group
    question: Can I rename a user group without touching its URL?
  - id: groups_delete
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 6
  slug: sewerai-groups-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The labels API from SewerAI — 4 operation(s) for labels.
  name: SewerAI Labels API
  phrasing_intents:
  - id: labels_classifications_video_list
    intent: List video observation classifications
    question: What video observation classifications exist for a given system?
  - id: labels_classifications_video_create
    intent: Create a video observation classification
    question: How do I add a new classification to the video observation system?
  - id: labels_classifications_video_read
    intent: Get a video observation classification
    question: What code and version does a video classification have?
  - id: labels_classifications_video_update
    intent: Replace a video observation classification
    question: How do I overwrite a video classification's code and version?
  - id: labels_classifications_video_partial_update
    intent: Edit fields of a video classification
    question: Can I change just the description of a video classification?
  - id: labels_classifications_video_delete
    intent: Delete a video observation classification
    question: How do I remove a video classification?
  - id: labels_regressions_video_list
    intent: List video observation regressions
    question: Which video observations have regressions for a given system?
  - id: labels_regressions_video_create
    intent: Create a video observation regression
    question: How do I record a regression in the video observation system?
  phrasing_ops: 12
  slug: sewerai-labels-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The modeling API from SewerAI — 43 operation(s) for modeling.
  name: SewerAI Modeling API
  phrasing_intents:
  - id: modeling_bbinference_list
    intent: List bounding box inference assignments
    question: Which bounding box inference assignments have been created?
  - id: modeling_bbinference_create
    intent: Create a bounding box inference assignment
    question: How do I start object detection inference on a video?
  - id: modeling_bbinference_AutoBBModels
    intent: List auto bounding box models
    question: What auto-generated bounding box models exist?
  - id: modeling_bbinference_MakeObsModel
    intent: Create an object detection model from a video
    question: How do I train a new object detection model from a video?
  - id: modeling_bbinference_ObsParams
    intent: Get object detection model parameters
    question: What parameters does an object detection model need?
  - id: modeling_bbinference_read
    intent: Get a bounding box inference assignment
    question: How do I view one object detection inference run?
  - id: modeling_bbinference_update
    intent: Replace a bounding box inference assignment
    question: How do I overwrite an object detection inference run?
  - id: modeling_bbinference_partial_update
    intent: Update fields of a bounding box inference assignment
    question: Can I change just the video or models on an inference run?
  phrasing_ops: 83
  slug: sewerai-modeling-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The note API from SewerAI — 4 operation(s) for note.
  name: SewerAI Note API
  phrasing_intents:
  - id: note_list
    intent: List my notes
    question: Can I see all the notes I've saved?
  - id: note_create
    intent: Add a note to an inspection
    question: How do I add a note to an inspection?
  - id: note_get_filter_options
    intent: Get filter options for notes
    question: What filters can I use to search notes?
  - id: note_get_taggable_users
    intent: List users who can be tagged in notes
    question: Who can I tag in a note?
  - id: note_read
    intent: Get an inspection note
    question: What does a specific note say?
  - id: note_update
    intent: Replace an inspection note
    question: How do I overwrite an existing note completely?
  - id: note_partial_update
    intent: Edit part of an inspection note
    question: Can I change just the text of a note without resending everything?
  - id: note_delete
    intent: Delete a note
    question: How do I delete a note?
  phrasing_ops: 8
  slug: sewerai-note-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The notification-preferences API from SewerAI — 4 operation(s) for notification-preferences.
  name: SewerAI Notification Preferences API
  phrasing_intents:
  - id: notification-preferences_list
    intent: List notification preferences
    question: Which notification preferences are set for my account?
  - id: notification-preferences_create
    intent: Create a notification preference
    question: How do I set up a new notification preference for a user?
  - id: notification-preferences_create_by_category
    intent: Create preferences for a notification category
    question: Can I create notification preferences for a whole category at once?
  - id: notification-preferences_destroy_by_category
    intent: Delete preferences for a notification category
    question: Can I remove all notification preferences for one category?
  - id: notification-preferences_read
    intent: Get a notification preference
    question: What notification method is set for a preference?
  - id: notification-preferences_update
    intent: Replace a notification preference
    question: How do I overwrite an existing notification preference?
  - id: notification-preferences_partial_update
    intent: Change how one notification type is delivered
    question: Can I change the delivery method for just one notification type?
  - id: notification-preferences_delete
    intent: Delete a notification preference
    question: How do I remove a single notification preference I no longer need?
  phrasing_ops: 8
  slug: sewerai-notification-preferences-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The notifications API from SewerAI — 4 operation(s) for notifications.
  name: SewerAI Notifications API
  phrasing_intents:
  - id: notifications_list
    intent: List notifications
    question: What notifications have I received?
  - id: notifications_create
    intent: Send a notification
    question: How do I send a notification to a user?
  - id: notifications_mark_all_read
    intent: Mark all notifications as read
    question: How do I mark every notification as read in one call?
  - id: notifications_reference
    intent: Get the notification reference
    question: What does the notification reference contain?
  - id: notifications_read
    intent: Read a notification
    question: How do I read one notification by its ID?
  - id: notifications_update
    intent: Replace a notification
    question: How do I overwrite a notification's content?
  - id: notifications_partial_update
    intent: Mark a notification read
    question: How do I mark a notification as read without changing its content?
  - id: notifications_delete
    intent: Delete a notification
    question: How do I delete a notification?
  phrasing_ops: 8
  slug: sewerai-notifications-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The observationclassifications API from SewerAI — 3 operation(s) for observationclassifications.
  name: SewerAI Observationclassifications API
  phrasing_intents:
  - id: observationclassifications_list
    intent: List customer observation classifications
    question: Which customer observation classifications exist for a snippet?
  - id: observationclassifications_get_stats
    intent: Get stats for customer observation classifications
    question: What statistics are available for customer observation classifications?
  - id: observationclassifications_read
    intent: Get a customer observation classification
    question: What does one customer observation classification record contain?
  phrasing_ops: 3
  slug: sewerai-observationclassifications-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The profiles API from SewerAI — 2 operation(s) for profiles.
  name: SewerAI Profiles API
  phrasing_intents:
  - id: profiles_list
    intent: List user profiles
    question: Which user profiles exist in my SewerAI account?
  - id: profiles_create
    intent: Create a user profile
    question: How do I save a new user profile with a URL?
  - id: profiles_read
    intent: Get a user profile
    question: What does a specific user profile contain?
  - id: profiles_update
    intent: Replace a user profile
    question: How do I overwrite a user profile with a new URL?
  - id: profiles_partial_update
    intent: Update fields of a user profile
    question: Can I change just the URL on an existing profile?
  - id: profiles_delete
    intent: Delete a user profile
    question: How do I remove a user profile?
  phrasing_ops: 6
  slug: sewerai-profiles-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The project_tasks API from SewerAI — 5 operation(s) for project_tasks.
  name: SewerAI Project Tasks API
  phrasing_intents:
  - id: project_tasks_list
    intent: List all project tasks
    question: Which tasks are assigned to me across all projects?
  - id: project_tasks_create
    intent: Create a project task
    question: How do I create a new task for a project?
  - id: project_tasks_GetUserTasks
    intent: List my project tasks
    question: What project tasks have been assigned to me?
  - id: project_tasks_read
    intent: Get a project task
    question: How do I view one project task by its ID?
  - id: project_tasks_update
    intent: Replace a project task
    question: How do I overwrite a task's details completely?
  - id: project_tasks_partial_update
    intent: Change some fields of a task
    question: Can I change just a task's status without resending it?
  - id: project_tasks_delete
    intent: Delete a project task
    question: How do I delete a task I no longer need?
  - id: project_tasks_GetSubtask
    intent: Get a subtask of a task
    question: How do I view the subtask attached to a parent task?
  phrasing_ops: 9
  slug: sewerai-project-tasks-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The saitests API from SewerAI — 1 operation(s) for saitests.
  name: SewerAI Saitests API
  phrasing_intents:
  - id: saitests_get_tests
    intent: List the test cases
    question: What test cases are available for my agent?
  phrasing_ops: 1
  slug: sewerai-saitests-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The schemas API from SewerAI — 2 operation(s) for schemas.
  name: SewerAI Schemas API
  phrasing_intents:
  - id: schemas_get_condition_schema
    intent: Get the condition schema
    question: What fields does a condition schema define for my snippets?
  - id: schemas_get_header_fields
    intent: Get the snippet header fields
    question: Which fields go in the header of a snippet?
  phrasing_ops: 2
  slug: sewerai-schemas-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The submittal API from SewerAI — 3 operation(s) for submittal.
  name: SewerAI Submittal API
  phrasing_intents:
  - id: submittal_list
    intent: List submittals
    question: Which submittals have been sent out for review?
  - id: submittal_create
    intent: Create a submittal
    question: How do I submit a new submittal for review?
  - id: submittal_read
    intent: Get a submittal
    question: What are the details of one submittal?
  - id: submittal_update
    intent: Replace a submittal
    question: How do I overwrite a submittal's whole record?
  - id: submittal_partial_update
    intent: Update fields on a submittal
    question: Can I change just the reviewers on a submittal?
  - id: submittal_delete
    intent: Delete a submittal
    question: How do I delete a submittal?
  - id: submittal_send_reminder
    intent: Send a reminder on a submittal
    question: How do I remind reviewers of a submittal?
  phrasing_ops: 7
  slug: sewerai-submittal-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The token API from SewerAI — 2 operation(s) for token.
  name: SewerAI Token API
  phrasing_intents:
  - id: token_create
    intent: Get an access token
    question: How do I get an access token for the API?
  - id: token_refresh_create
    intent: Refresh an access token
    question: Can I swap a refresh token for a new access token?
  phrasing_ops: 2
  slug: sewerai-token-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The users API from SewerAI — 19 operation(s) for users.
  name: SewerAI Users API
  phrasing_intents:
  - id: v1_users_list
    intent: List users in the v1 API
    question: Who are the users in the v1 users API?
  - id: v1_users_create
    intent: Create a user in the v1 API
    question: How do I create a user with the v1 API?
  - id: v1_users_read
    intent: Get a v1 user
    question: What are the details of one user in the v1 API?
  - id: v1_users_update
    intent: Replace a v1 user
    question: How do I overwrite a v1 user's details?
  - id: v1_users_partial_update
    intent: Update a v1 user partially
    question: How do I change just a user's email in the v1 API?
  - id: v1_users_delete
    intent: Delete a v1 user
    question: How do I delete a user from the v1 API?
  - id: users_list
    intent: List users in the v2 API
    question: Who are the users in the v2 users API?
  - id: users_create
    intent: Create a user in the v2 API
    question: How do I create a user with the v2 API?
  phrasing_ops: 29
  slug: sewerai-users-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The videos API from SewerAI — 89 operation(s) for videos.
  name: SewerAI Videos API
  slug: sewerai-videos-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Assets API from SewerAI — 2 operation(s) for assets.
  name: SewerAI Assets API
  phrasing_intents:
  - id: v1_assets_list
    intent: List sewer assets
    question: Which sewer assets are in my account?
  - id: v1_assets_create
    intent: Add a sewer asset
    question: How do I add a sewer pipe or manhole to my account?
  - id: v1_assets_read
    intent: Get a sewer asset
    question: What are the details of one sewer asset?
  - id: v1_assets_update
    intent: Replace a sewer asset's details
    question: How do I overwrite a sewer asset's full record?
  - id: v1_assets_partial_update
    intent: Change some sewer asset fields
    question: Can I change just the length of a sewer asset?
  - id: v1_assets_delete
    intent: Delete a sewer asset
    question: How do I delete a sewer asset?
  phrasing_ops: 6
  slug: sewerai-assets-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Inspections API from SewerAI — 5 operation(s) for inspections.
  name: SewerAI Inspections API
  phrasing_intents:
  - id: v1_inspections_list
    intent: List sewer inspections
    question: Which sewer inspections have been recorded?
  - id: v1_inspections_create
    intent: Create a sewer inspection
    question: How do I record a new sewer inspection?
  - id: v1_inspections_AutoCode
    intent: Auto-code sewer inspection observations
    question: Can I auto-code the observations of a sewer inspection?
  - id: v1_inspections_observations_list
    intent: List observations of a sewer inspection
    question: What observations were made during a sewer inspection?
  - id: v1_inspections_observations_create
    intent: Add an observation to a sewer inspection
    question: How do I add an observation to a sewer inspection?
  - id: v1_inspections_observations_read
    intent: Get one observation of a sewer inspection
    question: What does a specific observation on a sewer inspection say?
  - id: v1_inspections_observations_update
    intent: Replace a sewer inspection observation
    question: How do I overwrite a sewer inspection observation with new values?
  - id: v1_inspections_observations_partial_update
    intent: Edit fields of a sewer inspection observation
    question: Can I change just the description of an observation on a sewer inspection?
  phrasing_ops: 13
  slug: sewerai-inspections-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Observations API from SewerAI — 2 operation(s) for observations.
  name: SewerAI Observations API
  phrasing_intents:
  - id: v1_observations_list
    intent: List observations
    question: What observations have been recorded?
  - id: v1_observations_read
    intent: Get one observation
    question: How do I read a single observation by its ID?
  phrasing_ops: 2
  slug: sewerai-observations-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Organizations API from SewerAI — 2 operation(s) for organizations.
  name: SewerAI Organizations API
  phrasing_intents:
  - id: v1_organizations_list
    intent: List organizations
    question: Which organizations are registered in SewerAI?
  - id: v1_organizations_create
    intent: Create an organization
    question: How do I register a new organization?
  - id: v1_organizations_read
    intent: Get an organization
    question: What details are stored for one organization?
  - id: v1_organizations_update
    intent: Replace an organization's details
    question: How do I overwrite an organization's full record?
  - id: v1_organizations_partial_update
    intent: Update an organization's details
    question: Can I change just an organization's phone number?
  - id: v1_organizations_delete
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 6
  slug: sewerai-organizations-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Projects API from SewerAI — 2 operation(s) for projects.
  name: SewerAI Projects API
  phrasing_intents:
  - id: v1_projects_list
    intent: List projects
    question: Which projects are tracked in SewerAI?
  - id: v1_projects_create
    intent: Create a project
    question: How do I create a new project?
  - id: v1_projects_read
    intent: Get a project
    question: What are the details of one project?
  - id: v1_projects_update
    intent: Replace a project's details
    question: How do I overwrite a project's name and client?
  - id: v1_projects_partial_update
    intent: Update a project's fields
    question: Can I change just a project's description?
  - id: v1_projects_delete
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 6
  slug: sewerai-projects-api
- baseURL: https://api.sewerai.com/v1
  baseurl_source: declared
  description: The Schema API from SewerAI — 3 operation(s) for schema.
  name: SewerAI Schema API
  phrasing_intents:
  - id: api_schema_list
    intent: Get the API's OpenAPI schema
    question: Where can I get the OpenAPI schema for the SewerAI API?
  - id: api_schema_redoc_list
    intent: List the API schema in ReDoc format
    question: Can I browse the API schema in ReDoc?
  - id: api_schema_swagger_list
    intent: List the API schema in Swagger format
    question: Can I see the API schema as a Swagger document?
  phrasing_ops: 3
  slug: sewerai-schema-api
artifact_total: 93
common:
- group: auth
  href: https://artifacts.apis.io/sewerai/security/sewerai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sewerai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sewerai/security/sewerai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sewerai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sewerai/agentic-access/sewerai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sewerai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sewerai/rules/sewerai-rules.yml
  title: ''
  type: Spectral
  url: rules/sewerai-rules.yml
- group: design
  href: https://artifacts.apis.io/sewerai/json-ld/sewerai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sewerai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sewerai/vocabulary/sewerai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sewerai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/sewerai/security/sewerai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sewerai-trust-center.yml
- group: other
  href: https://artifacts.apis.io/sewerai/hosts/sewerai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sewerai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sewerai/vendors/sewerai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sewerai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sewerai.com/newsroom
- group: other
  href: https://artifacts.apis.io/sewerai/capabilities/sewerai-capability-edges.yml
  title: SewerAI Business Capability Map
  type: CapabilityMap
  url: capabilities/sewerai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sewerai/overlays/sewerai-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sewerai-swagger-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sewerai/security/sewerai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sewerai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sewerai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sewerai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sewerai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sewerai.com/#sewerai-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sewerai.com/#introduction
- group: operate
  title: ''
  type: Support
  url: https://help.sewerai.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sewerai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sewerai.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sewerai-org
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sewerai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.sewerai.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.sewerai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sewerai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sewerai.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sewerai.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sewerai.com/changelog
- group: operate
  href: https://artifacts.apis.io/sewerai/changelog/sewerai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sewerai-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sewerai.com/
- group: auth
  href: https://artifacts.apis.io/sewerai/security/sewerai-trust-center.yml
  title: ''
  type: Compliance
  url: security/sewerai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sewerai/authentication/sewerai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sewerai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sewerai/conventions/sewerai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sewerai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sewerai/conformance/sewerai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sewerai-conformance.yml
- group: design
  href: https://artifacts.apis.io/sewerai/lifecycle/sewerai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sewerai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sewerai/data-model/sewerai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sewerai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sewerai/llms/sewerai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sewerai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sewerai/plans/sewerai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sewerai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sewerai/rate-limits/sewerai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sewerai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sewerai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sewerai/terms/sewerai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sewerai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sewerai/privacy/sewerai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sewerai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sewerai/compliance/sewerai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sewerai-compliance.yml
- group: other
  href: https://artifacts.apis.io/sewerai/eligibility/sewerai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sewerai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sewerai/ai-preferences/sewerai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sewerai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sewerai/data-license/sewerai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sewerai-data-license.yml
created: '2026-08-27'
description: SewerAI is a Walnut Creek, California software company (founded 2019, SewerAI Corp) building AI computer-vision and cloud asset-management software for underground wastewater infrastructure. Its platform pairs PIONEER, a cloud CCTV inspection and sewer asset-management environment, with AutoCode, a computer-vision engine that automatically assigns NASSCO observation codes to sewer pipe, lateral and manhole inspection video, plus Risk & Rehab, Sewer3D, QAI and Smart Project Builder. It is NASSCO-certified software for PACP, LACP and MACP import and export, and sells to municipal utilities, engineering firms and inspection contractors. SewerAI publishes a versioned REST Enterprise API (v1) at api.sewerai.com for creating organizations, assets, projects, inspections, observations and videos, uploading inspection footage via presigned S3 posts, kicking off AutoCode runs, and pulling coded results and exports back into GIS, CMMS and work-order systems such as Esri ArcGIS, Trimble
  Cityworks, OpenGov Cartegraph, Lucity, Infor and Unearth.
finops:
- has_sources: true
  method: derived
  name: SewerAI Finops
  primary_unit: ''
  service_category: ''
  slug: sewerai-finops
  template: true
image: https://sewerai.com/opengraph-image
json_schemas:
- name: AccountProject
  property_count: 14
  slug: sewerai-account-project
- name: Account
  property_count: 15
  slug: sewerai-account
- name: AIAnnotation
  property_count: 12
  slug: sewerai-aiannotation
- name: AnalyticsDashboard
  property_count: 9
  slug: sewerai-analytics-dashboard
- name: AssetList
  property_count: 21
  slug: sewerai-asset-list
- name: BBInferenceAssignment
  property_count: 17
  slug: sewerai-bbinference-assignment
- name: BoundingBox
  property_count: 17
  slug: sewerai-bounding-box
- name: Comment
  property_count: 10
  slug: sewerai-comment
- name: CortTokenObtainPair
  property_count: 2
  slug: sewerai-cort-token-obtain-pair
- name: DownloadHistory
  property_count: 10
  slug: sewerai-download-history
- name: ETETest
  property_count: 32
  slug: sewerai-etetest
- name: ExportRead
  property_count: 7
  slug: sewerai-export-read
- name: Export
  property_count: 20
  slug: sewerai-export
- name: ExportWrite
  property_count: 2
  slug: sewerai-export-write
- name: File
  property_count: 13
  slug: sewerai-file
- name: FrameQualityReview
  property_count: 12
  slug: sewerai-frame-quality-review
- name: GISMap
  property_count: 5
  slug: sewerai-gismap
- name: Group
  property_count: 2
  slug: sewerai-group
- name: InferenceAssignment
  property_count: 15
  slug: sewerai-inference-assignment
- name: InspectionList
  property_count: 30
  slug: sewerai-inspection-list
- name: MainlineAssetRead
  property_count: 33
  slug: sewerai-mainline-asset-read
- name: MainlineAssetWrite
  property_count: 33
  slug: sewerai-mainline-asset-write
- name: Note
  property_count: 15
  slug: sewerai-note
- name: NotificationPreference
  property_count: 6
  slug: sewerai-notification-preference
- name: Notification
  property_count: 10
  slug: sewerai-notification
- name: ObservationClassificationAnalytics
  property_count: 21
  slug: sewerai-observation-classification-analytics
- name: ObservationRead
  property_count: 24
  slug: sewerai-observation-read
- name: ObservationRun
  property_count: 27
  slug: sewerai-observation-run
- name: ObservationWrite
  property_count: 23
  slug: sewerai-observation-write
- name: OrganizationRead
  property_count: 18
  slug: sewerai-organization-read
- name: OrganizationWrite
  property_count: 18
  slug: sewerai-organization-write
- name: Profile
  property_count: 3
  slug: sewerai-profile
- name: ProjectRead
  property_count: 16
  slug: sewerai-project-read
- name: ProjectTask
  property_count: 14
  slug: sewerai-project-task
- name: ProjectWrite
  property_count: 16
  slug: sewerai-project-write
- name: ProvisionalObservationClassification
  property_count: 22
  slug: sewerai-provisional-observation-classification
- name: RegressionModel
  property_count: 17
  slug: sewerai-regression-model
- name: Submittal
  property_count: 16
  slug: sewerai-submittal
- name: TokenRefresh
  property_count: 2
  slug: sewerai-token-refresh
- name: TrainingModel
  property_count: 19
  slug: sewerai-training-model
- name: UserList
  property_count: 5
  slug: sewerai-user-list
- name: UserRead
  property_count: 7
  slug: sewerai-user-read
- name: User
  property_count: 27
  slug: sewerai-user
- name: VideoObservationClassification
  property_count: 12
  slug: sewerai-video-observation-classification
- name: VideoObservationRegression
  property_count: 11
  slug: sewerai-video-observation-regression
- name: VideoPayout
  property_count: 12
  slug: sewerai-video-payout
- name: VideoRead
  property_count: 15
  slug: sewerai-video-read
- name: Video
  property_count: 73
  slug: sewerai-video
- name: VideoWrite
  property_count: 15
  slug: sewerai-video-write
jsonld:
- class_count: 57
  name: Sewerai Context
  property_count: 605
  slug: sewerai-context
layout: provider
modified: '2026-08-27'
name: SewerAI
nav: Providers
network: true
overview: 'SewerAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Account Usage API, Accounts API, Analytics API, and 28 more. Tagged areas include Wastewater, Water Infrastructure, Sewer Inspection, Asset Management, and Computer Vision.


  The SewerAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SewerAI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: SewerAI Plans Pricing
  plan_count: 3
  slug: sewerai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: SewerAI Rate Limits
  slug: sewerai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: SewerAI API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: sewerai-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.52
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.5
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sewerai/sewerai-2026-09-02T155055.png
security:
- kind: authentication
  name: SewerAI Authentication
  slug: sewerai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SewerAI Domain Security
  slug: sewerai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SewerAI Vulnerability Disclosure
  slug: sewerai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SewerAI Trust Center
  slug: sewerai-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: sewerai-export-inspection-data
  slug: sewerai-export-inspection-data
  url: https://artifacts.apis.io/sewerai/skills/sewerai-export-inspection-data.md
- name: sewerai-pull-coded-observations
  slug: sewerai-pull-coded-observations
  url: https://artifacts.apis.io/sewerai/skills/sewerai-pull-coded-observations.md
- name: sewerai-upload-inspection-and-run-autocode
  slug: sewerai-upload-inspection-and-run-autocode
  url: https://artifacts.apis.io/sewerai/skills/sewerai-upload-inspection-and-run-autocode.md
slug: sewerai
tags:
- Wastewater
- Water Infrastructure
- Sewer Inspection
- Asset Management
- Computer Vision
- Artificial Intelligence
- GIS
- Public Works
- Construction Technology
- nassco
- Cctv Inspection
website: https://www.sewerai.com/
---
