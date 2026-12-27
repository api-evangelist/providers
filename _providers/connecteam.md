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
  - scopes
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 0
  name: Connecteam Agentic Access
  operation_count: 164
  slug: connecteam-agentic-access
  summary_line: 164 operations · 95 acting
api_count: 1
apis:
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Account API from Connecteam — 1 operation(s) for account.
  name: Connecteam Account API
  phrasing_intents:
  - id: get_account_information_me_get
    intent: Get my Connecteam account information
    question: What account information is available for the signed-in user?
  phrasing_ops: 1
  slug: connecteam-account-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Assets:v1:Asset API from Connecteam — 1 operation(s) for assets:v1:asset.
  name: Connecteam Assets:v1:Asset API
  phrasing_intents:
  - id: get_metadata_per_asset_assets_v1_asset__assetId__get
    intent: Get metadata for an asset
    question: What metadata is stored on a particular asset?
  phrasing_ops: 1
  slug: connecteam-assets-v1-asset-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Attachments:v1:Files API from Connecteam — 4 operation(s) for attachments:v1:files.
  name: Connecteam Attachments:v1:Files API
  phrasing_intents:
  - id: generate_upload_url_attachments_v1_files_generate_upload_url_post
    intent: Generate a pre-signed upload URL for an attachment
    question: How do I get a secure link to upload a file to Connecteam?
  - id: finalize_upload_attachments_v1_files_complete_upload__fileId__put
    intent: Finalize an uploaded attachment
    question: How do I confirm an attachment upload so it's registered?
  - id: get_file_url_attachments_v1_files__fileId__get
    intent: Get metadata for an uploaded attachment
    question: What is the status of an attachment I already uploaded?
  - id: generate_download_url_attachments_v1_files_download_url_post
    intent: Generate a time-limited download link for a file
    question: How do I create a temporary link to download a file?
  phrasing_ops: 4
  slug: connecteam-attachments-v1-files-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Breadcrumbs:Breadcrumbs API from Connecteam — 3 operation(s) for breadcrumbs:breadcrumbs.
  name: Connecteam Breadcrumbs:Breadcrumbs API
  phrasing_intents:
  - id: generate_breadcrumbs_report_time_clock_breadcrumbs_v1_report_post
    intent: Generate a time clock breadcrumbs report
    question: How do I get a daily breadcrumbs report of time clock activity?
  - id: get_report_status_time_clock_breadcrumbs_v1_report__fileId__get
    intent: Check a breadcrumbs report
    question: Has my breadcrumbs report finished generating?
  - id: download_breadcrumbs_report_time_clock_breadcrumbs_v1_report__fileId__download_get
    intent: Download a breadcrumbs report
    question: How do I download the JSON breadcrumbs report once it's ready?
  phrasing_ops: 3
  slug: connecteam-breadcrumbs-breadcrumbs-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Chat:v1:Conversations API from Connecteam — 3 operation(s) for chat:v1:conversations.
  name: Connecteam Chat:v1:Conversations API
  phrasing_intents:
  - id: create_conversation_chat_v1_conversations_post
    intent: Create a team chat or channel
    question: How do I create a new team chat for my project?
  - id: get_conversations_chat_v1_conversations_get
    intent: List team chats and channels
    question: Which team chats and channels exist in my account?
  - id: send_message_to_conversation_chat_v1_conversations__conversationId__message_post
    intent: Post a message to a chat
    question: How do I post a message into a team chat or channel?
  - id: send_message_to_private_conversation_chat_v1_conversations_privateMessage__userId__post
    intent: Send a private message to a user
    question: How do I send a private message to one employee?
  phrasing_ops: 4
  slug: connecteam-chat-v1-conversations-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:PayRuleAssignment API from Connecteam — 1 operation(s) for company policies:v1:payruleassignment.
  name: Connecteam Company Policies:v1:PayRuleAssignment API
  phrasing_intents:
  - id: assign_user_to_policy_company_policies_v1_pay_rule_policies__payRulePolicyId__assignments_put
    intent: Assign a user to a pay rule policy
    question: How do I assign an employee to a pay rule policy?
  - id: list_assignments_company_policies_v1_pay_rule_policies__payRulePolicyId__assignments_get
    intent: List users assigned to a pay rule policy
    question: Which employees are assigned to a given pay rule policy?
  - id: delete_assignment_company_policies_v1_pay_rule_policies__payRulePolicyId__assignments__assignmentId__delete
    intent: Remove a pay rule policy assignment
    question: Can I remove one employee's assignment from a pay rule policy?
  phrasing_ops: 3
  slug: connecteam-company-policies-v1-payruleassignment-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:PayRulePolicies API from Connecteam — 1 operation(s) for company policies:v1:payrulepolicies.
  name: Connecteam Company Policies:v1:PayRulePolicies API
  phrasing_intents:
  - id: get_pay_rule_policies_company_policies_v1_pay_rule_policies_get
    intent: List pay rule policies
    question: Which pay rule policies are set up for my company?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-payrulepolicies-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Connecteam API Documentation API from Connecteam — 0 operation(s) for connecteam api documentation.
  name: Connecteam API Documentation API
  slug: connecteam-connecteam-api-documentation-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The DailyNote:v1:DailyNote API from Connecteam — 1 operation(s) for dailynote:v1:dailynote.
  name: Connecteam Daily Note:v1:Daily Note API
  phrasing_intents:
  - id: get_note_daily_info_v1_daily_note__noteId__get
    intent: Get a daily note
    question: How do I read one daily note by its ID?
  - id: update_note_daily_info_v1_daily_note__noteId__put
    intent: Update a daily note
    question: How do I change the title of a daily note?
  - id: delete_note_daily_info_v1_daily_note__noteId__delete
    intent: Delete a daily note
    question: How do I delete a daily note?
  phrasing_ops: 3
  slug: connecteam-dailynote-v1-dailynote-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The DailyNote:v1:DailyNotes API from Connecteam — 1 operation(s) for dailynote:v1:dailynotes.
  name: Connecteam Daily Note:v1:Daily Notes API
  phrasing_intents:
  - id: create_note_daily_info_v1_daily_notes_post
    intent: Create a daily note for a schedule
    question: How do I create a daily note for a specific date on a schedule?
  phrasing_ops: 1
  slug: connecteam-dailynote-v1-dailynotes-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Forms:v1:Form Submissions API from Connecteam — 2 operation(s) for forms:v1:form submissions.
  name: Connecteam Forms:v1:Form Submissions API
  phrasing_intents:
  - id: get_form_submissions_forms_v1_forms__formId__form_submissions_get
    intent: List submissions for a form
    question: What has been submitted to a form?
  - id: get_form_submission_forms_v1_forms__formId__form_submissions__formSubmissionId__get
    intent: Get one form submission
    question: How do I see the answers in one form submission?
  - id: update_form_submissions_forms_v1_forms__formId__form_submissions__formSubmissionId__put
    intent: Update a form submission's manager fields
    question: Can I update the manager fields on a form submission?
  phrasing_ops: 3
  slug: connecteam-forms-v1-form-submissions-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Forms:v1:Forms API from Connecteam — 2 operation(s) for forms:v1:forms.
  name: Connecteam Forms:v1:Forms API
  phrasing_intents:
  - id: get_form_forms_v1_forms__formId__get
    intent: Get a form by ID
    question: How do I look up one form's details from its ID?
  - id: get_forms_forms_v1_forms_get
    intent: List forms
    question: Which forms exist on my account?
  phrasing_ops: 2
  slug: connecteam-forms-v1-forms-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Forms:v1:Questions API from Connecteam — 2 operation(s) for forms:v1:questions.
  name: Connecteam Forms:v1:Questions API
  phrasing_intents:
  - id: get_dropdown_question_options_forms_v1_forms__formId__questions__questionId__get
    intent: List options of a dropdown question
    question: What values can be selected for a dropdown question on a form?
  - id: add_dropdown_options_forms_v1_forms__formId__questions__questionId__post
    intent: Add options to a dropdown question
    question: How do I add a new value to a dropdown question?
  - id: update_dropdown_options_forms_v1_forms__formId__questions__questionId__options__optionId__put
    intent: Rename a dropdown option
    question: How do I change the label of an existing dropdown option?
  - id: delete_dropdown_option_forms_v1_forms__formId__questions__questionId__options__optionId__delete
    intent: Remove a dropdown option
    question: How do I delete a value from a dropdown question?
  phrasing_ops: 4
  slug: connecteam-forms-v1-questions-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Jobs:v1:Custom Fields API from Connecteam — 1 operation(s) for jobs:v1:custom fields.
  name: Connecteam Jobs:v1:Custom Fields API
  phrasing_intents:
  - id: get_resource_custom_fields_jobs_v1_custom_fields_get
    intent: List job custom fields
    question: What custom fields are defined for jobs?
  phrasing_ops: 1
  slug: connecteam-jobs-v1-custom-fields-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Jobs:v1:Job API from Connecteam — 1 operation(s) for jobs:v1:job.
  name: Connecteam Jobs:v1:Job API
  phrasing_intents:
  - id: get_job_jobs_v1_jobs__jobId__get
    intent: Get a job
    question: How do I look up one job by its ID?
  - id: update_job_jobs_v1_jobs__jobId__put
    intent: Update a job
    question: Can I edit an existing job?
  - id: delete_job_jobs_v1_jobs__jobId__delete
    intent: Delete a job
    question: How do I delete a job?
  phrasing_ops: 3
  slug: connecteam-jobs-v1-job-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Jobs:v1:Jobs API from Connecteam — 1 operation(s) for jobs:v1:jobs.
  name: Connecteam Jobs:v1:Jobs API
  phrasing_intents:
  - id: get_jobs_jobs_v1_jobs_get
    intent: List jobs
    question: Which jobs are set up on a scheduler?
  - id: create_jobs_jobs_v1_jobs_post
    intent: Create jobs
    question: How do I add a new job to a scheduler?
  phrasing_ops: 2
  slug: connecteam-jobs-v1-jobs-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Onboarding:v1:Onboarding:Assignments API from Connecteam — 1 operation(s) for onboarding:v1:onboarding:assignments.
  name: Connecteam Onboarding:v1:Onboarding:Assignments API
  phrasing_intents:
  - id: get_pack_assignments_onboarding_v1_packs__packId__assignments_get
    intent: List users assigned to an onboarding pack
    question: Which users have been assigned to a specific onboarding pack?
  - id: create_pack_assignments_onboarding_v1_packs__packId__assignments_post
    intent: Assign users to an onboarding pack
    question: How do I assign several new hires to an onboarding pack at once?
  phrasing_ops: 2
  slug: connecteam-onboarding-v1-onboarding-assignments-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Onboarding:v1:Onboarding:Packs API from Connecteam — 1 operation(s) for onboarding:v1:onboarding:packs.
  name: Connecteam Onboarding:v1:Onboarding:Packs API
  phrasing_intents:
  - id: get_packs_onboarding_v1_packs_get
    intent: List onboarding packs
    question: What onboarding packs are available for new hires?
  phrasing_ops: 1
  slug: connecteam-onboarding-v1-onboarding-packs-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Pay Rates:v1:Pay Rates:v1:PayRates API from Connecteam — 2 operation(s) for pay rates:v1:pay rates:v1:payrates.
  name: Connecteam Pay Rates:v1:Pay Rates:v1:PayRates API
  phrasing_intents:
  - id: get_pay_rates_pay_rates_v1_pay_rates_get
    intent: Get pay rates for users
    question: What hourly rate is on file for a user in a given date range?
  - id: set_pay_rates_pay_rates_v1_pay_rates_put
    intent: Set or update pay rates
    question: How do I set hourly rates for several employees?
  - id: delete_pay_rate_pay_rates_v1_pay_rates_users__userId___effectiveDate__delete
    intent: Delete a pay rate entry
    question: How do I remove an old pay rate for a user?
  phrasing_ops: 3
  slug: connecteam-pay-rates-v1-pay-rates-v1-payrates-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Publishers:v1:Publishers API from Connecteam — 1 operation(s) for publishers:v1:publishers.
  name: Connecteam Publishers:v1:Publishers API
  phrasing_intents:
  - id: get_publishers_publishers_v1_publishers_get
    intent: List custom publishers
    question: Which custom publishers have I created?
  phrasing_ops: 1
  slug: connecteam-publishers-v1-publishers-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Sales:Sales V1:Sales Daily API from Connecteam — 1 operation(s) for sales:sales v1:sales daily.
  name: Connecteam Sales:Sales V1:Sales Daily API
  phrasing_intents:
  - id: get_daily_sales_sales_v1_daily_sales_get
    intent: Get daily sales totals per location
    question: How much did each location sell each day over a date range?
  phrasing_ops: 1
  slug: connecteam-sales-sales-v1-sales-daily-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Sales:Sales V1:Sales Locations API from Connecteam — 1 operation(s) for sales:sales v1:sales locations.
  name: Connecteam Sales:Sales V1:Sales Locations API
  phrasing_intents:
  - id: get_locations_sales_v1_locations_get
    intent: List sales locations
    question: Which sales locations are set up for my account?
  - id: create_location_sales_v1_locations_post
    intent: Create a sales location
    question: How do I add a new sales location for syncing?
  phrasing_ops: 2
  slug: connecteam-sales-sales-v1-sales-locations-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Sales:Sales V1:Sales Locations:Sales Daily API from Connecteam — 1 operation(s) for sales:sales v1:sales locations:sales daily.
  name: Connecteam Sales:Sales V1:Sales Locations:Sales Daily API
  phrasing_intents:
  - id: update_projected_sales_sales_v1_locations__locationId__daily_sales_put
    intent: Set projected sales for a location
    question: How do I set projected sales for a store for the next week?
  phrasing_ops: 1
  slug: connecteam-sales-sales-v1-sales-locations-sales-daily-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Sales:Sales V1:Sales Transactions API from Connecteam — 2 operation(s) for sales:sales v1:sales transactions.
  name: Connecteam Sales:Sales V1:Sales Transactions API
  phrasing_intents:
  - id: create_transactions_sales_v1_transactions_post
    intent: Create sale transactions
    question: How do I record new sales transactions for a location?
  - id: delete_transactions_by_period_sales_v1_transactions_delete
    intent: Delete transactions in a period
    question: How do I remove all transactions from a date range?
  - id: delete_transaction_sales_v1_transactions__transactionId__delete
    intent: Delete a single transaction
    question: How do I remove one transaction by its ID?
  phrasing_ops: 3
  slug: connecteam-sales-sales-v1-sales-transactions-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers API from Connecteam — 1 operation(s) for schedule:v1:schedulers.
  name: Connecteam Schedule:v1:Schedulers API
  phrasing_intents:
  - id: get_schedulers_scheduler_v1_schedulers_get
    intent: List schedulers
    question: Which schedulers are set up on my account?
  phrasing_ops: 1
  slug: connecteam-schedule-v1-schedulers-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Schedule Unavailabilities API from Connecteam — 1 operation(s) for schedule:v1:schedulers:schedule:schedule unavailabilities.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Schedule Unavailabilities API
  phrasing_intents:
  - id: get_unavailabilities_scheduler_v1_schedulers__schedulerId__unavailabilities_get
    intent: List a schedule's unavailabilities
    question: How do I see when a schedule's users are unavailable?
  phrasing_ops: 1
  slug: connecteam-schedule-v1-schedulers-schedule-schedule-unavailabilities-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Schedule Unavailability API from Connecteam — 2 operation(s) for schedule:v1:schedulers:schedule:schedule unavailability.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Schedule Unavailability API
  phrasing_intents:
  - id: create_scheduler_unavailability_scheduler_v1_schedulers__schedulerId__unavailability_post
    intent: Mark a user unavailable on a schedule
    question: How do I record a staff member as unavailable on a schedule for a date?
  - id: delete_scheduler_unavailability_scheduler_v1_schedulers__schedulerId__unavailability__unavailabilityId__delete
    intent: Delete one unavailability on a schedule
    question: How do I remove a gap from a scheduler's availability?
  phrasing_ops: 2
  slug: connecteam-schedule-v1-schedulers-schedule-schedule-unavailability-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Shift Auto Assign API from Connecteam — 2 operation(s) for schedule:v1:schedulers:schedule:shift auto assign.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Shift Auto Assign API
  phrasing_intents:
  - id: create_autofill_request_scheduler_v1_schedulers__schedulerId__shifts_auto_assign_post
    intent: Request auto-assigning shifts
    question: How do I auto-assign several shifts to staff at once?
  - id: get_autofill_status_scheduler_v1_schedulers__schedulerId__shifts_auto_assign__autoAssignRequestId__get
    intent: Check an auto-assign request
    question: Has my auto-assign request finished processing?
  phrasing_ops: 2
  slug: connecteam-schedule-v1-schedulers-schedule-shift-auto-assign-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Shift Custom Fields API from Connecteam — 1 operation(s) for schedule:v1:schedulers:schedule:shift custom fields.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Shift Custom Fields API
  phrasing_intents:
  - id: get_shift_custom_fields_scheduler_v1_schedulers__schedulerId__custom_fields_get
    intent: List a scheduler's shift custom fields
    question: What custom fields are defined for a schedule's shifts?
  phrasing_ops: 1
  slug: connecteam-schedule-v1-schedulers-schedule-shift-custom-fields-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Shift layers API from Connecteam — 2 operation(s) for schedule:v1:schedulers:schedule:shift layers.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Shift layers API
  phrasing_intents:
  - id: get_shift_layers_scheduler_v1_schedulers__schedulerId__shift_layers_get
    intent: List shift layers on a schedule
    question: What shift layers are defined on a schedule?
  - id: get_shift_layer_values_scheduler_v1_schedulers__schedulerId__shift_layers__layerId__values_get
    intent: List possible values of a shift layer
    question: What values can a shift layer take?
  phrasing_ops: 2
  slug: connecteam-schedule-v1-schedulers-schedule-shift-layers-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Schedule:Shifts:Shifts API from Connecteam — 2 operation(s) for schedule:v1:schedulers:schedule:shifts:shifts.
  name: Connecteam Schedule:v1:Schedulers:Schedule:Shifts:Shifts API
  phrasing_intents:
  - id: get_shifts_scheduler_v1_schedulers__schedulerId__shifts_get
    intent: List shifts on a schedule
    question: What shifts are scheduled for a given time window on a schedule?
  - id: create_shifts_scheduler_v1_schedulers__schedulerId__shifts_post
    intent: Create shifts on a schedule
    question: How do I add new shifts to a schedule?
  - id: delete_shifts_by_ids_scheduler_v1_schedulers__schedulerId__shifts_delete
    intent: Delete shifts from a schedule
    question: How do I remove shifts from a schedule by their IDs?
  - id: update_shifts_scheduler_v1_schedulers__schedulerId__shifts_put
    intent: Update shifts on a schedule
    question: How do I edit existing shifts on a schedule?
  - id: get_shift_by_id_scheduler_v1_schedulers__schedulerId__shifts__shiftId__get
    intent: Get a shift on a schedule
    question: What are the details of one shift on a schedule?
  - id: delete_shift_by_id_scheduler_v1_schedulers__schedulerId__shifts__shiftId__delete
    intent: Delete a shift from a schedule
    question: How do I delete one shift from a schedule?
  phrasing_ops: 6
  slug: connecteam-schedule-v1-schedulers-schedule-shifts-shifts-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v1:Schedulers:Unavailabilities API from Connecteam — 1 operation(s) for schedule:v1:schedulers:unavailabilities.
  name: Connecteam Schedule:v1:Schedulers:Unavailabilities API
  phrasing_intents:
  - id: get_unavailabilities_scheduler_v1_schedulers_user_unavailability_get
    intent: Get a user's unavailabilities
    question: What time-off requests and shifts block a user during a period?
  phrasing_ops: 1
  slug: connecteam-schedule-v1-schedulers-unavailabilities-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v2:Schedulers:Schedule:Shift Auto Assign (V2):Shift Auto Assign API from Connecteam — 2 operation(s) for schedule:v2:schedulers:schedule:shift auto assign (v2):shift auto assign.
  name: Connecteam Schedule:v2:Schedulers:Schedule:Shift Auto Assign (V2):Shift Auto Assign API
  phrasing_intents:
  - id: create_autofill_request_scheduler_v2_schedulers__schedulerId__shifts_auto_assign_post
    intent: Request auto-assigning shifts
    question: How do I auto-assign several shifts to staff at once?
  - id: get_autofill_status_scheduler_v2_schedulers__schedulerId__shifts_auto_assign__autoAssignRequestId__get
    intent: Check an auto-assign request
    question: Which shifts were successfully auto-assigned in my request?
  phrasing_ops: 2
  slug: connecteam-schedule-v2-schedulers-schedule-shift-auto-assign-v2-shift-auto-assign-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v2:Schedulers:Schedule:Shifts (V2):Shifts API from Connecteam — 2 operation(s) for schedule:v2:schedulers:schedule:shifts (v2):shifts.
  name: Connecteam Schedule:v2:Schedulers:Schedule:Shifts (V2):Shifts API
  phrasing_intents:
  - id: get_shifts_scheduler_v2_schedulers__schedulerId__shifts_get
    intent: List shifts on a schedule
    question: What shifts are scheduled on a schedule between two dates?
  - id: create_shifts_scheduler_v2_schedulers__schedulerId__shifts_post
    intent: Create shifts on a schedule
    question: How do I add new shifts to a schedule?
  - id: delete_shifts_by_ids_scheduler_v2_schedulers__schedulerId__shifts_delete
    intent: Delete shifts on a schedule
    question: How do I remove several shifts from a schedule at once?
  - id: update_shifts_scheduler_v2_schedulers__schedulerId__shifts_put
    intent: Update shifts on a schedule
    question: How do I edit several shifts on a schedule at once?
  - id: get_shift_by_id_scheduler_v2_schedulers__schedulerId__shifts__shiftId__get
    intent: Get a shift on a schedule
    question: What are the details of one shift on a schedule?
  - id: delete_shift_by_id_scheduler_v2_schedulers__schedulerId__shifts__shiftId__delete
    intent: Delete a shift from a schedule
    question: How do I remove one shift from a schedule?
  phrasing_ops: 6
  slug: connecteam-schedule-v2-schedulers-schedule-shifts-v2-shifts-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Schedule:v2:Schedulers:Unavailabilities (V2):Unavailabilities API from Connecteam — 1 operation(s) for schedule:v2:schedulers:unavailabilities (v2):unavailabilities.
  name: Connecteam Schedule:v2:Schedulers:Unavailabilities (V2):Unavailabilities API
  phrasing_intents:
  - id: get_unavailabilities_scheduler_v2_schedulers_user_unavailability_get
    intent: Get a user's unavailabilities
    question: What time-off requests and shifts is a user unavailable for?
  phrasing_ops: 1
  slug: connecteam-schedule-v2-schedulers-unavailabilities-v2-unavailabilities-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Settings:v1:Webhook API from Connecteam — 2 operation(s) for settings:v1:webhook.
  name: Connecteam Settings:v1:Webhook API
  phrasing_intents:
  - id: get_webhook_settings_v1_webhooks__webhookId__get
    intent: Get a webhook's settings
    question: What URL and events does a particular webhook send to?
  - id: update_webhook_settings_v1_webhooks__webhookId__put
    intent: Update a webhook's URL or events
    question: How do I change the URL a webhook posts to?
  - id: delete_webhook_settings_v1_webhooks__webhookId__delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: create_webhook_settings_v1_webhooks_post
    intent: Create a webhook
    question: How do I send Connecteam events to my own endpoint?
  - id: get_webhooks_by_type_settings_v1_webhooks_get
    intent: List webhooks for a feature
    question: Which webhooks are set up for a particular feature like users or tasks?
  phrasing_ops: 5
  slug: connecteam-settings-v1-webhook-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Tasks:v1:SubTasks:Tasks:TaskBoards API from Connecteam — 2 operation(s) for tasks:v1:subtasks:tasks:taskboards.
  name: Connecteam Tasks:v1:Sub Tasks:Tasks:Task Boards API
  phrasing_intents:
  - id: get_subtasks_tasks_v1_taskboards__taskBoardId__tasks__taskId__sub_tasks_get
    intent: List the sub-tasks of a task
    question: What sub-tasks belong to a parent task on a task board?
  - id: create_subtask_tasks_v1_taskboards__taskBoardId__tasks__taskId__sub_tasks_post
    intent: Add a sub-task to a task
    question: How do I add a sub-task to a parent task?
  - id: update_subtask_tasks_v1_taskboards__taskBoardId__tasks__taskId__sub_tasks__subTaskId__put
    intent: Update a sub-task
    question: Can I mark an existing sub-task as completed?
  - id: delete_subtask_tasks_v1_taskboards__taskBoardId__tasks__taskId__sub_tasks__subTaskId__delete
    intent: Delete a sub-task
    question: How do I remove a sub-task from a task?
  phrasing_ops: 4
  slug: connecteam-tasks-v1-subtasks-tasks-taskboards-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Tasks:v1:TaskBoards API from Connecteam — 1 operation(s) for tasks:v1:taskboards.
  name: Connecteam Tasks:v1:Task Boards API
  phrasing_intents:
  - id: get_tasks_boards_tasks_v1_taskboards_get
    intent: List task boards
    question: Which task boards exist in my account?
  phrasing_ops: 1
  slug: connecteam-tasks-v1-taskboards-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Tasks:v1:TaskLabels API from Connecteam — 1 operation(s) for tasks:v1:tasklabels.
  name: Connecteam Tasks:v1:Task Labels API
  phrasing_intents:
  - id: get_task_labels_tasks_v1_taskboards__taskBoardId__labels_get
    intent: List labels on a task board
    question: What labels are set up on a task board?
  phrasing_ops: 1
  slug: connecteam-tasks-v1-tasklabels-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Tasks:v1:Tasks:TasksBoards API from Connecteam — 2 operation(s) for tasks:v1:tasks:tasksboards.
  name: Connecteam Tasks:v1:Tasks:Tasks Boards API
  phrasing_intents:
  - id: delete_task_tasks_v1_taskboards__taskBoardId__tasks__taskId__delete
    intent: Delete a task from a task board
    question: How do I remove a task from a task board?
  - id: update_task_tasks_v1_taskboards__taskBoardId__tasks__taskId__put
    intent: Update a task on a task board
    question: How do I change the due date or assignees of a task on a task board?
  - id: get_tasks_tasks_v1_taskboards__taskBoardId__tasks_get
    intent: List tasks on a task board
    question: Which tasks are on a particular task board?
  - id: create_task_tasks_v1_taskboards__taskBoardId__tasks_post
    intent: Create a task on a task board
    question: How do I assign a new task to a user on a task board?
  phrasing_ops: 4
  slug: connecteam-tasks-v1-tasks-tasksboards-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks API from Connecteam — 1 operation(s) for time clock:v1:timeclocks.
  name: Connecteam Time Clock:v1:TimeClocks API
  phrasing_intents:
  - id: get_time_clocks_time_clock_v1_time_clocks_get
    intent: List time clocks
    question: Which time clocks are set up for my account?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ClockIn API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:clockin.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ClockIn API
  phrasing_intents:
  - id: clock_user_in_time_clock_v1_time_clocks__timeClockId__clock_in_post
    intent: Clock an employee in on a time clock
    question: How do I record an employee's start of shift on a time clock?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-clockin-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ClockOut API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:clockout.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ClockOut API
  phrasing_intents:
  - id: clock_user_out_time_clock_v1_time_clocks__timeClockId__clock_out_post
    intent: Clock an employee out of a time clock
    question: How do I record the end of an employee's shift on a time clock?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-clockout-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:GeoFences API from Connecteam — 2 operation(s) for time clock:v1:timeclocks:timeclock:geofences.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:GeoFences API
  phrasing_intents:
  - id: create_geofences_time_clock_v1_time_clocks__timeClockId__geofences_post
    intent: Add geofences to a time clock
    question: How do I add a geo zone to a time clock?
  - id: get_geofences_time_clock_v1_time_clocks__timeClockId__geofences_get
    intent: List geofences on a time clock
    question: Which geofences are set up on a time clock?
  - id: get_geofence_time_clock_v1_time_clocks__timeClockId__geofences__fenceId__get
    intent: Get a geofence on a time clock
    question: What are the details of one geofence on a time clock?
  - id: delete_geo_fence_time_clock_v1_time_clocks__timeClockId__geofences__fenceId__delete
    intent: Delete a geofence from a time clock
    question: How do I remove a geo zone from a time clock?
  phrasing_ops: 4
  slug: connecteam-time-clock-v1-timeclocks-timeclock-geofences-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:Get timesheet totals API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:get timesheet totals.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:Get timesheet totals API
  phrasing_intents:
  - id: get_timesheet_total_hours_time_clock_v1_time_clocks__timeClockId__timesheet_get
    intent: Get total hours worked on a time clock
    question: How many hours did each employee work on a time clock over a date range?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-get-timesheet-totals-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:LockDays API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:lockdays.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:LockDays API
  phrasing_intents:
  - id: update_user_lock_days_time_clock_v1_time_clocks__timeClockId__users__userId__lock_days_put
    intent: Lock or unlock days on a user's time clock
    question: How do I stop a user from editing time on specific dates?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-lockdays-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ManualBreaks API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:manualbreaks.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ManualBreaks API
  phrasing_intents:
  - id: get_manual_breaks_time_clock_v1_time_clocks__timeClockId__manual_breaks_get
    intent: List manual breaks on a time clock
    question: What manual breaks has a time clock recorded?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-manualbreaks-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ManualBreaks:ManualBreakClockIn API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:manualbreaks:manualbreakclockin.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ManualBreaks:ManualBreakClockIn API
  phrasing_intents:
  - id: clock_in_manual_break_time_clock_v1_time_clocks__timeClockId__manual_breaks__manualBreakId__clock_in_post
    intent: Start a manual break for an employee
    question: How do I clock an employee into a manual break on a time clock?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-manualbreaks-manualbreakclockin-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ManualBreaks:ManualBreakClockOut API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:manualbreaks:manualbreakclockout.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ManualBreaks:ManualBreakClockOut API
  phrasing_intents:
  - id: clock_out_manual_break_time_clock_v1_time_clocks__timeClockId__manual_breaks_clock_out_post
    intent: Clock out of a manual break
    question: How do I end a manual break and return to the job?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-manualbreaks-manualbreakclockout-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:ShiftAttachments API from Connecteam — 1 operation(s) for time clock:v1:timeclocks:timeclock:shiftattachments.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:ShiftAttachments API
  phrasing_intents:
  - id: get_shift_attachments_time_clock_v1_time_clocks__timeClockId__shift_attachments_get
    intent: List a time clock's shift attachments
    question: What photos or files are attached to shifts on a time clock?
  phrasing_ops: 1
  slug: connecteam-time-clock-v1-timeclocks-timeclock-shiftattachments-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Clock:v1:TimeClocks:TimeClock:TimeActivities API from Connecteam — 2 operation(s) for time clock:v1:timeclocks:timeclock:timeactivities.
  name: Connecteam Time Clock:v1:TimeClocks:TimeClock:TimeActivities API
  phrasing_intents:
  - id: get_time_activities_time_clock_v1_time_clocks__timeClockId__time_activities_get
    intent: List time activities on a time clock
    question: What shifts and manual breaks were recorded on a time clock between two dates?
  - id: create_time_activities_time_clock_v1_time_clocks__timeClockId__time_activities_post
    intent: Create time activities on a time clock
    question: How do I add a shift or manual break to a time clock?
  - id: update_time_activities_time_clock_v1_time_clocks__timeClockId__time_activities_put
    intent: Update time activities on a time clock
    question: How do I correct a shift or manual break on a time clock?
  - id: delete_time_activity_time_clock_v1_time_clocks__timeClockId__time_activities__timeActivityId__delete
    intent: Delete a time activity from a time clock
    question: How do I remove a shift or manual break from a time clock?
  phrasing_ops: 4
  slug: connecteam-time-clock-v1-timeclocks-timeclock-timeactivities-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Off:v1:Balances API from Connecteam — 2 operation(s) for time off:v1:balances.
  name: Connecteam Time Off:v1:Balances API
  phrasing_intents:
  - id: get_balances_time_off_v1_policy_types__policyTypeId__balances_get
    intent: List time-off balances for a policy type
    question: How much time off does each employee have under a given policy type?
  - id: put_user_balance_time_off_v1_policy_types__policyTypeId__balances__userId__put
    intent: Set a user's time-off balance
    question: How do I set an employee's leave balance to a specific number?
  phrasing_ops: 2
  slug: connecteam-time-off-v1-balances-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Off:v1:PolicyAssignment API from Connecteam — 1 operation(s) for time off:v1:policyassignment.
  name: Connecteam Time Off:v1:PolicyAssignment API
  phrasing_intents:
  - id: assign_user_to_policy_time_off_v1_time_off_policies__timeOffPolicyId__assignments_put
    intent: Assign a user to a time-off policy
    question: How do I give a new employee a time-off balance under a policy?
  phrasing_ops: 1
  slug: connecteam-time-off-v1-policyassignment-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Off:v1:PolicyTypes API from Connecteam — 1 operation(s) for time off:v1:policytypes.
  name: Connecteam Time Off:v1:PolicyTypes API
  phrasing_intents:
  - id: get_policy_groups_time_off_v1_policy_types_get
    intent: List time-off policy types
    question: What types of time-off policies does our account have?
  phrasing_ops: 1
  slug: connecteam-time-off-v1-policytypes-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Time Off:v1:TimeOffRequests API from Connecteam — 2 operation(s) for time off:v1:timeoffrequests.
  name: Connecteam Time Off:v1:TimeOffRequests API
  phrasing_intents:
  - id: list_time_off_requests_time_off_v1_requests_get
    intent: List time-off requests overlapping a date range
    question: Which employees took time off between two dates?
  - id: post_time_off_request_time_off_v1_requests_post
    intent: Request time off under a policy
    question: How do I request a day off for an employee?
  - id: put_time_off_request_time_off_v1_requests__requestId__put
    intent: Update a time-off request
    question: Can I change the dates on an existing time-off request?
  phrasing_ops: 3
  slug: connecteam-time-off-v1-timeoffrequests-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Admins API from Connecteam — 1 operation(s) for users:v1:admins.
  name: Connecteam Users:v1:Admins API
  phrasing_intents:
  - id: invite_admin_users_v1_admins_post
    intent: Promote a user to admin
    question: How do I make an existing user an admin?
  phrasing_ops: 1
  slug: connecteam-users-v1-admins-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Assignments API from Connecteam — 1 operation(s) for users:v1:assignments.
  name: Connecteam Users:v1:Assignments API
  phrasing_intents:
  - id: get_user_assignments_users_v1_users__userId__assignments_get
    intent: List a user's assigned assets
    question: Which tools or equipment has a particular employee been assigned?
  phrasing_ops: 1
  slug: connecteam-users-v1-assignments-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Custom Field Categories API from Connecteam — 1 operation(s) for users:v1:custom field categories.
  name: Connecteam Users:v1:Custom Field Categories API
  phrasing_intents:
  - id: get_custom_fields_users_v1_custom_field_categories_get
    intent: List user custom field categories
    question: What custom field categories exist for users?
  phrasing_ops: 1
  slug: connecteam-users-v1-custom-field-categories-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Custom Fields API from Connecteam — 1 operation(s) for users:v1:custom fields.
  name: Connecteam Users:v1:Custom Fields API
  phrasing_intents:
  - id: get_custom_fields_users_v1_custom_fields_get
    intent: List user custom fields
    question: What custom fields are defined for users?
  - id: create_custom_fields_users_v1_custom_fields_post
    intent: Create user custom fields
    question: How do I add new custom fields to users?
  - id: update_custom_fields_users_v1_custom_fields_put
    intent: Update user custom fields
    question: How do I change the settings of existing user custom fields?
  - id: delete_custom_fields_users_v1_custom_fields_delete
    intent: Delete user custom fields
    question: How do I remove custom fields from users?
  phrasing_ops: 4
  slug: connecteam-users-v1-custom-fields-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Custom Fields:Custom Field options API from Connecteam — 2 operation(s) for users:v1:custom fields:custom field options.
  name: Connecteam Users:v1:Custom Fields:Custom Field options API
  phrasing_intents:
  - id: get_custom_field_options_users_v1_custom_fields__customFieldId__options_get
    intent: List options of a user custom field
    question: What values are available for a dropdown custom field on users?
  - id: create_custom_field_option_users_v1_custom_fields__customFieldId__options_post
    intent: Add an option to a user custom field
    question: How do I add a new value to a user dropdown custom field?
  - id: edit_custom_field_option_users_v1_custom_fields__customFieldId__options__optionId__put
    intent: Rename or disable a user custom field option
    question: Can I rename an existing value in a user custom field?
  - id: delete_custom_field_option_users_v1_custom_fields__customFieldId__options__optionId__delete
    intent: Delete a user custom field option
    question: How do I remove a value from a user custom field?
  phrasing_ops: 4
  slug: connecteam-users-v1-custom-fields-custom-field-options-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Notes API from Connecteam — 1 operation(s) for users:v1:notes.
  name: Connecteam Users:v1:Notes API
  phrasing_intents:
  - id: create_note_users_v1_users__userId__notes_post
    intent: Add a note to a user's profile
    question: How do I add a note to an employee's profile?
  phrasing_ops: 1
  slug: connecteam-users-v1-notes-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Payslips API from Connecteam — 1 operation(s) for users:v1:payslips.
  name: Connecteam Users:v1:Payslips API
  phrasing_intents:
  - id: create_payslip_users_v1_users__userId__payslips_post
    intent: Upload a payslip for a user
    question: How do I upload a payslip for an employee?
  phrasing_ops: 1
  slug: connecteam-users-v1-payslips-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Pending Request Users API from Connecteam — 3 operation(s) for users:v1:pending request users.
  name: Connecteam Users:v1:Pending Request Users API
  phrasing_intents:
  - id: get_pending_users_users_v1_pending_users_get
    intent: List pending user join requests
    question: Which new users have asked to join our team and are waiting on an admin?
  - id: create_pending_users_users_v1_pending_users_post
    intent: Request new users to join
    question: How do I invite new people to join the team through pending requests?
  - id: bulk_delete_pending_users_users_v1_pending_users_delete
    intent: Delete several pending user requests
    question: Can I remove multiple pending user requests at once?
  - id: update_pending_users_status_users_v1_pending_users__put
    intent: Approve or reject pending users
    question: How do I approve or reject several pending users in one request?
  - id: update_pending_user_users_v1_pending_users__pendingUserId__put
    intent: Update a pending user request
    question: Can I edit the details of one pending user request?
  - id: delete_pending_user_users_v1_pending_users__pendingUserId__delete
    intent: Delete a pending user request
    question: How do I hard delete one pending user request?
  phrasing_ops: 6
  slug: connecteam-users-v1-pending-request-users-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Performance API from Connecteam — 1 operation(s) for users:v1:performance.
  name: Connecteam Users:v1:Performance API
  phrasing_intents:
  - id: update_performance_users_v1_users__userId__performance__date__put
    intent: Record a user's performance data for a date
    question: How do I log a team member's performance for a specific day?
  phrasing_ops: 1
  slug: connecteam-users-v1-performance-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Performance Indicators API from Connecteam — 1 operation(s) for users:v1:performance indicators.
  name: Connecteam Users:v1:Performance Indicators API
  phrasing_intents:
  - id: get_indicators_users_v1_performance_indicators_get
    intent: Get performance metric indicators
    question: What performance indicators are available for my account?
  phrasing_ops: 1
  slug: connecteam-users-v1-performance-indicators-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Smart Group Segments API from Connecteam — 1 operation(s) for users:v1:smart group segments.
  name: Connecteam Users:v1:Smart Group Segments API
  phrasing_intents:
  - id: get_smart_group_segments_users_v1_smart_group_segments_get
    intent: List smart group segments
    question: What smart group segments exist in my account?
  - id: create_smart_group_segment_users_v1_smart_group_segments_post
    intent: Create a smart group segment
    question: How do I create a smart group segment with a color?
  phrasing_ops: 2
  slug: connecteam-users-v1-smart-group-segments-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Smart Groups API from Connecteam — 2 operation(s) for users:v1:smart groups.
  name: Connecteam Users:v1:Smart Groups API
  phrasing_intents:
  - id: get_smart_groups_users_v1_smart_groups_get
    intent: List smart groups
    question: Which smart groups exist in my account?
  - id: create_smart_group_users_v1_smart_groups_post
    intent: Create a smart group
    question: How do I create a smart group from a dropdown field?
  - id: update_smart_group_users_v1_smart_groups__smartGroupId__put
    intent: Update a smart group
    question: Can I change the filters on an existing smart group?
  - id: delete_smart_group_users_v1_smart_groups__smartGroupId__delete
    intent: Delete a smart group
    question: How do I remove a smart group I no longer use?
  phrasing_ops: 4
  slug: connecteam-users-v1-smart-groups-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Users:v1:Users API from Connecteam — 2 operation(s) for users:v1:users.
  name: Connecteam Users:v1:Users API
  phrasing_intents:
  - id: get_users_users_v1_users_get
    intent: List users
    question: How do I get every user in my account?
  - id: create_users_users_v1_users_post
    intent: Create users
    question: How do I add new employees to the account?
  - id: archive_users_users_v1_users_delete
    intent: Archive or delete users
    question: How do I archive users instead of deleting them?
  - id: edit_users_users_v1_users_put
    intent: Update users by phone or user ID
    question: How do I update a user's details when I only have their phone number?
  - id: delete_user_users_v1_users__userId__delete
    intent: Delete a single user
    question: How do I permanently delete one user?
  phrasing_ops: 5
  slug: connecteam-users-v1-users-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The OAuth API from Connecteam — 1 operation(s) for oauth.
  name: Connecteam O Auth API
  phrasing_intents:
  - id: oauth_token_docs_oauth_v1_token_post
    intent: Get an access token with client credentials
    question: How do I get an access token for the Connecteam API using my client ID and secret?
  phrasing_ops: 1
  slug: connecteam-oauth-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:PayRulePolicyPayRules API from Connecteam — 1 operation(s) for company policies:v1:payrulepolicypayrules.
  name: Connecteam Company Policies:v1:PayRulePolicyPayRules API
  phrasing_intents:
  - id: add_pay_rule_to_policy_company_policies_v1_pay_rule_policies__payRulePolicyId__pay_rules__payRuleId__put
    intent: Add a pay rule to a pay rule policy
    question: How do I put a pay rule into a pay rule policy?
  - id: remove_pay_rule_from_policy_company_policies_v1_pay_rule_policies__payRulePolicyId__pay_rules__payRuleId__delete
    intent: Remove a pay rule from a pay rule policy
    question: How do I take a pay rule out of a pay rule policy?
  phrasing_ops: 2
  slug: connecteam-company-policies-v1-payrulepolicypayrules-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:PayRules API from Connecteam — 1 operation(s) for company policies:v1:payrules.
  name: Connecteam Company Policies:v1:PayRules API
  phrasing_intents:
  - id: get_pay_rules_company_policies_v1_pay_rules_get
    intent: List pay rules
    question: What pay rules apply to my company?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-payrules-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:SchedulingRuleAssignment API from Connecteam — 1 operation(s) for company policies:v1:schedulingruleassignment.
  name: Connecteam Company Policies:v1:SchedulingRuleAssignment API
  phrasing_intents:
  - id: assign_users_to_policy_company_policies_v1_scheduling_rule_policies__schedulingRulePolicyId__assignments_put
    intent: Assign users to a scheduling rule policy
    question: How do I apply a scheduling rule policy to several users at once?
  - id: list_assignments_company_policies_v1_scheduling_rule_policies__schedulingRulePolicyId__assignments_get
    intent: List assignments of a scheduling rule policy
    question: Which users are assigned to a scheduling rule policy?
  phrasing_ops: 2
  slug: connecteam-company-policies-v1-schedulingruleassignment-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:SchedulingRulePolicies API from Connecteam — 1 operation(s) for company policies:v1:schedulingrulepolicies.
  name: Connecteam Company Policies:v1:SchedulingRulePolicies API
  phrasing_intents:
  - id: get_scheduling_rule_policies_company_policies_v1_scheduling_rule_policies_get
    intent: List scheduling rule policies
    question: Which scheduling rules apply to my account?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-schedulingrulepolicies-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:SchedulingRulePolicy API from Connecteam — 1 operation(s) for company policies:v1:schedulingrulepolicy.
  name: Connecteam Company Policies:v1:SchedulingRulePolicy API
  phrasing_intents:
  - id: delete_scheduling_rule_policy_company_policies_v1_scheduling_rule_policies__schedulingRulePolicyId__delete
    intent: Delete a scheduling rule policy
    question: How do I remove a scheduling rule policy and all its assignments?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-schedulingrulepolicy-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:UserCustomSchedulingRulePolicies API from Connecteam — 1 operation(s) for company policies:v1:usercustomschedulingrulepolicies.
  name: Connecteam Company Policies:v1:UserCustomSchedulingRulePolicies API
  phrasing_intents:
  - id: get_user_scheduling_rule_policies_company_policies_v1_users__userId__scheduling_rule_policies_get
    intent: Get a user's scheduling rule policies
    question: Which scheduling rules apply to a particular employee?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-usercustomschedulingrulepolicies-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:UserWorkingHours API from Connecteam — 1 operation(s) for company policies:v1:userworkinghours.
  name: Connecteam Company Policies:v1:UserWorkingHours API
  phrasing_intents:
  - id: get_user_working_hours_company_policies_v1_users__userId__working_hours_get
    intent: Get a user's working hours
    question: What hours are set for a user?
  - id: set_user_custom_working_hours_company_policies_v1_users__userId__working_hours_put
    intent: Set a user's custom working hours
    question: How do I set custom hours for a user?
  - id: delete_user_custom_working_hours_company_policies_v1_users__userId__working_hours_delete
    intent: Remove a user's custom working hours
    question: How do I clear a user's custom hours?
  phrasing_ops: 3
  slug: connecteam-company-policies-v1-userworkinghours-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:WorkingHoursAssignment API from Connecteam — 2 operation(s) for company policies:v1:workinghoursassignment.
  name: Connecteam Company Policies:v1:WorkingHoursAssignment API
  phrasing_intents:
  - id: assign_users_to_policy_company_policies_v1_working_hours_policies__workingHoursPolicyId__assignments_put
    intent: Assign users to a working hours policy
    question: How do I apply a working hours policy to several employees at once?
  - id: unassign_user_from_policy_company_policies_v1_working_hours_policies__workingHoursPolicyId__assignments__userId__delete
    intent: Unassign a user from a working hours policy
    question: Can I remove one employee from a working hours policy without losing their custom hours?
  phrasing_ops: 2
  slug: connecteam-company-policies-v1-workinghoursassignment-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Company Policies:v1:WorkingHoursPolicies API from Connecteam — 1 operation(s) for company policies:v1:workinghourspolicies.
  name: Connecteam Company Policies:v1:WorkingHoursPolicies API
  phrasing_intents:
  - id: get_working_hours_policies_company_policies_v1_working_hours_policies_get
    intent: List working hours policies
    question: What working hours policies are set up for my account?
  phrasing_ops: 1
  slug: connecteam-company-policies-v1-workinghourspolicies-api
- baseURL: https://api.connecteam.com
  baseurl_source: declared
  description: The Documents:v1:Documents API from Connecteam — 3 operation(s) for documents:v1:documents.
  name: Connecteam Documents:v1:Documents API
  phrasing_intents:
  - id: get_documents_documents_v1_documents_get
    intent: List document templates
    question: Which document templates am I allowed to view?
  - id: get_user_documents_documents_v1_user_documents_get
    intent: List users' document assignments
    question: Which employees have been assigned a given document?
  - id: put_user_document_entry_documents_v1_users__userId__documents__documentId__entry_put
    intent: Upload a document entry for a user
    question: How do I upload a file for an employee's document?
  phrasing_ops: 3
  slug: connecteam-documents-v1-documents-api
artifact_total: 98
asyncapis:
- description: ''
  name: Connecteam Events Webhooks
  slug: connecteam-events-webhooks
collections:
- collection_type: open
  name: Connecteam API documentation
  slug: open-connecteam-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/connecteam/capabilities/connecteam-capability-edges.yml
  title: Connecteam Business Capability Map
  type: CapabilityMap
  url: capabilities/connecteam-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/connecteam/agentic-access/connecteam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connecteam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/connecteam/security/connecteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connecteam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/connecteam/scopes/connecteam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/connecteam-scopes.yml
- group: auth
  href: https://artifacts.apis.io/connecteam/authentication/connecteam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connecteam-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://connecteam.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.connecteam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.connecteam.com/docs/introduction-1
- group: docs
  title: ''
  type: APIReference
  url: https://developer.connecteam.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.connecteam.com/docs/introduction-1
- group: operate
  title: ''
  type: Support
  url: https://help.connecteam.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.connecteam.com/en/
- group: company
  title: ''
  type: Blog
  url: https://connecteam.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Connecteam
- group: commercial
  title: ''
  type: Pricing
  url: https://connecteam.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://connecteam.com/employee-app-360-funnel/
- group: start
  title: ''
  type: Login
  url: https://connecteam.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://connecteam.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://connecteam.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://connecteam.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.connecteam.com/changelog
- group: auth
  href: https://artifacts.apis.io/connecteam/security/connecteam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/connecteam-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://connecteam.com/trust-center/
- group: agent
  href: https://artifacts.apis.io/connecteam/llms/connecteam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connecteam-llms.txt
- group: agent
  href: https://artifacts.apis.io/connecteam/well-known/connecteam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connecteam-well-known.yml
- group: other
  href: https://artifacts.apis.io/connecteam/well-known/connecteam-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/connecteam-api-catalog.json
- group: build
  href: https://artifacts.apis.io/connecteam/packages/connecteam-packages.yml
  title: ''
  type: Packages
  url: packages/connecteam-packages.yml
- group: design
  href: https://artifacts.apis.io/connecteam/conventions/connecteam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connecteam-conventions.yml
- group: operate
  href: https://artifacts.apis.io/connecteam/rate-limits/connecteam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/connecteam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/connecteam/plans/connecteam-plans.yml
  title: ''
  type: Plans
  url: plans/connecteam-plans.yml
- group: design
  href: https://artifacts.apis.io/connecteam/errors/connecteam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connecteam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connecteam/lifecycle/connecteam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connecteam-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/connecteam/changelog/connecteam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connecteam-changelog.yml
- group: design
  href: https://artifacts.apis.io/connecteam/conformance/connecteam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connecteam-conformance.yml
- group: design
  href: https://artifacts.apis.io/connecteam/data-model/connecteam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/connecteam-data-model.yml
- group: other
  href: https://artifacts.apis.io/connecteam/overlays/connecteam-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/connecteam-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/connecteam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/connecteam/asyncapi/connecteam-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/connecteam-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/connecteam/mcp/connecteam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connecteam-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/connecteam/terms/connecteam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connecteam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connecteam/privacy/connecteam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connecteam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connecteam/compliance/connecteam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/connecteam-compliance.yml
- group: other
  href: https://artifacts.apis.io/connecteam/eligibility/connecteam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connecteam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/connecteam/ai-preferences/connecteam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/connecteam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/connecteam/data-license/connecteam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connecteam-data-license.yml
created: '2026-08-01'
description: Connecteam is a mobile-first workforce management platform for deskless and non-desk teams, bundling time clock and GPS timesheets, job scheduling, task boards, digital forms and checklists, chat and company communication, HR onboarding, time off, pay rates and sales data into three purchasable hubs (Operations, Communications, HR & Skills). Its public REST API at api.connecteam.com is described by an OpenAPI 3.1 contract covering 145 operations across 98 paths, authenticated either with a company X-API-KEY header or OAuth 2.0 client-credentials tokens scoped across 61 named permissions, and it declares 41 webhook events for time activity, shifts, users, tasks, forms and chat. API access is gated to the Expert plan and above, with per-plan rate limits surfaced in x-ratelimit-* response headers.
finops:
- has_sources: true
  method: derived
  name: Connecteam Finops
  primary_unit: first 30 users
  service_category: ''
  slug: connecteam-finops
  template: false
image: https://connecteam.com/wp-content/uploads/2024/03/Share-image-homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.connecteam.com over HTTP; 3 tools listed.
  name: Connecteam MCP Server
  slug: connecteam
modified: '2026-09-16'
name: Connecteam
nav: Providers
network: true
overview: 'Connecteam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Account API, Assets:v1:Asset API, Attachments:v1:Files API, and 76 more. Tagged areas include Company, Workforce Management, Human Resources, Time Tracking, and Scheduling.


  The Connecteam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Connecteam''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Connecteam Plans
  plan_count: 14
  slug: connecteam-plans
- name: Connecteam Price Estimates
  plan_count: 0
  slug: connecteam-price-estimates
random_paper: 13
rate_limits:
- limit_count: 6
  name: Connecteam Rate Limits
  slug: connecteam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Connecteam API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: connecteam-rules
scopes:
- name: Connecteam Scopes
  scope_count: 62
  slug: connecteam-scopes
  summary_line: 62 scopes · clientCredentials
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.8
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 69.1
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 98.7
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/connecteam/connecteam-2026-08-07T163740.png
security:
- kind: authentication
  name: Connecteam Authentication
  slug: connecteam-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Connecteam Domain Security
  slug: connecteam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Connecteam Trust Center
  slug: connecteam-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, GDPR, HIPAA, CCPA, PCI DSS
skill_count: 6
skills:
- name: Build and publish a shift schedule
  slug: connecteam-build-a-schedule
  url: https://artifacts.apis.io/connecteam/skills/connecteam-build-a-schedule.md
- name: Collect and export digital form submissions
  slug: connecteam-collect-form-submissions
  url: https://artifacts.apis.io/connecteam/skills/connecteam-collect-form-submissions.md
- name: Manage time-off policies, balances and requests
  slug: connecteam-manage-time-off
  url: https://artifacts.apis.io/connecteam/skills/connecteam-manage-time-off.md
- name: Onboard a new employee into Connecteam
  slug: connecteam-onboard-employee
  url: https://artifacts.apis.io/connecteam/skills/connecteam-onboard-employee.md
- name: Subscribe to Connecteam webhooks
  slug: connecteam-subscribe-to-events
  url: https://artifacts.apis.io/connecteam/skills/connecteam-subscribe-to-events.md
- name: Clock employees in and out and reconcile timesheets
  slug: connecteam-time-clock-timesheets
  url: https://artifacts.apis.io/connecteam/skills/connecteam-time-clock-timesheets.md
slug: connecteam
tags:
- Company
- Workforce Management
- Human Resources
- Time Tracking
- Scheduling
- Employee Communication
- Task Management
- Forms
- Deskless
- Software-as-a-Service
website: https://connecteam.com/
---
