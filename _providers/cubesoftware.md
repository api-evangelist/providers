---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 167
  human_in_the_loop: 1
  name: Cube Planning, Inc. Agentic Access
  operation_count: 296
  slug: cubesoftware-agentic-access
  summary_line: 296 operations · 167 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Agents API from Cube — 7 operation(s) for agents.
  name: Cube Agents API
  phrasing_intents:
  - id: agents_categories_list
    intent: List agent categories with prompts
    question: What agent categories exist and what prompts do they include?
  - id: agents_categories_retrieve
    intent: Get one agent category by slug
    question: What prompts are in a specific agent category?
  - id: agents_credits_usage_list
    intent: List per-user credit usage
    question: How much of my agent credits have each user consumed this billing period?
  - id: agents_credits_usage_retrieve
    intent: Get one user's credit usage
    question: How many credits has a specific user used?
  - id: agents_credits_usage_me_retrieve
    intent: Get my credit usage
    question: How many credits have I used this billing period?
  - id: agents_credits_usage_summary_retrieve
    intent: Summarize credit allocation and usage
    question: How much of my agent credits are left this period in each tier?
  - id: agents_widget_builder_create
    intent: Build a widget definition from a prompt
    question: Can AI build a widget definition from a natural language prompt?
  phrasing_ops: 7
  slug: cubesoftware-agents-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Attributes are additional metadata that can be applied to values in the cube. They show up as additional columns in drilldowns, for instance.
  name: Cube Attributes API
  phrasing_intents:
  - id: attributes_retrieve
    intent: Get a company's attributes
    question: What attributes are defined for a company?
  - id: attributes_create
    intent: Create or update a company attribute
    question: How do I add a new attribute to a company?
  phrasing_ops: 2
  slug: cubesoftware-attributes-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The audit trail tracks the changes of values within the cube and helps with governance.
  name: Cube Audit Trail API
  phrasing_intents:
  - id: governance_audit_trail_list
    intent: List audit trail events
    question: Who imported data into Cube, and when?
  - id: governance_audit_trail_groups_retrieve
    intent: List audit trail event groups
    question: Can I see audit trail events grouped by publish batch?
  - id: governance_audit_trail_types_retrieve
    intent: List audit trail event types
    question: Which kinds of events are logged in the audit trail?
  - id: governance_change_retrieve
    intent: Get one audit trail event
    question: What did a specific audit trail event record?
  - id: governance_change_revert_create
    intent: Revert an audit trail event
    question: How do I undo a governance change by restoring its values?
  - id: governance_change_values_retrieve
    intent: List values changed by an audit trail event
    question: Which data values changed as a result of an audit trail event?
  phrasing_ops: 6
  slug: cubesoftware-audit-trail-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Auth API from Cube — 3 operation(s) for auth.
  name: Cube Auth API
  phrasing_intents:
  - id: auth_devices_list
    intent: List my enabled MFA devices
    question: Which multi-factor authentication devices are confirmed on my account?
  - id: auth_embed_token_create
    intent: Create an embed token
    question: How do I get a short-lived token for an embedded portal page?
  - id: auth_embed_token_exchange_create
    intent: Exchange an embed token for an access token
    question: Can I turn an embed token into a standard OAuth2 access token?
  phrasing_ops: 3
  slug: cubesoftware-auth-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Cube API supports user authentication via OAuth2 using the OAuth2 Authorization Code Flow. To authenticate via OAuth2, an application must first be registered.
  name: Cube Authentication API
  phrasing_intents:
  - id: auth_access_token_create
    intent: Get an access token by email and password
    question: How do I get an access token with my email and password?
  - id: auth_permissions_retrieve
    intent: Get a permission group
    question: What permissions does a given permission group have?
  phrasing_ops: 2
  slug: cubesoftware-authentication-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Canvases API from Cube — 10 operation(s) for canvases.
  name: Cube Canvases API
  phrasing_intents:
  - id: canvases_list
    intent: List my canvases
    question: Which canvases do I have access to?
  - id: canvases_create
    intent: Create a canvas
    question: How do I create a new canvas for my company?
  - id: canvases_tabs_create
    intent: Add a tab to a canvas
    question: How do I add a new tab to an existing canvas?
  - id: canvases_tabs_partial_update
    intent: Rename or reposition a canvas tab
    question: Can I rename an existing canvas tab?
  - id: canvases_tabs_destroy
    intent: Delete a canvas tab
    question: How do I remove a tab from a canvas?
  - id: canvases_tabs_layout_update
    intent: Set the layout of a canvas tab
    question: How do I assign widgets to a canvas tab?
  - id: canvases_retrieve
    intent: View a canvas and its tabs
    question: What tabs and widgets does a specific canvas contain?
  - id: canvases_partial_update
    intent: Edit a canvas's name, description or sharing
    question: How do I rename an existing canvas or change its description?
  phrasing_ops: 18
  slug: cubesoftware-canvases-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The ChatSettings API from Cube — 1 operation(s) for chatsettings.
  name: Cube ChatSettings API
  phrasing_intents:
  - id: agents_settings_retrieve
    intent: Get agent settings
    question: What custom context is set on my agents?
  - id: agents_settings_update
    intent: Replace agent settings
    question: How do I overwrite all agent settings at once?
  - id: agents_settings_partial_update
    intent: Change part of agent settings
    question: Can I change just the custom context on agents?
  phrasing_ops: 3
  slug: cubesoftware-chatsettings-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Comments API from Cube — 2 operation(s) for comments.
  name: Cube Comments API
  phrasing_intents:
  - id: comments_list
    intent: List comments on an object
    question: How do I see all comments left on a particular record?
  - id: comments_create
    intent: Post a comment on an object
    question: How do I add a comment to a record?
  - id: comments_retrieve
    intent: Get a comment
    question: How do I fetch one comment by its ID?
  - id: comments_partial_update
    intent: Edit a comment
    question: How do I edit an existing comment?
  - id: comments_destroy
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 5
  slug: cubesoftware-comments-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: A user in Cube belongs to one or more companies. Companies are how various teams of employees manage their data (dimensions, etc) and permissions (users, etc).
  name: Cube Companies API
  phrasing_intents:
  - id: company_settings_retrieve
    intent: Get a company's settings
    question: What settings are configured for my company?
  - id: company_settings_create
    intent: Update a company's settings
    question: How do I change the Cube access end date for my company?
  - id: company_team_list
    intent: List a company's team members
    question: Who are the users in my company?
  phrasing_ops: 3
  slug: cubesoftware-companies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Company Groups API from Cube — 4 operation(s) for company groups.
  name: Cube Company Groups API
  phrasing_intents:
  - id: company_groups_list
    intent: List my company's user groups
    question: Which user groups exist in my company?
  - id: company_groups_create
    intent: Create a user group
    question: How do I create a new group of users in my company?
  - id: company_groups_subcube_access_rules_list
    intent: List a group's subcube access rules
    question: Which subcube access rules apply to a user group?
  - id: company_groups_subcube_access_rules_create
    intent: Add a subcube access rule to a group
    question: How do I give a group write access to certain dimensions of a subcube?
  - id: company_groups_subcube_access_rules_retrieve
    intent: Get a subcube access rule
    question: What dimensions and write access does one subcube access rule grant?
  - id: company_groups_subcube_access_rules_update
    intent: Replace a subcube access rule
    question: How do I overwrite a group's subcube access rule entirely?
  - id: company_groups_subcube_access_rules_partial_update
    intent: Change some fields of a subcube access rule
    question: Can I change only the dimensions on a subcube access rule?
  - id: company_groups_subcube_access_rules_destroy
    intent: Delete a subcube access rule
    question: How do I revoke a group's subcube access rule?
  phrasing_ops: 12
  slug: cubesoftware-company-groups-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The compliance API from Cube — 1 operation(s) for compliance.
  name: Cube Compliance API
  phrasing_intents:
  - id: compliance_customer_event_create
    intent: Record a customer event for compliance
    question: How do I log a churned or onboarded customer for compliance?
  phrasing_ops: 1
  slug: cubesoftware-compliance-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Connections to external source systems allow Cube to automatically import source dimensions and transaction data.
  name: Cube Connections API
  phrasing_intents:
  - id: connection_deactivate_create
    intent: Deactivate a connection
    question: How do I deactivate a connection so it drops out of the UI?
  - id: connection_import_settings_retrieve
    intent: Get import settings for a connection
    question: What settings does a connection need to start an import?
  - id: connection_resync_create
    intent: Resync a connection's dimensions
    question: How do I resync dimensions from a source connection?
  - id: connection_salesforce_soql_retrieve
    intent: Query Salesforce data
    question: How do I run a SoQL query against a Salesforce connection?
  - id: connection_source_file_storage_retrieve
    intent: List source files for a connection
    question: What managed source files and folders exist for a connection?
  - id: connection_source_file_storage_partial_update
    intent: Rename a source file
    question: How do I rename a source file in a connection?
  - id: connection_source_file_storage_delete_create
    intent: Delete source files from a connection
    question: How do I delete several source files from a connection at once?
  - id: connection_source_file_storage_download_create
    intent: Generate a download URL for a source file
    question: How do I get a download link for a source file in a connection?
  phrasing_ops: 14
  slug: cubesoftware-connections-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The cube API from Cube — 2 operation(s) for cube.
  name: Cube API
  phrasing_intents:
  - id: cube_list
    intent: List cube values
    question: What cube values exist in my account?
  - id: cube_create
    intent: Create a cube value
    question: How do I create a new cube value from a matrix?
  - id: cube_retrieve
    intent: Get a cube value
    question: How do I read one cube value by its ID?
  - id: cube_update
    intent: Replace a cube value
    question: How do I overwrite a cube value's matrix and addon?
  - id: cube_partial_update
    intent: Change some fields of a cube value
    question: How do I change just the message on a cube value?
  - id: cube_destroy
    intent: Delete a cube value
    question: How do I delete a cube value?
  phrasing_ops: 6
  slug: cubesoftware-cube-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The data stored in a cube for a company, organized by their dimensions.
  name: Cube Data API
  phrasing_intents:
  - id: cube_analyze_create
    intent: Analyze a 2D data matrix for cube dimensions
    question: How do I figure out where the dimensions sit in a 2D data matrix before loading it into the cube?
  - id: cube_export_list
    intent: List all cube data exports
    question: Which data exports have been run for my company?
  - id: cube_export_create
    intent: Start a new cube data export
    question: How do I kick off a new data export from the cube?
  - id: cube_export_notification_stale_data_retrieve
    intent: Get stale data notification settings
    question: Is the stale data notification on for my cube exports?
  - id: cube_export_notification_stale_data_update
    intent: Set stale data notification settings
    question: How do I turn stale data notifications on or off?
  - id: cube_export_schedule_list
    intent: List cube export schedules
    question: Which data export schedules are set up for my company?
  - id: cube_export_schedule_create
    intent: Create a cube export schedule
    question: How do I schedule a daily cube data export?
  - id: cube_export_schedule_partial_update
    intent: Update a cube export schedule
    question: How do I change the hour a scheduled export runs?
  phrasing_ops: 13
  slug: cubesoftware-cube-data-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Cube Value Range API from Cube — 4 operation(s) for cube value range.
  name: Cube Value Range API
  phrasing_intents:
  - id: ranges_list
    intent: List all cube value ranges
    question: Which cube value ranges are available to my company?
  - id: ranges_create
    intent: Create a cube value range
    question: How do I create a new cube value range?
  - id: ranges_retrieve
    intent: Get a value range's headers in A1 notation
    question: What are the A1 headers of a value range?
  - id: ranges_update
    intent: Replace a value range's definition
    question: How do I overwrite an existing value range's full definition?
  - id: ranges_partial_update
    intent: Change fields on a value range
    question: Can I rename a value range without resending its headers?
  - id: ranges_destroy
    intent: Delete a value range
    question: How do I permanently delete a cube value range?
  - id: ranges_a1_retrieve
    intent: Get a value range with A1 headers
    question: Can I fetch a value range's headers as A1 notation?
  - id: ranges_dimensions_retrieve
    intent: Get a value range's row and column dimensions
    question: Can I see a value range's headers split into row and column dimensions?
  phrasing_ops: 8
  slug: cubesoftware-cube-value-range-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Currencies API from Cube — 13 operation(s) for currencies.
  name: Cube Currencies API
  phrasing_intents:
  - id: currencies_company_list
    intent: List a company's enabled currencies
    question: Which currencies has my company enabled for exchange rates?
  - id: currencies_company_bulk_update_update
    intent: Replace all of a company's currencies
    question: Can I set the full list of currencies for my company in one bulk call?
  - id: currencies_rates_list
    intent: List currency conversion rates
    question: What exchange rates are set for a given currency pair?
  - id: currencies_rates_create
    intent: Create a currency conversion rate
    question: How do I add a new exchange rate between two currencies?
  - id: currencies_rates_retrieve
    intent: Retrieve a currency conversion rate by ID
    question: How do I fetch a single currency conversion rate by its ID?
  - id: currencies_rates_update
    intent: Replace a currency conversion rate
    question: How do I overwrite an existing exchange rate with a new one?
  - id: currencies_rates_partial_update
    intent: Change fields on a currency rate
    question: Can I change just the rate on an existing currency conversion rate?
  - id: currencies_rates_destroy
    intent: Delete a currency conversion rate
    question: Can I remove an outdated currency exchange rate?
  phrasing_ops: 23
  slug: cubesoftware-currencies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Access the underlying Dashboards of Cube
  name: Cube Dashboard API
  phrasing_intents:
  - id: dashboard_list
    intent: List my dashboards
    question: Which dashboards exist in my company?
  - id: dashboard_create
    intent: Create a dashboard
    question: How do I add a new dashboard to Cube?
  - id: dashboard_embed_retrieve
    intent: Get an embed URL for a dashboard
    question: How do I get a link to embed a dashboard on my website?
  - id: dashboard_retrieve
    intent: Get a dashboard by ID
    question: What are the settings of a specific dashboard?
  - id: dashboard_partial_update
    intent: Update a dashboard's settings
    question: How do I change a dashboard's name or sharing scheme?
  - id: dashboard_destroy
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  - id: dashboard_default_partial_update
    intent: Set a dashboard as the default (deprecated)
    question: Is there an older endpoint that still sets the default dashboard?
  phrasing_ops: 7
  slug: cubesoftware-dashboard-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Cube often uses uploads as a way to load in transaction data for a given data table or connection. You can use the API to create new uploads, send files, and track the status of an upload.
  name: Cube Data Table Uploads API
  phrasing_intents:
  - id: data_tables_upload_retrieve
    intent: Get a data table upload
    question: What was the status of the file I uploaded to a data table?
  - id: data_tables_upload_create
    intent: Start an upload for a data table
    question: How do I kick off an upload to a data table?
  - id: data_tables_upload_update
    intent: Update a data table upload
    question: Can I change the status of an existing data table upload?
  - id: data_tables_upload_import_create
    intent: Start importing an uploaded data table
    question: How do I kick off the import of a data table upload?
  - id: data_tables_upload_part_create
    intent: Upload a part of a data table upload
    question: How do I upload a large data table in parts?
  phrasing_ops: 5
  slug: cubesoftware-data-table-uploads-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Data Tables are a generic way to organize the source dimensions, mappings, uploads, and imports from an outside source into Cube (e.g. ERP connections, imported flat files, spreadsheet updates, employ
  name: Cube Data Tables API
  phrasing_intents:
  - id: list
    intent: List a company's data tables
    question: What data tables does my company have?
  - id: retrieve_3
    intent: Get one data table
    question: How do I look up a single data table by ID?
  - id: data_tables_create
    intent: Update a data table's name or description
    question: How do I rename an existing data table?
  - id: data_tables_partial_update
    intent: Update a data table's settings
    question: How do I change the settings of an existing data table?
  - id: data_tables_dimensions_retrieve
    intent: List a data table's dimensions
    question: Which dimensions does a data table have?
  - id: data_tables_dimensions_create
    intent: Create or modify a data table's dimensions
    question: How do I add new dimensions to a data table?
  - id: data_tables_dimensions_mappings_rules_list
    intent: List a data table's auto mapping rules
    question: What auto mapping rules exist for a data table?
  - id: data_tables_dimensions_mappings_rules_create
    intent: Create or modify a data table's auto mapping rules
    question: How do I add a new auto mapping rule to a data table?
  phrasing_ops: 13
  slug: cubesoftware-data-tables-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: 'Dimensions store the organizational hierarchy for a company and outline how their data is structured. All companies have top level dimensions called Account, Scenario, Department, and Time. They also '
  name: Cube Dimensions API
  phrasing_intents:
  - id: DimensionList
    intent: List dimensions
    question: Which dimensions exist in my Cube?
  - id: DimensionCreate
    intent: Create a dimension
    question: How do I create a new dimension under a parent?
  - id: DimensionRetrieve
    intent: Get a dimension
    question: What are the details of one dimension?
  - id: DimensionUpdate
    intent: Update a dimension
    question: How do I change a dimension's formula or write protection?
  - id: dimensions_duplicate_create
    intent: Duplicate a scenario dimension
    question: How do I copy a scenario dimension?
  - id: dimensions_mappings_retrieve_2
    intent: Get a dimension's table mappings
    question: Which source data tables map to a dimension?
  - id: dimensions_options_retrieve
    intent: Get dimension change options
    question: What parents, write protection and rollup types can a dimension have?
  - id: dimensions_status_create
    intent: Enable or disable a dimension
    question: How do I disable a dimension?
  phrasing_ops: 22
  slug: cubesoftware-dimensions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Drilldown API from Cube — 1 operation(s) for drilldown.
  name: Cube Drilldown API
  phrasing_intents:
  - id: cube_drilldown_retrieve
    intent: Drill down into a cube value
    question: How do I see what makes up a budget total for a time period?
  phrasing_ops: 1
  slug: cubesoftware-drilldown-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The ERP API from Cube — 4 operation(s) for erp.
  name: Cube ERP API
  phrasing_intents:
  - id: data_tables_transaction_events_list
    intent: List transaction events for a data table
    question: What transactions happened in a data table over a period?
  - id: data_tables_transactions_uploads_download_retrieve
    intent: Queue a transaction export
    question: How do I export transaction data from a data table?
  - id: data_tables_transactions_uploads_complete_create
    intent: Complete a transaction file upload
    question: How do I finish uploading a transaction file so it gets imported?
  - id: data_tables_transactions_uploads_presign_create
    intent: Get a presigned URL to upload transaction files
    question: Can I upload a transaction file directly to S3 from my browser?
  phrasing_ops: 4
  slug: cubesoftware-erp-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: This endpoint can be used to track generic events completed by users.
  name: Cube Events API
  phrasing_intents:
  - id: user_event_create
    intent: Track a generic event completed by a user
    question: How do I record a generic event a user completed?
  phrasing_ops: 1
  slug: cubesoftware-events-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: 'Cube uses formulas to calculate values for a dimension, based on other dimensions. Examples: - Gross Margin = "Revenue" - "Cost of Goods Sold" - Net Income = "Gross Margin" - "Expense" You can use for'
  name: Cube Formulas API
  phrasing_intents:
  - id: dimensions_formulas_retrieve
    intent: List formulas for a dimension
    question: What formulas are defined on a particular dimension?
  - id: formulas_retrieve
    intent: List a user's formulas
    question: Which formulas does my user account have access to?
  - id: formulas_recalculate_create
    intent: Recalculate a formula
    question: How do I force a formula to recalculate?
  phrasing_ops: 3
  slug: cubesoftware-formulas-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Integrations API from Cube — 7 operation(s) for integrations.
  name: Cube Integrations API
  phrasing_intents:
  - id: company_integrations_list
    intent: List a company's integrations
    question: Which integrations are connected to my company?
  - id: company_integrations_create
    intent: Add an integration to a company
    question: How do I connect a new integration to my company?
  - id: company_integrations_retrieve
    intent: Get a company integration
    question: How do I look up one integration a company has?
  - id: company_integrations_partial_update
    intent: Update a company integration's settings
    question: Can I change the settings of an integration a company already has?
  - id: company_integrations_destroy
    intent: Remove an integration from a company
    question: How do I disconnect an integration from my company?
  - id: integrations_list
    intent: List all integrations
    question: What integrations are installed in my company?
  - id: integrations_retrieve
    intent: Get an integration
    question: How do I look up an integration by ID?
  - id: integrations_merge_link_complete_create
    intent: Complete a Merge link setup
    question: How do I finish a Merge link connection after the user signs in?
  phrasing_ops: 10
  slug: cubesoftware-integrations-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Invitations API from Cube — 3 operation(s) for invitations.
  name: Cube Invitations API
  phrasing_intents:
  - id: company_invitations_list
    intent: List a company's invitations
    question: Who has been invited to my company?
  - id: company_invitations_create
    intent: Invite someone to a company
    question: How do I invite a new person to my company?
  - id: company_invitations_retrieve
    intent: Get one company invitation
    question: Has a particular invitation been accepted?
  - id: company_invitations_update
    intent: Replace a company invitation
    question: Can I resend an invitation by replacing all its fields?
  - id: company_invitations_partial_update
    intent: Change fields on an invitation
    question: Can I change just the permission group on an invitation?
  - id: company_invitations_destroy
    intent: Delete a company invitation
    question: How do I stop someone from accepting an invitation?
  - id: company_invitations_resend_update
    intent: Resend an invitation
    question: How do I send an invitation email again?
  phrasing_ops: 7
  slug: cubesoftware-invitations-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Library API from Cube — 12 operation(s) for library.
  name: Cube Library API
  phrasing_intents:
  - id: folders_list
    intent: List library folders
    question: What folders exist in our company's library?
  - id: folders_create
    intent: Create a library folder
    question: How do I create a new folder in the library?
  - id: folders_retrieve
    intent: Get a library folder
    question: What are the details of a specific library folder?
  - id: folders_partial_update
    intent: Rename or move a library folder
    question: Can I rename an existing library folder?
  - id: folders_destroy
    intent: Delete a library folder
    question: How do I delete a folder from the library?
  - id: library_list
    intent: List library entries
    question: What is in our company's library, folders, templates and files?
  - id: library_items_list
    intent: List items in the content library
    question: What items are in our company's content library?
  - id: library_items_create
    intent: Add a file or URL to the library
    question: How do I add a spreadsheet file to the library?
  phrasing_ops: 25
  slug: cubesoftware-library-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Notifications API from Cube — 2 operation(s) for notifications.
  name: Cube Notifications API
  phrasing_intents:
  - id: notification_schedules_retrieve
    intent: Get a workflow's reminder schedule
    question: What task reminders are set up for a workflow?
  - id: notification_schedules_update
    intent: Replace a workflow's reminder schedule
    question: How do I change the reminders on a workflow?
  - id: notification_subscriptions_retrieve
    intent: List who watches a target
    question: Who is watching a workflow or connection?
  - id: notification_subscriptions_update
    intent: Replace a target's watchers
    question: How do I change who gets notified about a workflow?
  phrasing_ops: 4
  slug: cubesoftware-notifications-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Permissions API from Cube — 2 operation(s) for permissions.
  name: Cube Permissions API
  phrasing_intents:
  - id: permissions_list
    intent: List permissions
    question: Which permissions are available in the system?
  - id: permissions_retrieve
    intent: Get a permission by ID
    question: How do I look up one permission by its ID?
  phrasing_ops: 2
  slug: cubesoftware-permissions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The PlanModeSessions API from Cube — 1 operation(s) for planmodesessions.
  name: Cube PlanModeSessions API
  phrasing_intents:
  - id: agents_planner_plan_mode_sessions_list
    intent: List plan mode sessions
    question: Which plan mode sessions exist for my company?
  phrasing_ops: 1
  slug: cubesoftware-planmodesessions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Planning Table API from Cube — 4 operation(s) for planning table.
  name: Cube Planning Table API
  phrasing_intents:
  - id: tables_list
    intent: List planning tables
    question: Which planning tables exist in my company?
  - id: tables_create
    intent: Create a planning table
    question: How do I create a planning table with a column schema?
  - id: tables_retrieve
    intent: Get a planning table
    question: What columns and sharing scheme does a planning table have?
  - id: tables_partial_update
    intent: Update a planning table
    question: Can I rename a planning table or change its sharing scheme?
  - id: tables_destroy
    intent: Delete a planning table
    question: How do I delete a planning table?
  - id: tables_datasets_list
    intent: List a planning table's datasets
    question: What scenarios does a planning table have datasets for?
  - id: tables_datasets_update
    intent: Update a planning table's datasets
    question: How do I save new scenario data into a planning table?
  - id: tables_compute_calculated_columns_create
    intent: Preview calculated column values
    question: Can I see what calculated column values would be before saving a schema?
  phrasing_ops: 8
  slug: cubesoftware-planning-table-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Scenarios API from Cube — 1 operation(s) for scenarios.
  name: Cube Scenarios API
  phrasing_intents:
  - id: dimensions_scenarios_variance_analysis_create
    intent: Run a variance analysis across dimensions
    question: How do I compare actuals to budget across dimensions?
  phrasing_ops: 1
  slug: cubesoftware-scenarios-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Alternative hierarchies & grouping of dimensions in Cube
  name: Cube Tags API
  phrasing_intents:
  - id: TagList
    intent: List all tags in a company
    question: Which tags exist in my company?
  - id: TagCreate
    intent: Create a tag with members
    question: How do I create a tag that groups specific members?
  - id: TagRetrieve
    intent: Get a tag's details
    question: What members does a particular tag include?
  - id: TagUpdate
    intent: Update a tag's name and members
    question: Can I rename a tag or change which members it includes?
  - id: tags_recalculate_create
    intent: Recalculate a tag's formulas
    question: How do I refresh a tag's formulas after changing its members?
  phrasing_ops: 5
  slug: cubesoftware-tags-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Taskflow API from Cube — 11 operation(s) for taskflow.
  name: Cube Taskflow API
  phrasing_intents:
  - id: action_items_list
    intent: List my action items
    question: What action items have I created in Taskflow?
  - id: action_items_create
    intent: Create an action item
    question: How do I add a new action item to my list?
  - id: action_items_retrieve
    intent: Get an action item
    question: How do I see the details of one action item?
  - id: action_items_partial_update
    intent: Update an action item
    question: How do I mark an action item as completed?
  - id: action_items_destroy
    intent: Delete an action item
    question: How do I delete an action item I no longer need?
  - id: processes_list
    intent: List workflows
    question: Which workflows have I created or own?
  - id: processes_create
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: processes_retrieve
    intent: Get a workflow
    question: How do I view the details of one workflow?
  phrasing_ops: 21
  slug: cubesoftware-taskflow-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Team API from Cube — 1 operation(s) for team.
  name: Cube Team API
  phrasing_intents:
  - id: company_team_devices_list
    intent: List MFA devices for team members
    question: Which team members have two-factor devices confirmed?
  phrasing_ops: 1
  slug: cubesoftware-team-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: User endpoints allow for various functionality tied to users.
  name: Cube User API
  phrasing_intents:
  - id: user_retrieve
    intent: Get my user profile
    question: What user information is stored for me?
  - id: user_companies_retrieve
    intent: List the companies I belong to
    question: Which companies am I a member of?
  - id: user_company_settings_retrieve
    intent: Get my company's settings
    question: What settings are configured for my company?
  - id: user_company_settings_create
    intent: Update my company's settings
    question: How do I change a setting for the company I'm signed in to?
  - id: user_password_forgot_create
    intent: Start a forgot-password reset
    question: How do I reset my password if I forgot it?
  - id: user_settings_spreadsheets_retrieve
    intent: Get spreadsheet settings
    question: What row, column and filter defaults does the spreadsheet use?
  - id: user_settings_spreadsheets_update_create
    intent: Turn the Excel undo warning on or off
    question: How do I stop the Excel undo warning from showing?
  - id: user_user_companies_retrieve
    intent: List companies with my permissions
    question: Which companies do I have access to, and what permissions do I have?
  phrasing_ops: 8
  slug: cubesoftware-user-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The UserCompanies API from Cube — 3 operation(s) for usercompanies.
  name: Cube UserCompanies API
  phrasing_intents:
  - id: company_users_list
    intent: List users in a company
    question: Who are the users assigned to my company?
  - id: company_users_retrieve
    intent: Get a user company relationship
    question: What permission group does a specific user company have?
  - id: company_users_update
    intent: Replace a user company record
    question: How do I overwrite a user company record with all its fields?
  - id: company_users_partial_update
    intent: Change a user company's fields
    question: Can I change just a user company's permission group?
  - id: company_users_destroy
    intent: Deactivate a user company
    question: How do I stop a user from accessing my company's data?
  - id: company_users_me_retrieve
    intent: Get my user company record
    question: Which company and permission group do I have?
  phrasing_ops: 6
  slug: cubesoftware-usercompanies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Workflow API from Cube — 5 operation(s) for workflow.
  name: Cube Workflow API
  phrasing_intents:
  - id: company_workflow_executions_list
    intent: List workflow executions
    question: Which workflows are still processing or failed in my company?
  - id: company_workflow_executions_cancel_create
    intent: Cancel a running workflow
    question: How do I stop a workflow that is still processing?
  - id: company_workflow_executions_clear_create
    intent: Mark a workflow as deleted
    question: How do I clear a workflow so no one sees it anymore?
  - id: company_workflow_types_list
    intent: List registered workflow types
    question: What workflow types are registered for my company?
  - id: company_workflow_types_retrieve
    intent: Get a workflow type's shape
    question: What stages and labels does a registered workflow type have?
  phrasing_ops: 5
  slug: cubesoftware-workflow-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Chat Messages API from Cube Planning, Inc., for chat messages.
  name: Cube Planning, Inc. Chat Messages API
  phrasing_intents:
  - id: agents_chat_messages_retrieve
    intent: List chat messages in a session
    question: How do I see the chat messages from a session?
  - id: agents_chat_messages_create
    intent: Send a chat message in a session
    question: How do I send a new message to a session?
  - id: agents_chat_messages_retrieve_2
    intent: Get one chat message
    question: How do I read a single chat message by its ID?
  phrasing_ops: 3
  slug: cubesoftware-chat-messages-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Chat Sessions API from Cube Planning, Inc., for chat sessions.
  name: Cube Planning, Inc. Chat Sessions API
  phrasing_intents:
  - id: agents_chat_sessions_list
    intent: List my chat sessions
    question: What chat sessions have I had with the AI agent?
  - id: agents_chat_sessions_create
    intent: Create a chat session
    question: How do I start a new chat session with the agent?
  - id: agents_chat_sessions_retrieve
    intent: Get a chat session
    question: How do I see the details of one chat session?
  phrasing_ops: 3
  slug: cubesoftware-chat-sessions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Content Type API from Cube Planning, Inc., for content type.
  name: Cube Planning, Inc. Content Type API
  phrasing_intents:
  - id: content_types_list
    intent: List content types
    question: Which content types exist in my company's data model?
  - id: content_types_retrieve
    intent: Get a content type
    question: How do I look up one content type by id?
  phrasing_ops: 2
  slug: cubesoftware-content-type-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Permission Sets API from Cube Planning, Inc., for permission sets.
  name: Cube Planning, Inc. Permission Sets API
  phrasing_intents:
  - id: permissionsets_list
    intent: List permission sets
    question: Which permission sets are available in Cube?
  - id: permissionsets_retrieve
    intent: Get a permission set
    question: How do I look up one permission set by ID?
  phrasing_ops: 2
  slug: cubesoftware-permission-sets-api
artifact_total: 231
collections:
- collection_type: open
  name: Cube Agents API
  slug: open-cubesoftware-agents-api
- collection_type: open
  name: Cube Agents Attributes API
  slug: open-cubesoftware-attributes-api
- collection_type: open
  name: Cube Agents Audit Trail API
  slug: open-cubesoftware-audit-trail-api
- collection_type: open
  name: Cube Agents Auth API
  slug: open-cubesoftware-auth-api
- collection_type: open
  name: Cube Agents Authentication API
  slug: open-cubesoftware-authentication-api
- collection_type: open
  name: Cube Agents Canvases API
  slug: open-cubesoftware-canvases-api
- collection_type: open
  name: Cube Agents ChatMessages API
  slug: open-cubesoftware-chatmessages-api
- collection_type: open
  name: Cube Agents ChatSessions API
  slug: open-cubesoftware-chatsessions-api
- collection_type: open
  name: Cube Agents ChatSettings API
  slug: open-cubesoftware-chatsettings-api
- collection_type: open
  name: Cube Agents Comments API
  slug: open-cubesoftware-comments-api
- collection_type: open
  name: Cube Agents Companies API
  slug: open-cubesoftware-companies-api
- collection_type: open
  name: Cube Agents Company Groups API
  slug: open-cubesoftware-company-groups-api
- collection_type: open
  name: Cube Agents compliance API
  slug: open-cubesoftware-compliance-api
- collection_type: open
  name: Cube Agents Connections API
  slug: open-cubesoftware-connections-api
- collection_type: open
  name: Cube Agents ContentType API
  slug: open-cubesoftware-contenttype-api
- collection_type: open
  name: Agents cube API
  slug: open-cubesoftware-cube-api
- collection_type: open
  name: Cube Agents Cube Data API
  slug: open-cubesoftware-cube-data-api
- collection_type: open
  name: Cube Agents Cube Value Range API
  slug: open-cubesoftware-cube-value-range-api
- collection_type: open
  name: Cube Agents Currencies API
  slug: open-cubesoftware-currencies-api
- collection_type: open
  name: Cube Agents Dashboard API
  slug: open-cubesoftware-dashboard-api
- collection_type: open
  name: Cube Agents Data Table Uploads API
  slug: open-cubesoftware-data-table-uploads-api
- collection_type: open
  name: Cube Agents Data Tables API
  slug: open-cubesoftware-data-tables-api
- collection_type: open
  name: Cube Agents Dimensions API
  slug: open-cubesoftware-dimensions-api
- collection_type: open
  name: Cube Agents Drilldown API
  slug: open-cubesoftware-drilldown-api
- collection_type: open
  name: Cube Agents ERP API
  slug: open-cubesoftware-erp-api
- collection_type: open
  name: Cube Agents Events API
  slug: open-cubesoftware-events-api
- collection_type: open
  name: Cube Agents Formulas API
  slug: open-cubesoftware-formulas-api
- collection_type: open
  name: Cube Agents Integrations API
  slug: open-cubesoftware-integrations-api
- collection_type: open
  name: Cube Agents Invitations API
  slug: open-cubesoftware-invitations-api
- collection_type: open
  name: Cube Agents Library API
  slug: open-cubesoftware-library-api
- collection_type: open
  name: Cube Agents Notifications API
  slug: open-cubesoftware-notifications-api
- collection_type: open
  name: Cube Agents Permissions API
  slug: open-cubesoftware-permissions-api
- collection_type: open
  name: Cube Agents permissionsets API
  slug: open-cubesoftware-permissionsets-api
- collection_type: open
  name: Cube Agents PlanModeSessions API
  slug: open-cubesoftware-planmodesessions-api
- collection_type: open
  name: Cube Agents Planning Table API
  slug: open-cubesoftware-planning-table-api
- collection_type: open
  name: Cube Agents Scenarios API
  slug: open-cubesoftware-scenarios-api
- collection_type: open
  name: Cube Agents Tags API
  slug: open-cubesoftware-tags-api
- collection_type: open
  name: Cube Agents Taskflow API
  slug: open-cubesoftware-taskflow-api
- collection_type: open
  name: Cube Agents Team API
  slug: open-cubesoftware-team-api
- collection_type: open
  name: Cube Agents User API
  slug: open-cubesoftware-user-api
- collection_type: open
  name: Cube Agents UserCompanies API
  slug: open-cubesoftware-usercompanies-api
- collection_type: open
  name: Cube Agents Workflow API
  slug: open-cubesoftware-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/finops/cubesoftware-finops.yml
  title: ''
  type: FinOps
  url: finops/cubesoftware-finops.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/rules/cubesoftware-rules.yml
  title: ''
  type: Spectral
  url: rules/cubesoftware-rules.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/json-ld/cubesoftware-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cubesoftware-context.jsonld
- group: design
  href: https://artifacts.apis.io/cubesoftware/vocabulary/cubesoftware-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cubesoftware-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/hosts/cubesoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubesoftware-hosts.yml
- group: build
  href: https://artifacts.apis.io/cubesoftware/integrations/cubesoftware-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cubesoftware-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/vendors/cubesoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cubesoftware-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cubesoftware.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.cubesoftware.com/news
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/plans/cubesoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubesoftware-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/capabilities/cubesoftware-capability-edges.yml
  title: Cube Business Capability Map
  type: CapabilityMap
  url: capabilities/cubesoftware-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cubesoftware.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cubesoftware.com/developer-center
- group: docs
  title: ''
  type: Documentation
  url: https://help.cubesoftware.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://api.cubesoftware.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cubesoftware.com/developer-center
- group: operate
  title: ''
  type: Support
  url: https://help.cubesoftware.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.cubesoftware.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cubesoftware.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubesoftware.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cubesoftware.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://portal.cubesoftware.com/account/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubesoftware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubesoftware.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.cubesoftware.com/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cubesoftware.com/product-updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cubesoftware.com
- group: auth
  title: ''
  type: Compliance
  url: https://security.cubesoftware.com/
- group: auth
  href: https://artifacts.apis.io/cubesoftware/authentication/cubesoftware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubesoftware-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/scopes/cubesoftware-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cubesoftware-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/well-known/cubesoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubesoftware-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/mcp/cubesoftware-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cubesoftware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/llms/cubesoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cubesoftware-llms.txt
- group: other
  href: https://artifacts.apis.io/cubesoftware/overlays/cubesoftware-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubesoftware-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cubesoftware/conformance/cubesoftware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubesoftware-conformance.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/errors/cubesoftware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubesoftware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/lifecycle/cubesoftware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubesoftware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/conventions/cubesoftware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubesoftware-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/data-model/cubesoftware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubesoftware-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/agentic-access/cubesoftware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubesoftware-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/security/cubesoftware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cubesoftware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/security/cubesoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubesoftware-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/terms/cubesoftware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubesoftware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/privacy/cubesoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubesoftware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/compliance/cubesoftware-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cubesoftware-compliance.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/eligibility/cubesoftware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubesoftware-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/data-license/cubesoftware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cubesoftware-data-license.yml
created: '2026-07-17'
description: Cube is an AI-powered financial planning and analysis (FP&A) platform for finance teams. It connects a company's source systems and spreadsheets into a single financial data model, letting teams budget, forecast, run scenario and what-if analysis, and report from the comfort of Excel and Google Sheets. The Cube API (OAuth 2.0, 296 operations across data tables, dimensions, formulas, exports, and company administration) exposes the same functionality that powers Cube's universal spreadsheet add-ons and integrations, so teams can push and pull their financial data programmatically. Cube is SOC 2 Type II certified and GDPR-compliant, built on AWS.
finops:
- has_sources: true
  method: derived
  name: Cube Planning, Inc. Finops
  primary_unit: ''
  service_category: ''
  slug: cubesoftware-finops
  template: true
image: https://8159624.fs1.hubspotusercontent-na1.net/hubfs/8159624/Cube%20website%20-%202024/Logos/cube-logo-navy.svg
json_schemas:
- name: A1CubeValueRange
  property_count: 20
  slug: cubesoftware-a1-cube-value-range
- name: ActionItem
  property_count: 9
  slug: cubesoftware-action-item
- name: AgentCategory
  property_count: 5
  slug: cubesoftware-agent-category
- name: AttributeRequest
  property_count: 3
  slug: cubesoftware-attribute-request
- name: AttributeResponse
  property_count: 6
  slug: cubesoftware-attribute-response
- name: AuditLogEventType
  property_count: 3
  slug: cubesoftware-audit-log-event-type
- name: AuditTrailChange
  property_count: 9
  slug: cubesoftware-audit-trail-change
- name: AuthGroupPermissions
  property_count: 2
  slug: cubesoftware-auth-group-permissions
- name: AuthTokenView
  property_count: 2
  slug: cubesoftware-auth-token-view
- name: BusinessIntelligenceExport
  property_count: 6
  slug: cubesoftware-business-intelligence-export
- name: CanvasListSchema
  property_count: 10
  slug: cubesoftware-canvas-list-schema
- name: Canvas
  property_count: 12
  slug: cubesoftware-canvas
- name: ChatSession
  property_count: 8
  slug: cubesoftware-chat-session
- name: ChatSettings
  property_count: 3
  slug: cubesoftware-chat-settings
- name: Comment
  property_count: 12
  slug: cubesoftware-comment
- name: CompanyGroupOpenApiDoc_1
  property_count: 7
  slug: cubesoftware-company-group-open-api-doc-1
- name: CompanyGroup
  property_count: 15
  slug: cubesoftware-company-group
- name: CompanyIntegration
  property_count: 6
  slug: cubesoftware-company-integration
- name: Company
  property_count: 6
  slug: cubesoftware-company
- name: CompanySettings
  property_count: 6
  slug: cubesoftware-company-settings
- name: CompleteUpload
  property_count: 2
  slug: cubesoftware-complete-upload
- name: ConnectionImportSettingsResponse
  property_count: 6
  slug: cubesoftware-connection-import-settings-response
- name: Connection
  property_count: 7
  slug: cubesoftware-connection
- name: ContentType
  property_count: 3
  slug: cubesoftware-content-type
- name: ConversionRate
  property_count: 12
  slug: cubesoftware-conversion-rate
- name: CreateDashboard
  property_count: 12
  slug: cubesoftware-create-dashboard
- name: CreditUsageByUser
  property_count: 5
  slug: cubesoftware-credit-usage-by-user
- name: CreditUsageSummary
  property_count: 2
  slug: cubesoftware-credit-usage-summary
- name: CubeBatchUpdateRequest
  property_count: 4
  slug: cubesoftware-cube-batch-update-request
- name: CubeDataRequest
  property_count: 6
  slug: cubesoftware-cube-data-request
- name: CubeDrilldownResponse
  property_count: 7
  slug: cubesoftware-cube-drilldown-response
- name: CubeUpdateResponse
  property_count: 4
  slug: cubesoftware-cube-update-response
- name: CubeValueRangeListSchema
  property_count: 10
  slug: cubesoftware-cube-value-range-list-schema
- name: Currency
  property_count: 1
  slug: cubesoftware-currency
- name: CustomerEvent
  property_count: 7
  slug: cubesoftware-customer-event
- name: Dashboard
  property_count: 11
  slug: cubesoftware-dashboard
- name: data
  property_count: 2
  slug: cubesoftware-data
- name: DimensionExchangeRateTypeMapping
  property_count: 11
  slug: cubesoftware-dimension-exchange-rate-type-mapping
- name: DimensionFormula
  property_count: 6
  slug: cubesoftware-dimension-formula
- name: DimensionListApiDocAttributes_2
  property_count: 4
  slug: cubesoftware-dimension-list-api-doc-attributes-2
- name: DimensionList
  property_count: 23
  slug: cubesoftware-dimension-list
- name: DimensionMappingNested
  property_count: 7
  slug: cubesoftware-dimension-mapping-nested
- name: dimension_options_serializer
  property_count: 5
  slug: cubesoftware-dimension-options-serializer
- name: Dimension
  property_count: 15
  slug: cubesoftware-dimension
- name: EmbedTokenCreateResponse
  property_count: 1
  slug: cubesoftware-embed-token-create-response
- name: EmbedTokenExchangeRequest
  property_count: 1
  slug: cubesoftware-embed-token-exchange-request
- name: ExchangeRateType
  property_count: 6
  slug: cubesoftware-exchange-rate-type
- name: FileNode
  property_count: 7
  slug: cubesoftware-file-node
- name: Folder
  property_count: 11
  slug: cubesoftware-folder
- name: formula_recalc_message_serializer
  property_count: 1
  slug: cubesoftware-formula-recalc-message-serializer
- name: ImportDataRequest
  property_count: 4
  slug: cubesoftware-import-data-request
- name: Import
  property_count: 12
  slug: cubesoftware-import
- name: Integration
  property_count: 5
  slug: cubesoftware-integration
- name: LibraryItem
  property_count: 10
  slug: cubesoftware-library-item
- name: Matrix
  property_count: 4
  slug: cubesoftware-matrix
- name: MergeScenarioApi
  property_count: 2
  slug: cubesoftware-merge-scenario-api
- name: MetadataMessage
  property_count: 2
  slug: cubesoftware-metadata-message
- name: MfaDevice
  property_count: 4
  slug: cubesoftware-mfa-device
- name: NotificationScheduleReplaceRequest
  property_count: 1
  slug: cubesoftware-notification-schedule-replace-request
- name: NotificationScheduleResponse
  property_count: 2
  slug: cubesoftware-notification-schedule-response
- name: NotificationSubscriptionReplaceRequest
  property_count: 1
  slug: cubesoftware-notification-subscription-replace-request
- name: NotificationSubscriptionsReplaceResponse
  property_count: 4
  slug: cubesoftware-notification-subscriptions-replace-response
- name: NotificationSubscriptionsResponse
  property_count: 2
  slug: cubesoftware-notification-subscriptions-response
- name: OlapCubeChange
  property_count: 12
  slug: cubesoftware-olap-cube-change
- name: PaginatedAuditTrailGroupList
  property_count: 4
  slug: cubesoftware-paginated-audit-trail-group-list
- name: PaginatedAuditTrailListItemList
  property_count: 4
  slug: cubesoftware-paginated-audit-trail-list-item-list
- name: PaginatedCreditUsageByUserList
  property_count: 4
  slug: cubesoftware-paginated-credit-usage-by-user-list
- name: PatchedA1CubeValueRange
  property_count: 20
  slug: cubesoftware-patched-a1-cube-value-range
- name: PatchedActionItem
  property_count: 9
  slug: cubesoftware-patched-action-item
- name: PatchedCanvas
  property_count: 12
  slug: cubesoftware-patched-canvas
- name: PatchedChatSettings
  property_count: 3
  slug: cubesoftware-patched-chat-settings
- name: PatchedComment
  property_count: 12
  slug: cubesoftware-patched-comment
- name: PatchedCompanyGroupOpenApiDoc_2
  property_count: 7
  slug: cubesoftware-patched-company-group-open-api-doc-2
- name: PatchedCompanyIntegration
  property_count: 6
  slug: cubesoftware-patched-company-integration
- name: PatchedConversionRate
  property_count: 12
  slug: cubesoftware-patched-conversion-rate
- name: PatchedCubeDataRequest
  property_count: 6
  slug: cubesoftware-patched-cube-data-request
- name: PatchedCurrency
  property_count: 8
  slug: cubesoftware-patched-currency
- name: PatchedDashboard
  property_count: 11
  slug: cubesoftware-patched-dashboard
- name: PatchedFolder
  property_count: 11
  slug: cubesoftware-patched-folder
- name: PatchedLibraryItem
  property_count: 10
  slug: cubesoftware-patched-library-item
- name: PatchedPlanningTable
  property_count: 12
  slug: cubesoftware-patched-planning-table
- name: PatchedScheduledDataExport
  property_count: 4
  slug: cubesoftware-patched-scheduled-data-export
- name: PatchedSourceDataTable
  property_count: 13
  slug: cubesoftware-patched-source-data-table
- name: PatchedSubcubeAccessRule
  property_count: 9
  slug: cubesoftware-patched-subcube-access-rule
- name: PatchedTask
  property_count: 15
  slug: cubesoftware-patched-task
- name: PatchedTemplate
  property_count: 22
  slug: cubesoftware-patched-template
- name: PatchedUserCompany
  property_count: 11
  slug: cubesoftware-patched-user-company
- name: PatchedUserInvitationUpdateOpenApiDocAttributes_1
  property_count: 5
  slug: cubesoftware-patched-user-invitation-update-open-api-doc-attributes-1
- name: PatchedWidget
  property_count: 6
  slug: cubesoftware-patched-widget
- name: Permission
  property_count: 4
  slug: cubesoftware-permission
- name: PermissionSet
  property_count: 11
  slug: cubesoftware-permission-set
- name: PlanModeSessionList
  property_count: 8
  slug: cubesoftware-plan-mode-session-list
- name: PlanningTableCompute
  property_count: 2
  slug: cubesoftware-planning-table-compute
- name: PlanningTableDataset
  property_count: 10
  slug: cubesoftware-planning-table-dataset
- name: PlanningTable
  property_count: 12
  slug: cubesoftware-planning-table
- name: PresignUpload
  property_count: 2
  slug: cubesoftware-presign-upload
- name: Process
  property_count: 9
  slug: cubesoftware-process
- name: ResyncRequest
  property_count: 2
  slug: cubesoftware-resync-request
- name: RowColumnCubeValueRange
  property_count: 17
  slug: cubesoftware-row-column-cube-value-range
- name: ScheduleDataTableImportRequest
  property_count: 6
  slug: cubesoftware-schedule-data-table-import-request
- name: ScheduledDataExport
  property_count: 4
  slug: cubesoftware-scheduled-data-export
- name: ScheduledSourceDataTableImports
  property_count: 13
  slug: cubesoftware-scheduled-source-data-table-imports
- name: SimpleUserCompany
  property_count: 2
  slug: cubesoftware-simple-user-company
- name: SourceDataTable
  property_count: 13
  slug: cubesoftware-source-data-table
- name: SourceDataTableUpload
  property_count: 11
  slug: cubesoftware-source-data-table-upload
- name: SourceDimensionTree
  property_count: 22
  slug: cubesoftware-source-dimension-tree
- name: SubcubeAccessRule
  property_count: 9
  slug: cubesoftware-subcube-access-rule
- name: TagCreateRequest
  property_count: 3
  slug: cubesoftware-tag-create-request
- name: TagCreateResponse
  property_count: 5
  slug: cubesoftware-tag-create-response
- name: TagResponse
  property_count: 5
  slug: cubesoftware-tag-response
- name: TagUpdateRequest
  property_count: 2
  slug: cubesoftware-tag-update-request
- name: TagUpdateResponse
  property_count: 5
  slug: cubesoftware-tag-update-response
- name: TagsResponse
  property_count: 5
  slug: cubesoftware-tags-response
- name: Task
  property_count: 15
  slug: cubesoftware-task
- name: TeamMemberDevices
  property_count: 2
  slug: cubesoftware-team-member-devices
- name: Template
  property_count: 22
  slug: cubesoftware-template
- name: TransactionEvent
  property_count: 10
  slug: cubesoftware-transaction-event
- name: UploadPart
  property_count: 5
  slug: cubesoftware-upload-part
- name: UserCompany
  property_count: 4
  slug: cubesoftware-user-company
- name: UserCompanySettingsRequest
  property_count: 1
  slug: cubesoftware-user-company-settings-request
- name: UserCompanySettingsResponse
  property_count: 2
  slug: cubesoftware-user-company-settings-response
- name: UserCompanyViewResponse
  property_count: 2
  slug: cubesoftware-user-company-view-response
- name: UserEventResponseRequest
  property_count: 2
  slug: cubesoftware-user-event-response-request
- name: UserEventResponse
  property_count: 3
  slug: cubesoftware-user-event-response
- name: UserInvitation
  property_count: 12
  slug: cubesoftware-user-invitation
- name: UserInvitationUpdateOpenApiDocAttributes_1
  property_count: 5
  slug: cubesoftware-user-invitation-update-open-api-doc-attributes-1
- name: User
  property_count: 9
  slug: cubesoftware-user
- name: UserSpreadsheetSettingsResponse
  property_count: 2
  slug: cubesoftware-user-spreadsheet-settings-response
- name: WidgetBuilderRequest
  property_count: 2
  slug: cubesoftware-widget-builder-request
- name: WidgetRenderRequest
  property_count: 6
  slug: cubesoftware-widget-render-request
- name: Widget
  property_count: 6
  slug: cubesoftware-widget
- name: WorkflowExecution
  property_count: 17
  slug: cubesoftware-workflow-execution
- name: WorkflowExecutionV2
  property_count: 19
  slug: cubesoftware-workflow-execution-v2
- name: WorkflowTypeDetail
  property_count: 4
  slug: cubesoftware-workflow-type-detail
- name: WorkflowTypeListRow
  property_count: 5
  slug: cubesoftware-workflow-type-list-row
jsonld:
- class_count: 120
  name: Cubesoftware Context
  property_count: 211
  slug: cubesoftware-context
layout: provider
modified: '2026-09-16'
name: Cube Planning, Inc.
nav: Providers
network: true
overview: 'Cube Planning, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Cube Agents API, Cube Attributes API, Cube Audit Trail API, and 39 more. Tagged areas include Company, FP&A, Financial Planning, Finance, and Budgeting.


  The Cube Planning, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cube Planning, Inc.''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Cube Planning, Inc. Plans Pricing
  plan_count: 3
  slug: cubesoftware-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cube Planning, Inc. API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 13
  slug: cubesoftware-rules
scopes:
- name: Cube Planning, Inc. Scopes
  scope_count: 3
  slug: cubesoftware-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.22
  coverage:
    artifact_dirs: 48
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 72.5
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: derived
    skills: unknown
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
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cubesoftware/cubesoftware-2026-07-25T210859.png
security:
- kind: authentication
  name: Cube Planning, Inc. Authentication
  slug: cubesoftware-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cube Planning, Inc. Domain Security
  slug: cubesoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cube Planning, Inc. Trust Center
  slug: cubesoftware-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: export-cube-data
  slug: cubesoftware-export-cube-data
  url: https://artifacts.apis.io/cubesoftware/skills/cubesoftware-export-cube-data.md
- name: manage-cube-dimensions
  slug: cubesoftware-manage-dimensions
  url: https://artifacts.apis.io/cubesoftware/skills/cubesoftware-manage-dimensions.md
- name: upload-data-into-a-cube-data-table
  slug: cubesoftware-upload-to-data-table
  url: https://artifacts.apis.io/cubesoftware/skills/cubesoftware-upload-to-data-table.md
slug: cubesoftware
tags:
- Company
- FP&A
- Financial Planning
- Finance
- Budgeting
- Forecasting
- Analytics
- Spreadsheets
- Software-as-a-Service
website: https://cubesoftware.com
---
