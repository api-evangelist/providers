---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Cint Agentic Access
  operation_count: 158
  slug: cint-agentic-access
  summary_line: 158 operations · 61 acting
api_count: 1
apis:
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Endpoints for managing Accounts-related resources, such as users.
  name: Cint Accounts API
  phrasing_intents:
  - id: get_user_accounts
    intent: List accounts I can access
    question: Which Cint accounts am I authorized to access?
  - id: get_account_users
    intent: List users on an account
    question: Who has access to a given account?
  - id: get_account_service_clients
    intent: List service clients on an account
    question: Which service clients are available for an account?
  - id: get_user_account_business_unit_id
    intent: Get a user's default business unit
    question: Which business unit is assigned to a user on their account?
  phrasing_ops: 4
  slug: cint-accounts-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, update, delete and list global and account Allocation templates. Templates allow you to store and automate your policy towards suppliers on the Exchange.
  name: Cint Allocation Templates Admin API
  phrasing_intents:
  - id: get_account_allocation_template_association
    intent: Get an account's default allocation template
    question: Which allocation template is set as default for my account?
  - id: set_account_allocation_template_association
    intent: Assign a default allocation template to an account
    question: How do I set a default allocation template for an account?
  - id: list_account_allocation_templates
    intent: List an account's allocation templates
    question: What allocation templates exist for my account?
  - id: create_account_allocation_template
    intent: Create an allocation template for an account
    question: How do I create a new allocation template for an account?
  - id: get_account_allocation_template_by_template_id
    intent: Get an allocation template for an account
    question: What are the allocation specs of a template on my account?
  - id: update_account_allocation_template
    intent: Update an allocation template for an account
    question: How do I change the name or allocations of an account template?
  - id: delete_account_allocation_template
    intent: Delete an allocation template from an account
    question: How do I delete an allocation template from my account?
  - id: list_global_allocation_templates
    intent: List global allocation templates
    question: What allocation templates are available across all accounts?
  phrasing_ops: 10
  slug: cint-allocation-templates-admin-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Platform-wide definitions endpoints.
  name: Cint Definitions API
  phrasing_intents:
  - id: get_business_units
    intent: List business units in an account
    question: Which business units are set up in my account?
  - id: get_clients
    intent: List clients in an account
    question: What clients have been configured in my account?
  - id: get_countries
    intent: List countries for target group filtering
    question: Which countries can I use to filter a target group?
  - id: get_industries
    intent: List industries for target groups
    question: What industries can I associate with my target groups?
  - id: get_industry_lockouts
    intent: List industry lockout options
    question: Can I stop respondents from joining a study if they recently completed one in the same industry?
  - id: get_integration_use_cases
    intent: List supported integration use cases
    question: What integration use cases are supported?
  - id: get_locales
    intent: List well-supported locales
    question: Which country and language combinations are best supported on the platform?
  - id: get_study_types
    intent: List study types for target groups
    question: What study types can I assign to a target group?
  phrasing_ops: 9
  slug: cint-definitions-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: For more information, if you need functionality in this section, please contact your account manager
  name: Cint Exclusive Endpoints API
  phrasing_intents:
  - id: generate_price_prediction
    intent: Predict the cost per interview for a target group
    question: How much will a future survey target group cost per interview?
  - id: get_target_group_price
    intent: Get the cost per interview for a target group
    question: What is the current cost per interview for a target group?
  phrasing_ops: 2
  slug: cint-exclusive-endpoints-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Understand the success of the Target Groups you want to run, have already saved or are in field by providing a Target Group ID or details.
  name: Cint Feasibility API
  phrasing_intents:
  - id: calculate_target_group_feasibility
    intent: Estimate feasibility of a draft target group
    question: How many completes can I expect for a new target group before I save it?
  - id: calculate_target_group_feasibility_by_id
    intent: Estimate feasibility of an existing target group
    question: Can I test different CPIs on a target group I already uploaded?
  phrasing_ops: 2
  slug: cint-feasibility-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, update and obtain Target Group Fielding runs and Fielding Assistant assignments. This is critical for launching, scheduling and completing Target Groups.
  name: Cint Fielding API
  phrasing_intents:
  - id: create_launch_fielding_run_from_draft_job
    intent: Launch a draft target group live
    question: How do I make a draft target group live right away?
  - id: get_launch_fielding_run_from_draft_job
    intent: Check a launch-from-draft job
    question: Has my draft target group launch job finished?
  - id: create_schedule_fielding_run_from_draft_job
    intent: Schedule a draft target group to go live
    question: Can I schedule a draft target group to go live at a set start time?
  - id: get_schedule_fielding_run_from_draft_job
    intent: Check a schedule-from-draft job
    question: Has my draft target group schedule job finished?
  - id: get_fielding_runs_by_target_group_id
    intent: List fielding runs for a target group
    question: When is my target group currently live collecting data?
  - id: get_fielding_run
    intent: Get a fielding run's details
    question: What start and end times does a fielding run have?
  - id: update_fielding_run
    intent: Change a fielding run's dates
    question: Can I change the start and end dates of a live fielding run?
  - id: complete_fielding_run
    intent: Complete a fielding run early
    question: Can I close a live target group before its end date?
  phrasing_ops: 12
  slug: cint-fielding-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Get, update Target Group Fielding Assistant assignments. Fielding Assistant provides optional modules to automate common workflows and optimise your Target Group.
  name: Cint Fielding Assistant API
  phrasing_intents:
  - id: get_fielding_assistant_assignment
    intent: Get a target group's fielding assistant settings
    question: Which modules are currently enabled on a target group's fielding assistant?
  - id: create_or_update_fielding_assistant_assignment
    intent: Set a target group's fielding assistant settings
    question: How do I turn on pacing for a target group?
  phrasing_ops: 2
  slug: cint-fielding-assistant-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Asynchronously update Target Group Fielding Runs in batches.
  name: Cint Fielding (Batch) API
  phrasing_intents:
  - id: create_bulk_complete_target_groups_job
    intent: Complete several target groups at once
    question: How do I mark a batch of target groups as completed in one job?
  - id: get_bulk_complete_target_groups_job
    intent: Check a bulk complete job
    question: Did my bulk job to complete target groups finish?
  - id: create_bulk_launch_target_groups_job
    intent: Launch several target groups at once
    question: How do I start fielding runs for many target groups in one batch?
  - id: get_bulk_launch_target_groups_job
    intent: Check a bulk launch job
    question: Did my bulk job to launch target groups finish?
  - id: create_bulk_pause_target_groups_job
    intent: Pause several target groups at once
    question: How do I pause a batch of live target groups?
  - id: get_bulk_pause_target_groups_job
    intent: Check a bulk pause job
    question: Did my bulk job to pause target groups finish?
  - id: create_bulk_relaunch_target_groups_job
    intent: Relaunch several target groups at once
    question: How do I restart fielding runs for completed target groups in one job?
  - id: get_bulk_relaunch_target_groups_job
    intent: Check a bulk relaunch job
    question: Did my bulk job to relaunch target groups finish?
  phrasing_ops: 10
  slug: cint-fielding-batch-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: ':::info Fulfillment endpoints are for S2S enabled clients only. ::: Endpoints for managing respondent statuses while a target group is fielding.'
  name: Cint Fulfillment API
  phrasing_intents:
  - id: get_respondent_status
    intent: Check a respondent's survey session status
    question: Has the respondent finished the survey yet?
  - id: update_respondent_status
    intent: Mark a respondent's survey status
    question: How do I mark a respondent as screenout or quota full?
  phrasing_ops: 2
  slug: cint-fulfillment-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Select the best times for launching your Target Groups. Use before feasibility to optimise fill and time in field.
  name: Cint Intelligent Calendar API
  phrasing_intents:
  - id: suggest_days
    intent: Estimate fielding days for a target group
    question: How many days will a target group take to field?
  - id: suggest_time_range
    intent: Suggest an optimal fielding time range
    question: When is the best time to field a survey in a locale?
  phrasing_ops: 2
  slug: cint-intelligent-calendar-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Management of Target Group profiles after launch—including creating, updating, retrieving, and deleting profile configurations, along with their conditions, quotas, and interlock settings.
  name: Cint Manage Profiles for Launched Target Groups API
  phrasing_intents:
  - id: list_profiles
    intent: List profiles on a launched target group
    question: Which profiles are on a target group after it has launched?
  - id: get_profile
    intent: Get a profile on a launched target group
    question: How do I look up one profile on a target group that's already live?
  - id: update_profile_filling_goal
    intent: Change a target group's completion goal
    question: How do I change how many completions a launched target group needs?
  - id: batch_delete_profiles
    intent: Delete several profiles from a target group
    question: How do I remove multiple profiles from a target group that's already live?
  - id: manage_target_group_profiles
    intent: Replace all profiles on a launched target group
    question: How do I replace every profile on a target group that's already live?
  phrasing_ops: 5
  slug: cint-manage-profiles-for-launched-target-groups-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Endpoints for managing your Notifications Webhooks.
  name: Cint Notifications Webhooks API
  phrasing_intents:
  - id: get_webhooks
    intent: List an account's webhook subscriptions
    question: Which webhook subscriptions are configured for my account?
  - id: create_webhook
    intent: Subscribe a URL to account webhook events
    question: How do I start receiving real-time notifications when specific events happen?
  - id: get_webhook
    intent: Get one webhook subscription
    question: What URL and events does a specific webhook use?
  - id: update_webhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a different URL?
  - id: delete_webhook
    intent: Delete a webhook subscription
    question: How do I stop receiving notifications from a webhook?
  - id: list_webhook_events_history
    intent: List past deliveries of a webhook's events
    question: Did my webhook fail to deliver a notification, and when?
  - id: regenerate_webhook_secret
    intent: Rotate a webhook's signing secret
    question: How do I rotate a webhook's secret so old payloads stop verifying?
  - id: get_webhook_events
    intent: List webhook event types
    question: Which webhook events can I subscribe to?
  phrasing_ops: 8
  slug: cint-notifications-webhooks-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Helps by generating different profile configurations, including interlocked profiles for draft.
  name: Cint Profiling Helper API
  phrasing_intents:
  - id: generate_blended_profile
    intent: Blend regular profiles into one target group profile
    question: How do I combine several regular profiles into a single blended profile?
  - id: validate_profiles
    intent: Validate a target group profile without creating it
    question: Can I check a profile for overlapping quotas before creating a target group?
  phrasing_ops: 2
  slug: cint-profiling-helper-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: List all profiling questions including account specific questions with translations and categories. Profiling questions allow you to target and filter respondents based on their characteristics.
  name: Cint Profiling Library API
  phrasing_intents:
  - id: account_questions_translation
    intent: List profiling questions and answers for an account
    question: What profiling questions and answers can I use to define a target group?
  - id: list_all_question_categories
    intent: List profiling question categories
    question: What question categories can I choose profiling questions from?
  phrasing_ops: 2
  slug: cint-profiling-library-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Get the distribution of available respondents for Target Group profiles, including retrieving supplier distribution per quota.
  name: Cint Profiling Quotas By Supplier API
  phrasing_intents:
  - id: get_panel_distribution_by_profile
    intent: See how a profile's quotas are distributed
    question: How are completes for a profile projected to be split across suppliers?
  - id: get_panel_distribution_draft
    intent: Calculate a new target group's supplier distribution
    question: How would my new target group's completions be distributed across suppliers?
  phrasing_ops: 2
  slug: cint-profiling-quotas-by-supplier-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, manage and reuse audience descriptions and templates to allow for efficient and automated targeting workflows on the Cint Exchange.
  name: Cint Profiling Templates API
  phrasing_intents:
  - id: list_profile_templates
    intent: List profiling templates
    question: Which profiling templates are available for my account?
  - id: create_profile_template
    intent: Create a demand profiling template
    question: How do I save a template of questions for a demand survey?
  - id: get_profile_template
    intent: Get a profiling template
    question: What questions are in a particular profiling template?
  - id: edit_profile_template
    intent: Edit a profiling template
    question: How do I change the questions in an existing profiling template?
  - id: delete_profile_template
    intent: Delete a profiling template
    question: How do I permanently delete a profiling template?
  phrasing_ops: 5
  slug: cint-profiling-templates-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, list and update projects. Projects are a flexible container for Target Groups and enable basic aggregation and automation.
  name: Cint Projects API
  phrasing_intents:
  - id: list_account_projects
    intent: List demand projects
    question: Which demand projects exist for an account?
  - id: create_project
    intent: Create a demand project
    question: How do I create a new demand project?
  - id: get_project_by_id
    intent: Get a demand project
    question: What are the full details of a demand project?
  - id: update_project
    intent: Update a demand project
    question: How do I rename a demand project?
  - id: project_overview
    intent: Get a demand project summary
    question: What is the status and key stats of a demand project?
  phrasing_ops: 5
  slug: cint-projects-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Validate, Submit and check reconciliations for one or more target groups.
  name: Cint Reconciliations API
  phrasing_intents:
  - id: get_reconciliations_by_account_id
    intent: List reconciliation submissions
    question: Which reconciliation submissions have I made for a demand account?
  - id: post_reconciliations
    intent: Submit a CSV of RIDs for reconciliation
    question: How do I reconcile respondent IDs as completed or refunded?
  - id: get_reconciliation_by_request_id
    intent: Get a reconciliation submission
    question: What's the status of a reconciliation I submitted?
  - id: get_target_groups_by_request_id
    intent: List target groups in a reconciliation
    question: Which target groups were included in a reconciliation submission?
  - id: get_target_group_by_request_id_and_target_group_id
    intent: Get one target group's reconciliation details
    question: How many respondents were reconciled for a single target group?
  - id: get_recon_downloads
    intent: Download a reconciliation result file
    question: Where do I download the list of expired or invalid respondent IDs?
  - id: get_eligible_target_groups
    intent: List target groups eligible for reconciliation
    question: Which target groups have sessions that can be reconciled this month?
  - id: post_reconciliations_completes
    intent: Submit respondent IDs as completed
    question: How do I mark respondents as completed for a project?
  phrasing_ops: 9
  slug: cint-reconciliations-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, update, list and delete recontacts for a target group. Recontacts allow only specific respondents to enter your survey and are part of a larger workflow that needs specific configurations acro
  name: Cint Recontacts API
  phrasing_intents:
  - id: create_all_recontact_rsids_removal_job
    intent: Remove all recontact respondent IDs
    question: How do I wipe every respondent ID out of a target group's recontact list?
  - id: recontacts_remove_all_rsids_job_status
    intent: Check a recontact ID removal job
    question: Has my job to remove all recontact IDs finished yet?
  - id: recontact_create_upload_rsids_by_file_job
    intent: Upload recontact IDs from a file
    question: How do I bulk add respondent IDs to a target group's recontact list?
  - id: get_recontacts_rsids_upload_file_job_status
    intent: Check a recontact ID upload job
    question: Is my file upload of recontact respondent IDs done?
  - id: recontact_create_upload_respondents_by_file_job
    intent: Upload recontact opportunities by file
    question: How do I upload recontact opportunities from a file of respondent IDs?
  - id: recontact_list_upload_respondents_by_file_jobs
    intent: List recontact upload jobs
    question: Which recontact upload jobs have I run on this target group?
  - id: get_recontact_upload_respondents_by_file_job
    intent: Check a recontact respondents-by-file job
    question: Has my recontact respondent list upload finished processing?
  - id: recontact_download_job_file
    intent: Download the file behind a recontact job
    question: Can I download the file I uploaded for a recontact job?
  phrasing_ops: 10
  slug: cint-recontacts-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Aggregate reports that roll statistics up on an _Account_, _Business Unit_, _Project_ and _Target Group_ level.
  name: Cint Reports API
  phrasing_intents:
  - id: report_requests
    intent: List report requests
    question: Which report requests have been made for my account?
  - id: download_report_v2
    intent: Download a generated report
    question: How do I download the file of a report I requested?
  - id: share_report
    intent: Get a shareable link to a report
    question: How can I share a report with someone without giving them access to my account?
  - id: report_status
    intent: Check a report request's status
    question: Has my report finished generating yet?
  - id: generate_report
    intent: Request a report to be generated
    question: How do I generate a report of survey completions for a date range?
  phrasing_ops: 5
  slug: cint-reports-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: The Respondent Exclusions API from Cint — 17 operation(s) for respondent exclusions.
  name: Cint Respondent Exclusions API
  phrasing_intents:
  - id: get_exclusion_groups_by_account_id
    intent: List exclusion groups
    question: Which exclusion groups exist in my account?
  - id: create_exclusion_group
    intent: Create an exclusion group
    question: How do I stop respondents from taking several target groups?
  - id: get_exclusion_group_by_id
    intent: Get an exclusion group
    question: What tag and description does a given exclusion group have?
  - id: update_exclusion_group_by_id
    intent: Update an exclusion group
    question: Can I rename an existing exclusion group?
  - id: delete_exclusion_group_by_id
    intent: Delete an exclusion group
    question: How do I delete an exclusion group?
  - id: get_exclusion_group_target_group_exclusions
    intent: List target groups in an exclusion group
    question: Which target groups are in a given exclusion group?
  - id: add_target_groups_to_exclusion_group
    intent: Add target groups to an exclusion group
    question: How do I make respondents who finish one target group skip the others in a group?
  - id: remove_target_groups_from_exclusion_group
    intent: Remove target groups from an exclusion group
    question: Can I take a target group out of an exclusion group?
  phrasing_ops: 21
  slug: cint-respondent-exclusions-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Allows you to insert respondent unique code(s) into the survey URL for each respondent entering the session.
  name: Cint Respondent Unique Codes API
  phrasing_intents:
  - id: upload_live_respondent_unique_codes
    intent: Upload live respondent unique codes
    question: How do I load respondent unique codes into the live URL of a target group?
  - id: get_live_respondent_unique_codes_stats
    intent: Get live respondent unique code usage
    question: How many live respondent unique codes are left unconsumed?
  - id: delete_unconsumed_live_respondent_unique_codes
    intent: Delete unconsumed live respondent codes
    question: Can I wipe all unconsumed codes from the live URL?
  - id: upload_test_respondent_unique_codes
    intent: Upload test respondent unique codes
    question: How do I load respondent unique codes into the test URL?
  - id: get_test_respondent_unique_codes_stats
    intent: Get test respondent unique code usage
    question: How many test respondent unique codes are still unconsumed?
  - id: delete_unconsumed_test_respondent_unique_codes
    intent: Delete unconsumed test respondent codes
    question: Can I wipe all unconsumed codes from the test URL?
  phrasing_ops: 6
  slug: cint-respondent-unique-codes-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, update, list supplier allocations for a target group. Allocations allow filtering and limiting of the available suppliers on the Exchange.
  name: Cint Target Group Allocations API
  phrasing_intents:
  - id: get_account_allocation_template_for_business_unit_id
    intent: Get a business unit's account allocation template
    question: What supplier rules does a business unit's account allocation template define?
  - id: get_global_allocation_template_by_id_for_business_unit_id
    intent: Get a business unit's global allocation template
    question: What global allocation rules apply to a business unit's open exchange suppliers?
  - id: get_system_allocation_template_by_business_unit_id
    intent: Get a business unit's fallback allocation template
    question: What supplier rules does the system default template use for a business unit?
  - id: get_target_group_allocation_specification
    intent: Get a target group's supplier allocations
    question: Which suppliers are blocked for a target group, and how are they grouped?
  - id: update_target_group_allocation_specification
    intent: Update a target group's supplier allocations
    question: How do I block suppliers for a target group?
  phrasing_ops: 5
  slug: cint-target-group-allocations-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Create, update, list and other operations on Target Groups. A Target Group is the main unit of work in the Exchange.
  name: Cint Target Groups API
  phrasing_intents:
  - id: get_list_target_groups
    intent: List a project's target groups
    question: Which target groups are set up in my demand project?
  - id: create_target_group
    intent: Create a target group in draft
    question: How do I create a new target group for a demand project?
  - id: get_target_group
    intent: Retrieve a draft target group
    question: How do I view a target group I'm still editing?
  - id: update_target_group
    intent: Update a draft target group
    question: Can I change the expected incidence rate of a target group I'm still editing?
  - id: get_target_group_details
    intent: Get a launched target group's metadata
    question: What business unit, study type and industry does a launched target group belong to?
  - id: update_launched_target_group_details
    intent: Update a launched target group's metadata
    question: Can I change the live URL of a target group that's already live?
  - id: get_rate_card
    intent: Get a business unit's rate card
    question: What does a rate card look like for a given country and business unit?
  - id: get_target_group_rate_card
    intent: Get a target group's rate card
    question: What price will my target group actually charge once it goes live?
  phrasing_ops: 16
  slug: cint-target-groups-api
- baseURL: https://api.cint.com/v1
  baseurl_source: declared
  description: Asynchronously create, update and delete Target Groups in batches.
  name: Cint Target Groups (Batch) API
  phrasing_intents:
  - id: create_bulk_update_target_group_project_manager_job
    intent: Bulk reassign project manager on target groups
    question: How do I change the project manager for several target groups at once in Cint?
  - id: get_bulk_update_target_group_project_manager_job
    intent: Check a bulk target group project manager update
    question: Has my bulk target group project manager update finished?
  phrasing_ops: 2
  slug: cint-target-groups-batch-api
arazzos:
- description: Create a project and target group, check feasibility, then launch a fielding run.
  name: Launch a Cint Exchange Target Group
  slug: cint-launch-target-group
artifact_total: 60
asyncapis:
- description: ''
  name: Cint Webhooks
  slug: cint-webhooks
collections:
- collection_type: open
  name: Demand Accounts API
  slug: open-cint-accounts-api
- collection_type: open
  name: Demand Accounts Allocation Templates Admin API
  slug: open-cint-allocation-templates-admin-api
- collection_type: open
  name: Demand Accounts Definitions API
  slug: open-cint-definitions-api
- collection_type: open
  name: Demand Accounts Exclusive Endpoints API
  slug: open-cint-exclusive-endpoints-api
- collection_type: open
  name: Demand Accounts Feasibility API
  slug: open-cint-feasibility-api
- collection_type: open
  name: Demand Accounts Fielding API
  slug: open-cint-fielding-api
- collection_type: open
  name: Demand Accounts Fielding Assistant API
  slug: open-cint-fielding-assistant-api
- collection_type: open
  name: Demand Accounts Fielding (Batch) API
  slug: open-cint-fielding-batch-api
- collection_type: open
  name: Demand Accounts Fulfillment API
  slug: open-cint-fulfillment-api
- collection_type: open
  name: Demand Accounts Intelligent Calendar API
  slug: open-cint-intelligent-calendar-api
- collection_type: open
  name: Demand Accounts Manage Profiles for Launched Target Groups API
  slug: open-cint-manage-profiles-for-launched-target-groups-api
- collection_type: open
  name: Demand Accounts Notifications Webhooks API
  slug: open-cint-notifications-webhooks-api
- collection_type: open
  name: Demand Accounts Profiling Helper API
  slug: open-cint-profiling-helper-api
- collection_type: open
  name: Demand Accounts Profiling Library API
  slug: open-cint-profiling-library-api
- collection_type: open
  name: Demand Accounts Profiling Quotas By Supplier API
  slug: open-cint-profiling-quotas-by-supplier-api
- collection_type: open
  name: Demand Accounts Profiling Templates API
  slug: open-cint-profiling-templates-api
- collection_type: open
  name: Demand Accounts Projects API
  slug: open-cint-projects-api
- collection_type: open
  name: Demand Accounts Reconciliations API
  slug: open-cint-reconciliations-api
- collection_type: open
  name: Demand Accounts Recontacts API
  slug: open-cint-recontacts-api
- collection_type: open
  name: Demand Accounts Reports API
  slug: open-cint-reports-api
- collection_type: open
  name: Demand Accounts Respondent Exclusions API
  slug: open-cint-respondent-exclusions-api
- collection_type: open
  name: Demand Accounts Respondent Unique Codes API
  slug: open-cint-respondent-unique-codes-api
- collection_type: open
  name: Demand Accounts Target Group Allocations API
  slug: open-cint-target-group-allocations-api
- collection_type: open
  name: Demand Accounts Target Groups API
  slug: open-cint-target-groups-api
- collection_type: open
  name: Demand Accounts Target Groups (Batch) API
  slug: open-cint-target-groups-batch-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cint.com/feed/
- group: other
  href: https://artifacts.apis.io/cint/capabilities/cint-capability-edges.yml
  title: Cint Business Capability Map
  type: CapabilityMap
  url: capabilities/cint-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cint.com/demand/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cint.com/demand/docs/2025-12-18/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cint.com/demand/docs/2025-12-18/reference/demand-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cint.com/demand/docs/2025-12-18/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.cint.com/start-integration/
- group: operate
  title: ''
  type: Support
  url: https://help.cint.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cint.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cint.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.cint.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cint.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cint.com/
- group: auth
  href: https://artifacts.apis.io/cint/security/cint-trust-center.yml
  title: ''
  type: Compliance
  url: security/cint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cint/security/cint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cint-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cint/agentic-access/cint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cint/authentication/cint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cint-authentication.yml
- group: design
  href: https://artifacts.apis.io/cint/conventions/cint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cint-conventions.yml
- group: design
  href: https://artifacts.apis.io/cint/conventions/cint-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cint-conventions.yml
- group: design
  href: https://artifacts.apis.io/cint/errors/cint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cint/lifecycle/cint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cint-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cint/changelog/cint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cint-changelog.yml
- group: design
  href: https://artifacts.apis.io/cint/conformance/cint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cint-conformance.yml
- group: design
  href: https://artifacts.apis.io/cint/asyncapi/cint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cint/data-model/cint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cint-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cint/mcp/cint-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cint/llms/cint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cint-llms.txt
- group: other
  href: https://artifacts.apis.io/cint/overlays/cint-demand-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cint-demand-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cint/arazzo/cint-launch-target-group.yml
  title: Launch a Cint Exchange Target Group
  type: Arazzo
  url: arazzo/cint-launch-target-group.yml
- group: other
  href: https://artifacts.apis.io/cint/privacy/cint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cint-privacy-policy.yml
created: '2026-07-17'
description: 'Cint is the world''s largest global research marketplace, connecting researchers, brands, and agencies with millions of survey respondents across 130+ countries. The Cint Exchange Demand API is a REST API for buying market-research sample programmatically: create projects and target groups, run feasibility, launch and manage fielding runs, handle respondent exclusions and recontacts, reconcile completed interviews, and receive event notifications via webhooks. Cint also operates Lucid Measurement (ad-campaign brand lift) and Cint Engage (audience monetization). Surfaced as a Creandum portfolio company and enriched from Cint''s public developer portal.'
image: https://www.cint.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Cint
nav: Providers
network: true
overview: 'Cint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, Allocation Templates Admin API, Definitions API, and 22 more. Tagged areas include Company, Market Research, Survey Sample, Consumer Insights, and Data Collection.


  The Cint catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cint''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 25 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Cint API Rules
  rule_count: 62
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 16
  slug: cint-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cint/cint-2026-07-25T205351.png
security:
- kind: authentication
  name: Cint Authentication
  slug: cint-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cint Domain Security
  slug: cint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cint Trust Center
  slug: cint-trust-center
  summary_line: ISO 20252:2019, Cyber Essentials
skill_count: 3
skills:
- name: Launch a survey Target Group on the Cint Exchange
  slug: cint-launch-target-group
  url: https://artifacts.apis.io/cint/skills/cint-launch-target-group.md
- name: Subscribe to Cint webhook event notifications
  slug: cint-manage-webhooks
  url: https://artifacts.apis.io/cint/skills/cint-manage-webhooks.md
- name: Reconcile completes on the Cint Exchange
  slug: cint-reconcile-completes
  url: https://artifacts.apis.io/cint/skills/cint-reconcile-completes.md
slug: cint
tags:
- Company
- Market Research
- Survey Sample
- Consumer Insights
- Data Collection
- Ad Measurement
- Marketplace
- Panel
website: https://www.cint.com/
---
