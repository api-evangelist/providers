---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: About API from Mealie — 3 operation(s) for admin: about.'
  name: 'Mealie Admin: About API'
  phrasing_intents:
  - id: get_app_info_api_admin_about_get
    intent: Get general app information
    question: What version of the app is running?
  - id: get_app_statistics_api_admin_about_statistics_get
    intent: Get app statistics
    question: How many recipes and users does the app have?
  - id: check_app_config_api_admin_about_check_get
    intent: Check the app configuration
    question: Is the app configured correctly?
  phrasing_ops: 3
  slug: mealie-admin-about-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: AI Providers API from Mealie — 2 operation(s) for admin: ai providers.'
  name: 'Mealie Admin: AI Providers API'
  phrasing_intents:
  - id: create_ai_provider_api_admin_groups__group_id__ai_providers_providers_post
    intent: Add an AI provider to a group
    question: How do I add a custom AI provider to a Mealie group?
  - id: get_ai_provider_api_admin_groups__group_id__ai_providers_providers__provider_id__get
    intent: Get an AI provider in a group
    question: What model and base URL does an AI provider use?
  - id: update_ai_provider_api_admin_groups__group_id__ai_providers_providers__provider_id__put
    intent: Update an AI provider in a group
    question: Can I change the model or API key of an existing AI provider?
  - id: delete_ai_provider_api_admin_groups__group_id__ai_providers_providers__provider_id__delete
    intent: Delete an AI provider from a group
    question: How do I remove an AI provider from a group?
  phrasing_ops: 4
  slug: mealie-admin-ai-providers-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Backups API from Mealie — 4 operation(s) for admin: backups.'
  name: 'Mealie Admin: Backups API'
  phrasing_intents:
  - id: get_all_api_admin_backups_get
    intent: List backup files
    question: Which backup files are available to restore?
  - id: create_one_api_admin_backups_post
    intent: Create a backup
    question: How do I back up my Mealie data?
  - id: get_one_api_admin_backups__file_name__get
    intent: Get a backup download link
    question: How do I download a specific backup file?
  - id: delete_one_api_admin_backups__file_name__delete
    intent: Delete a backup file
    question: How do I delete an old backup file?
  - id: upload_one_api_admin_backups_upload_post
    intent: Upload a backup archive
    question: How do I upload a .zip archive to import later?
  - id: import_one_api_admin_backups__file_name__restore_post
    intent: Restore from a backup
    question: How do I restore my data from a saved backup?
  phrasing_ops: 6
  slug: mealie-admin-backups-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Debug API from Mealie — 1 operation(s) for admin: debug.'
  name: 'Mealie Admin: Debug API'
  phrasing_intents:
  - id: debug_openai_api_admin_debug_openai__provider_id__post
    intent: Debug an OpenAI provider
    question: Can I debug the OpenAI provider settings for a recipe?
  phrasing_ops: 1
  slug: mealie-admin-debug-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Email API from Mealie — 1 operation(s) for admin: email.'
  name: 'Mealie Admin: Email API'
  phrasing_intents:
  - id: check_email_config_api_admin_email_get
    intent: Get the email configuration
    question: Is email configured in my Mealie instance?
  - id: send_test_email_api_admin_email_post
    intent: Send a test email
    question: How do I test that email is working in Mealie?
  phrasing_ops: 2
  slug: mealie-admin-email-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Maintenance API from Mealie — 5 operation(s) for admin: maintenance.'
  name: 'Mealie Admin: Maintenance API'
  phrasing_intents:
  - id: get_maintenance_summary_api_admin_maintenance_get
    intent: Get the maintenance summary
    question: What maintenance tasks are pending in Mealie?
  - id: get_storage_details_api_admin_maintenance_storage_get
    intent: Get storage usage details
    question: How much storage is used and available?
  - id: clean_images_api_admin_maintenance_clean_images_post
    intent: Purge non-webp images from storage
    question: Can I remove all images that aren't webp files?
  - id: clean_temp_api_admin_maintenance_clean_temp_post
    intent: Clean the temporary file directory
    question: How do I clear the temp directory?
  - id: clean_recipe_folders_api_admin_maintenance_clean_recipe_folders_post
    intent: Delete recipe folders with invalid names
    question: How do I remove recipe folders that aren't valid UUIDs?
  phrasing_ops: 5
  slug: mealie-admin-maintenance-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Manage Groups API from Mealie — 2 operation(s) for admin: manage groups.'
  name: 'Mealie Admin: Manage Groups API'
  phrasing_intents:
  - id: get_all_api_admin_groups_get
    intent: List user groups
    question: Which user groups exist in my Mealie instance?
  - id: create_one_api_admin_groups_post
    intent: Create an admin group
    question: How do I add a new admin group to control Mealie permissions?
  - id: get_one_api_admin_groups__item_id__get
    intent: Get a user group
    question: What are the settings of one user group?
  - id: update_one_api_admin_groups__item_id__put
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: delete_one_api_admin_groups__item_id__delete
    intent: Delete a user group
    question: How do I remove a user group?
  phrasing_ops: 5
  slug: mealie-admin-manage-groups-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Manage Households API from Mealie — 2 operation(s) for admin: manage households.'
  name: 'Mealie Admin: Manage Households API'
  phrasing_intents:
  - id: get_all_api_admin_households_get
    intent: List meal plan households
    question: Which households exist in my meal plan setup?
  - id: create_one_api_admin_households_post
    intent: Create a meal plan household
    question: How do I create a new household for meal planning?
  - id: get_one_api_admin_households__item_id__get
    intent: Get a meal plan household
    question: What are the settings of one household?
  - id: update_one_api_admin_households__item_id__put
    intent: Update a meal plan household
    question: How do I rename an existing household?
  - id: delete_one_api_admin_households__item_id__delete
    intent: Delete a meal plan household
    question: How do I delete a household?
  phrasing_ops: 5
  slug: mealie-admin-manage-households-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Admin: Manage Users API from Mealie — 4 operation(s) for admin: manage users.'
  name: 'Mealie Admin: Manage Users API'
  phrasing_intents:
  - id: get_all_api_admin_users_get
    intent: List admin users
    question: Who are the admin users in my Mealie instance?
  - id: create_one_api_admin_users_post
    intent: Create an admin user
    question: How do I add a new admin user with a password?
  - id: unlock_users_api_admin_users_unlock_post
    intent: Unlock admin users
    question: How do I unlock admin users who are locked out?
  - id: get_one_api_admin_users__item_id__get
    intent: Get an admin user
    question: What are the details of one admin user?
  - id: update_one_api_admin_users__item_id__put
    intent: Update an admin user
    question: How do I change an admin user's email or group?
  - id: delete_one_api_admin_users__item_id__delete
    intent: Delete an admin user
    question: How do I remove an admin user?
  - id: generate_token_api_admin_users_password_reset_token_post
    intent: Generate a password reset token
    question: How do I generate a password reset token for a user?
  phrasing_ops: 7
  slug: mealie-admin-manage-users-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The App: About API from Mealie — 3 operation(s) for app: about.'
  name: 'Mealie App: About API'
  phrasing_intents:
  - id: get_app_info_api_app_about_get
    intent: Get general app information
    question: What version and build info does the Mealie app report?
  - id: get_startup_info_api_app_about_startup_info_get
    intent: Get helpful startup information
    question: What startup information does the app return when it starts?
  - id: get_app_theme_api_app_about_theme_get
    intent: Get the current theme settings
    question: What theme settings is the app using?
  phrasing_ops: 3
  slug: mealie-app-about-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Categories API from Mealie — 2 operation(s) for explore: categories.'
  name: 'Mealie Explore: Categories API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__organizers_categories_get
    intent: List categories in a recipe group
    question: What categories are in a recipe group?
  - id: get_one_api_explore_groups__group_slug__organizers_categories__item_id__get
    intent: Get one category in a recipe group
    question: Can I fetch a single category by its ID?
  phrasing_ops: 2
  slug: mealie-explore-categories-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Cookbooks API from Mealie — 2 operation(s) for explore: cookbooks.'
  name: 'Mealie Explore: Cookbooks API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__cookbooks_get
    intent: List cookbooks in a group
    question: What cookbooks are in a meal plan group?
  - id: get_one_api_explore_groups__group_slug__cookbooks__item_id__get
    intent: Get one cookbook
    question: How do I view a single cookbook?
  phrasing_ops: 2
  slug: mealie-explore-cookbooks-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Foods API from Mealie — 2 operation(s) for explore: foods.'
  name: 'Mealie Explore: Foods API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__foods_get
    intent: List foods in a food group
    question: What ingredients are in a food group?
  - id: get_one_api_explore_groups__group_slug__foods__item_id__get
    intent: Get a food in a food group
    question: How do I look up one ingredient in a food group?
  phrasing_ops: 2
  slug: mealie-explore-foods-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Households API from Mealie — 2 operation(s) for explore: households.'
  name: 'Mealie Explore: Households API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__households_get
    intent: List households in a group
    question: Which households belong to a meal planning group?
  - id: get_household_api_explore_groups__group_slug__households__household_slug__get
    intent: Get a household
    question: What details are stored for one household?
  phrasing_ops: 2
  slug: mealie-explore-households-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Recipes API from Mealie — 3 operation(s) for explore: recipes.'
  name: 'Mealie Explore: Recipes API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__recipes_get
    intent: List recipes in a group
    question: Which recipes are in my meal plan group?
  - id: suggest_recipes_api_explore_groups__group_slug__recipes_suggestions_get
    intent: Suggest recipes from ingredients on hand
    question: What recipes can I make with the ingredients I already have?
  - id: get_recipe_api_explore_groups__group_slug__recipes__recipe_slug__get
    intent: Get a recipe
    question: How do I view one recipe in a group?
  phrasing_ops: 3
  slug: mealie-explore-recipes-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Tags API from Mealie — 2 operation(s) for explore: tags.'
  name: 'Mealie Explore: Tags API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__organizers_tags_get
    intent: List organizer tags in a group
    question: What tags are used to organize recipes in a group?
  - id: get_one_api_explore_groups__group_slug__organizers_tags__item_id__get
    intent: Get one organizer tag
    question: How do I look up a single organizer tag by ID?
  phrasing_ops: 2
  slug: mealie-explore-tags-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Explore: Tools API from Mealie — 2 operation(s) for explore: tools.'
  name: 'Mealie Explore: Tools API'
  phrasing_intents:
  - id: get_all_api_explore_groups__group_slug__organizers_tools_get
    intent: List organizer tools in a group
    question: What tools are available to organizers in a group?
  - id: get_one_api_explore_groups__group_slug__organizers_tools__item_id__get
    intent: Get one organizer tool
    question: How do I look up a single organizer tool by ID?
  phrasing_ops: 2
  slug: mealie-explore-tools-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: AI Provider Settings API from Mealie — 1 operation(s) for groups: ai provider settings.'
  name: 'Mealie Groups: AI Provider Settings API'
  phrasing_intents:
  - id: get_ai_provider_settings_api_groups_ai_providers_settings_get
    intent: Get the group's AI provider settings
    question: Which AI, audio and image providers does my group use?
  - id: update_ai_provider_settings_api_groups_ai_providers_settings_put
    intent: Update the group's AI provider settings
    question: How do I change the default AI provider for my group?
  phrasing_ops: 2
  slug: mealie-groups-ai-provider-settings-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: AI Providers API from Mealie — 2 operation(s) for groups: ai providers.'
  name: 'Mealie Groups: AI Providers API'
  phrasing_intents:
  - id: create_ai_provider_api_groups_ai_providers_providers_post
    intent: Add an AI provider for recipe generation
    question: How do I connect my own AI model to Mealie for recipe generation?
  - id: get_ai_provider_api_groups_ai_providers_providers__provider_id__get
    intent: Get an AI provider
    question: What model and base URL does a specific AI provider use?
  - id: update_ai_provider_api_groups_ai_providers_providers__provider_id__put
    intent: Update an AI provider
    question: How do I change the model or API key of an existing AI provider?
  - id: delete_ai_provider_api_groups_ai_providers_providers__provider_id__delete
    intent: Delete an AI provider
    question: How do I remove an AI provider I no longer use?
  phrasing_ops: 4
  slug: mealie-groups-ai-providers-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Households API from Mealie — 2 operation(s) for groups: households.'
  name: 'Mealie Groups: Households API'
  phrasing_intents:
  - id: get_all_households_api_groups_households_get
    intent: List all meal plan households
    question: Which households exist in my meal plan setup?
  - id: get_one_household_api_groups_households__household_slug__get
    intent: Get a meal plan household
    question: How do I look up one meal plan household by its slug?
  phrasing_ops: 2
  slug: mealie-groups-households-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Migrations API from Mealie — 1 operation(s) for groups: migrations.'
  name: 'Mealie Groups: Migrations API'
  phrasing_intents:
  - id: start_data_migration_api_groups_migrations_post
    intent: Start a group data migration
    question: How do I migrate data from one group to another?
  phrasing_ops: 1
  slug: mealie-groups-migrations-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Multi Purpose Labels API from Mealie — 2 operation(s) for groups: multi purpose labels.'
  name: 'Mealie Groups: Multi Purpose Labels API'
  phrasing_intents:
  - id: get_all_api_groups_labels_get
    intent: List group labels
    question: What labels are defined for my recipe groups?
  - id: create_one_api_groups_labels_post
    intent: Create a group label
    question: How do I create a new label for my recipe groups?
  - id: get_one_api_groups_labels__item_id__get
    intent: Get a group label
    question: What name and color does one group label have?
  - id: update_one_api_groups_labels__item_id__put
    intent: Update a group label
    question: How do I rename an existing group label?
  - id: delete_one_api_groups_labels__item_id__delete
    intent: Delete a group label
    question: How do I delete a group label I no longer use?
  phrasing_ops: 5
  slug: mealie-groups-multi-purpose-labels-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Reports API from Mealie — 2 operation(s) for groups: reports.'
  name: 'Mealie Groups: Reports API'
  phrasing_intents:
  - id: get_all_api_groups_reports_get
    intent: List group reports
    question: What reports have been generated for my group?
  - id: get_one_api_groups_reports__item_id__get
    intent: Get a group report
    question: How do I view one group report?
  - id: delete_one_api_groups_reports__item_id__delete
    intent: Delete a group report
    question: How do I delete a group report?
  phrasing_ops: 3
  slug: mealie-groups-reports-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Seeders API from Mealie — 3 operation(s) for groups: seeders.'
  name: 'Mealie Groups: Seeders API'
  phrasing_intents:
  - id: seed_foods_api_groups_seeders_foods_post
    intent: Seed the food list
    question: How do I load the default food list into a group?
  - id: seed_labels_api_groups_seeders_labels_post
    intent: Seed the label list
    question: How do I load the default label list into a group?
  - id: seed_units_api_groups_seeders_units_post
    intent: Seed the unit list
    question: How do I load the default unit list into a group?
  phrasing_ops: 3
  slug: mealie-groups-seeders-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Groups: Self Service API from Mealie — 5 operation(s) for groups: self service.'
  name: 'Mealie Groups: Self Service API'
  phrasing_intents:
  - id: get_logged_in_user_group_api_groups_self_get
    intent: Get my group
    question: Which group am I a member of?
  - id: get_group_members_api_groups_members_get
    intent: List group members
    question: Who are the other members of my group?
  - id: get_group_member_api_groups_members__username_or_id__get
    intent: Get a group member
    question: How do I look up one group member by username?
  - id: get_group_preferences_api_groups_preferences_get
    intent: Get group preferences
    question: What preferences are set for my group?
  - id: update_group_preferences_api_groups_preferences_put
    intent: Update group preferences
    question: How do I make my group private?
  - id: get_storage_api_groups_storage_get
    intent: Get group storage usage
    question: How much storage is my group using?
  phrasing_ops: 6
  slug: mealie-groups-self-service-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Cookbooks API from Mealie — 2 operation(s) for households: cookbooks.'
  name: 'Mealie Households: Cookbooks API'
  phrasing_intents:
  - id: get_all_api_households_cookbooks_get
    intent: List cookbook collections
    question: Which cookbook collections exist in my household?
  - id: create_one_api_households_cookbooks_post
    intent: Create a cookbook collection
    question: How do I create a new cookbook collection?
  - id: update_many_api_households_cookbooks_put
    intent: Update many cookbook collections
    question: Can I change several cookbook collections in one request?
  - id: get_one_api_households_cookbooks__item_id__get
    intent: Get a cookbook collection
    question: What are the details of one cookbook collection?
  - id: update_one_api_households_cookbooks__item_id__put
    intent: Update a cookbook collection
    question: How do I rename or reposition a cookbook collection?
  - id: delete_one_api_households_cookbooks__item_id__delete
    intent: Delete a cookbook collection
    question: How do I delete a cookbook collection?
  phrasing_ops: 6
  slug: mealie-households-cookbooks-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Event Notifications API from Mealie — 3 operation(s) for households: event notifications.'
  name: 'Mealie Households: Event Notifications API'
  phrasing_intents:
  - id: get_all_api_households_events_notifications_get
    intent: List event notification settings
    question: Which event notifications are configured for my household?
  - id: create_one_api_households_events_notifications_post
    intent: Create an event notification setting
    question: How do I get a household event sent to a notification app?
  - id: get_one_api_households_events_notifications__item_id__get
    intent: Get an event notification setting
    question: What URL and options does one event notification setting use?
  - id: update_one_api_households_events_notifications__item_id__put
    intent: Update an event notification setting
    question: How do I change the URL a household event notification goes to?
  - id: delete_one_api_households_events_notifications__item_id__delete
    intent: Delete an event notification setting
    question: How do I stop a household event from being notified?
  - id: test_notification_api_households_events_notifications__item_id__test_post
    intent: Test an event notification setting
    question: Can I send a test notification to check my event notification URL?
  phrasing_ops: 6
  slug: mealie-households-event-notifications-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Invitations API from Mealie — 2 operation(s) for households: invitations.'
  name: 'Mealie Households: Invitations API'
  phrasing_intents:
  - id: get_invite_tokens_api_households_invitations_get
    intent: List household invite tokens
    question: Which invite tokens exist for my household?
  - id: create_invite_token_api_households_invitations_post
    intent: Create a household invite token
    question: How do I generate a new link to invite someone to my household?
  - id: email_invitation_api_households_invitations_email_post
    intent: Email an invitation to a household
    question: How do I send an invite to a household by email?
  phrasing_ops: 3
  slug: mealie-households-invitations-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Mealplan Rules API from Mealie — 2 operation(s) for households: mealplan rules.'
  name: 'Mealie Households: Mealplan Rules API'
  phrasing_intents:
  - id: get_all_api_households_mealplans_rules_get
    intent: List meal plan rules
    question: Which days are blocked out for meal planning?
  - id: create_one_api_households_mealplans_rules_post
    intent: Add a meal plan rule
    question: How do I block a day from meal planning?
  - id: get_one_api_households_mealplans_rules__item_id__get
    intent: Get a meal plan rule
    question: What does one meal plan rule contain?
  - id: update_one_api_households_mealplans_rules__item_id__put
    intent: Update a meal plan rule
    question: Can I change the day or type of an existing meal plan rule?
  - id: delete_one_api_households_mealplans_rules__item_id__delete
    intent: Delete a meal plan rule
    question: How do I remove a meal plan rule?
  phrasing_ops: 5
  slug: mealie-households-mealplan-rules-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Mealplans API from Mealie — 4 operation(s) for households: mealplans.'
  name: 'Mealie Households: Mealplans API'
  phrasing_intents:
  - id: get_all_api_households_mealplans_get
    intent: List meal plan entries
    question: What meals are planned for a date range?
  - id: create_one_api_households_mealplans_post
    intent: Add a meal plan entry
    question: How do I add a recipe to the meal plan for a date?
  - id: get_todays_meals_api_households_mealplans_today_get
    intent: Get today's meal plan
    question: What is planned for dinner tonight?
  - id: create_random_meal_api_households_mealplans_random_post
    intent: Get a random meal for a date
    question: Can the meal plan suggest a random recipe for a day?
  - id: get_one_api_households_mealplans__item_id__get
    intent: Get a meal plan entry
    question: What recipe is planned for a specific meal plan entry?
  - id: update_one_api_households_mealplans__item_id__put
    intent: Update a meal plan entry
    question: How do I change the recipe on a meal plan entry?
  - id: delete_one_api_households_mealplans__item_id__delete
    intent: Delete a meal plan entry
    question: How do I remove a meal from the meal plan?
  phrasing_ops: 7
  slug: mealie-households-mealplans-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Recipe Actions API from Mealie — 3 operation(s) for households: recipe actions.'
  name: 'Mealie Households: Recipe Actions API'
  phrasing_intents:
  - id: get_all_api_households_recipe_actions_get
    intent: List recipe actions
    question: What recipe actions are set up in my household?
  - id: create_one_api_households_recipe_actions_post
    intent: Add a recipe action
    question: How do I add a new recipe action to my household?
  - id: get_one_api_households_recipe_actions__item_id__get
    intent: Get a recipe action
    question: What type and URL does a specific recipe action have?
  - id: update_one_api_households_recipe_actions__item_id__put
    intent: Update a recipe action
    question: How do I change the URL of an existing recipe action?
  - id: delete_one_api_households_recipe_actions__item_id__delete
    intent: Delete a recipe action
    question: How do I remove a recipe action I no longer use?
  - id: trigger_action_api_households_recipe_actions__item_id__trigger__recipe_slug__post
    intent: Trigger a recipe action
    question: How do I run a recipe action for a specific recipe?
  phrasing_ops: 6
  slug: mealie-households-recipe-actions-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Self Service API from Mealie — 6 operation(s) for households: self service.'
  name: 'Mealie Households: Self Service API'
  phrasing_intents:
  - id: get_logged_in_user_household_api_households_self_get
    intent: Get my household
    question: Which household am I logged in to?
  - id: get_household_recipe_api_households_self_recipes__recipe_slug__get
    intent: Get a household recipe
    question: How do I view one recipe in my household?
  - id: get_household_members_api_households_members_get
    intent: List household members
    question: Who are the members of my household?
  - id: get_household_preferences_api_households_preferences_get
    intent: Get household preferences
    question: What preferences are set for my household?
  - id: update_household_preferences_api_households_preferences_put
    intent: Update household preferences
    question: How do I make recipes public or private for my household?
  - id: set_member_permissions_api_households_permissions_put
    intent: Set a household member's permissions
    question: How do I make someone a household manager?
  - id: get_statistics_api_households_statistics_get
    intent: Get household statistics
    question: How many recipes and members does my household have?
  phrasing_ops: 7
  slug: mealie-households-self-service-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Shopping List Items API from Mealie — 3 operation(s) for households: shopping list items.'
  name: 'Mealie Households: Shopping List Items API'
  phrasing_intents:
  - id: get_all_api_households_shopping_items_get
    intent: List shopping list items
    question: What items are on my household shopping list?
  - id: create_one_api_households_shopping_items_post
    intent: Add an item to a shopping list
    question: How do I add an item to a shopping list?
  - id: update_many_api_households_shopping_items_put
    intent: Update many shopping list items at once
    question: Can I check off several shopping list items in one request?
  - id: delete_many_api_households_shopping_items_delete
    intent: Remove several shopping list items
    question: Can I delete several items from a shopping list at once?
  - id: create_many_api_households_shopping_items_create_bulk_post
    intent: Add many items to a shopping list
    question: Can I add a batch of items to a shopping list in one call?
  - id: get_one_api_households_shopping_items__item_id__get
    intent: Get a shopping list item
    question: What quantity and unit does a shopping list item have?
  - id: update_one_api_households_shopping_items__item_id__put
    intent: Update a shopping list item
    question: How do I change the quantity of one item on the shopping list?
  - id: delete_one_api_households_shopping_items__item_id__delete
    intent: Remove a shopping list item
    question: How do I cross one item off the shopping list?
  phrasing_ops: 8
  slug: mealie-households-shopping-list-items-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Shopping Lists API from Mealie — 6 operation(s) for households: shopping lists.'
  name: 'Mealie Households: Shopping Lists API'
  phrasing_intents:
  - id: get_all_api_households_shopping_lists_get
    intent: List shopping lists
    question: What shopping lists exist in my household?
  - id: create_one_api_households_shopping_lists_post
    intent: Create a shopping list
    question: How do I create a new shopping list?
  - id: get_one_api_households_shopping_lists__item_id__get
    intent: Get a shopping list
    question: What items are on a particular shopping list?
  - id: update_one_api_households_shopping_lists__item_id__put
    intent: Update a shopping list
    question: How do I rename a shopping list?
  - id: delete_one_api_households_shopping_lists__item_id__delete
    intent: Delete a shopping list
    question: How do I delete a shopping list?
  - id: update_label_settings_api_households_shopping_lists__item_id__label_settings_put
    intent: Update label settings on a shopping list
    question: Can I change how labels appear on a shopping list?
  - id: add_recipe_ingredients_to_list_api_households_shopping_lists__item_id__recipe_post
    intent: Add all ingredients of a recipe to a list
    question: How do I add every ingredient of a recipe to a shopping list?
  - id: add_single_recipe_ingredients_to_list_api_households_shopping_lists__item_id__recipe__recipe_id__post
    intent: Add one recipe's ingredients to a list
    question: Can I add just one recipe's ingredients to a shopping list?
  phrasing_ops: 9
  slug: mealie-households-shopping-lists-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Households: Webhooks API from Mealie — 4 operation(s) for households: webhooks.'
  name: 'Mealie Households: Webhooks API'
  phrasing_intents:
  - id: get_all_api_households_webhooks_get
    intent: List scheduled household webhooks
    question: Which webhooks are scheduled for my household?
  - id: create_one_api_households_webhooks_post
    intent: Schedule a household webhook
    question: How do I send a webhook to my household every time a recipe is updated?
  - id: rerun_webhooks_api_households_webhooks_rerun_post
    intent: Rerun today's scheduled household webhooks
    question: Can I resend all household webhooks that were scheduled for today?
  - id: get_one_api_households_webhooks__item_id__get
    intent: Get a household webhook
    question: What URL and schedule does a specific household webhook have?
  - id: update_one_api_households_webhooks__item_id__put
    intent: Update a household webhook
    question: How do I change the URL a household webhook posts to?
  - id: delete_one_api_households_webhooks__item_id__delete
    intent: Delete a household webhook
    question: How do I stop a household webhook from firing?
  - id: test_one_api_households_webhooks__item_id__test_post
    intent: Test a household webhook
    question: Can I send a test payload to a household webhook before it goes live?
  phrasing_ops: 7
  slug: mealie-households-webhooks-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Organizer: Categories API from Mealie — 5 operation(s) for organizer: categories.'
  name: 'Mealie Organizer: Categories API'
  phrasing_intents:
  - id: get_all_api_organizers_categories_get
    intent: List recipe categories
    question: What recipe categories are set up in my Mealie instance?
  - id: create_one_api_organizers_categories_post
    intent: Create a recipe category
    question: How do I add a new category to group recipes?
  - id: get_all_empty_api_organizers_categories_empty_get
    intent: List categories with no recipes
    question: Which categories are empty of recipes?
  - id: merge_categories_api_organizers_categories_merge_post
    intent: Merge two recipe categories
    question: Can I combine two categories into one?
  - id: get_one_api_organizers_categories__item_id__get
    intent: List recipes in a category
    question: Which recipes belong to a particular category?
  - id: update_one_api_organizers_categories__item_id__put
    intent: Rename a recipe category
    question: How do I rename an existing recipe category?
  - id: delete_one_api_organizers_categories__item_id__delete
    intent: Delete a recipe category
    question: How do I remove a category I no longer use?
  - id: get_one_by_slug_api_organizers_categories_slug__category_slug__get
    intent: Look up a category by slug
    question: Can I fetch a category using its slug?
  phrasing_ops: 8
  slug: mealie-organizer-categories-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Organizer: Tags API from Mealie — 5 operation(s) for organizer: tags.'
  name: 'Mealie Organizer: Tags API'
  phrasing_intents:
  - id: get_all_api_organizers_tags_get
    intent: List recipe tags
    question: What tags are available for organizing my recipes?
  - id: create_one_api_organizers_tags_post
    intent: Create a recipe tag
    question: How do I create a new tag for my recipes?
  - id: get_empty_tags_api_organizers_tags_empty_get
    intent: List tags not used on recipes
    question: Which tags are still unused on any recipe?
  - id: merge_tags_api_organizers_tags_merge_post
    intent: Merge two recipe tags
    question: How do I combine two tags into one?
  - id: get_one_api_organizers_tags__item_id__get
    intent: List recipes in a tag
    question: Which recipes are in a particular tag?
  - id: update_one_api_organizers_tags__item_id__put
    intent: Rename a recipe tag
    question: How do I rename an existing recipe tag?
  - id: delete_recipe_tag_api_organizers_tags__item_id__delete
    intent: Delete a recipe tag
    question: How do I remove a recipe tag?
  - id: get_one_by_slug_api_organizers_tags_slug__tag_slug__get
    intent: Look up a recipe tag by slug
    question: How do I find a recipe tag when I only know its slug?
  phrasing_ops: 8
  slug: mealie-organizer-tags-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Organizer: Tools API from Mealie — 3 operation(s) for organizer: tools.'
  name: 'Mealie Organizer: Tools API'
  phrasing_intents:
  - id: get_all_api_organizers_tools_get
    intent: List organizer tools
    question: Which tools are available to organize my household?
  - id: create_one_api_organizers_tools_post
    intent: Create an organizer tool
    question: How do I add a new tool for organizing recipes?
  - id: get_one_api_organizers_tools__item_id__get
    intent: Get an organizer tool
    question: What is configured on a specific organizer tool?
  - id: update_one_api_organizers_tools__item_id__put
    intent: Update an organizer tool
    question: How do I rename an existing organizer tool?
  - id: delete_one_api_organizers_tools__item_id__delete
    intent: Delete a shopping tool
    question: Can I delete a custom tool from the shopping tools list?
  - id: get_one_by_slug_api_organizers_tools_slug__tool_slug__get
    intent: Get an organizer tool by slug
    question: Can I look up an organizer tool by its slug?
  phrasing_ops: 6
  slug: mealie-organizer-tools-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Bulk Actions API from Mealie — 7 operation(s) for recipe: bulk actions.'
  name: 'Mealie Recipe: Bulk Actions API'
  phrasing_intents:
  - id: bulk_tag_recipes_api_recipes_bulk_actions_tag_post
    intent: Tag several recipes at once
    question: How do I add the same tag to a batch of recipes?
  - id: bulk_settings_recipes_api_recipes_bulk_actions_settings_post
    intent: Apply settings to several recipes
    question: Can I change the servings or prep time of many recipes in one go?
  - id: bulk_categorize_recipes_api_recipes_bulk_actions_categorize_post
    intent: Move several recipes into a category
    question: How do I move a batch of recipes into a new category?
  - id: bulk_delete_recipes_api_recipes_bulk_actions_delete_post
    intent: Delete several recipes
    question: How do I delete a batch of recipes at once?
  - id: bulk_export_recipes_api_recipes_bulk_actions_export_post
    intent: Export several recipes
    question: How do I export a batch of recipes to a file?
  - id: get_exported_data_api_recipes_bulk_actions_export_get
    intent: List bulk export jobs
    question: Which bulk export jobs have I run?
  - id: get_exported_data_token_api_recipes_bulk_actions_export__export_id__download_get
    intent: Get a download token for an export
    question: How do I download a bulk export file?
  - id: purge_export_data_api_recipes_bulk_actions_export_purge_delete
    intent: Purge all bulk export data
    question: How do I clear every bulk export file and data?
  phrasing_ops: 8
  slug: mealie-recipe-bulk-actions-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Comments API from Mealie — 3 operation(s) for recipe: comments.'
  name: 'Mealie Recipe: Comments API'
  phrasing_intents:
  - id: get_recipe_comments_api_recipes__slug__comments_get
    intent: List comments on a recipe
    question: What comments have other users left on a recipe?
  - id: get_all_api_comments_get
    intent: List all comments
    question: Can I see every comment across all recipes?
  - id: create_one_api_comments_post
    intent: Comment on a recipe
    question: How do I leave a comment on a recipe?
  - id: get_one_api_comments__item_id__get
    intent: Get a comment
    question: Can I read one comment by its ID?
  - id: update_one_api_comments__item_id__put
    intent: Edit a comment
    question: Can I edit a comment I already posted?
  - id: delete_one_api_comments__item_id__delete
    intent: Delete a comment
    question: Can I delete a comment?
  phrasing_ops: 6
  slug: mealie-recipe-comments-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: CRUD API from Mealie — 16 operation(s) for recipe: crud.'
  name: 'Mealie Recipe: CRUD API'
  phrasing_intents:
  - id: test_parse_recipe_url_api_recipes_test_scrape_url_post
    intent: Preview what a recipe scraper would extract from a URL
    question: Can I test-scrape a recipe URL before saving it?
  - id: create_recipe_from_html_or_json_api_recipes_create_html_or_json_post
    intent: Parse a recipe from HTML or JSON
    question: Can I turn a recipe's HTML page into a saved recipe?
  - id: create_recipe_from_html_or_json_stream_api_recipes_create_html_or_json_stream_post
    intent: Parse a recipe from HTML or JSON
    question: How do I parse a recipe from a URL's HTML into a new recipe?
  - id: parse_recipe_url_api_recipes_create_url_post
    intent: Scrape a recipe from a URL
    question: Can I scrape a recipe straight from a recipe website URL?
  - id: parse_recipe_url_stream_api_recipes_create_url_stream_post
    intent: Stream a recipe scraped from a URL
    question: Can I stream the progress of scraping a recipe from a URL?
  - id: create_recipe_with_ai_api_recipes_create_ai_post
    intent: Create a recipe with AI from text, HTML or images
    question: Can AI write a recipe from a description and images?
  - id: create_recipe_with_ai_stream_api_recipes_create_ai_stream_post
    intent: Stream AI recipe creation from text, HTML or images
    question: Can I stream AI recipe generation from a description and images?
  - id: parse_recipe_url_bulk_api_recipes_create_url_bulk_post
    intent: Scrape many recipes from URLs in bulk
    question: Can I scrape several recipe URLs in one request?
  phrasing_ops: 24
  slug: mealie-recipe-crud-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Exports API from Mealie — 2 operation(s) for recipe: exports.'
  name: 'Mealie Recipe: Exports API'
  phrasing_intents:
  - id: get_recipe_formats_and_templates_api_recipes_exports_get
    intent: List recipe export formats and templates
    question: Which formats and templates can I export recipes as?
  - id: get_recipe_as_format_api_recipes__slug__exports_get
    intent: Export a recipe as a format
    question: How do I export a recipe as a PDF or Markdown?
  phrasing_ops: 2
  slug: mealie-recipe-exports-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Images and Assets API from Mealie — 5 operation(s) for recipe: images and assets.'
  name: 'Mealie Recipe: Images and Assets API'
  phrasing_intents:
  - id: get_recipe_img_api_media_recipes__recipe_id__images__file_name__get
    intent: Get a recipe's image
    question: How do I fetch a picture attached to a recipe?
  - id: get_recipe_timeline_event_img_api_media_recipes__recipe_id__images_timeline__timeline_event_id___file_name__get
    intent: Get a recipe timeline event image
    question: How do I get the image for a step in a recipe's timeline?
  - id: get_recipe_asset_api_media_recipes__recipe_id__assets__file_name__get
    intent: Get a recipe asset
    question: How do I download an asset attached to a recipe?
  - id: get_user_image_api_media_users__user_id___file_name__get
    intent: Get a user's profile image
    question: How do I fetch a user's profile picture?
  - id: get_validation_text_api_media_docker_validate_txt_get
    intent: Check the Docker media proxy
    question: How do I confirm the Docker media proxy is running?
  phrasing_ops: 5
  slug: mealie-recipe-images-and-assets-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Ingredient Parser API from Mealie — 2 operation(s) for recipe: ingredient parser.'
  name: 'Mealie Recipe: Ingredient Parser API'
  phrasing_intents:
  - id: parse_ingredient_api_parser_ingredient_post
    intent: Parse a single ingredient string
    question: How do I break down one ingredient line into amount, unit and name?
  - id: parse_ingredients_api_parser_ingredients_post
    intent: Parse several ingredient lines at once
    question: Can I send a list of ingredient lines and get parsed amounts back for all of them?
  phrasing_ops: 2
  slug: mealie-recipe-ingredient-parser-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Shared API from Mealie — 2 operation(s) for recipe: shared.'
  name: 'Mealie Recipe: Shared API'
  phrasing_intents:
  - id: get_shared_recipe_api_recipes_shared__token_id__get
    intent: Open a shared recipe
    question: How do I open a recipe shared with a link?
  - id: get_shared_recipe_as_zip_api_recipes_shared__token_id__zip_get
    intent: Download a shared recipe as a zip
    question: Can I download a shared recipe with its image as a zip?
  phrasing_ops: 2
  slug: mealie-recipe-shared-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipe: Timeline API from Mealie — 3 operation(s) for recipe: timeline.'
  name: 'Mealie Recipe: Timeline API'
  phrasing_intents:
  - id: get_all_api_recipes_timeline_events_get
    intent: List recipe timeline events
    question: What happened on my recipes over time?
  - id: create_one_api_recipes_timeline_events_post
    intent: Add an event to a recipe's timeline
    question: How do I log a note on a recipe's timeline?
  - id: get_one_api_recipes_timeline_events__item_id__get
    intent: Get a recipe timeline event
    question: What does one recipe timeline event say?
  - id: update_one_api_recipes_timeline_events__item_id__put
    intent: Edit a recipe timeline event
    question: How do I change the message on a recipe timeline event?
  - id: delete_one_api_recipes_timeline_events__item_id__delete
    intent: Delete a recipe timeline event
    question: How do I remove an event from a recipe's timeline?
  - id: update_event_image_api_recipes_timeline_events__item_id__image_put
    intent: Replace a recipe timeline event's image
    question: How do I change the image on a recipe timeline event?
  phrasing_ops: 6
  slug: mealie-recipe-timeline-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipes: Foods API from Mealie — 3 operation(s) for recipes: foods.'
  name: 'Mealie Recipes: Foods API'
  phrasing_intents:
  - id: get_all_api_foods_get
    intent: List food ingredients
    question: What ingredients have I added to my recipe database?
  - id: create_one_api_foods_post
    intent: Add a food ingredient
    question: How do I add a new ingredient like basil to my food list?
  - id: merge_one_api_foods_merge_put
    intent: Merge duplicate food ingredients
    question: How do I combine two duplicate food ingredients into one?
  - id: get_one_api_foods__item_id__get
    intent: Get a food ingredient
    question: What aliases and label does a specific ingredient have?
  - id: update_one_api_foods__item_id__put
    intent: Update a food ingredient
    question: How do I change an ingredient's name or aliases?
  - id: delete_one_api_foods__item_id__delete
    intent: Delete a food ingredient
    question: How do I remove an ingredient from my food list?
  phrasing_ops: 6
  slug: mealie-recipes-foods-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Recipes: Units API from Mealie — 3 operation(s) for recipes: units.'
  name: 'Mealie Recipes: Units API'
  phrasing_intents:
  - id: get_all_api_units_get
    intent: List measurement units
    question: What units of measurement are available for recipes?
  - id: create_one_api_units_post
    intent: Add a measurement unit
    question: How do I add a new unit like 'cups' to the unit list?
  - id: merge_one_api_units_merge_put
    intent: Merge two measurement units
    question: How do I combine two units that mean the same thing?
  - id: get_one_api_units__item_id__get
    intent: Get a measurement unit
    question: What are the details of one unit?
  - id: update_one_api_units__item_id__put
    intent: Update a measurement unit
    question: How do I rename an existing unit?
  - id: delete_one_api_units__item_id__delete
    intent: Delete a measurement unit
    question: How do I remove a unit I no longer use?
  phrasing_ops: 6
  slug: mealie-recipes-units-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Shared: Recipes API from Mealie — 2 operation(s) for shared: recipes.'
  name: 'Mealie Shared: Recipes API'
  phrasing_intents:
  - id: get_all_api_shared_recipes_get
    intent: List shared recipes
    question: Which recipes have been shared with me?
  - id: create_one_api_shared_recipes_post
    intent: Share a recipe
    question: How do I share a recipe with others?
  - id: get_one_api_shared_recipes__item_id__get
    intent: Get a shared recipe by ID
    question: How do I fetch one shared recipe by its item ID?
  - id: delete_one_api_shared_recipes__item_id__delete
    intent: Delete a shared recipe
    question: How do I stop sharing a recipe?
  phrasing_ops: 4
  slug: mealie-shared-recipes-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Authentication API from Mealie — 7 operation(s) for users: authentication.'
  name: 'Mealie Users: Authentication API'
  phrasing_intents:
  - id: get_token_api_auth_token_post
    intent: Log in with username and password
    question: How do I get an access token with my Mealie username and password?
  - id: oauth_login_api_auth_oauth_get
    intent: Start an OAuth login
    question: How do I begin logging in with my Google or GitHub account?
  - id: oauth_callback_api_auth_oauth_callback_get
    intent: Complete the OAuth login callback
    question: What happens after I sign in with Google and it redirects back?
  - id: oauth_native_config_api_auth_oauth_native_config_get
    intent: Get OIDC config for a native client
    question: What parameters does a native app need to build an OIDC request?
  - id: oauth_native_token_api_auth_oauth_native_token_post
    intent: Exchange an OAuth code for a token
    question: How does a native app exchange an authorization code for a token without a browser session?
  - id: refresh_token_api_auth_refresh_post
    intent: Refresh an expired session token
    question: How do I get a new session token without logging in again?
  - id: logout_api_auth_logout_post
    intent: Log out of the current session
    question: How do I sign out of my current session?
  phrasing_ops: 7
  slug: mealie-users-authentication-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: CRUD API from Mealie — 6 operation(s) for users: crud.'
  name: 'Mealie Users: CRUD API'
  phrasing_intents:
  - id: get_logged_in_user_api_users_self_get
    intent: Get the logged-in user
    question: What are the details of the user I am signed in as?
  - id: get_logged_in_user_ratings_api_users_self_ratings_get
    intent: List the logged-in user's ratings
    question: Which recipes have I rated so far?
  - id: get_logged_in_user_rating_for_recipe_api_users_self_ratings__recipe_id__get
    intent: Get one recipe rating
    question: What rating did I give a specific recipe?
  - id: get_logged_in_user_favorites_api_users_self_favorites_get
    intent: List the logged-in user's favorites
    question: Which recipes are saved as favorites by the signed-in user?
  - id: update_password_api_users_password_put
    intent: Change the logged-in user's password
    question: How do I reset my own password?
  - id: update_user_api_users__item_id__put
    intent: Update a user account
    question: Can I change another user's email or admin status?
  phrasing_ops: 6
  slug: mealie-users-crud-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Images API from Mealie — 1 operation(s) for users: images.'
  name: 'Mealie Users: Images API'
  phrasing_intents:
  - id: update_user_image_api_users__id__image_post
    intent: Update a user's profile image
    question: How do I upload a new profile photo for a user?
  phrasing_ops: 1
  slug: mealie-users-images-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Passwords API from Mealie — 2 operation(s) for users: passwords.'
  name: 'Mealie Users: Passwords API'
  phrasing_intents:
  - id: forgot_password_api_users_forgot_password_post
    intent: Send a password reset email
    question: How do I get a reset link emailed to a user?
  - id: reset_password_api_users_reset_password_post
    intent: Reset a user's password
    question: How do I set a new password with a reset token?
  phrasing_ops: 2
  slug: mealie-users-passwords-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Ratings API from Mealie — 4 operation(s) for users: ratings.'
  name: 'Mealie Users: Ratings API'
  phrasing_intents:
  - id: get_ratings_api_users__id__ratings_get
    intent: List a user's rated recipes
    question: Which recipes has a particular user already rated?
  - id: get_favorites_api_users__id__favorites_get
    intent: List a user's favorited recipes
    question: What recipes has a user favorited?
  - id: set_rating_api_users__id__ratings__slug__post
    intent: Rate a recipe
    question: How do I rate a recipe as a specific user?
  - id: add_favorite_api_users__id__favorites__slug__post
    intent: Add a recipe to favorites
    question: How do I add a recipe to a user's favorites?
  - id: remove_favorite_api_users__id__favorites__slug__delete
    intent: Remove a recipe from favorites
    question: How do I unfavorite a recipe for a user?
  phrasing_ops: 5
  slug: mealie-users-ratings-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Registration API from Mealie — 1 operation(s) for users: registration.'
  name: 'Mealie Users: Registration API'
  phrasing_intents:
  - id: register_new_user_api_users_register_post
    intent: Register a new user
    question: How do I sign up a new user with a username and password?
  phrasing_ops: 1
  slug: mealie-users-registration-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: 'The Users: Tokens API from Mealie — 2 operation(s) for users: tokens.'
  name: 'Mealie Users: Tokens API'
  phrasing_intents:
  - id: create_api_token_api_users_api_tokens_post
    intent: Create an API token
    question: How do I get an API key to access the Mealie API?
  - id: delete_api_token_api_users_api_tokens__token_id__delete
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 2
  slug: mealie-users-tokens-api
- baseURL: https://demo.mealie.io/api
  baseurl_source: declared
  description: The Utils API from Mealie — 1 operation(s) for utils.
  name: Mealie Utils API
  phrasing_intents:
  - id: download_file_api_utils_download_get
    intent: Download a file using a token
    question: How do I download a file from the server using a file token?
  phrasing_ops: 1
  slug: mealie-utils-api
artifact_total: 69
asyncapis:
- description: ''
  name: Mealie Events
  slug: mealie-events
common:
- group: operate
  href: https://artifacts.apis.io/mealie/rate-limits/mealie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mealie-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/mealie/capabilities/mealie-capability-edges.yml
  title: Mealie Business Capability Map
  type: CapabilityMap
  url: capabilities/mealie-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mealie/overlays/mealie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mealie-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://mealie.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mealie.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mealie.io
- group: docs
  title: ''
  type: APIReference
  url: https://demo.mealie.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mealie.io/documentation/getting-started/introduction/
- group: operate
  title: ''
  type: Support
  url: https://github.com/mealie-recipes/mealie/discussions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mealie-recipes
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mealie-recipes/mealie
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.mealie.io/documentation/getting-started/roadmap/
- group: start
  title: ''
  type: Sandbox
  url: https://demo.mealie.io
- group: operate
  href: https://artifacts.apis.io/mealie/changelog/mealie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mealie-changelog.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mealie-recipes/mealie/releases
- group: auth
  href: https://artifacts.apis.io/mealie/security/mealie-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mealie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mealie/security/mealie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mealie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mealie/security/mealie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mealie-domain-security.yml
- group: build
  href: https://artifacts.apis.io/mealie/packages/mealie-packages.yml
  title: ''
  type: Packages
  url: packages/mealie-packages.yml
- group: commercial
  href: https://artifacts.apis.io/mealie/plans/mealie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mealie-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mealie/llms/mealie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mealie-llms.txt
- group: agent
  href: https://artifacts.apis.io/mealie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: License
  url: https://github.com/mealie-recipes/mealie/blob/mealie-next/LICENSE
- group: commercial
  href: https://artifacts.apis.io/mealie/data-license/mealie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mealie-data-license.yml
created: '2026-08-27'
description: 'Mealie is an open-source (AGPL-3.0), self-hosted recipe manager, meal planner and shopping-list application built on a FastAPI REST backend and a Vue frontend. Every feature in the UI is driven by the same public REST API: recipe CRUD and import-by-URL scraping, AI-assisted recipe creation, cookbooks, meal plans and mealplan rules, shopping lists and list items with cross-application "extras" key/value pairs, households and groups with multi-purpose labels, food/unit/tool organizers, a public "Explore" surface for unauthenticated browsing of shared content, scheduled webhooks, Apprise-backed event notifications, and admin backup/maintenance operations. The instance publishes its own OpenAPI 3.1 document and interactive Swagger UI at /openapi.json and /docs, authenticates with long-lived bearer API tokens (plus OIDC and LDAP for user login), and shares a uniform pagination, filtering and ordering grammar across nearly every collection endpoint.'
finops:
- has_sources: true
  method: derived
  name: Mealie Finops
  primary_unit: ''
  service_category: ''
  slug: mealie-finops
  template: true
image: https://avatars.githubusercontent.com/u/92342333?v=4
layout: provider
modified: '2026-08-27'
name: Mealie
nav: Providers
network: true
overview: 'Mealie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Admin: About API, Admin: AI Providers API, Admin: Backups API, and 54 more. Tagged areas include Company, Recipes, Food, Meal Planning, and Shopping Lists.


  The Mealie catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mealie''s developer surface includes documentation, API reference, getting-started guide, support, sandbox, changelog, and 18 more developer resources.'
plans:
- name: Mealie Plans Pricing
  plan_count: 0
  slug: mealie-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Mealie Rate Limits
  slug: mealie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Mealie API Rules
  rule_count: 49
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 11
  slug: mealie-rules
scopes:
- name: Mealie Scopes
  scope_count: 0
  slug: mealie-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: base
      contribution: 4.49
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.24
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 85.0
  previous_composite: 46.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 57
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mealie/mealie-2026-09-02T150450.png
security:
- kind: authentication
  name: Mealie Authentication
  slug: mealie-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: Mealie Domain Security
  slug: mealie-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Mealie Vulnerability Disclosure
  slug: mealie-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: mealie-import-recipe-from-url
  slug: mealie-import-recipe-from-url
  url: https://artifacts.apis.io/mealie/skills/mealie-import-recipe-from-url.md
- name: mealie-plan-week-and-build-shopping-list
  slug: mealie-plan-week-and-build-shopping-list
  url: https://artifacts.apis.io/mealie/skills/mealie-plan-week-and-build-shopping-list.md
- name: mealie-sync-shopping-list-to-external-app
  slug: mealie-sync-shopping-list-to-external-app
  url: https://artifacts.apis.io/mealie/skills/mealie-sync-shopping-list-to-external-app.md
slug: mealie
tags:
- Company
- Recipes
- Food
- Meal Planning
- Shopping Lists
- Self-Hosted
- Open Source
- Household
- Nutrition
- Home Automation
website: https://mealie.io
---
