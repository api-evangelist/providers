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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 237
  human_in_the_loop: 10
  name: Baserow Agentic Access
  operation_count: 385
  slug: baserow-agentic-access
  summary_line: 385 operations · 237 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Admin API from Baserow — 14 operation(s) for admin.
  name: Baserow Admin API
  phrasing_intents:
  - id: admin_dashboard
    intent: View new and active user counts
    question: How many new and active users did we get in the last 24 hours?
  - id: admin_list_users
    intent: List all users
    question: Who are all the users in the instance?
  - id: admin_create_user
    intent: Create a user
    question: Can I create a user through the admin API even if signups are disabled?
  - id: admin_edit_user
    intent: Update a user
    question: Can I deactivate a user without deleting them?
  - id: admin_delete_user
    intent: Delete a user
    question: Can I delete a user I created, and can I delete myself?
  - id: admin_impersonate_user
    intent: Impersonate a user
    question: Can I log in as another user to debug their workspace?
  - id: admin_list_workspaces
    intent: List all workspaces
    question: Which workspaces exist on the instance?
  - id: admin_delete_workspace
    intent: Delete a workspace and its apps
    question: Does deleting a workspace also remove the apps inside it?
  phrasing_ops: 19
  slug: baserow-admin-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Admin data scanner API from Baserow — 7 operation(s) for admin data scanner.
  name: Baserow Admin data scanner API
  phrasing_intents:
  - id: admin_data_scanner_list_results
    intent: List data scan results across all scans
    question: What data scan results were found across every scan?
  - id: admin_data_scanner_delete_result
    intent: Resolve a data scan result
    question: How do I mark a data scan result as reviewed?
  - id: admin_data_scanner_export_results
    intent: Export data scan results to CSV
    question: Can I export all data scan results to a CSV file?
  - id: admin_data_scanner_list_scans
    intent: List data scans
    question: Which data scans are configured on my Baserow instance?
  - id: admin_data_scanner_create_scan
    intent: Create a data scan
    question: How do I search the instance for credit card numbers or other sensitive data?
  - id: admin_data_scanner_get_scan
    intent: Get a data scan
    question: What pattern and frequency does a particular data scan use?
  - id: admin_data_scanner_update_scan
    intent: Update a data scan
    question: Can I change the pattern or frequency of an existing data scan?
  - id: admin_data_scanner_delete_scan
    intent: Delete a data scan and its results
    question: How do I delete a data scan along with all of its results?
  phrasing_ops: 10
  slug: baserow-admin-data-scanner-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The AI Assistant API from Baserow — 4 operation(s) for ai assistant.
  name: Baserow AI Assistant API
  phrasing_intents:
  - id: list_assistant_chats
    intent: List my AI assistant chats
    question: What AI assistant chats have I had in a workspace?
  - id: list_assistant_chat_messages
    intent: List messages in an AI assistant chat
    question: What has the AI assistant already said in my chat?
  - id: send_message_to_assistant_chat
    intent: Send a message to an AI assistant chat (cancel path)
    question: How do I ask the Baserow AI assistant a question through the cancel chat path?
  - id: cancel_assistant_message
    intent: Cancel an AI assistant message generation (cancel path)
    question: How do I stop the AI assistant from generating a reply in a chat?
  - id: list_assistant_chat_messages_2
    intent: List messages in an assistant chat
    question: What messages are in my assistant chat?
  - id: send_message_to_assistant_chat_2
    intent: Send a message to an AI assistant chat (messages path)
    question: How do I send a message to an AI assistant chat using the messages endpoint?
  - id: cancel_assistant_message_2
    intent: Cancel an AI assistant message generation (messages path)
    question: How do I cancel an AI assistant message generation with the messages endpoint?
  - id: submit_assistant_message_feedback
    intent: Rate an assistant message
    question: Can I give feedback on an assistant message?
  phrasing_ops: 8
  slug: baserow-ai-assistant-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Applications API from Baserow — 5 operation(s) for applications.
  name: Baserow Applications API
  phrasing_intents:
  - id: list_all_applications
    intent: List all my applications
    question: Which applications do I have access to across all my workspaces?
  - id: workspace_get_application
    intent: Get an application
    question: How do I look up one application by its ID?
  - id: workspace_update_application
    intent: Rename or edit an application
    question: Can I rename an application or change its favicon?
  - id: workspace_delete_application
    intent: Delete an application
    question: How do I delete an application and everything inside it?
  - id: duplicate_application_async
    intent: Duplicate an application
    question: How do I make a copy of an application with all its tables and rows?
  - id: workspace_list_applications
    intent: List an application's applications
    question: Which applications belong to a specific workspace?
  - id: workspace_create_application
    intent: Create an application in a workspace
    question: How do I create a new database, dashboard or automation application?
  - id: workspace_order_applications
    intent: Reorder an application's applications
    question: How do I change the order of applications in a workspace?
  phrasing_ops: 8
  slug: baserow-applications-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Audit log API from Baserow — 8 operation(s) for audit log.
  name: Baserow Audit log API
  phrasing_intents:
  - id: audit_log_list
    intent: List audit log entries (admin)
    question: Which actions have been logged in my workspace's audit log?
  - id: audit_log_action_types
    intent: List action types in the audit log
    question: What kinds of actions are recorded in the audit log?
  - id: async_audit_log_export
    intent: Export the audit log to CSV
    question: How do I export the audit log to a CSV file?
  - id: audit_log_users
    intent: List users in the audit log
    question: Which users have actions in the audit log?
  - id: audit_log_list_2
    intent: List audit log entries for a workspace
    question: Who made changes in my workspace and when?
  - id: audit_log_action_types_2
    intent: List distinct audit log action types
    question: Which kinds of changes can be logged in the audit trail?
  - id: async_audit_log_export_2
    intent: Export the user audit log to CSV
    question: How do I export my workspace's audit log to CSV?
  - id: audit_log_users_2
    intent: List users who appear in the audit log
    question: Which people have performed actions that show up in the audit log?
  phrasing_ops: 8
  slug: baserow-audit-log-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Auth API from Baserow — 11 operation(s) for auth.
  name: Baserow Auth API
  phrasing_intents:
  - id: list_auth_providers
    intent: List SSO and social login providers
    question: Which third-party login providers are configured for my workspace?
  - id: create_auth_provider
    intent: Add a social or SSO login provider
    question: How do I let users log in with Google or Facebook?
  - id: get_auth_provider
    intent: Get a configured login provider
    question: What settings does one of my configured login providers have?
  - id: update_auth_provider
    intent: Update a login provider's settings
    question: Can I change the settings of an existing authentication provider?
  - id: delete_auth_provider
    intent: Remove a login provider
    question: How do I disable a social login provider?
  - id: list_auth_providers_login_options
    intent: List login options for the configured providers
    question: Which login options do users see when they visit the login page?
  - id: oauth_provider_login_callback
    intent: Complete an OAuth2 login callback
    question: What happens after a user finishes logging in with Google?
  - id: oauth_provider_login_redirect
    intent: Redirect to an OAuth2 provider's login
    question: How do I send a user to log in with Google?
  phrasing_ops: 15
  slug: baserow-auth-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Automation history API from Baserow — 2 operation(s) for automation history.
  name: Baserow Automation history API
  phrasing_intents:
  - id: get_automation_node_result
    intent: Get an automation node's result
    question: What did a specific automation node return after it ran?
  - id: get_automation_node_histories
    intent: List an automation workflow's node histories
    question: Which nodes ran in an automation workflow history?
  phrasing_ops: 2
  slug: baserow-automation-history-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Automation nodes API from Baserow — 6 operation(s) for automation nodes.
  name: Baserow Automation nodes API
  phrasing_intents:
  - id: update_automation_node
    intent: Rename or relabel an automation node
    question: Can I relabel a node in my workflow?
  - id: delete_automation_node
    intent: Delete an automation node
    question: How do I delete a single node from a workflow?
  - id: duplicate_automation_node
    intent: Duplicate an automation node
    question: How do I copy an automation node to add another of the same type?
  - id: move_automation_node
    intent: Move an automation node to a new position
    question: How do I move a node in a workflow up or down?
  - id: replace_automation_node
    intent: Replace an automation node with a different type
    question: How do I swap an automation step for a different kind of step?
  - id: simulate_dispatch_automation_node
    intent: Simulate dispatching an automation node
    question: How do I test what an automation node would dispatch without saving?
  - id: list_nodes
    intent: List the nodes of an automation workflow
    question: What steps make up an automation workflow?
  - id: create_automation_node
    intent: Add a new automation node to a workflow
    question: How do I add a create-row or update-row step to an automation?
  phrasing_ops: 8
  slug: baserow-automation-nodes-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Automation workflows API from Baserow — 7 operation(s) for automation workflows.
  name: Baserow Automation workflows API
  phrasing_intents:
  - id: create_automation_workflow
    intent: Create an automation workflow
    question: How do I create a new workflow inside an automation?
  - id: order_automation_workflows
    intent: Reorder an automation's workflows
    question: How do I change the order of workflows in an automation?
  - id: get_automation_workflow
    intent: Get an automation workflow
    question: What does a specific automation workflow contain?
  - id: update_automation_workflow
    intent: Update an automation workflow
    question: How do I rename an automation workflow?
  - id: delete_automation_workflow
    intent: Delete an automation workflow
    question: How do I delete a workflow from an automation?
  - id: duplicate_automation_workflow_async
    intent: Duplicate an automation workflow
    question: How do I copy an automation workflow?
  - id: get_automation_workflow_history
    intent: Get an automation workflow's history
    question: What has changed on an automation workflow over time?
  - id: publish_automation_workflow
    intent: Publish an automation workflow
    question: How do I publish an automation workflow?
  phrasing_ops: 9
  slug: baserow-automation-workflows-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder data sources API from Baserow — 9 operation(s) for builder data sources.
  name: Baserow Builder data sources API
  phrasing_intents:
  - id: update_builder_page_data_source
    intent: Update a Builder data source
    question: How do I rename a Builder data source or change its interval?
  - id: delete_builder_page_data_source
    intent: Delete a Builder data source
    question: How do I delete a data source from a Baserow Builder page?
  - id: dispatch_builder_page_data_source
    intent: Run a Builder data source now
    question: How do I trigger a Builder data source immediately instead of waiting for its schedule?
  - id: move_builder_page_data_source
    intent: Move a Builder data source
    question: How do I reorder a Builder data source on a page?
  - id: get_record_names_builder_page_data_source
    intent: Get record names from a Builder data source
    question: How do I turn a list of record IDs into their names using a Builder data source?
  - id: dispatch_public_builder_page_data_source
    intent: Run a published Builder data source
    question: How do I trigger a public Builder data source without logging in?
  - id: list_public_builder_page_data_sources
    intent: List public Builder data sources
    question: Which data sources are published on a public Builder page?
  - id: dispatch_public_builder_page_data_sources
    intent: Run data sources on a published page
    question: How do I trigger the data sources on a page published live?
  phrasing_ops: 11
  slug: baserow-builder-data-sources-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder domains API from Baserow — 5 operation(s) for builder domains.
  name: Baserow Builder domains API
  phrasing_intents:
  - id: get_builder_domains
    intent: List a builder's custom and subdomain URLs
    question: Which custom and subdomain URLs are attached to my builder?
  - id: create_builder_domain
    intent: Add a custom or subdomain URL to a builder
    question: How do I add a custom domain to my builder?
  - id: order_builder_domains
    intent: Reorder a builder's domains
    question: How do I change the order of the domains on a builder?
  - id: update_builder_domain
    intent: Change a builder's domain name or type
    question: Can I rename an existing custom domain on my builder?
  - id: delete_builder_domain
    intent: Remove a domain from a builder
    question: How do I remove a custom domain from my builder?
  - id: publish_builder_domain
    intent: Publish a builder to a domain
    question: How do I publish my builder's current version to a domain?
  - id: ask_public_builder_domain_exists
    intent: Check whether a public builder domain exists
    question: Is a given domain already taken for a builder?
  phrasing_ops: 7
  slug: baserow-builder-domains-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder elements API from Baserow — 5 operation(s) for builder elements.
  name: Baserow Builder elements API
  phrasing_intents:
  - id: list_public_builder_page_elements
    intent: List elements of a published builder page
    question: What elements are on a published builder page?
  - id: update_builder_page_element
    intent: Update a builder page element
    question: How do I change the visibility or styles of a builder element?
  - id: delete_builder_page_element
    intent: Delete a builder page element
    question: How do I remove an element from a builder page?
  - id: duplicate_builder_page_element
    intent: Duplicate a builder page element
    question: How do I copy an element and its children to another page?
  - id: move_builder_page_element
    intent: Move a builder page element
    question: How do I reorder elements on a builder page?
  - id: list_builder_page_elements
    intent: List elements of a builder page
    question: What elements are on a builder page I have access to?
  - id: create_builder_page_element
    intent: Add an element to a builder page
    question: How do I add a heading or text element to a builder page?
  phrasing_ops: 7
  slug: baserow-builder-elements-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder pages API from Baserow — 4 operation(s) for builder pages.
  name: Baserow Builder pages API
  phrasing_intents:
  - id: create_builder_page
    intent: Create a builder page
    question: How do I add a new page to my application builder?
  - id: order_builder_pages
    intent: Reorder builder pages
    question: How do I change the order of pages in my builder?
  - id: update_builder_page
    intent: Update a builder page
    question: How do I rename or change the visibility of a builder page?
  - id: delete_builder_page
    intent: Delete a builder page
    question: How do I remove a page from my application builder?
  - id: duplicate_builder_page_async
    intent: Duplicate a builder page
    question: How do I copy a builder page to a new one?
  phrasing_ops: 5
  slug: baserow-builder-pages-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder public API from Baserow — 6 operation(s) for builder public.
  name: Baserow Builder public API
  phrasing_intents:
  - id: get_public_builder_by_id
    intent: Get a published builder by ID
    question: How do I get the published builder and its pages from its builder ID?
  - id: get_public_builder_by_domain_name
    intent: Get a published builder by domain name
    question: How do I get the public builder for a domain name?
  - id: get_public_builder_custom_code
    intent: Get a builder's CSS or JS
    question: How do I get the CSS or JS custom code for a builder?
  - id: get_public_builder_custom_code_2
    intent: Get a builder's public CSS
    question: How do I get only the public CSS for a builder?
  - id: get_public_builder_custom_code_3
    intent: Get a builder's public JS
    question: How do I get only the public JS for a builder?
  - id: get_public_builder_custom_code_4
    intent: Get custom CSS or JS for a builder
    question: Can I get the custom CSS or JS for a published builder?
  phrasing_ops: 6
  slug: baserow-builder-public-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder theme API from Baserow — 1 operation(s) for builder theme.
  name: Baserow Builder theme API
  phrasing_intents:
  - id: update_builder_theme
    intent: Update a builder theme
    question: How do I change the primary color of my builder theme?
  phrasing_ops: 1
  slug: baserow-builder-theme-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Builder workflow actions API from Baserow — 5 operation(s) for builder workflow actions.
  name: Baserow Builder workflow actions API
  phrasing_intents:
  - id: list_public_builder_page_workflow_actions
    intent: List the public workflow actions on a page
    question: Which workflow actions on my published page are public?
  - id: list_builder_page_workflow_actions
    intent: List the workflow actions on a page
    question: What workflow actions are attached to a builder page?
  - id: create_builder_page_workflow_action
    intent: Add a workflow action to a page
    question: How do I make a button on my page send a notification when clicked?
  - id: order_builder_workflow_actions
    intent: Reorder a page's workflow actions
    question: How do I change the order workflow actions run on a page?
  - id: update_builder_page_workflow_action
    intent: Update a workflow action
    question: How do I change the title or description of an existing workflow action?
  - id: delete_builder_page_workflow_action
    intent: Delete a workflow action
    question: How do I remove a workflow action from a page?
  - id: dispatch_builder_page_workflow_action
    intent: Run a workflow action now
    question: How do I trigger a workflow action on a page right away?
  phrasing_ops: 7
  slug: baserow-builder-workflow-actions-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Core webhooks API from Baserow — 1 operation(s) for core webhooks.
  name: Baserow Core webhooks API
  phrasing_intents:
  - id: handle_core_webhook_request_get
    intent: Receive a webhook request
    question: How does Baserow receive a webhook payload?
  - id: handle_core_webhook_request_post
    intent: Send a webhook request
    question: How do I send a webhook request?
  - id: handle_core_webhook_request_put
    intent: Update a webhook request
    question: Can I update a webhook request?
  - id: handle_core_webhook_request_patch
    intent: Record a received webhook request
    question: How do I save a webhook request I received for a core webhook?
  - id: handle_core_webhook_request_delete
    intent: Delete a webhook request
    question: Can I delete a webhook request?
  phrasing_ops: 5
  slug: baserow-core-webhooks-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Dashboard data sources API from Baserow — 3 operation(s) for dashboard data sources.
  name: Baserow Dashboard data sources API
  phrasing_intents:
  - id: list_dashboard_data_sources
    intent: List a dashboard's data sources
    question: Which data sources feed my dashboard?
  - id: update_dashboard_data_source
    intent: Update a dashboard data source
    question: How do I change the table or view a dashboard data source pulls from?
  - id: dispatch_dashboard_data_source
    intent: Run a dashboard data source now
    question: Can I trigger a dashboard data source right away instead of waiting for its schedule?
  phrasing_ops: 3
  slug: baserow-dashboard-data-sources-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Dashboard widgets API from Baserow — 2 operation(s) for dashboard widgets.
  name: Baserow Dashboard widgets API
  phrasing_intents:
  - id: list_dashboard_widgets
    intent: List the widgets on a dashboard
    question: What widgets are on a dashboard?
  - id: create_dashboard_widget
    intent: Add a widget to a dashboard
    question: How do I add a new widget to a dashboard?
  - id: update_dashboard_widget
    intent: Update a dashboard widget
    question: Can I rename a widget on a dashboard?
  - id: delete_dashboard_widget
    intent: Delete a dashboard widget
    question: How do I remove a widget from a dashboard?
  phrasing_ops: 4
  slug: baserow-dashboard-widgets-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table calendar view API from Baserow — 2 operation(s) for database table calendar view.
  name: Baserow Database table calendar view API
  phrasing_intents:
  - id: public_list_database_table_calendar_view_rows
    intent: List calendar view rows for a public link
    question: How do I show a public calendar view's rows for a date range?
  - id: list_database_table_calendar_view_rows
    intent: List calendar view rows for an authenticated user
    question: How do I group my table rows by a date field in a calendar view?
  phrasing_ops: 2
  slug: baserow-database-table-calendar-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table export API from Baserow — 2 operation(s) for database table export.
  name: Baserow Database table export API
  phrasing_intents:
  - id: get_export_job
    intent: Check an export job's progress
    question: Has my table export finished yet?
  - id: export_table
    intent: Export a database table
    question: How do I download a Baserow table as CSV or Excel?
  phrasing_ops: 2
  slug: baserow-database-table-export-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table fields API from Baserow — 9 operation(s) for database table fields.
  name: Baserow Database table fields API
  phrasing_intents:
  - id: get_database_table_field
    intent: Get a database table field
    question: What type and settings does a particular database field have?
  - id: update_database_table_field
    intent: Update a database table field
    question: Can I rename a database column or change its type?
  - id: delete_database_table_field
    intent: Delete a database table field
    question: How do I remove a column from a database table?
  - id: duplicate_table_field
    intent: Duplicate a database table field
    question: Can I copy an existing column into a new field?
  - id: generate_table_ai_field_value
    intent: Generate AI values for a field
    question: How do I run an AI prompt against specific rows of a field?
  - id: get_database_field_unique_row_values
    intent: List unique values in a field
    question: Which values appear most often in a column?
  - id: password_field_authentication
    intent: Check a password stored in a field
    question: How do I verify a password stored in a row against a given password?
  - id: list_database_table_fields
    intent: List the fields of a database table
    question: What columns does a particular database table have?
  phrasing_ops: 12
  slug: baserow-database-table-fields-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table form view API from Baserow — 3 operation(s) for database table form view.
  name: Baserow Database table form view API
  phrasing_intents:
  - id: get_edit_row_database_table_form_view
    intent: Get a row to edit in a form view
    question: How do I load the current values of a row in a form view so a user can edit it?
  - id: update_edit_row_database_table_form_view
    intent: Update a row through a form view
    question: Can a user edit an existing row through a form view using its edit token?
  - id: get_meta_database_table_form_view
    intent: Get a form view's metadata
    question: What fields does a public form view contain, so I can build the form?
  - id: submit_database_table_form_view
    intent: Submit a form view
    question: How do I submit a form view to create a new row?
  - id: upload_file_form_view
    intent: Upload a file to a form view
    question: Can I upload a file to a form view without logging in?
  phrasing_ops: 5
  slug: baserow-database-table-form-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table gallery view API from Baserow — 2 operation(s) for database table gallery view.
  name: Baserow Database table gallery view API
  phrasing_intents:
  - id: public_list_database_table_gallery_view_rows
    intent: List public rows of a gallery view
    question: How do I show the public gallery view of a database table?
  - id: list_database_table_gallery_view_rows
    intent: List rows of a gallery view
    question: How do I list the rows of a gallery view in my workspace?
  phrasing_ops: 2
  slug: baserow-database-table-gallery-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table grid view API from Baserow — 5 operation(s) for database table grid view.
  name: Baserow Database table grid view API
  phrasing_intents:
  - id: get_database_table_public_grid_view_field_aggregations
    intent: Get aggregations for a public grid view
    question: What are the averages and totals for my public grid view?
  - id: public_list_database_table_grid_view_rows
    intent: List rows of a public grid view
    question: How do I read the rows of a public view without logging in?
  - id: list_database_table_grid_view_rows
    intent: List rows of a grid view
    question: How do I list the rows of a database table view?
  - id: filter_database_table_grid_view_rows
    intent: Filter a view's rows and fields
    question: How do I refresh only certain rows and fields of a view?
  - id: get_database_table_grid_view_field_aggregation
    intent: Get one field's aggregation
    question: How do I get the sum of a single column in a view?
  - id: get_database_table_grid_view_field_aggregations
    intent: Get all field aggregations of a view
    question: How do I get the sum, average and count for every column in a view?
  phrasing_ops: 6
  slug: baserow-database-table-grid-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table kanban view API from Baserow — 2 operation(s) for database table kanban view.
  name: Baserow Database table kanban view API
  phrasing_intents:
  - id: public_list_database_table_kanban_view_rows
    intent: List rows of a public kanban view
    question: How do I get the rows of a public kanban view grouped by its select options?
  - id: list_database_table_kanban_view_rows
    intent: List kanban view rows grouped by select option
    question: How do I list the rows in a kanban view grouped by each select option?
  phrasing_ops: 2
  slug: baserow-database-table-kanban-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table rows API from Baserow — 11 operation(s) for database table rows.
  name: Baserow Database table rows API
  phrasing_intents:
  - id: list_database_table_row_names
    intent: Look up the names of rows by id
    question: What are the display names of specific rows across my Baserow tables?
  - id: list_database_table_rows
    intent: List rows in a database table
    question: How do I list every row in a database table?
  - id: create_database_table_row
    intent: Create a row in a database table
    question: How do I add a new row to a database table?
  - id: get_database_table_row
    intent: Get a row from a database table
    question: How do I fetch one row from a database table?
  - id: update_database_table_row
    intent: Update a row in a database table
    question: How do I change the values of an existing row?
  - id: delete_database_table_row
    intent: Delete a row from a database table
    question: How do I delete a row from a database table?
  - id: get_adjacent_database_table_row
    intent: Get the next or previous row in a table
    question: How do I find the row that comes before or after a given row?
  - id: get_database_table_row_history
    intent: Get the change history of a row
    question: How do I see who changed a row and when?
  phrasing_ops: 17
  slug: baserow-database-table-rows-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table timeline view API from Baserow — 2 operation(s) for database table timeline view.
  name: Baserow Database table timeline view API
  phrasing_intents:
  - id: public_list_database_table_timeline_view_rows
    intent: List public timeline view rows
    question: How do I show the public timeline view of a database table?
  - id: list_database_table_timeline_view_rows
    intent: List a timeline view's rows
    question: How do I list the rows of a timeline view in my workspace?
  phrasing_ops: 2
  slug: baserow-database-table-timeline-view-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table view decorations API from Baserow — 2 operation(s) for database table view decorations.
  name: Baserow Database table view decorations API
  phrasing_intents:
  - id: list_database_table_view_decorations
    intent: List a view's row decorations
    question: Which row decorations are applied to a database view?
  - id: create_database_table_view_decoration
    intent: Add a row decoration to a view
    question: How do I highlight rows in a database view with a background color?
  - id: get_database_table_view_decoration
    intent: Get a row decoration
    question: What type and value provider does a specific row decoration use?
  - id: update_database_table_view_decoration
    intent: Update a row decoration
    question: Can I change the value provider of an existing row decoration?
  - id: delete_database_table_view_decoration
    intent: Delete a table view decoration
    question: How do I remove a column width decoration from a database table view?
  phrasing_ops: 5
  slug: baserow-database-table-view-decorations-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table view export API from Baserow — 2 operation(s) for database table view export.
  name: Baserow Database table view export API
  phrasing_intents:
  - id: export_publicly_shared_view
    intent: Export a publicly shared view
    question: How do I export a publicly shared view to CSV or Excel?
  - id: get_public_view_export_job
    intent: Get a public view export job
    question: Has my public view export finished?
  phrasing_ops: 2
  slug: baserow-database-table-view-export-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table view filters API from Baserow — 4 operation(s) for database table view filters.
  name: Baserow Database table view filters API
  phrasing_intents:
  - id: create_database_table_view_filter_group
    intent: Create a filter group for a database view
    question: How do I group several filters together in a database view?
  - id: list_database_table_view_filters
    intent: List filters on a database view
    question: Which filters are applied to a database view?
  - id: create_database_table_view_filter
    intent: Add a filter to a database view
    question: How do I show only rows where a field matches a value in a database view?
  - id: get_database_table_view_filter_group
    intent: Get a database view filter group
    question: What type of logic does a particular filter group use?
  - id: update_database_table_view_filter_group
    intent: Change a database view filter group's logic
    question: Can I change an existing filter group from AND to OR logic?
  - id: delete_database_table_view_filter_group
    intent: Delete a database view filter group
    question: How do I remove a filter group from a database view?
  - id: get_database_table_view_filter
    intent: Get a database view filter
    question: What field, operator and value does a specific filter use?
  - id: update_database_table_view_filter
    intent: Change a database view filter
    question: Can I change the field or value of an existing filter?
  phrasing_ops: 9
  slug: baserow-database-table-view-filters-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table view groupings API from Baserow — 3 operation(s) for database table view groupings.
  name: Baserow Database table view groupings API
  phrasing_intents:
  - id: list_database_table_view_groupings
    intent: List a view's grouping fields
    question: Which fields is my database view grouped by?
  - id: create_database_table_view_group
    intent: Add a grouping field to a view
    question: How do I group a database view by a field?
  - id: prioritize_database_table_view_group_bys
    intent: Reorder a view's groupings
    question: How do I change which grouping is applied first?
  - id: get_database_table_view_group
    intent: Get one view grouping
    question: What field and order does a specific grouping use?
  - id: update_database_table_view_group
    intent: Change a view grouping
    question: How do I change the field a grouping uses?
  - id: delete_database_table_view_group
    intent: Remove a grouping from a view
    question: How do I remove a grouping from a database view?
  phrasing_ops: 6
  slug: baserow-database-table-view-groupings-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table view sortings API from Baserow — 3 operation(s) for database table view sortings.
  name: Baserow Database table view sortings API
  phrasing_intents:
  - id: list_database_table_view_sortings
    intent: List a view's sortings
    question: What sortings are applied to a database view?
  - id: create_database_table_view_sort
    intent: Add a sort to a view
    question: How do I sort a database view by a field?
  - id: prioritize_database_table_view_sortings
    intent: Reorder a view's sortings
    question: How do I change which sort is applied first in a view?
  - id: get_database_table_view_sort
    intent: Get a view sorting
    question: What field and order does a particular view sorting use?
  - id: update_database_table_view_sort
    intent: Update a view sorting
    question: How do I change the field a view sorting uses?
  - id: delete_database_table_view_sort
    intent: Delete a view sorting
    question: How do I remove a sort from a database view?
  phrasing_ops: 6
  slug: baserow-database-table-view-sortings-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table views API from Baserow — 14 operation(s) for database table views.
  name: Baserow Database table views API
  phrasing_intents:
  - id: premium_view_attributes_update
    intent: Set premium view attributes
    question: How do I change the logo setting on a view only premium users can see?
  - id: database_table_public_view_link_row_field_lookup
    intent: Look up link row values in a public view
    question: How can a visitor find the row IDs linked in a public view?
  - id: public_view_token_auth
    intent: Get a JWT token for a password-protected view
    question: How do I get a JWT token for a password-protected public view?
  - id: get_public_view_info
    intent: Get info needed to display a shared view
    question: What do I need to display a publicly shared view?
  - id: get_public_view_row
    intent: Get one row from a public view
    question: How do I fetch a single row from a publicly shared view?
  - id: get_database_table_view
    intent: Get a database table view
    question: What filters and sortings does a database view have?
  - id: update_database_table_view
    intent: Update a database table view
    question: How do I rename a database view?
  - id: delete_database_table_view
    intent: Delete a database table view
    question: How do I delete a database view?
  phrasing_ops: 18
  slug: baserow-database-table-views-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database table webhooks API from Baserow — 3 operation(s) for database table webhooks.
  name: Baserow Database table webhooks API
  phrasing_intents:
  - id: get_database_table_webhook
    intent: Get a table webhook
    question: How do I see the URL and events of a table webhook?
  - id: update_database_table_webhook
    intent: Update a table webhook
    question: Can I change the URL a table webhook posts to?
  - id: delete_database_table_webhook
    intent: Delete a table webhook
    question: How do I remove a webhook from a table?
  - id: list_database_table_webhooks
    intent: List a table's webhooks
    question: Which webhooks are attached to a table?
  - id: create_database_table_webhook
    intent: Create a table webhook
    question: How do I send a webhook to my server every time a row is created in a table?
  - id: test_call_database_table_webhook
    intent: Test a database table webhook
    question: How do I test a table webhook without waiting for an event?
  phrasing_ops: 6
  slug: baserow-database-table-webhooks-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database tables API from Baserow — 13 operation(s) for database tables.
  name: Baserow Database tables API
  phrasing_intents:
  - id: get_periodic_data_sync_interval
    intent: Get a data sync's periodic interval
    question: How often does a data sync run?
  - id: update_periodic_data_sync_interval
    intent: Change a data sync's periodic interval
    question: Can I make a data sync run hourly instead of daily?
  - id: get_table_data_sync
    intent: Get a table data sync
    question: What type and properties does a table data sync have?
  - id: update_table_data_sync
    intent: Update a table data sync
    question: Can I change which fields a table data sync syncs?
  - id: get_table_data_sync_properties
    intent: List a table data sync's properties
    question: Which fields can I choose when creating a table data sync?
  - id: sync_data_sync_table_async
    intent: Sync a table data sync now
    question: Can I force a table data sync to sync right away?
  - id: create_database_data_sync_table
    intent: Create a table data sync
    question: How do I sync a Jira project into a Baserow table?
  - id: get_table_data_sync_type_properties
    intent: List properties for a table data sync type
    question: What fields does a Jira table data sync need?
  phrasing_ops: 18
  slug: baserow-database-tables-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Database tokens API from Baserow — 3 operation(s) for database tokens.
  name: Baserow Database tokens API
  phrasing_intents:
  - id: list_database_tokens
    intent: List my database tokens
    question: Which database tokens have I created?
  - id: create_database_token
    intent: Create a database token
    question: How do I create a personal API token for a workspace?
  - id: get_database_token
    intent: Get a database token
    question: What permissions does a specific database token have?
  - id: update_database_token
    intent: Update a database token
    question: Can I rotate the key of an existing database token?
  - id: delete_database_token
    intent: Delete a database token
    question: How do I revoke a personal API token I no longer need?
  - id: check_database_token
    intent: Check a database token
    question: How can I test whether a personal API token is valid?
  phrasing_ops: 6
  slug: baserow-database-tokens-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Field permissions API from Baserow — 1 operation(s) for field permissions.
  name: Baserow Field permissions API
  phrasing_intents:
  - id: get_field_permissions
    intent: Get a field's write and form permissions
    question: Which roles can edit a particular field and can it be shown in forms?
  - id: update_field_permissions
    intent: Update a field's write and form permissions
    question: How do I stop non-editors from changing a field's value?
  phrasing_ops: 2
  slug: baserow-field-permissions-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Field rules API from Baserow — 3 operation(s) for field rules.
  name: Baserow Field rules API
  phrasing_intents:
  - id: get_field_rules
    intent: List a table's field rules
    question: What field rules are set on a table?
  - id: create_field_rule
    intent: Create a date dependency field rule
    question: How do I make a date dependency rule that starts on a date field?
  - id: get_invalid_rows
    intent: List rows that break field rules
    question: Which rows in a table violate its field rules?
  - id: update_field_rule
    intent: Update a field rule
    question: How do I deactivate a field rule without deleting it?
  - id: delete_field_rule
    intent: Delete a field rule
    question: How do I remove a field rule from a table?
  phrasing_ops: 5
  slug: baserow-field-rules-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Health API from Baserow — 3 operation(s) for health.
  name: Baserow Health API
  phrasing_intents:
  - id: celery_queue_size_check
    intent: Check the Celery queue size
    question: Is the Celery task queue getting too long?
  - id: email_tester
    intent: Send a test email
    question: How do I test that Baserow can send emails?
  - id: full_health_check
    intent: Run a full health check
    question: Is every service in Baserow healthy right now?
  phrasing_ops: 3
  slug: baserow-health-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Integrations API from Baserow — 3 operation(s) for integrations.
  name: Baserow Integrations API
  phrasing_intents:
  - id: list_application_integrations
    intent: List an application's integrations
    question: Which integrations are connected to my Baserow application?
  - id: create_application_integration
    intent: Create an application integration
    question: How do I connect a Slack bot to my application?
  - id: update_application_integration
    intent: Update an application integration
    question: How do I change the settings of an existing integration?
  - id: delete_application_integration
    intent: Delete an application integration
    question: How do I disconnect an integration from my application?
  - id: move_application_integration
    intent: Reorder an application integration
    question: How do I change the order of integrations in my app?
  phrasing_ops: 5
  slug: baserow-integrations-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Jobs API from Baserow — 3 operation(s) for jobs.
  name: Baserow Jobs API
  phrasing_intents:
  - id: list_job
    intent: List background jobs
    question: Which long-running background jobs are still running?
  - id: create_job
    intent: Start a background job
    question: How do I duplicate an application or table in the background?
  - id: get_job
    intent: Get a background job's progress
    question: How far along is a background job I started?
  - id: cancel_job
    intent: Cancel a background job
    question: Can I stop a background job that is still running?
  phrasing_ops: 4
  slug: baserow-jobs-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The MCP endpoints API from Baserow — 2 operation(s) for mcp endpoints.
  name: Baserow MCP endpoints API
  phrasing_intents:
  - id: get_mcp_endpoint
    intent: Get an MCP endpoint
    question: How do I view the details of one MCP endpoint?
  - id: update_mcp_endpoint
    intent: Rename an MCP endpoint
    question: Can I rename an MCP endpoint?
  - id: delete_mcp_endpoint
    intent: Delete an MCP endpoint
    question: How do I remove an MCP endpoint?
  - id: list_mcp_endpoints
    intent: List MCP endpoints
    question: Which MCP endpoints do I have?
  - id: create_mcp_endpoint
    intent: Create an MCP endpoint
    question: How do I create an MCP endpoint for my workspace?
  phrasing_ops: 5
  slug: baserow-mcp-endpoints-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Notifications API from Baserow — 3 operation(s) for notifications.
  name: Baserow Notifications API
  phrasing_intents:
  - id: list_workspace_notifications
    intent: List a workspace's notifications
    question: What notifications have been sent to my workspace?
  - id: clear_workspace_notifications
    intent: Clear all notifications for a workspace
    question: How do I clear every notification in a workspace at once?
  - id: mark_notification_as_read
    intent: Mark one notification as read
    question: How do I mark a single notification as read?
  - id: mark_all_workspace_notifications_as_read
    intent: Mark all workspace notifications as read
    question: How do I clear every unread notification in my workspace at once?
  phrasing_ops: 4
  slug: baserow-notifications-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Role assignments API from Baserow — 2 operation(s) for role assignments.
  name: Baserow Role assignments API
  phrasing_intents:
  - id: list_role_assignments
    intent: List role assignments in a workspace
    question: Who has what role in my workspace?
  - id: assign_role
    intent: Assign a role to a subject
    question: How do I give a user a role in a workspace?
  - id: batch_assign_role
    intent: Assign roles to many subjects at once
    question: Can I give the same role to several users in one request?
  phrasing_ops: 3
  slug: baserow-role-assignments-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Search API from Baserow — 1 operation(s) for search.
  name: Baserow Search API
  phrasing_intents:
  - id: workspace_search
    intent: Search a workspace's content
    question: How do I search everything in a Baserow workspace?
  phrasing_ops: 1
  slug: baserow-search-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Secure file serve API from Baserow — 1 operation(s) for secure file serve.
  name: Baserow Secure file serve API
  phrasing_intents:
  - id: secure_file_serve_download
    intent: Download a file via secure file serve
    question: How do I download a file using the secure file serve feature?
  phrasing_ops: 1
  slug: baserow-secure-file-serve-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Settings API from Baserow — 3 operation(s) for settings.
  name: Baserow Settings API
  phrasing_intents:
  - id: get_settings
    intent: Get the admin settings
    question: What admin settings are configured on my Baserow instance?
  - id: get_instance_id
    intent: Get the self-hosted instance ID
    question: What is the instance ID of my self-hosted Baserow installation?
  - id: update_settings
    intent: Update admin settings
    question: How do I turn off new signups for my Baserow instance?
  phrasing_ops: 3
  slug: baserow-settings-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Snapshots API from Baserow — 3 operation(s) for snapshots.
  name: Baserow Snapshots API
  phrasing_intents:
  - id: delete_snapshot
    intent: Delete an application snapshot
    question: How do I permanently delete a snapshot I no longer need?
  - id: restore_snapshot
    intent: Restore an application from a snapshot
    question: Can I bring back an application exactly as it was at a point in time?
  - id: list_snapshots
    intent: List snapshots of an application
    question: Which snapshots exist for my application?
  - id: create_snapshot
    intent: Take a snapshot of an application
    question: How do I back up an entire application at a point in time?
  phrasing_ops: 4
  slug: baserow-snapshots-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Teams API from Baserow — 4 operation(s) for teams.
  name: Baserow Teams API
  phrasing_intents:
  - id: get_team
    intent: Get a team
    question: What are the details of a team in my workspace?
  - id: update_team
    intent: Rename a team
    question: How do I rename a team?
  - id: delete_team
    intent: Delete a team
    question: How do I delete a team from my workspace?
  - id: list_team_subjects
    intent: List the members of a team
    question: Who are the members of a team?
  - id: create_subject
    intent: Add a member to a team
    question: How do I add a user to a team?
  - id: get_subject
    intent: Get a team member
    question: What are the details of one member of a team?
  - id: delete_subject
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  - id: workspace_list_teams
    intent: List teams in a workspace
    question: Which teams exist in my workspace?
  phrasing_ops: 9
  slug: baserow-teams-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Templates API from Baserow — 3 operation(s) for templates.
  name: Baserow Templates API
  phrasing_intents:
  - id: list_templates
    intent: List application templates
    question: What application templates are available to start from?
  - id: install_template
    intent: Install a template into a workspace
    question: How do I install a template into a workspace?
  - id: install_template_async
    intent: Start an async template install
    question: Can I install a template in the background without waiting?
  phrasing_ops: 3
  slug: baserow-templates-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Trash API from Baserow — 3 operation(s) for trash.
  name: Baserow Trash API
  phrasing_intents:
  - id: get_trash_structure
    intent: Browse the trash structure
    question: Which workspaces and applications have items in the trash?
  - id: restore
    intent: Restore a trashed item
    question: How do I bring a trashed table or field back?
  - id: workspace_get_contents
    intent: List a workspace's trash contents
    question: What is in the trash of a workspace?
  - id: workspace_empty_contents
    intent: Empty a workspace's trash
    question: How do I permanently clear the trash of a workspace?
  phrasing_ops: 4
  slug: baserow-trash-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The User API from Baserow — 17 operation(s) for user.
  name: Baserow User API
  phrasing_intents:
  - id: create_user
    intent: Create a Baserow account
    question: How do I sign up for a Baserow account with an email and password?
  - id: update_account
    intent: Update my own account details
    question: How do I change my own email notification frequency?
  - id: change_email
    intent: Confirm an email change
    question: How do I confirm a new email address after requesting it?
  - id: change_password
    intent: Change my password
    question: How do I change my password if I know the old one?
  - id: dashboard
    intent: View my user dashboard
    question: What workspace invitations do I have waiting on my dashboard?
  - id: redo
    intent: Redo my latest action
    question: How do I undo the last action I undid by mistake?
  - id: reset_password
    intent: Reset a forgotten password
    question: How do I set a new password without knowing the old one?
  - id: schedule_account_deletion
    intent: Schedule my account for deletion
    question: How do I delete my Baserow account?
  phrasing_ops: 17
  slug: baserow-user-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The User files API from Baserow — 2 operation(s) for user files.
  name: Baserow User files API
  phrasing_intents:
  - id: upload_file
    intent: Upload a file to Baserow
    question: How do I upload a file to Baserow by posting its contents?
  - id: upload_via_url
    intent: Upload a file by URL
    question: Can I have Baserow download a file from a URL I give it?
  phrasing_ops: 2
  slug: baserow-user-files-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The User source roles API from Baserow — 1 operation(s) for user source roles.
  name: Baserow User source roles API
  phrasing_intents:
  - id: list_application_user_source_roles
    intent: List roles of an application's user sources
    question: Which roles are assigned to user sources in an application?
  phrasing_ops: 1
  slug: baserow-user-source-roles-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The User sources API from Baserow — 12 operation(s) for user sources.
  name: Baserow User sources API
  phrasing_intents:
  - id: list_application_user_source_users
    intent: List users from an application's user sources
    question: How do I see the first five users pulled from a user source in my application?
  - id: list_application_user_sources
    intent: List user sources on an application
    question: Which user sources exist on my application?
  - id: create_application_user_source
    intent: Create a user source on an application
    question: How do I add a new user source to an application?
  - id: user_source_token_refresh
    intent: Refresh a user source access token
    question: How do I get a new access token for a user source after the old one expired?
  - id: user_source_token_blacklist
    intent: Blacklist a user source refresh token
    question: How do I sign a user out of a user source by blacklisting their refresh token?
  - id: update_application_user_source
    intent: Update a user source on an application
    question: How do I change the integration or email field of an existing user source?
  - id: delete_application_user_source
    intent: Delete a user source
    question: How do I delete the user source for a user's login method?
  - id: user_source_force_token_auth
    intent: Force-authenticate a user source user
    question: How do I force a user to be authenticated against a user source by their ID?
  phrasing_ops: 14
  slug: baserow-user-sources-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Workspace invitations API from Baserow — 5 operation(s) for workspace invitations.
  name: Baserow Workspace invitations API
  phrasing_intents:
  - id: get_workspace_invitation
    intent: Get a workspace invitation
    question: What permissions does a pending workspace invitation give?
  - id: update_workspace_invitation
    intent: Change a workspace invitation's permissions
    question: Can I change the permissions a pending workspace invitation gives?
  - id: delete_workspace_invitation
    intent: Delete a workspace invitation
    question: How do I withdraw an invitation to a workspace?
  - id: accept_workspace_invitation
    intent: Accept a workspace invitation
    question: How do I accept an invitation to join a workspace?
  - id: reject_workspace_invitation
    intent: Decline a workspace invitation
    question: Can I turn down an invitation to a workspace?
  - id: get_workspace_invitation_by_token
    intent: Look up a workspace invitation by token
    question: Can I fetch a workspace invitation from its token?
  - id: list_workspace_invitations
    intent: List invitations to a workspace
    question: Who has been invited to a workspace?
  - id: create_workspace_invitation
    intent: Invite someone to a workspace
    question: How do I invite a teammate to a workspace?
  phrasing_ops: 8
  slug: baserow-workspace-invitations-api
- baseURL: https://api.baserow.io
  baseurl_source: declared
  description: The Workspaces API from Baserow — 14 operation(s) for workspaces.
  name: Baserow Workspaces API
  phrasing_intents:
  - id: list_workspaces
    intent: List my workspaces
    question: Which workspaces do I have access to?
  - id: create_workspace
    intent: Create a workspace
    question: How do I create a new workspace for my company?
  - id: update_workspace
    intent: Rename or toggle AI models in a workspace
    question: Can I rename a workspace or turn its generative AI models on or off?
  - id: delete_workspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  - id: list_workspace_exports
    intent: List exports of a workspace
    question: What exports have been created for my workspace?
  - id: export_workspace_applications_async
    intent: Export a workspace's apps to a file
    question: How do I export all the applications in a workspace to a file?
  - id: import_export_resource
    intent: Delete an imported export resource
    question: How do I remove an imported export resource from a workspace?
  - id: import_workspace_applications_async
    intent: Import apps from an uploaded file
    question: How do I import a set of applications from a file into a workspace?
  phrasing_ops: 18
  slug: baserow-workspaces-api
artifact_total: 127
collections:
- collection_type: open
  name: Baserow API spec Admin API
  slug: open-baserow-admin-api
- collection_type: open
  name: Baserow API spec Admin Admin data scanner API
  slug: open-baserow-admin-data-scanner-api
- collection_type: open
  name: Baserow API spec Admin AI Assistant API
  slug: open-baserow-ai-assistant-api
- collection_type: open
  name: Baserow API spec Admin Applications API
  slug: open-baserow-applications-api
- collection_type: open
  name: Baserow API spec Admin Audit log API
  slug: open-baserow-audit-log-api
- collection_type: open
  name: Baserow API spec Admin Auth API
  slug: open-baserow-auth-api
- collection_type: open
  name: Baserow API spec Admin Automation history API
  slug: open-baserow-automation-history-api
- collection_type: open
  name: Baserow API spec Admin Automation nodes API
  slug: open-baserow-automation-nodes-api
- collection_type: open
  name: Baserow API spec Admin Automation workflows API
  slug: open-baserow-automation-workflows-api
- collection_type: open
  name: Baserow API spec Admin Builder data sources API
  slug: open-baserow-builder-data-sources-api
- collection_type: open
  name: Baserow API spec Admin Builder domains API
  slug: open-baserow-builder-domains-api
- collection_type: open
  name: Baserow API spec Admin Builder elements API
  slug: open-baserow-builder-elements-api
- collection_type: open
  name: Baserow API spec Admin Builder pages API
  slug: open-baserow-builder-pages-api
- collection_type: open
  name: Baserow API spec Admin Builder public API
  slug: open-baserow-builder-public-api
- collection_type: open
  name: Baserow API spec Admin Builder theme API
  slug: open-baserow-builder-theme-api
- collection_type: open
  name: Baserow API spec Admin Builder workflow actions API
  slug: open-baserow-builder-workflow-actions-api
- collection_type: open
  name: Baserow API spec Admin Core webhooks API
  slug: open-baserow-core-webhooks-api
- collection_type: open
  name: Baserow API spec Admin Dashboard data sources API
  slug: open-baserow-dashboard-data-sources-api
- collection_type: open
  name: Baserow API spec Admin Dashboard widgets API
  slug: open-baserow-dashboard-widgets-api
- collection_type: open
  name: Baserow API spec Admin Database table calendar view API
  slug: open-baserow-database-table-calendar-view-api
- collection_type: open
  name: Baserow API spec Admin Database table export API
  slug: open-baserow-database-table-export-api
- collection_type: open
  name: Baserow API spec Admin Database table fields API
  slug: open-baserow-database-table-fields-api
- collection_type: open
  name: Baserow API spec Admin Database table form view API
  slug: open-baserow-database-table-form-view-api
- collection_type: open
  name: Baserow API spec Admin Database table gallery view API
  slug: open-baserow-database-table-gallery-view-api
- collection_type: open
  name: Baserow API spec Admin Database table grid view API
  slug: open-baserow-database-table-grid-view-api
- collection_type: open
  name: Baserow API spec Admin Database table kanban view API
  slug: open-baserow-database-table-kanban-view-api
- collection_type: open
  name: Baserow API spec Admin Database table rows API
  slug: open-baserow-database-table-rows-api
- collection_type: open
  name: Baserow API spec Admin Database table timeline view API
  slug: open-baserow-database-table-timeline-view-api
- collection_type: open
  name: Baserow API spec Admin Database table view decorations API
  slug: open-baserow-database-table-view-decorations-api
- collection_type: open
  name: Baserow API spec Admin Database table view export API
  slug: open-baserow-database-table-view-export-api
- collection_type: open
  name: Baserow API spec Admin Database table view filters API
  slug: open-baserow-database-table-view-filters-api
- collection_type: open
  name: Baserow API spec Admin Database table view groupings API
  slug: open-baserow-database-table-view-groupings-api
- collection_type: open
  name: Baserow API spec Admin Database table view sortings API
  slug: open-baserow-database-table-view-sortings-api
- collection_type: open
  name: Baserow API spec Admin Database table views API
  slug: open-baserow-database-table-views-api
- collection_type: open
  name: Baserow API spec Admin Database table webhooks API
  slug: open-baserow-database-table-webhooks-api
- collection_type: open
  name: Baserow API spec Admin Database tables API
  slug: open-baserow-database-tables-api
- collection_type: open
  name: Baserow API spec Admin Database tokens API
  slug: open-baserow-database-tokens-api
- collection_type: open
  name: Baserow API spec Admin Field permissions API
  slug: open-baserow-field-permissions-api
- collection_type: open
  name: Baserow API spec Admin Field rules API
  slug: open-baserow-field-rules-api
- collection_type: open
  name: Baserow API spec Admin Health API
  slug: open-baserow-health-api
- collection_type: open
  name: Baserow API spec Admin Integrations API
  slug: open-baserow-integrations-api
- collection_type: open
  name: Baserow API spec Admin Jobs API
  slug: open-baserow-jobs-api
- collection_type: open
  name: Baserow API spec Admin MCP endpoints API
  slug: open-baserow-mcp-endpoints-api
- collection_type: open
  name: Baserow API spec Admin Notifications API
  slug: open-baserow-notifications-api
- collection_type: open
  name: Baserow API spec Admin Role assignments API
  slug: open-baserow-role-assignments-api
- collection_type: open
  name: Baserow API spec Admin Search API
  slug: open-baserow-search-api
- collection_type: open
  name: Baserow API spec Admin Secure file serve API
  slug: open-baserow-secure-file-serve-api
- collection_type: open
  name: Baserow API spec Admin Settings API
  slug: open-baserow-settings-api
- collection_type: open
  name: Baserow API spec Admin Snapshots API
  slug: open-baserow-snapshots-api
- collection_type: open
  name: Baserow API spec Admin Teams API
  slug: open-baserow-teams-api
- collection_type: open
  name: Baserow API spec Admin Templates API
  slug: open-baserow-templates-api
- collection_type: open
  name: Baserow API spec Admin Trash API
  slug: open-baserow-trash-api
- collection_type: open
  name: Baserow API spec Admin User API
  slug: open-baserow-user-api
- collection_type: open
  name: Baserow API spec Admin User files API
  slug: open-baserow-user-files-api
- collection_type: open
  name: Baserow API spec Admin User source roles API
  slug: open-baserow-user-source-roles-api
- collection_type: open
  name: Baserow API spec Admin User sources API
  slug: open-baserow-user-sources-api
- collection_type: open
  name: Baserow API spec Admin Workspace invitations API
  slug: open-baserow-workspace-invitations-api
- collection_type: open
  name: Baserow API spec Admin Workspaces API
  slug: open-baserow-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/baserow/capabilities/baserow-capability-edges.yml
  title: Baserow Business Capability Map
  type: CapabilityMap
  url: capabilities/baserow-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/baserow/baserow/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/baserow/baserow/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/baserow/baserow/blob/develop/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/baserow/baserow/blob/develop/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/baserow/agentic-access/baserow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/baserow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/baserow/security/baserow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baserow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/baserow/authentication/baserow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baserow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://baserow.io
- group: docs
  title: ''
  type: Documentation
  url: https://baserow.io/docs/index
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/baserow
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/baserow/baserow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/baserow/
- group: other
  title: ''
  type: X
  url: https://twitter.com/baserow
- group: company
  title: ''
  type: Blog
  url: https://baserow.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://baserow.io/blog/category/release
- group: commercial
  title: ''
  type: Pricing
  url: https://baserow.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.baserow.org/
- group: operate
  title: ''
  type: Community
  url: https://community.baserow.io/
- group: operate
  title: ''
  type: FAQ
  url: https://baserow.io/faq
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/baserow/refs/heads/main/plans/baserow-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/baserow/refs/heads/main/rate-limits/baserow-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/baserow/refs/heads/main/finops/baserow-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/baserow/refs/heads/main/vocabulary/baserow-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/baserow/refs/heads/main/json-ld/baserow-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/baserow/baserow-mcp
created: '2026-06-12'
description: Baserow is an open-source no-code database platform that allows teams to build databases, automations, applications, and AI agents without writing code. It offers a REST API for programmatically managing workspaces, databases, tables, rows, fields, and views. The platform is available as a cloud-hosted service at baserow.io or as a self-hosted deployment via Docker, giving organizations full control over their data. Baserow is GDPR, HIPAA, and SOC 2 Type II compliant, and is trusted by over 150,000 users as an open alternative to tools like Airtable.
examples:
- key_count: 2
  name: Baserow Api Examples
  slug: baserow-api-examples
finops:
- has_sources: true
  method: derived
  name: Baserow Finops
  primary_unit: user
  service_category: ''
  slug: baserow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baserow.png
json_schemas:
- name: Baserow API Schemas
  property_count: 0
  slug: baserow-schemas
jsonld:
- class_count: 20
  name: Baserow Context
  property_count: 22
  slug: baserow-context
layout: provider
modified: '2026-06-12'
name: Baserow
nav: Providers
network: true
overview: 'Baserow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Admin API, Admin data scanner API, AI Assistant API, and 55 more. Tagged areas include No-Code, Database, Open Source, REST API, and Self-Hosted.


  The Baserow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Baserow''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, FAQ, and 20 more developer resources.'
plans:
- name: Baserow Plans Pricing
  plan_count: 4
  slug: baserow-plans-pricing
- name: Baserow Price Estimates
  plan_count: 0
  slug: baserow-price-estimates
random_paper: 35
rate_limits:
- limit_count: 4
  name: Baserow Rate Limits
  slug: baserow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Baserow — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: baserow-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.7
    catalog_earned_first_party: 24.0
    catalog_gap: 31.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 62.8
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 58
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/baserow/baserow-2026-06-20T173022.png
security:
- kind: authentication
  name: Baserow Authentication
  slug: baserow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Baserow Domain Security
  slug: baserow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: baserow
tags:
- No-Code
- Database
- Open Source
- REST API
- Self-Hosted
- Tables
- Rows
- Automation
website: https://baserow.io
---
