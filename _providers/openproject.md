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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 0
  name: OpenProject Agentic Access
  operation_count: 297
  slug: openproject-agentic-access
  summary_line: 297 operations · 124 acting
api_count: 2
apis:
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: An action is a change one can trigger within the OpenProject instance. This could be creating a work package, exporting work packages or updating a user. An action can also be something where the user
  name: OpenProject Actions & Capabilities API
  phrasing_intents:
  - id: List_actions
    intent: List the actions a user can perform
    question: Which actions can a user perform across OpenProject?
  - id: View_action
    intent: Get one action
    question: What does a specific action allow a user to do?
  - id: List_capabilities
    intent: List a principal's capabilities in a context
    question: What can a user do in a given context?
  - id: View_global_context
    intent: Get the global capability context
    question: What is the global context for capabilities?
  - id: View_capabilities
    intent: Get one capability
    question: What does a specific capability allow?
  phrasing_ops: 5
  slug: openproject-actions-capabilities-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: '## Local Properties | Property | Description | Type | Constraints | Supported operations | | :---------: | ------------- | ---- | ----------- | -------------------- | | id | Activity id | Integer | x '
  name: OpenProject Activities API
  phrasing_intents:
  - id: get_activity
    intent: Get a single activity
    question: Can I fetch one activity by its ID?
  - id: update_activity
    intent: Comment on or mark an activity internal
    question: Can I add a comment to an activity?
  - id: list_activity_attachments
    intent: List attachments on an activity
    question: Which files are attached to an activity?
  - id: create_activity_attachment
    intent: Attach a file to an activity
    question: Can I upload a file to an activity?
  - id: list_activity_emoji_reactions
    intent: List emoji reactions on an activity
    question: Which emoji reactions has an activity received?
  - id: toggle_activity_emoji_reaction
    intent: React with an emoji on an activity
    question: Can I react to an activity with an emoji?
  - id: list_work_package_activities_emoji_reactions
    intent: List emoji reactions across a work package's activities
    question: Which emoji reactions have been left on all activities of a work package?
  phrasing_ops: 7
  slug: openproject-activities-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Attachments are files that were uploaded to OpenProject. Each attachment belongs to a single container (e.g. a work package or a board message). ## Actions | Link | Description | Condition | |:-------'
  name: OpenProject Attachments API
  phrasing_intents:
  - id: list_activity_attachments
    intent: List attachments on an activity
    question: Which files are attached to a particular activity?
  - id: create_activity_attachment
    intent: Attach a file to an activity
    question: How do I attach a file to an activity?
  - id: create_attachment
    intent: Upload an attachment without a container
    question: Can I upload a file attachment before the work package or meeting it belongs to exists?
  - id: delete_attachment
    intent: Delete an attachment
    question: How do I permanently remove a file attachment?
  - id: view_attachment
    intent: Get an attachment
    question: How do I download a file attachment?
  - id: List_attachments_by_meeting
    intent: List attachments on a meeting
    question: Which files are attached to a meeting?
  - id: Add_attachment_to_meeting
    intent: Attach a file to a meeting
    question: How do I attach a file to an existing meeting?
  - id: List_attachments_by_post
    intent: List attachments on a forum post
    question: Which files are attached to a forum post?
  phrasing_ops: 13
  slug: openproject-attachments-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: '*Note: Budgets are currently only implemented as a stub. Further properties of budgets might be added at a future date, however they will require the view budget permission to be displayed.* ## Linked'
  name: OpenProject Budgets API
  phrasing_intents:
  - id: view_Budget
    intent: Get a budget
    question: How do I look up one budget by its id?
  - id: view_Budgets_of_a_Project
    intent: List a project's budgets
    question: Which budgets are set up for a project?
  phrasing_ops: 2
  slug: openproject-budgets-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The categories endpoints return collections or single entities of type `Category`. The following tables list the different properties of `Category` entities. ## Linked Properties | Link | Description '
  name: OpenProject Categories API
  phrasing_intents:
  - id: View_Category
    intent: Get a category
    question: How do I look up one category by its ID?
  - id: List_categories_of_a_project
    intent: List a project's categories (deprecated)
    question: Can I still list a project's categories with the old endpoint?
  - id: List_categories_of_a_workspace
    intent: List a workspace's categories
    question: How do I list the categories of a workspace?
  phrasing_ops: 3
  slug: openproject-categories-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Whenever a client calls a resource that can return more than one element, it will receive a collection of elements. However as collections can become quite large, the API will **not** simply return a '
  name: OpenProject Collections API
  phrasing_intents:
  - id: view_aggregated_result
    intent: View aggregated example results
    question: Can I group example results by a column and show totals?
  phrasing_ops: 1
  slug: openproject-collections-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The configuration endpoint allows to read certain configuration parameters of the OpenProject instance. Note that there is no 1:1 relationship between this endpoint and the settings an administrator h
  name: OpenProject Configuration API
  phrasing_intents:
  - id: View_configuration
    intent: View global configuration
    question: What global configuration properties does OpenProject use?
  - id: View_project_configuration
    intent: View a project's configuration
    question: What configuration is set for a specific project?
  phrasing_ops: 2
  slug: openproject-configuration-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Custom actions are a preconfigured set of changes that are applied to a work package. Currently, this resource is a stub. The conditions and changes defined for the custom action are not yet present i
  name: OpenProject Custom actions API
  phrasing_intents:
  - id: get_custom_action
    intent: Get a custom action
    question: What does a custom action do and what buttons does it add?
  - id: Execute_custom_action
    intent: Execute a custom action on a work package
    question: How do I run a custom action on a work package?
  phrasing_ops: 2
  slug: openproject-custom-actions-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Custom Field Items API from OpenProject — 2 operation(s) for custom field items.
  name: OpenProject Custom Field Items API
  phrasing_intents:
  - id: get_custom_field_item
    intent: Get a custom field item
    question: How do I look up one custom field item by ID?
  - id: get_custom_field_item_branch
    intent: Get the ancestor branch of a custom field item
    question: How do I see the full path of parents for a custom field item?
  phrasing_ops: 2
  slug: openproject-custom-field-items-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Custom Fields API from OpenProject — 1 operation(s) for custom fields.
  name: OpenProject Custom Fields API
  phrasing_intents:
  - id: get_custom_field_items
    intent: Get the hierarchy of a custom field
    question: What values can I choose from for a custom field?
  phrasing_ops: 1
  slug: openproject-custom-fields-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The custom options endpoints return collections or single entities of type `CustomOption`. The following tables list the different properties of `CustomOption` entities. ## Linked Properties | Link | '
  name: OpenProject Custom Options API
  phrasing_intents:
  - id: View_Custom_Option
    intent: Get one custom option
    question: How do I read a single custom option by id?
  phrasing_ops: 1
  slug: openproject-custom-options-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'A document is a file containing a list of attachments. *Please note, that the endpoint is only a stub for now.* ## Actions None yet ## Linked Properties | Link | Description | Type | Constraints | Sup'
  name: OpenProject Documents API
  phrasing_intents:
  - id: List_Documents
    intent: List documents in a project
    question: Which documents are stored in my OpenProject project?
  - id: View_document
    intent: View a document
    question: How do I read the full text of one document?
  - id: Update_document
    intent: Rename or edit a document
    question: How do I rename a document?
  phrasing_ops: 3
  slug: openproject-documents-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The EmojiReactions API from OpenProject — 2 operation(s) for emojireactions.
  name: OpenProject EmojiReactions API
  phrasing_intents:
  - id: list_activity_emoji_reactions
    intent: List emoji reactions on an activity
    question: Which emoji reactions have been left on a single activity?
  - id: toggle_activity_emoji_reaction
    intent: React with an emoji on an activity
    question: How do I react with an emoji on a comment or activity?
  - id: list_work_package_activities_emoji_reactions
    intent: List emoji reactions across a work package's activities
    question: Can I see every emoji reaction across all activities of one work package?
  phrasing_ops: 3
  slug: openproject-emojireactions-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Favorites API from OpenProject — 2 operation(s) for favorites.
  name: OpenProject Favorites API
  phrasing_intents:
  - id: Unfavorite_Project
    intent: Remove a project from favorites (deprecated)
    question: How do I unfavorite a project with the deprecated projects endpoint?
  - id: Favorite_Project
    intent: Add a project to favorites (deprecated)
    question: How do I favorite a project with the older projects endpoint?
  - id: Unfavorite_Workspace
    intent: Unfavorite a workspace
    question: How do I unfavorite a workspace?
  - id: Favorite_Workspace
    intent: Favorite a workspace
    question: How do I favorite a workspace?
  phrasing_ops: 4
  slug: openproject-favorites-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The File Links API from OpenProject — 14 operation(s) for file links.
  name: OpenProject File Links API
  phrasing_intents:
  - id: list_project_storages
    intent: List project storages
    question: Which project storages exist in my OpenProject instance?
  - id: get_project_storage
    intent: Get a project storage
    question: What are the details of one project storage?
  - id: open_project_storage
    intent: Open a project storage's remote folder
    question: How do I open the remote folder of a project storage?
  - id: open_storage
    intent: Open a storage's remote root
    question: How do I open the root of a storage?
  - id: view_file_link
    intent: Get a file link
    question: What are the details of a file link on a work package?
  - id: delete_file_link
    intent: Remove a file link
    question: How do I unlink a file from a work package?
  - id: open_file_link
    intent: Get an open link for a linked file
    question: How do I get a link to open the file a file link points to?
  - id: download_file_link
    intent: Get a download link for a linked file
    question: How do I download the file a file link points to?
  phrasing_ops: 19
  slug: openproject-file-links-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'This API provides forms as a concept to aid in editing or creating resources. The goal of forms is to: * make writable properties of a resource discoverable * show to which values a property can be se'
  name: OpenProject Forms API
  phrasing_intents:
  - id: show_or_validate_form
    intent: Show or validate a form
    question: How do I render a form for a subject?
  phrasing_ops: 1
  slug: openproject-forms-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: A grid is a layout for a page or a part of the page of the OpenProject application. It defines the structure (number of rows and number of columns) as well as the contents of the page. The contents is
  name: OpenProject Grids API
  phrasing_intents:
  - id: list_grids
    intent: List dashboard grids
    question: Which dashboard grids are available to me?
  - id: create_grid
    intent: Create a dashboard grid
    question: How do I add a new dashboard grid with rows and columns?
  - id: Grid_Create_Form
    intent: Get the form to create a grid
    question: What constraints apply when creating a dashboard grid?
  - id: get_grid
    intent: Get a dashboard grid
    question: How do I fetch one dashboard grid by id?
  - id: update_grid
    intent: Update a dashboard grid
    question: Can I resize an existing dashboard grid?
  - id: Grid_Update_Form
    intent: Get the form to update a grid
    question: What constraints apply when updating a dashboard grid?
  phrasing_ops: 6
  slug: openproject-grids-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Groups are collections of users. They support assigning/unassigning multiple users to/from a project in one operation. This resource does not yet have the form and schema endpoints. But as all propert
  name: OpenProject Groups API
  phrasing_intents:
  - id: list_groups
    intent: List groups
    question: Which user groups exist in OpenProject?
  - id: create_group
    intent: Create a group
    question: How do I create a new user group?
  - id: delete_group
    intent: Delete a group
    question: How do I delete a user group?
  - id: get_group
    intent: Get a group
    question: What are the details of a specific group?
  - id: update_group
    intent: Update a group's name
    question: How do I rename an existing group?
  phrasing_ops: 5
  slug: openproject-groups-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The help texts endpoints return collections or single entities of type `HelpText`. The following tables list the different properties of `HelpText` entities. ## Linked Properties | Link | Description '
  name: OpenProject Help texts API
  phrasing_intents:
  - id: list_help_texts
    intent: List help texts
    question: What help texts are available in OpenProject?
  - id: get_help_text
    intent: Get a help text
    question: How do I fetch a single help text by id?
  phrasing_ops: 2
  slug: openproject-help-texts-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Meetings API from OpenProject — 2 operation(s) for meetings.
  name: OpenProject Meetings API
  phrasing_intents:
  - id: list_meetings
    intent: List meetings I can see
    question: Which meetings are visible to me?
  - id: get_meeting
    intent: Get a meeting
    question: How do I look up one meeting by id?
  phrasing_ops: 2
  slug: openproject-meetings-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Users and groups can become members of a project. Such a membership will also have one or more roles assigned to it. By that, memberships control the permissions a user has within a project. There are
  name: OpenProject Memberships API
  phrasing_intents:
  - id: list_memberships
    intent: List project memberships
    question: Who is a member of which project?
  - id: create_membership
    intent: Add a member to a project
    question: How do I add a user to a project?
  - id: get_memberships_available_projects
    intent: List projects where I can add members
    question: In which projects can I manage members?
  - id: form_create_membership
    intent: Validate a membership creation form
    question: Can I check a membership creation form before saving it?
  - id: get_membership_schema
    intent: Get the membership resource schema
    question: What attributes does a membership object have?
  - id: delete_membership
    intent: Remove a membership
    question: How do I remove someone from a project?
  - id: get_membership
    intent: Get a membership
    question: What role does a specific membership have?
  - id: update_membership
    intent: Change a membership's role
    question: Can I change a member's role in a project?
  phrasing_ops: 9
  slug: openproject-memberships-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'News are articles written by users in order to inform other users of important information. ## Actions | Link | Description | Condition | |:-------------------:|---------------------------------------'
  name: OpenProject News API
  phrasing_intents:
  - id: List_News
    intent: List news items
    question: How do I see the latest project news?
  - id: create_news
    intent: Post a news item
    question: How do I post a company-wide announcement?
  - id: View_news
    intent: View a news item
    question: How do I read one news post?
  - id: update_news
    intent: Edit a news item
    question: How do I correct a typo in a news post?
  - id: delete_news
    intent: Delete a news item
    question: How do I remove an old news post?
  phrasing_ops: 5
  slug: openproject-news-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Notifications are created through notifiable actions in OpenProject. Notifications are triggered by actions carried out in the system by users, e.g. editing a work package, but can also be send out be
  name: OpenProject Notifications API
  phrasing_intents:
  - id: list_notifications
    intent: List in-app notifications
    question: Which in-app notifications do I have waiting?
  - id: read_notifications
    intent: Mark all notifications as read
    question: How do I clear all my unread notifications at once?
  - id: unread_notifications
    intent: Mark all notifications as unread
    question: Can I make all my notifications unread again?
  - id: view_notification
    intent: Get an in-app notification
    question: What does a specific notification say?
  - id: view_notification_detail
    intent: Get a detail of a notification
    question: Can I read one detail inside a notification?
  - id: read_notification
    intent: Mark a notification as read
    question: How do I mark a single notification as read?
  - id: unread_notification
    intent: Mark a notification as unread
    question: Can I mark one notification as unread again?
  phrasing_ops: 7
  slug: openproject-notifications-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Portfolios are one of the types of [workspaces](https://www.openproject.org/docs/api/endpoints/workspaces) in OpenProject structuring the information (e.g. work packages, wikis) into smaller sets. The
  name: OpenProject Portfolios API
  phrasing_intents:
  - id: list_portfolios
    intent: List portfolios
    question: Which portfolios can I see in OpenProject?
  - id: View_portfolio
    intent: View a portfolio
    question: What are the details of a portfolio?
  - id: Update_Portfolio
    intent: Update a portfolio
    question: Can I rename or deactivate a portfolio?
  - id: Delete_Portfolio
    intent: Delete a portfolio
    question: How do I permanently delete a portfolio?
  - id: Portfolio_update_form
    intent: Get the edit form for a portfolio
    question: What fields does the edit form for a portfolio show?
  phrasing_ops: 5
  slug: openproject-portfolios-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Represents a post in a board. Posts are also referred to as messages in the application. *This resource is currently a stub* ## Actions | Link | Description | Condition | |:-------------------:|------'
  name: OpenProject Posts API
  phrasing_intents:
  - id: View_Post
    intent: Get a discussion post
    question: How do I read a single discussion post by its ID?
  phrasing_ops: 1
  slug: openproject-posts-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Throughout OpenProject user input for many properties can be formatted using *Markdown*. Using the appropriate rendering endpoint it is possible to render custom formatted inputs into HTML and thus re
  name: OpenProject Previewing API
  phrasing_intents:
  - id: Preview_Markdown_document
    intent: Render Markdown to HTML
    question: Can I preview Markdown text as HTML before saving it?
  - id: Preview_plain_document
    intent: Preview plain text as HTML
    question: Can I see how plain text will look as HTML?
  phrasing_ops: 2
  slug: openproject-previewing-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Principals are the superclass of users, groups and placeholder users. This endpoint returns all principals within a joined collection but can be filtered to e.g. only return groups or users.
  name: OpenProject Principals API
  phrasing_intents:
  - id: list_placeholder_users
    intent: List placeholder users
    question: Which placeholder users exist for importing emails?
  - id: create_placeholder_user
    intent: Create a placeholder user
    question: How do I create a placeholder user for an email address?
  - id: delete_placeholder_user
    intent: Delete a placeholder user
    question: How do I remove a placeholder user?
  - id: view_placeholder_user
    intent: View a placeholder user
    question: What name is set on a placeholder user?
  - id: update_placeholder_user
    intent: Rename a placeholder user
    question: Can I rename a placeholder user?
  - id: list_principals
    intent: List all principals
    question: Who are all the principals in OpenProject?
  - id: list_Users
    intent: List users
    question: Which users exist in OpenProject?
  - id: create_user
    intent: Create a user
    question: How do I create a new user account?
  phrasing_ops: 11
  slug: openproject-principals-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The priorities endpoints return collections or single entities of type `Priority`. The following tables list the different properties of `Priority` entities. ## Linked Properties | Link | Description '
  name: OpenProject Priorities API
  phrasing_intents:
  - id: List_all_Priorities
    intent: List all priorities
    question: What priority levels are available for issues?
  - id: View_Priority
    intent: View a priority
    question: What does a specific priority level mean?
  phrasing_ops: 2
  slug: openproject-priorities-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Programs are one of the types of [workspaces](https://www.openproject.org/docs/api/endpoints/workspaces) in OpenProject structuring the information (e.g. work packages, wikis) into smaller sets. They '
  name: OpenProject Programs API
  phrasing_intents:
  - id: list_programs
    intent: List programs
    question: Which programs do I have access to?
  - id: View_program
    intent: View a program
    question: What are the details of a program?
  - id: Update_Program
    intent: Update a program
    question: Can I rename or archive a program?
  - id: Delete_Program
    intent: Delete a program
    question: How do I delete a program?
  - id: Program_update_form
    intent: Get the edit form for a program
    question: What fields can I edit on a program?
  phrasing_ops: 5
  slug: openproject-programs-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Project phases separate the whole of the project's duration into smaller, distinct parts. Such a phase will then have different focus on certain aspects of project management. E.g. while the first pha
  name: OpenProject Project Phase Definitions API
  phrasing_intents:
  - id: list_project_phase_definitions
    intent: List project phase definitions
    question: What project phase definitions exist in OpenProject?
  - id: get_project_phase_definition
    intent: Get a project phase definition
    question: How do I read one project phase definition by id?
  phrasing_ops: 2
  slug: openproject-project-phase-definitions-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Project phases separate the whole of the project's duration into smaller, distinct parts where each phase has its own start and end date. Such a phase will then have different focus on certain aspects
  name: OpenProject Project Phases API
  phrasing_intents:
  - id: get_project_phase
    intent: Get a project phase
    question: How do I look up a project phase by its ID?
  phrasing_ops: 1
  slug: openproject-project-phases-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Projects are one of the types of [workspaces](https://www.openproject.org/docs/api/endpoints/workspaces) in OpenProject structuring the information (e.g. work packages, wikis) into smaller sets. They '
  name: OpenProject Projects API
  phrasing_intents:
  - id: list_projects
    intent: List projects
    question: Which projects do I have access to in OpenProject?
  - id: create_project
    intent: Create a project
    question: How do I create a new project with a name and description?
  - id: Project_create_form
    intent: Get the new project form
    question: What attributes does a new project need before I create it?
  - id: View_project_schema
    intent: Get the project schema
    question: What fields does a project resource have?
  - id: Delete_Project
    intent: Delete a project
    question: How do I delete a project permanently?
  - id: View_project
    intent: View a project
    question: How do I look up one project by id?
  - id: Update_Project
    intent: Update a project
    question: How do I rename an existing project?
  - id: Project_update_form
    intent: Get the project update form
    question: What attributes can I change on an existing project?
  phrasing_ops: 17
  slug: openproject-projects-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'A query defines how work packages can be filtered and displayed. Clients can define a query once, store it, and use it later on to load the same set of filters and display options. ## Actions | Link |'
  name: OpenProject Queries API
  phrasing_intents:
  - id: View_default_query_for_project
    intent: Get a project's default query
    question: What does a project's default query show when I open it?
  - id: View_schema_for_project_queries
    intent: Get the schema for a project's queries
    question: What fields does a project query accept?
  - id: List_queries
    intent: List queries
    question: Which saved queries exist in OpenProject?
  - id: Create_query
    intent: Create a query
    question: How do I save a new query?
  - id: Available_projects_for_query
    intent: List projects a query can be assigned to
    question: Which projects can a query be assigned to?
  - id: View_default_query
    intent: Get the global default query
    question: What does the global default query show?
  - id: Query_Create_Form
    intent: Get the create query form
    question: What fields does a new query need?
  - id: View_schema_for_global_queries
    intent: Get the schema for global queries
    question: What fields does a global query accept?
  phrasing_ops: 16
  slug: openproject-queries-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: A QueryColumn can be referenced by a Query to denote the work package properties the client should display for the work packages returned as query results. The columns maps to the WorkPackage by the i
  name: OpenProject Query Columns API
  phrasing_intents:
  - id: View_Query_Column
    intent: Get a saved query column
    question: How do I look up a saved column in a saved query?
  phrasing_ops: 1
  slug: openproject-query-columns-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: A QueryFilterInstanceSchema is a Schema specifically for describing QueryFilterInstances. Because the behaviour of FilterInstances, with regards to the `values` property, differs from one another depe
  name: OpenProject Query Filter Instance Schema API
  phrasing_intents:
  - id: List_Query_Filter_Instance_Schemas_for_Project
    intent: List a project's query filter schemas
    question: Which filter instance schemas are defined for a project's queries?
  - id: List_Query_Filter_Instance_Schemas
    intent: List global query filter schemas
    question: What filter instance schemas exist for queries not tied to any project?
  - id: View_Query_Filter_Instance_Schema
    intent: Get one query filter instance schema
    question: How do I look up a single query filter schema by its id?
  - id: List_Query_Filter_Instance_Schemas_for_Workspace
    intent: List a workspace's query filter schemas
    question: Which filter instance schemas are defined for a workspace's queries?
  phrasing_ops: 4
  slug: openproject-query-filter-instance-schema-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: A QueryFilter can be referenced by a filter instance defined for a Query to denote the filtering applied to the query's work package results. This resource is not an instance of an applicable filter b
  name: OpenProject Query Filters API
  phrasing_intents:
  - id: View_Query_Filter
    intent: Get a saved query filter
    question: How do I look up a saved query filter by its ID?
  phrasing_ops: 1
  slug: openproject-query-filters-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'A QueryOperator can be referenced by a QueryFilter to denote the operator to be applied to the filter relation. ## Actions As of now, no actions are defined. ## Linked Properties | Property | Descript'
  name: OpenProject Query Operators API
  phrasing_intents:
  - id: View_Query_Operator
    intent: Look up a query operator
    question: What does a particular query operator do?
  phrasing_ops: 1
  slug: openproject-query-operators-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'A QuerySortBy can be referenced by a Query to denote the sorting applied to the query''s work package results. It consists of the columns to sort by as well as the direction (ascending/descending) ## A'
  name: OpenProject Query Sort Bys API
  phrasing_intents:
  - id: View_Query_Sort_By
    intent: Get a saved query sort order
    question: How do I look up a saved sort order for a query?
  phrasing_ops: 1
  slug: openproject-query-sort-bys-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Work packages may be related to each other in different ways. ``` +--------------+ +--------------+ | | 1 1 | | | Work package +-------------+--------------+ Work package | | | from | to | | +--------
  name: OpenProject Relations API
  phrasing_intents:
  - id: list_relations
    intent: List relations between work packages
    question: Which work packages are linked together in my project?
  - id: get_relation
    intent: Get a relation between work packages
    question: What type and lag does a specific relation have?
  - id: delete_relation
    intent: Delete a relation between work packages
    question: How do I unlink two work packages?
  - id: update_relation
    intent: Change a relation's type or lag
    question: Can I change the lag on an existing relation?
  - id: create_relation
    intent: Link two work packages together
    question: How do I link one work package to another?
  phrasing_ops: 5
  slug: openproject-relations-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Reminders API from OpenProject — 3 operation(s) for reminders.
  name: OpenProject Reminders API
  phrasing_intents:
  - id: list_reminders
    intent: List my active reminders
    question: What reminders are set for me right now?
  - id: update_reminder
    intent: Change a reminder's due date or note
    question: Can I move a reminder to a later date?
  - id: delete_reminder
    intent: Delete a reminder
    question: How do I remove a reminder I no longer need?
  - id: list_work_package_reminders
    intent: List reminders for a work package
    question: What reminders are coming up for a specific work package?
  - id: create_work_package_reminder
    intent: Set a reminder for a work package
    question: How do I get reminded when a work package is due?
  phrasing_ops: 5
  slug: openproject-reminders-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Revisions are sets of updates to files in the context of repositories linked in OpenProject. ## Linked Properties | Link | Description | Type | Constraints | Supported operations | |:----------------:'
  name: OpenProject Revisions API
  phrasing_intents:
  - id: View_revision
    intent: Get a repository revision
    question: What changed in a particular revision of the repository?
  phrasing_ops: 1
  slug: openproject-revisions-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: When principals (groups or users) are assigned to a project, they are receive roles in that project. Roles regulate access to specific resources by having permissions configured for them. Currently, t
  name: OpenProject Roles API
  phrasing_intents:
  - id: List_roles
    intent: List roles
    question: What roles are defined in OpenProject?
  - id: View_role
    intent: Get a role
    question: How do I look up one role by id?
  phrasing_ops: 2
  slug: openproject-roles-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The root resource contains links to available resources in the API. By following these links a client should be able to discover further resources in the API. *Note: Currently there is no list action '
  name: OpenProject Root API
  phrasing_intents:
  - id: view_root
    intent: Get the API root
    question: What links does the OpenProject API root expose?
  phrasing_ops: 1
  slug: openproject-root-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The schema provides detailed information about the properties of a resource. The schema is represented by a dictionary where keys are names of resource properties and values are objects describing the
  name: OpenProject Schemas API
  phrasing_intents:
  - id: view_the_schema
    intent: View an example schema
    question: Can I see what an example schema looks like?
  phrasing_ops: 1
  slug: openproject-schemas-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Work packages can be assigned to a sprint. This is employed in agile contexts such as Scrum or Kanban to group the work packages to be worked on within a defined time frame towards a defined goal. ## '
  name: OpenProject Sprints API
  phrasing_intents:
  - id: List_sprints_in_project
    intent: List sprints in a project
    question: Which sprints are defined in a particular project?
  - id: List_sprints
    intent: List sprints across all projects
    question: What sprints are visible to me across all projects?
  - id: get_sprint
    intent: Get a sprint
    question: How do I look up one sprint by id?
  phrasing_ops: 3
  slug: openproject-sprints-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The statuses endpoints return collections or single entities of type `Status`. The following tables list the different properties of `Status` entities. ## Linked Properties | Link | Description | Type'
  name: OpenProject Statuses API
  phrasing_intents:
  - id: list_statuses
    intent: List all work package statuses
    question: What work package statuses are available in OpenProject?
  - id: get_status
    intent: Get a work package status
    question: How do I look up one work package status by its ID?
  phrasing_ops: 2
  slug: openproject-statuses-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Time Entries API from OpenProject — 6 operation(s) for time entries.
  name: OpenProject Time Entries API
  phrasing_intents:
  - id: Time_entry_update_form
    intent: Get the edit form for a time entry
    question: What fields can I edit on an existing time entry?
  - id: Available_projects_for_time_entries
    intent: List projects I can log time in
    question: Which projects can I create a time entry in?
  - id: Time_entry_create_form
    intent: Get the create form for a time entry
    question: What do I need to fill in to log a new time entry?
  - id: View_time_entry_schema
    intent: View the time entry schema
    question: What attributes does a time entry have?
  - id: update_time_entry
    intent: Edit a time entry
    question: Can I correct the hours I recorded for a workday?
  - id: delete_time_entry
    intent: Delete a time entry
    question: How do I permanently remove a time entry?
  - id: get_time_entry
    intent: Get a time entry
    question: How do I look up one time entry by id?
  - id: list_time_entries
    intent: List time entries
    question: How do I see all my time entries?
  phrasing_ops: 9
  slug: openproject-time-entries-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Time entries are classified by an activity which is one item of a set of user defined activities (e.g. Design, Specification, Development). ## Actions None ## Linked Properties | Link | Description | '
  name: OpenProject Time entry activities API
  phrasing_intents:
  - id: get_time_entries_activity
    intent: Get a time entry activity
    question: How do I look up a time entry activity by its id?
  phrasing_ops: 1
  slug: openproject-time-entry-activities-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Work package types represented in the system. Types exist globally and are then activated for projects. ## Linked Properties | Link | Description | Type | Constraints | Supported operations | |:------'
  name: OpenProject Types API
  phrasing_intents:
  - id: List_types_available_in_a_project
    intent: List issue types available in a project
    question: Which issue types can I create in a given project?
  - id: List_all_Types
    intent: List all issue types
    question: What issue types exist across the whole system?
  - id: View_Type
    intent: Get one issue type
    question: How do I look up a single issue type by id?
  - id: List_types_available_in_a_workspace
    intent: List issue types available in a workspace
    question: Which issue types can I create in a given workspace?
  phrasing_ops: 4
  slug: openproject-types-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: User working times allow configuring per-user working hours and personal non-working days, in addition to the system-wide work schedule. A `UserWorkingHours` record defines how many hours a user works
  name: OpenProject User Working Times API
  phrasing_intents:
  - id: list_user_non_working_times
    intent: List a user's personal non-working times
    question: Which days has a user marked as personal non-working time?
  - id: create_user_non_working_time
    intent: Add a personal non-working time range
    question: How do I mark a personal holiday for a user?
  - id: view_user_non_working_time
    intent: View a personal non-working time record
    question: What start and end dates does a user's personal non-working record have?
  - id: update_user_non_working_time
    intent: Update a personal non-working time record
    question: Can I change the start and end dates of a personal non-working time?
  - id: delete_user_non_working_time
    intent: Delete a personal non-working time record
    question: How do I remove a personal non-working time from a user?
  - id: list_user_working_hours
    intent: List a user's working hours records
    question: What working hours records exist for a user?
  - id: create_user_working_hours
    intent: Add a working hours record
    question: How do I record a new working hours configuration for a user?
  - id: view_user_working_hours_record
    intent: View a working hours record
    question: What hours and availability does a working hours record specify?
  phrasing_ops: 10
  slug: openproject-user-working-times-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The users endpoints return collections or single entities of type `User`. The following tables list the different properties of `User` entities. ## Actions | Link | Description | Condition | |:-------'
  name: OpenProject Users API
  phrasing_intents:
  - id: list_Users
    intent: List users
    question: Who are the users in my OpenProject instance?
  - id: create_user
    intent: Create a user
    question: How do I add a new user to OpenProject?
  - id: View_user_schema
    intent: Get the user schema
    question: What fields does a user record have?
  - id: delete_user
    intent: Delete a user
    question: How do I permanently remove a user account?
  - id: view_user
    intent: Get a user
    question: How do I look up one user by ID?
  - id: update_user
    intent: Update a user
    question: How do I change an existing user's details?
  - id: User_update_form
    intent: Validate a user update
    question: Can I check a user update payload before saving it?
  - id: unlock_user
    intent: Unlock a locked user account
    question: How do I unlock a user account that was locked out?
  phrasing_ops: 9
  slug: openproject-users-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: '`Values::Property` represents a single key - value pair. That pair typically is an excerpt of the properties of a resource. `Values::Property` itself is not an independent resource. It will always be '
  name: OpenProject Values::Property API
  phrasing_intents:
  - id: view_notification_detail
    intent: Get a detail of a notification
    question: What does a specific detail of a notification contain?
  - id: View_values_schema
    intent: Get a values property schema
    question: What is the schema of a values property?
  phrasing_ops: 2
  slug: openproject-values-property-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Work Packages can be assigned to a version. As such, versions serve to group Work Packages into logical units where each group comprises all the work packages that needs to be finished in order for th
  name: OpenProject Versions API
  phrasing_intents:
  - id: List_versions_available_in_a_project
    intent: List versions available to a project
    question: Which versions are available to a project, including shared ones?
  - id: list_versions
    intent: List all versions
    question: How do I list every version across all projects?
  - id: create_version
    intent: Create a version
    question: How do I create a new version for a project?
  - id: Available_projects_for_versions
    intent: List projects where versions can be created
    question: In which projects can I create a new version?
  - id: Version_create_form
    intent: Get the create version form
    question: What attributes does a new version need?
  - id: View_version_schema
    intent: View the version schema
    question: What attributes and values does a version accept?
  - id: get_version
    intent: Get a version
    question: How do I look up a version by its ID?
  - id: delete_Version
    intent: Delete a version
    question: How do I delete a version?
  phrasing_ops: 11
  slug: openproject-versions-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: A View is a representation of some information. That information might be a query (currently it always is). The view will store the configuration on how to display the information but not the informat
  name: OpenProject Views API
  phrasing_intents:
  - id: List_views
    intent: List saved views
    question: Which saved views exist in my project?
  - id: View_view
    intent: Get a saved view
    question: What query and settings does a particular saved view use?
  - id: Create_views
    intent: Create a saved view
    question: How do I save a new view with a specific ID?
  phrasing_ops: 3
  slug: openproject-views-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'Represents an individual page in a project''s wiki. *This resource is currently a stub* ## Actions | Link | Description | Condition | |:-------------------:|--------------------------------------------'
  name: OpenProject Wiki Pages API
  phrasing_intents:
  - id: View_Wiki_Page
    intent: Get a wiki page
    question: How do I read the text of a wiki page?
  phrasing_ops: 1
  slug: openproject-wiki-pages-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The work packages endpoints return collections or single entities of type `WorkPackage`. The following tables list the different properties of `WorkPackage` entities. ## Actions | Link | Description |'
  name: OpenProject Work Packages API
  phrasing_intents:
  - id: Get_Project_Work_Package_Collection
    intent: List work packages in a project
    question: What work packages belong to a project?
  - id: Create_Project_Work_Package
    intent: Create a work package in a project
    question: How do I add a new work item to a project?
  - id: form_create_work_package_in_project
    intent: Validate a work package creation in a project
    question: Can I check a new work package is valid before creating it in a project?
  - id: Project_Available_assignees
    intent: List users assignable to a project
    question: Who can be assigned to work packages in a project?
  - id: list_work_packages
    intent: List all work packages
    question: How do I see every work package across the whole system?
  - id: create_work_package
    intent: Create a work package
    question: How do I create a work package without a project link?
  - id: form_create_work_package
    intent: Validate a new work package
    question: Can I validate a new work package before creating it?
  - id: list_work_package_schemas
    intent: List work package schemas
    question: What work package types and their schemas exist?
  phrasing_ops: 32
  slug: openproject-work-packages-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: 'The work schedule defines if days are working days or non-working days. A day can be a non-working day if any of these two conditions are met: - the day is a recurring non-working week day: a weekend '
  name: OpenProject Work Schedule API
  phrasing_intents:
  - id: list_non_working_days
    intent: List one-time non-working days
    question: Which holidays are marked as non-working days this year?
  - id: create_non_working_day
    intent: Add a one-time non-working day
    question: How do I mark a holiday as a non-working day?
  - id: view_non_working_day
    intent: View a one-time non-working day
    question: What name is given to a specific non-working day?
  - id: update_non_working_day
    intent: Rename a one-time non-working day
    question: Can I rename an existing non-working day?
  - id: delete_non_working_day
    intent: Remove a one-time non-working day
    question: Can I take a holiday back off the non-working calendar?
  - id: list_week_days
    intent: List work schedules for each weekday
    question: What are the working hours for each weekday?
  - id: update_week_days
    intent: Set work schedules for weekdays
    question: Can I set the working hours for several weekdays at once?
  - id: view_week_day
    intent: View a weekday's work schedule
    question: What are the working hours for a specific weekday?
  phrasing_ops: 11
  slug: openproject-work-schedule-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: The Workspace API from OpenProject — 1 operation(s) for workspace.
  name: OpenProject Workspace API
  phrasing_intents:
  - id: list_workspace
    intent: List workspaces
    question: Which workspaces can I see?
  phrasing_ops: 1
  slug: openproject-workspace-api
- baseURL: https://community.openproject.org/api/v3
  baseurl_source: declared
  description: Workspaces are containers for resources to be worked on and people with sets of permissions that work on the former. There is no actual workspace resource in OpenProject. Rather, it is the generic ter
  name: OpenProject Workspaces API
  phrasing_intents:
  - id: Unfavorite_Workspace
    intent: Remove a workspace from favorites
    question: How do I unfavorite a workspace?
  - id: Favorite_Workspace
    intent: Add a workspace to favorites
    question: How do I mark a workspace as a favorite?
  - id: List_types_available_in_a_workspace
    intent: List types available in a workspace
    question: Which content types can I create in a workspace?
  - id: View_workspace_schema
    intent: View the workspace schema
    question: What does the workspace schema look like?
  phrasing_ops: 4
  slug: openproject-workspaces-api
- baseURL: https://qa.openproject-edge.com
  baseurl_source: declared
  description: TBD
  name: OpenProject O Auth2 API
  phrasing_intents:
  - id: get_oauth_application
    intent: Get an OAuth application
    question: How do I look up an OAuth application by its id?
  - id: get_oauth_client_credentials
    intent: Get an OAuth client credential
    question: How do I fetch the client credentials for an OAuth application?
  phrasing_ops: 2
  slug: openproject-oauth2-api
- baseURL: https://qa.openproject-edge.com
  baseurl_source: declared
  description: 'The user preferences endpoints return collections or single entities of type `UserPreferences`. The following tables list the different properties of `UserPreferences` entities. ## Linked Properties |'
  name: OpenProject User Preferences API
  phrasing_intents:
  - id: Show_my_preferences
    intent: Show my user preferences
    question: What are my current user preferences in OpenProject?
  - id: Update_UserPreferences
    intent: Update my user preferences
    question: How do I change my time zone in OpenProject?
  phrasing_ops: 2
  slug: openproject-user-preferences-api
artifact_total: 268
collections:
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities API
  slug: open-openproject-actions-capabilities-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Activities API
  slug: open-openproject-activities-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Attachments API
  slug: open-openproject-attachments-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Budgets API
  slug: open-openproject-budgets-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Categories API
  slug: open-openproject-categories-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Collections API
  slug: open-openproject-collections-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Configuration API
  slug: open-openproject-configuration-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Custom actions API
  slug: open-openproject-custom-actions-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Custom Field Items API
  slug: open-openproject-custom-field-items-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Custom Fields API
  slug: open-openproject-custom-fields-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Custom Options API
  slug: open-openproject-custom-options-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Documents API
  slug: open-openproject-documents-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities EmojiReactions API
  slug: open-openproject-emojireactions-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Favorites API
  slug: open-openproject-favorites-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities File Links API
  slug: open-openproject-file-links-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Forms API
  slug: open-openproject-forms-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Grids API
  slug: open-openproject-grids-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Groups API
  slug: open-openproject-groups-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Help texts API
  slug: open-openproject-help-texts-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Meetings API
  slug: open-openproject-meetings-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Memberships API
  slug: open-openproject-memberships-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities News API
  slug: open-openproject-news-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Notifications API
  slug: open-openproject-notifications-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities OAuth 2 API
  slug: open-openproject-oauth-2-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Portfolios API
  slug: open-openproject-portfolios-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Posts API
  slug: open-openproject-posts-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Principals API
  slug: open-openproject-principals-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Priorities API
  slug: open-openproject-priorities-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Programs API
  slug: open-openproject-programs-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Project Phase Definitions API
  slug: open-openproject-project-phase-definitions-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Project Phases API
  slug: open-openproject-project-phases-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Projects API
  slug: open-openproject-projects-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Queries API
  slug: open-openproject-queries-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Query Columns API
  slug: open-openproject-query-columns-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Query Filter Instance Schema API
  slug: open-openproject-query-filter-instance-schema-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Query Filters API
  slug: open-openproject-query-filters-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Query Operators API
  slug: open-openproject-query-operators-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Query Sort Bys API
  slug: open-openproject-query-sort-bys-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Relations API
  slug: open-openproject-relations-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Reminders API
  slug: open-openproject-reminders-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Revisions API
  slug: open-openproject-revisions-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Roles API
  slug: open-openproject-roles-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Root API
  slug: open-openproject-root-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Schemas API
  slug: open-openproject-schemas-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Sprints API
  slug: open-openproject-sprints-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Statuses API
  slug: open-openproject-statuses-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Time Entries API
  slug: open-openproject-time-entries-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Time entry activities API
  slug: open-openproject-time-entry-activities-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Types API
  slug: open-openproject-types-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities User Working Times API
  slug: open-openproject-user-working-times-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities UserPreferences API
  slug: open-openproject-userpreferences-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Users API
  slug: open-openproject-users-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Values::Property API
  slug: open-openproject-values-property-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Versions API
  slug: open-openproject-versions-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Views API
  slug: open-openproject-views-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Wiki Pages API
  slug: open-openproject-wiki-pages-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Work Packages API
  slug: open-openproject-work-packages-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Work Schedule API
  slug: open-openproject-work-schedule-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities WorkPackages API
  slug: open-openproject-workpackages-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Workspace API
  slug: open-openproject-workspace-api
- collection_type: open
  name: OpenProject API V3 (Stable) Actions & Capabilities Workspaces API
  slug: open-openproject-workspaces-api
- collection_type: open
  name: OpenProject API V3 (Stable)
  slug: open-openproject
common:
- group: agent
  href: https://artifacts.apis.io/openproject/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openproject/rules/openproject-rules.yml
  title: ''
  type: Spectral
  url: rules/openproject-rules.yml
- group: design
  href: https://artifacts.apis.io/openproject/json-ld/openproject-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openproject-context.jsonld
- group: design
  href: https://artifacts.apis.io/openproject/vocabulary/openproject-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openproject-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openproject/data-model/openproject-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openproject-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.openproject.org/docs/security-and-privacy/statement-on-security/
- group: design
  href: https://artifacts.apis.io/openproject/errors/openproject-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openproject-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openproject/conformance/openproject-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openproject-conformance.yml
- group: other
  href: https://artifacts.apis.io/openproject/overlays/openproject-actions-capabilities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openproject-actions-capabilities-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/openproject/well-known/openproject-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openproject-security.txt
- group: agent
  href: https://artifacts.apis.io/openproject/well-known/openproject-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openproject-well-known.yml
- group: other
  href: https://artifacts.apis.io/openproject/hosts/openproject-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openproject-hosts.yml
- group: build
  href: https://artifacts.apis.io/openproject/integrations/openproject-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openproject-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openproject.org/de/rechtliches/nutzungsbedingungen/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.openproject.org/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openproject.org/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://community.openproject.org/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.openproject.org/docs/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openproject.org/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/openproject/finops/openproject-finops.yml
  title: ''
  type: FinOps
  url: finops/openproject-finops.yml
- group: operate
  href: https://artifacts.apis.io/openproject/rate-limits/openproject-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openproject-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openproject/plans/openproject-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openproject-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/openproject/capabilities/openproject-capability-edges.yml
  title: OpenProject Business Capability Map
  type: CapabilityMap
  url: capabilities/openproject-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openproject/agentic-access/openproject-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openproject-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openproject/security/openproject-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openproject-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openproject/security/openproject-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openproject-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openproject/authentication/openproject-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openproject-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openproject-gmbh
- group: company
  title: ''
  type: Website
  url: https://www.openproject.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.openproject.org/docs/
- group: other
  title: ''
  type: API
  url: https://www.openproject.org/docs/api/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/opf/openproject
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openproject.org/pricing/
- group: other
  title: ''
  type: SelfHosting
  url: https://www.openproject.org/docs/installation-and-operations/
- group: start
  title: ''
  type: Login
  url: https://community.openproject.org/login
- group: build
  title: ''
  type: Integrations
  url: https://www.openproject.org/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.openproject.org/feed.xml
created: '2025-01-08'
description: OpenProject is an open source project management platform offering work package tracking, Gantt charts, agile boards, time tracking, BIM, and enterprise project portfolio management. The OpenProject APIv3 is a hypermedia (HAL+JSON) REST API that exposes work packages, projects, users, attachments, custom fields, and many other resources.
finops:
- has_sources: true
  method: derived
  name: OpenProject Finops
  primary_unit: user
  service_category: ''
  slug: openproject-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openproject.png
json_schemas:
- name: ActivityCommentWriteModel
  property_count: 2
  slug: openproject-activity-comment-write-model
- name: ActivityModel
  property_count: 10
  slug: openproject-activity-model
- name: AttachmentModel
  property_count: 9
  slug: openproject-attachment-model
- name: Attachments_Model
  property_count: 5
  slug: openproject-attachments-model
- name: Available_projects_for_time_entriesModel
  property_count: 0
  slug: openproject-available-projects-for-time-entries-model
- name: Available_projects_for_versionsModel
  property_count: 0
  slug: openproject-available-projects-for-versions-model
- name: Available_projects_for_work_packageModel
  property_count: 0
  slug: openproject-available-projects-for-work-package-model
- name: BudgetModel
  property_count: 1
  slug: openproject-budget-model
- name: Budgets_by_ProjectModel
  property_count: 0
  slug: openproject-budgets-by-project-model
- name: Categories_by_WorkspaceModel
  property_count: 5
  slug: openproject-categories-by-workspace-model
- name: CategoryModel
  property_count: 3
  slug: openproject-category-model
- name: ConfigurationModel
  property_count: 5
  slug: openproject-configuration-model
- name: CustomActionModel
  property_count: 4
  slug: openproject-custom-action-model
- name: CustomOptionModel
  property_count: 3
  slug: openproject-custom-option-model
- name: DayCollectionModel
  property_count: 5
  slug: openproject-day-collection-model
- name: DayModel
  property_count: 5
  slug: openproject-day-model
- name: DocumentModel
  property_count: 5
  slug: openproject-document-model
- name: DocumentsModel
  property_count: 0
  slug: openproject-documents-model
- name: EmojiReactionModel
  property_count: 7
  slug: openproject-emoji-reaction-model
- name: EmojiReactions_Model
  property_count: 5
  slug: openproject-emoji-reactions-model
- name: Example_FormModel
  property_count: 0
  slug: openproject-example-form-model
- name: Example_SchemaModel
  property_count: 0
  slug: openproject-example-schema-model
- name: FileLinkCollectionReadModel
  property_count: 7
  slug: openproject-file-link-collection-read-model
- name: FileLinkReadModel
  property_count: 7
  slug: openproject-file-link-read-model
- name: FileUploadForm
  property_count: 2
  slug: openproject-file-upload-form
- name: GridCollectionModel
  property_count: 7
  slug: openproject-grid-collection-model
- name: GridReadModel
  property_count: 8
  slug: openproject-grid-read-model
- name: GridWriteModel
  property_count: 4
  slug: openproject-grid-write-model
- name: GroupCollectionModel
  property_count: 5
  slug: openproject-group-collection-model
- name: GroupModel
  property_count: 7
  slug: openproject-group-model
- name: GroupWriteModel
  property_count: 2
  slug: openproject-group-write-model
- name: HelpTextCollectionModel
  property_count: 5
  slug: openproject-help-text-collection-model
- name: HelpTextModel
  property_count: 6
  slug: openproject-help-text-model
- name: HierarchyItemCollectionModel
  property_count: 5
  slug: openproject-hierarchy-item-collection-model
- name: HierarchyItemReadModel
  property_count: 8
  slug: openproject-hierarchy-item-read-model
- name: List_actionsModel
  property_count: 0
  slug: openproject-list-actions-model
- name: List_available_parent_project_candidatesModel
  property_count: 5
  slug: openproject-list-available-parent-project-candidates-model
- name: List_capabilitiesModel
  property_count: 0
  slug: openproject-list-capabilities-model
- name: List_of_NewsModel
  property_count: 0
  slug: openproject-list-of-news-model
- name: List_workspaces_by_versionModel
  property_count: 0
  slug: openproject-list-workspaces-by-version-model
- name: MarkdownModel
  property_count: 0
  slug: openproject-markdown-model
- name: MeetingCollectionModel
  property_count: 7
  slug: openproject-meeting-collection-model
- name: MeetingModel
  property_count: 12
  slug: openproject-meeting-model
- name: MembershipCollectionModel
  property_count: 7
  slug: openproject-membership-collection-model
- name: MembershipFormModel
  property_count: 3
  slug: openproject-membership-form-model
- name: MembershipReadModel
  property_count: 6
  slug: openproject-membership-read-model
- name: MembershipSchemaModel
  property_count: 10
  slug: openproject-membership-schema-model
- name: MembershipWriteModel
  property_count: 2
  slug: openproject-membership-write-model
- name: NewsCreateModel
  property_count: 4
  slug: openproject-news-create-model
- name: NewsModel
  property_count: 6
  slug: openproject-news-model
- name: NonWorkingDayCollectionModel
  property_count: 5
  slug: openproject-non-working-day-collection-model
- name: NonWorkingDayModel
  property_count: 4
  slug: openproject-non-working-day-model
- name: NotificationCollectionModel
  property_count: 5
  slug: openproject-notification-collection-model
- name: NotificationModel
  property_count: 9
  slug: openproject-notification-model
- name: OAuthApplicationReadModel
  property_count: 10
  slug: openproject-oauth-application-read-model
- name: OAuthClientCredentialsReadModel
  property_count: 7
  slug: openproject-oauth-client-credentials-read-model
- name: Plain_TextModel
  property_count: 0
  slug: openproject-plain-text-model
- name: PortfolioCollectionModel
  property_count: 7
  slug: openproject-portfolio-collection-model
- name: PortfolioModel
  property_count: 12
  slug: openproject-portfolio-model
- name: PostModel
  property_count: 3
  slug: openproject-post-model
- name: PriorityCollectionModel
  property_count: 5
  slug: openproject-priority-collection-model
- name: PriorityModel
  property_count: 6
  slug: openproject-priority-model
- name: ProgramCollectionModel
  property_count: 7
  slug: openproject-program-collection-model
- name: ProgramModel
  property_count: 12
  slug: openproject-program-model
- name: ProjectCollectionModel
  property_count: 7
  slug: openproject-project-collection-model
- name: ProjectConfigurationModel
  property_count: 6
  slug: openproject-project-configuration-model
- name: ProjectModel
  property_count: 12
  slug: openproject-project-model
- name: ProjectPhaseDefinitionCollectionModel
  property_count: 7
  slug: openproject-project-phase-definition-collection-model
- name: ProjectPhaseDefinitionModel
  property_count: 10
  slug: openproject-project-phase-definition-model
- name: ProjectPhaseModel
  property_count: 7
  slug: openproject-project-phase-model
- name: ProjectStorageModel
  property_count: 6
  slug: openproject-project-storage-model
- name: QueriesModel
  property_count: 0
  slug: openproject-queries-model
- name: Query_ColumnModel
  property_count: 2
  slug: openproject-query-column-model
- name: Query_Filter_Instance_SchemaModel
  property_count: 2
  slug: openproject-query-filter-instance-schema-model
- name: Query_Filter_Instance_Schemas_For_WorkspaceModel
  property_count: 0
  slug: openproject-query-filter-instance-schemas-for-workspace-model
- name: Query_Filter_Instance_SchemasModel
  property_count: 0
  slug: openproject-query-filter-instance-schemas-model
- name: Query_FilterModel
  property_count: 1
  slug: openproject-query-filter-model
- name: QueryModel
  property_count: 16
  slug: openproject-query-model
- name: Query_OperatorModel
  property_count: 2
  slug: openproject-query-operator-model
- name: Query_Sort_ByModel
  property_count: 2
  slug: openproject-query-sort-by-model
- name: RelationCollectionModel
  property_count: 5
  slug: openproject-relation-collection-model
- name: RelationReadModel
  property_count: 9
  slug: openproject-relation-read-model
- name: RelationWriteModel
  property_count: 4
  slug: openproject-relation-write-model
- name: ReminderModel
  property_count: 4
  slug: openproject-reminder-model
- name: RevisionModel
  property_count: 7
  slug: openproject-revision-model
- name: RoleModel
  property_count: 4
  slug: openproject-role-model
- name: RolesModel
  property_count: 0
  slug: openproject-roles-model
- name: RootModel
  property_count: 4
  slug: openproject-root-model
- name: Schema_For_Global_QueriesModel
  property_count: 0
  slug: openproject-schema-for-global-queries-model
- name: Schema_For_Workspace_QueriesModel
  property_count: 0
  slug: openproject-schema-for-workspace-queries-model
- name: SchemaModel
  property_count: 3
  slug: openproject-schema-model
- name: SprintCollectionModel
  property_count: 5
  slug: openproject-sprint-collection-model
- name: SprintModel
  property_count: 9
  slug: openproject-sprint-model
- name: Star_QueryModel
  property_count: 0
  slug: openproject-star-query-model
- name: StatusCollectionModel
  property_count: 5
  slug: openproject-status-collection-model
- name: StatusModel
  property_count: 11
  slug: openproject-status-model
- name: StorageFilesModel
  property_count: 5
  slug: openproject-storage-files-model
- name: StorageReadModel
  property_count: 14
  slug: openproject-storage-read-model
- name: StorageWriteModel
  property_count: 6
  slug: openproject-storage-write-model
- name: TimeEntryActivityModel
  property_count: 7
  slug: openproject-time-entry-activity-model
- name: TimeEntryCollectionModel
  property_count: 5
  slug: openproject-time-entry-collection-model
- name: TimeEntryModel
  property_count: 10
  slug: openproject-time-entry-model
- name: TypeModel
  property_count: 9
  slug: openproject-type-model
- name: Types_by_WorkspaceModel
  property_count: 5
  slug: openproject-types-by-workspace-model
- name: TypesModel
  property_count: 0
  slug: openproject-types-model
- name: Unstar_QueryModel
  property_count: 0
  slug: openproject-unstar-query-model
- name: UserCollectionModel
  property_count: 5
  slug: openproject-user-collection-model
- name: UserCreateModel
  property_count: 9
  slug: openproject-user-create-model
- name: UserModel
  property_count: 15
  slug: openproject-user-model
- name: UserNonWorkingTimeCollectionModel
  property_count: 5
  slug: openproject-user-non-working-time-collection-model
- name: UserNonWorkingTimeModel
  property_count: 5
  slug: openproject-user-non-working-time-model
- name: UserPreferencesModel
  property_count: 0
  slug: openproject-user-preferences-model
- name: UserWorkingHoursCollectionModel
  property_count: 5
  slug: openproject-user-working-hours-collection-model
- name: UserWorkingHoursModel
  property_count: 12
  slug: openproject-user-working-hours-model
- name: ValuesPropertyModel
  property_count: 4
  slug: openproject-values-property-model
- name: VersionReadModel
  property_count: 11
  slug: openproject-version-read-model
- name: Version_schemaModel
  property_count: 0
  slug: openproject-version-schema-model
- name: View_actionModel
  property_count: 0
  slug: openproject-view-action-model
- name: View_capabilitiesModel
  property_count: 0
  slug: openproject-view-capabilities-model
- name: View_global_contextModel
  property_count: 0
  slug: openproject-view-global-context-model
- name: View_time_entry_schemaModel
  property_count: 0
  slug: openproject-view-time-entry-schema-model
- name: View_user_schemaModel
  property_count: 0
  slug: openproject-view-user-schema-model
- name: WatchersModel
  property_count: 5
  slug: openproject-watchers-model
- name: WeekDayCollectionModel
  property_count: 5
  slug: openproject-week-day-collection-model
- name: WeekDayCollectionWriteModel
  property_count: 2
  slug: openproject-week-day-collection-write-model
- name: Wiki_PageModel
  property_count: 3
  slug: openproject-wiki-page-model
- name: WorkPackageModel
  property_count: 24
  slug: openproject-work-package-model
- name: WorkPackageWriteModel
  property_count: 10
  slug: openproject-work-package-write-model
- name: WorkspaceCollectionModel
  property_count: 7
  slug: openproject-workspace-collection-model
- name: Workspaces_schemaModel
  property_count: 15
  slug: openproject-workspaces-schema-model
jsonld:
- class_count: 86
  name: Openproject Context
  property_count: 181
  slug: openproject-context
layout: provider
modified: '2026-05-19'
name: OpenProject
nav: Providers
network: true
overview: 'OpenProject publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Actions & Capabilities API, Activities API, Attachments API, and 58 more. Tagged areas include Agile, Gantt, Open Source, Project Management, and Time Tracking.


  The OpenProject catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenProject''s developer surface includes changelog, getting-started guide, authentication, documentation, GitHub presence, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: OpenProject Plans Pricing
  plan_count: 7
  slug: openproject-plans-pricing
- name: OpenProject Price Estimates
  plan_count: 0
  slug: openproject-price-estimates
random_paper: 33
rate_limits:
- limit_count: 3
  name: OpenProject Rate Limits
  slug: openproject-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: OpenProject API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 14
  slug: openproject-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.23
  coverage:
    artifact_dirs: 34
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 41.2
    discoverability: 78.6
    operational_transparency: 61.9
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 61
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openproject/openproject-2026-06-20T191026.png
security:
- kind: authentication
  name: OpenProject Authentication
  slug: openproject-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenProject Domain Security
  slug: openproject-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenProject Vulnerability Disclosure
  slug: openproject-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: openproject-attach-file-to-work-package
  slug: openproject-attach-file-to-work-package
  url: https://artifacts.apis.io/openproject/skills/openproject-attach-file-to-work-package.md
- name: openproject-create-and-view-query
  slug: openproject-create-and-view-query
  url: https://artifacts.apis.io/openproject/skills/openproject-create-and-view-query.md
- name: openproject-create-project
  slug: openproject-create-project
  url: https://artifacts.apis.io/openproject/skills/openproject-create-project.md
- name: openproject-create-time-entry
  slug: openproject-create-time-entry
  url: https://artifacts.apis.io/openproject/skills/openproject-create-time-entry.md
- name: openproject-create-work-package
  slug: openproject-create-work-package
  url: https://artifacts.apis.io/openproject/skills/openproject-create-work-package.md
slug: openproject
tags:
- Agile
- Gantt
- Open Source
- Project Management
- Time Tracking
- Work Packages
website: https://www.openproject.org
---
