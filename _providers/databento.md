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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 2
  name: Databento Agentic Access
  operation_count: 279
  slug: databento-agentic-access
  summary_line: 279 operations · 91 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: 'Low-latency live market data delivered over a raw TCP binary streaming protocol using Databento Binary Encoding (DBN) - the same normalized schemas as the historical API. Sessions authenticate with a '
  name: Databento Live Streaming API
  slug: databento-live-streaming-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: Reference and non-price data that complements the market data feeds - a security master (instrument definitions and identifiers), corporate actions (splits, dividends, symbol changes, and other events
  name: Databento Reference API
  phrasing_intents:
  - id: securityMasterGetRange
    intent: Get point-in-time security master records
    question: What instrument definitions and identifiers were in effect for a symbol on a given day?
  - id: securityMasterGetLast
    intent: Get the latest security master records
    question: What is the most recent security master record for a symbol?
  - id: corporateActionsGetRange
    intent: Get corporate action events over a date range
    question: What splits, dividends or symbol changes happened to a symbol between two dates?
  - id: adjustmentFactorsGetRange
    intent: Get price and volume adjustment factors
    question: How do I get the adjustment factors used to back-adjust a series?
  phrasing_ops: 4
  slug: databento-reference-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The adjustment_factors API from Databento — 1 operation(s) for adjustment_factors.
  name: Databento Adjustment Factors API
  phrasing_intents:
  - id: query_adjustment_factors_range_v0_adjustment_factors_get_range_post
    intent: Get adjustment factors for a date range
    question: What adjustment factors apply to a stock between two dates?
  phrasing_ops: 1
  slug: databento-adjustment-factors-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The analytics API from Databento — 1 operation(s) for analytics.
  name: Databento Analytics API
  phrasing_intents:
  - id: create_usage_collect_entry_v0_analytics_collect_post
    intent: Send a usage analytics event
    question: How do I send a usage analytics event from my app?
  phrasing_ops: 1
  slug: databento-analytics-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The auth API from Databento — 12 operation(s) for auth.
  name: Databento Auth API
  phrasing_intents:
  - id: login_v0_auth_login_post
    intent: Log in to Databento
    question: How do I log in to Databento with a username and password?
  - id: logout_v0_auth_logout_post
    intent: Log out of Databento
    question: How do I log out of my Databento session?
  - id: recover_account_v0_auth_recover__email__post
    intent: Recover a forgotten account
    question: How do I reset my password if I forgot my account email?
  - id: reset_password_v0_auth_reset_password_post
    intent: Reset a password with a token
    question: How do I set a new password using the token from a recovery email?
  - id: confirm_email_resend_v0_auth_confirm_email_resend_post
    intent: Resend the email confirmation link
    question: How do I get another confirmation email sent to my inbox?
  - id: confirm_email_otp_v0_auth_confirm_email_otp_post
    intent: Confirm an email with an OTP
    question: How do I confirm my email address with a one-time code?
  - id: confirm_email_token_v0_auth_confirm_email_token_post
    intent: Confirm an email with a token
    question: How do I confirm my email address using the token from the confirmation email?
  - id: authenticate_cram_v0_auth_cram_post
    intent: Authenticate with a Cram challenge
    question: How do I authenticate against a dataset using a Cram challenge?
  phrasing_ops: 12
  slug: databento-auth-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The billing API from Databento — 14 operation(s) for billing.
  name: Databento Billing API
  phrasing_intents:
  - id: get_dashboard_data_v0_billing_dashboard_get
    intent: View the billing dashboard
    question: What is my current billing balance and usage?
  - id: list_invoice_v0_billing_invoices_get
    intent: List past invoices
    question: What invoices have I been billed for in the past?
  - id: upcoming_invoice_v0_billing_upcoming_invoice_get
    intent: View the upcoming invoice
    question: How much will my next invoice be?
  - id: get_invoice_detail_v0_billing_invoice__invoice_id__get
    intent: Get an invoice's details
    question: What are the line items on a specific invoice?
  - id: events_v0_billing_events_post
    intent: Handle Stripe billing webhook events
    question: How do I process a Stripe billing webhook event?
  - id: tin_updated_v0_billing_tin_post
    intent: Update my tax identification number
    question: How do I change my company's tax ID?
  - id: get_credit_activity_v0_billing_credits_get
    intent: View credit activity
    question: What credits have I used or earned?
  - id: read_team_budget_v0_billing_team_budget_get
    intent: Read the team budget
    question: What is my team's current budget?
  phrasing_ops: 19
  slug: databento-billing-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The corporate_actions API from Databento — 1 operation(s) for corporate_actions.
  name: Databento Corporate Actions API
  phrasing_intents:
  - id: query_corporate_actions_range_v0_corporate_actions_get_range_post
    intent: Query corporate actions over a date range
    question: What dividends and splits were declared for a stock between two dates?
  - id: corporate_action_list_fields_v0_corporate_actions_list_events_get
    intent: List corporate action event types
    question: Which corporate action event types can I request?
  - id: corporate_action_list_enums_v0_corporate_actions_list_enums_get
    intent: List corporate action enum values
    question: What values can I use for corporate action event types?
  phrasing_ops: 3
  slug: databento-corporate-actions-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The Databento OpenAPI Specification API from Databento — 1 operation(s) for databento openapi specification.
  name: Databento OpenAPI Specification API
  phrasing_intents:
  - id: read_api_root_v0__get
    intent: Read the API root
    question: What does the Databento API root return?
  phrasing_ops: 1
  slug: databento-databento-openapi-specification-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The dataset API from Databento — 17 operation(s) for dataset.
  name: Databento Dataset API
  phrasing_intents:
  - id: get_dataset_file_sample_v0_dataset_sample_download__dataset___schema__get
    intent: Download a sample file of a dataset
    question: Can I download a sample file of a dataset in a particular schema?
  - id: get_dataset_sample_v0_dataset_sample_get
    intent: Preview a dataset sample
    question: Can I preview a few rows of a dataset before subscribing?
  - id: get_dataset_profile_v0_dataset_dataset_profile__dataset_id__get
    intent: Get a dataset's profile
    question: What does a dataset's profile contain?
  - id: get_dataset_details_v0_dataset_dataset_details__dataset_id__get
    intent: Get a dataset's details
    question: What are the details of a dataset, like its description and pricing?
  - id: get_all_schemas_v0_dataset_schemas_get
    intent: List all dataset schemas
    question: What schemas are available across all datasets?
  - id: get_dataset_supported_schemas_v0_dataset_schema__dataset_id__get
    intent: List a dataset's supported schemas
    question: Which schemas does a dataset support?
  - id: get_dataset_catalog_v0_dataset_catalog_get
    intent: List available datasets
    question: Which datasets are available to subscribe to?
  - id: get_service_offering_catalog_v0_dataset_service_catalog_get
    intent: List service offering catalogs
    question: What service offerings are available for datasets?
  phrasing_ops: 17
  slug: databento-dataset-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The display API from Databento — 1 operation(s) for display.
  name: Databento Display API
  phrasing_intents:
  - id: get_search_bar_config_v0_display_configuration_get
    intent: Get the search bar configuration
    question: What does the search bar configuration look like?
  phrasing_ops: 1
  slug: databento-display-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The docs API from Databento — 3 operation(s) for docs.
  name: Databento Docs API
  phrasing_intents:
  - id: docs_search_combo_v0_docs_search_post
    intent: Search compiled documentation
    question: How do I search the compiled docs for a term in a language?
  - id: docs_search_combo_v3_v0_docs_search_v3_post
    intent: Search compiled docs (v3)
    question: Can I search the compiled docs with the v3 search endpoint?
  - id: docs_search_compiled_endpoint_v0_docs_search_v4_post
    intent: Search compiled docs (v4)
    question: Can I search the compiled docs with the v4 search endpoint?
  - id: docs_download_v0_docs_download_get
    intent: Download compiled documentation
    question: How do I download the compiled docs for one language?
  phrasing_ops: 4
  slug: databento-docs-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The instrument API from Databento — 3 operation(s) for instrument.
  name: Databento Instrument API
  phrasing_intents:
  - id: get_instrument_list_v0_instrument_instrument_list_get
    intent: Look up an instrument by symbol
    question: What instrument ID does a symbol like SPX500 map to?
  - id: get_related_datasets_v0_instrument_related_datasets__dataset___asset_class___instrument__get
    intent: Find datasets that cover an instrument
    question: Which other datasets include a given instrument?
  - id: validate_instrument_v0_instrument_validate__dataset___asset_class___instrument__get
    intent: Check whether an instrument exists
    question: Is a given instrument symbol valid for a dataset?
  phrasing_ops: 3
  slug: databento-instrument-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The latency API from Databento — 6 operation(s) for latency.
  name: Databento Latency API
  phrasing_intents:
  - id: get_latency_histogram_v0_latency_histogram__datacenter__get
    intent: Get a latency histogram for a datacenter
    question: How much latency do I see from a specific datacenter over a time range?
  - id: get_last_latency_json_v0_latency_last_json_get
    intent: Get the latest latency JSON
    question: What is the most recent latency measurement in JSON format?
  - id: get_last_latency_text_v0_latency_last_txt_get
    intent: Get the latest latency text
    question: Can I get the latest latency as plain text?
  - id: get_latency_chart_v0_latency_chart_get
    intent: Get a latency chart for a location
    question: How has latency changed over time for a location?
  - id: get_latency_percentile_history_v0_latency_percentile_history_get
    intent: Get latency percentile history
    question: What has latency looked like over time for a location?
  - id: get_valid_arguments_v0_latency_valid_arguments_get
    intent: List valid latency chart arguments
    question: Which datacenters and locations can I chart latency for?
  phrasing_ops: 6
  slug: databento-latency-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The licensing API from Databento — 12 operation(s) for licensing.
  name: Databento Licensing API
  phrasing_intents:
  - id: get_data_licensing_view_v0_licensing_me_get
    intent: View my data licensing account
    question: What data licenses do I currently hold?
  - id: get_available_data_licenses_v0_licensing_available_licenses_get
    intent: List licenses available to me
    question: Which data licenses can I subscribe to?
  - id: get_data_licensing_subscription_status_v0_licensing_me_status_get
    intent: Check my data licensing subscription status
    question: Is my data license subscription active?
  - id: get_public_licensing_document_v0_licensing_documents__group___filename__get
    intent: Read a public licensing document
    question: What does the public license document say?
  - id: get_data_license_template_v0_licensing_templates__provider___filename__get
    intent: Download a license template
    question: Can I download a license template for a dataset?
  - id: get_pdf_preview_v0_licensing_me_preview_get
    intent: Preview my data license PDF
    question: Can I preview my data license as a PDF?
  - id: download_license_file_v0_licensing_me_files__provider___name___kind___date__get
    intent: Download a data license file
    question: Can I download my data license file?
  - id: upload_license_files_v0_licensing_me_files__provider___name___kind___date__post
    intent: Upload license files for a subscription
    question: How do I upload license files for a data license?
  phrasing_ops: 13
  slug: databento-licensing-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The log_post_param_vals API from Databento — 70 operation(s) for log_post_param_vals.
  name: Databento Log Post Param Vals API
  phrasing_intents:
  - id: submit_batch_request_with_token_auth_v0_batch_me_post
    intent: Submit a batch request with a token
    question: How do I request a large historical data file by batch?
  - id: list_batch_jobs_with_auth_token_v0_batch_me_get
    intent: List my own batch jobs
    question: Which batch jobs have I submitted?
  - id: submit_batch_request_with_basic_auth_v0_batch_submit_job_post
    intent: Submit a batch download job using basic auth
    question: How do I start a batch download job to request historical data?
  - id: list_batch_jobs_v0_batch_list_jobs_get
    intent: List all batch jobs
    question: Which batch jobs are running across the account?
  - id: get_job_progress_by_id_v0_batch_progress__job_id__get
    intent: Get progress of a batch job
    question: How far along is a batch job I submitted?
  - id: get_batch_files_for_job_v0_batch_files__job_id__get
    intent: List files of a batch job
    question: Where are the files of a completed batch job?
  - id: list_batch_job_files_with_basic_auth_v0_batch_list_files_get
    intent: List files produced by a batch job
    question: Which files did my batch job produce?
  - id: get_job_description_by_id_v0_batch_me_job_description__job_id__get
    intent: Get a batch job's description
    question: What symbols and schema did a batch job request?
  phrasing_ops: 80
  slug: databento-log-post-param-vals-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The registration API from Databento — 9 operation(s) for registration.
  name: Databento Registration API
  phrasing_intents:
  - id: peek_team_invitation_v0_registration_teams_invitation_peek_get
    intent: Preview a team invitation
    question: Is a team invitation still valid before I claim it?
  - id: close_trial_v0_registration_teams_close_trial_post
    intent: Close a trial account
    question: How do I end a trial and pay for my account?
  - id: claim_trial_invitation_v0_registration_teams_claim_trial_post
    intent: Claim a trial invitation
    question: How do I claim a trial invitation with my email and password?
  - id: complete_team_invitation_registration_v0_registration_teams__invitation_code__complete_post
    intent: Complete registration from a team invitation
    question: How do I finish signing up after accepting a team invitation?
  - id: register_account_v0_registration_register_post
    intent: Register a new account
    question: How do I sign up for a new account?
  - id: add_contact_for_user_signup_v0_registration_register_contact_post
    intent: Add contact details to a signup
    question: How do I add my company address and phone to the signup?
  - id: get_contact_for_user_signup_v0_registration_register_contact_get
    intent: Get the contact form for a signup
    question: What contact details does the signup wizard ask for?
  - id: add_billing_to_signup_wizard_v0_registration_register_billing_post
    intent: Add billing to the signup wizard
    question: How do I add a billing address to the signup wizard?
  phrasing_ops: 10
  slug: databento-registration-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The security_master API from Databento — 2 operation(s) for security_master.
  name: Databento Security Master API
  phrasing_intents:
  - id: query_security_master_last_v0_security_master_get_last_post
    intent: Get the latest security master record
    question: What is the most recent security master record for a symbol?
  - id: query_security_master_pit_range_v0_security_master_get_range_post
    intent: Get security master records over a time range
    question: Can I pull security master records for a date range?
  phrasing_ops: 2
  slug: databento-security-master-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The teams API from Databento — 11 operation(s) for teams.
  name: Databento Teams API
  phrasing_intents:
  - id: get_team_members_view_v0_teams_me_members_get
    intent: List members of my team
    question: Who are the members of the team I belong to?
  - id: get_team_member_v0_teams_me_members__user_id__get
    intent: Get one team member
    question: What role and status does a specific teammate have?
  - id: update_team_member_v0_teams_me_members__user_id__patch
    intent: Change a team member's role or limit
    question: Can I change a teammate's role or monthly data limit?
  - id: delete_member_v0_teams_me_members__user_id__delete
    intent: Remove a team member
    question: How do I remove someone from my team?
  - id: get_team_details_v0_teams_me_get
    intent: Get my team's details
    question: What is the name of the team I belong to?
  - id: update_team_details_v0_teams_me_patch
    intent: Rename my team or change its contact
    question: Can I rename the team I belong to?
  - id: delete_team_v0_teams_me_delete
    intent: Delete my team
    question: How do I delete the team I belong to?
  - id: get_contact_v0_teams_me_contact_get
    intent: Get my team's contact details
    question: What address and phone number is on file for my team?
  phrasing_ops: 18
  slug: databento-teams-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The usage API from Databento — 11 operation(s) for usage.
  name: Databento Usage API
  phrasing_intents:
  - id: get_request_time_creation_v0_usage_request_timestamps_get
    intent: Get when requests were created
    question: When were my requests actually created, not just received?
  - id: get_request_time_creation_team_v0_usage_teams_request_timestamps_get
    intent: Get team request creation times
    question: Can I see when my team's requests were created?
  - id: get_data_usage_recent_v0_usage_recent_get
    intent: Get recent data usage
    question: How much data have I used recently?
  - id: get_team_members_data_usage_recent_v0_usage_teams_recent_get
    intent: Get team members' recent data usage
    question: Can I see each member of my team's recent data usage?
  - id: get_data_usage_past_report_v0_usage_past_report_get
    intent: Get a past data usage report
    question: Can I get a historical data usage report for a date range?
  - id: get_data_usage_team_past_report_v0_usage_teams_past_report_get
    intent: Get a team's past usage report
    question: Where can I see a team's past data usage for a period?
  - id: get_data_usage_report_v0_usage_report_get
    intent: Get a data usage report
    question: What is my data usage across products for a date range?
  - id: get_team_members_data_usage_report_v0_usage_teams_report_get
    intent: Get a team members usage report
    question: Can I get a usage report broken down by my team members?
  phrasing_ops: 11
  slug: databento-usage-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The users API from Databento — 28 operation(s) for users.
  name: Databento Users API
  phrasing_intents:
  - id: read_current_user_v0_users_me_get
    intent: Get my own user profile
    question: Who am I logged in as on Databento?
  - id: update_current_user_name_v0_users_me_name_put
    intent: Update my own name
    question: How do I change the name on my own account?
  - id: get_email_update_intent_v0_users_me_email_update_intent_get
    intent: Check my pending email change
    question: Is there an email change waiting on my account?
  - id: create_email_update_intent_v0_users_me_email_update_intent_post
    intent: Request an email change
    question: How do I change the email on my account?
  - id: delete_email_update_intent_v0_users_me_email_update_intent_delete
    intent: Cancel a pending email change
    question: How do I cancel an email change I requested?
  - id: get_email_update_intent_detail_v0_users_email_update_get
    intent: Check an email change request
    question: What is the status of an email change request?
  - id: update_user_email_v0_users_email_update_put
    intent: Confirm an email change
    question: How do I confirm the email change I requested?
  - id: update_current_user_password_v0_users_me_password_put
    intent: Change my own password
    question: How do I change the password on my own account?
  phrasing_ops: 36
  slug: databento-users-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The oauth API from Databento, for oauth.
  name: Databento OAuth API
  phrasing_intents:
  - id: login_v0_oauth_login_get
    intent: Start the OAuth login flow for a user
    question: How do I begin the OAuth login process for a user?
  - id: consent_v0_oauth_consent_get
    intent: Show the OAuth consent screen
    question: How do I show the user the OAuth consent screen?
  - id: consent_action_v0_oauth_consent_post
    intent: Accept or decline an OAuth consent challenge
    question: How do I accept an OAuth consent challenge?
  - id: consent_info_v0_oauth_consent_info_get
    intent: Get details of an OAuth consent challenge
    question: What scopes and audiences does an OAuth consent challenge cover?
  - id: register_client_v0_oauth_register_post
    intent: Register an OAuth client
    question: How do I register a new OAuth client?
  - id: verified_apps_v0_oauth_verified_apps_get
    intent: List verified OAuth apps
    question: Which OAuth apps are verified by Databento?
  - id: get_permissions_v0_oauth_permissions__permission_type__get
    intent: Get a permission type's settings
    question: What settings does a given permission type have?
  - id: update_permissions_v0_oauth_permissions__permission_type__post
    intent: Update a permission type's settings
    question: How do I change the settings of a permission type?
  phrasing_ops: 14
  slug: databento-oauth-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The .well Known API from Databento, for .well known.
  name: Databento .well Known API
  phrasing_intents:
  - id: well_known_resources__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource URL
    question: Where is the OAuth protected resource URL for Databento?
  phrasing_ops: 1
  slug: databento-well-known-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The Batch API from Databento — 16 operation(s) for batch.
  name: Databento Batch API
  phrasing_intents:
  - id: batchSubmitJob
    intent: Submit a batch job for flat files
    question: How do I request a large historical data download as flat files?
  - id: batchListJobs
    intent: List batch jobs (legacy endpoint)
    question: What batch jobs have I submitted with the older batch endpoint?
  - id: batchListFiles
    intent: List output files of a completed batch job
    question: Where are the files from a batch job I already completed?
  - id: submit_batch_request_with_token_auth_v0_batch_me_post
    intent: Submit a batch request with a token (v0)
    question: How do I request historical data with my auth token?
  - id: list_batch_jobs_with_auth_token_v0_batch_me_get
    intent: List my batch jobs (v0)
    question: How do I see the batch jobs submitted under my auth token?
  - id: submit_batch_request_with_basic_auth_v0_batch_submit_job_post
    intent: Submit a batch request with basic auth (v0)
    question: How do I submit a batch job using basic auth?
  - id: list_batch_jobs_v0_batch_list_jobs_get
    intent: List batch jobs (v0)
    question: What batch jobs exist on the v0 batch endpoint?
  - id: get_job_progress_by_id_v0_batch_progress__job_id__get
    intent: Check progress of a batch job
    question: How far along is a batch job I submitted?
  phrasing_ops: 17
  slug: databento-batch-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The Metadata API from Databento — 21 operation(s) for metadata.
  name: Databento Metadata API
  phrasing_intents:
  - id: listPublishers
    intent: List data publishers
    question: Which data publishers are available to subscribe to?
  - id: listDatasets
    intent: List available datasets
    question: What dataset codes are available for a given date range?
  - id: listSchemas
    intent: List record schemas for a dataset
    question: Which record schemas exist for a given dataset?
  - id: listFields
    intent: List fields of a record schema
    question: What fields make up a record schema, and can I choose the encoding?
  - id: listUnitPrices
    intent: List per-unit prices for a dataset
    question: How much does each data schema and feed mode of a dataset cost per unit?
  - id: getDatasetCondition
    intent: Check a dataset's data quality per day
    question: Is a dataset's data available, degraded, pending or missing for each day?
  - id: getDatasetRange
    intent: Get a dataset's earliest and latest available time
    question: When does a dataset's data start and end?
  - id: getRecordCount
    intent: Estimate how many records a query would return
    question: How many records would a timeseries query return without streaming the data?
  phrasing_ops: 24
  slug: databento-metadata-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The symbology API from Databento — 2 operation(s) for symbology.
  name: Databento Symbology API
  phrasing_intents:
  - id: symbologyResolve
    intent: Resolve symbols between symbology types
    question: How do I map raw symbols to instrument IDs for a date range?
  - id: post_resolve_symbology_mappings_v0_symbology_resolve_post
    intent: Resolve symbols via POST
    question: Is there a v0 POST endpoint for resolving symbols?
  - id: get_resolve_symbology_mappings_v0_symbology_resolve_get
    intent: Resolve symbols via GET
    question: Can I resolve symbols between symbology types with a GET request?
  phrasing_ops: 3
  slug: databento-symbology-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The Time Series API from Databento — 2 operation(s) for time series.
  name: Databento Time Series API
  phrasing_intents:
  - id: timeseriesGetRange
    intent: Stream historical time-series records
    question: How do I stream historical trades or bars for a symbol over a date range?
  - id: timeseriesGetRangePost
    intent: Stream time-series records with a POST body
    question: Can I send a long list of symbols in a POST body to stream time-series data?
  - id: post_get_range_v0_timeseries_get_range_post
    intent: Request a timeseries range via POST body
    question: Can I POST a date range and symbols to get timeseries data?
  - id: get_range_v0_timeseries_get_range_get
    intent: Query timeseries data by date range
    question: How do I pull tick data for a ticker over a specific date range?
  phrasing_ops: 4
  slug: databento-time-series-api
artifact_total: 118
collections:
- collection_type: postman
  name: Databento Historical and Reference Batch API
  slug: postman-databento-batch-api
- collection_type: postman
  name: Databento Historical and Reference Batch Metadata API
  slug: postman-databento-metadata-api
- collection_type: postman
  name: Databento Historical and Batch Reference API
  slug: postman-databento-reference-api
- collection_type: postman
  name: Databento Historical and Reference Batch Symbology API
  slug: postman-databento-symbology-api
- collection_type: postman
  name: Databento Historical and Reference Batch Timeseries API
  slug: postman-databento-timeseries-api
- collection_type: open
  name: Databento Historical and Reference Batch API
  slug: open-databento-batch-api
- collection_type: open
  name: Databento Historical and Reference Batch Metadata API
  slug: open-databento-metadata-api
- collection_type: open
  name: Databento OpenAPI specification
  slug: open-databento-platform-openapi-official
- collection_type: open
  name: Databento Historical and Batch Reference API
  slug: open-databento-reference-api
- collection_type: open
  name: Databento Historical and Reference Batch Symbology API
  slug: open-databento-symbology-api
- collection_type: open
  name: Databento Historical and Reference Batch Timeseries API
  slug: open-databento-timeseries-api
- collection_type: open
  name: Databento Historical and Reference API
  slug: open-databento
common:
- group: design
  href: https://artifacts.apis.io/databento/rules/databento-rules.yml
  title: ''
  type: Spectral
  url: rules/databento-rules.yml
- group: design
  href: https://artifacts.apis.io/databento/json-ld/databento-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/databento-context.jsonld
- group: design
  href: https://artifacts.apis.io/databento/vocabulary/databento-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databento-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/databento/well-known/databento-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databento-well-known.yml
- group: other
  href: https://artifacts.apis.io/databento/hosts/databento-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databento-hosts.yml
- group: build
  href: https://artifacts.apis.io/databento/integrations/databento-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/databento-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/databento/vendors/databento-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databento-vendors.yml
- group: other
  href: https://artifacts.apis.io/databento/capabilities/databento-capability-edges.yml
  title: Databento Business Capability Map
  type: CapabilityMap
  url: capabilities/databento-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/databento/overview
- group: docs
  href: https://artifacts.apis.io/databento/openapi/_original/databento-platform-openapi-official.json
  title: Official Databento platform OpenAPI (hist.databento.com/openapi.json)
  type: OpenAPI
  url: openapi/_original/databento-platform-openapi-official.json
- group: other
  href: https://artifacts.apis.io/databento/overlays/databento-platform-official-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/databento-platform-official-overlay.yaml
- group: build
  href: https://artifacts.apis.io/databento/packages/databento-packages.yml
  title: ''
  type: Packages
  url: packages/databento-packages.yml
- group: build
  href: https://artifacts.apis.io/databento/packages/databento-packages.yml
  title: ''
  type: SDKs
  url: packages/databento-packages.yml
- group: agent
  href: https://artifacts.apis.io/databento/mcp/databento-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/databento-mcp.yml
- group: agent
  href: https://artifacts.apis.io/databento/llms/databento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databento-llms.txt
- group: design
  href: https://artifacts.apis.io/databento/conformance/databento-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databento-conformance.yml
- group: design
  href: https://artifacts.apis.io/databento/errors/databento-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databento-problem-types.yml
- group: design
  href: https://artifacts.apis.io/databento/lifecycle/databento-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/databento-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.databento.com
- group: operate
  title: ''
  type: Deprecation
  url: https://databento.com/docs/api-reference-historical/basics/versioning
- group: design
  href: https://artifacts.apis.io/databento/conventions/databento-conventions.yml
  title: ''
  type: Conventions
  url: conventions/databento-conventions.yml
- group: operate
  href: https://artifacts.apis.io/databento/changelog/databento-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databento-changelog.yml
- group: build
  href: https://artifacts.apis.io/databento/cli/databento-cli.yml
  title: ''
  type: CLI
  url: cli/databento-cli.yml
- group: design
  href: https://artifacts.apis.io/databento/data-model/databento-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databento-data-model.yml
- group: agent
  href: https://artifacts.apis.io/databento/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.databento.com
- group: commercial
  title: ''
  type: Pricing
  url: https://databento.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://databento.com/support
- group: start
  title: ''
  type: SignUp
  url: https://databento.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.databento.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.databento.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://databento.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://databento.com/docs/api-reference-historical
- group: build
  href: https://artifacts.apis.io/databento/collections/databento.postman_collection.json
  title: ''
  type: Postman
  url: collections/databento.postman_collection.json
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://databento.com/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/databento/security/databento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databento-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/databento/authentication/databento-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databento-authentication.yml
- group: agent
  href: https://artifacts.apis.io/databento/agentic-access/databento-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/databento-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/databento
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/databento
- group: company
  title: ''
  type: Website
  url: https://databento.com
- group: docs
  title: ''
  type: Documentation
  url: https://databento.com/docs
- group: commercial
  href: https://artifacts.apis.io/databento/plans/databento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databento-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/databento/rate-limits/databento-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/databento-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/databento/finops/databento-finops.yml
  title: ''
  type: FinOps
  url: finops/databento-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://databento.com/blog
- group: commercial
  href: https://artifacts.apis.io/databento/terms/databento-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/databento-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/databento/eligibility/databento-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/databento-eligibility.yml
created: '2026-07-11'
description: Databento is a market data platform that delivers historical and live financial market data through a single, normalized API. It covers equities, futures, options, and other asset classes across major venues, with full order book depth (MBO/MBP), trades, OHLCV bars, and reference data. Historical data is served over a REST HTTP API (hist.databento.com) with pay-as-you-go billing per byte streamed, while live data is delivered over a low-latency raw TCP binary protocol using Databento Binary Encoding (DBN). Official Python, C++, and Rust client libraries wrap both surfaces, and a Reference API provides security master, corporate actions, and adjustment factor data.
finops:
- has_sources: true
  method: derived
  name: Databento Finops
  primary_unit: license fees
  service_category: ''
  slug: databento-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/databento.png
json_schemas:
- name: BatchFileDetails
  property_count: 4
  slug: databento-batch-file-details
- name: BatchJobDescription
  property_count: 19
  slug: databento-batch-job-description
- name: BatchQuoteJobResponse
  property_count: 8
  slug: databento-batch-quote-job-response
- name: BillingDashboardView
  property_count: 10
  slug: databento-billing-dashboard-view
- name: Body_consent_action_v0_oauth_consent_post
  property_count: 4
  slug: databento-body-consent-action-v0-oauth-consent-post
- name: Body_docs_search_combo_v0_docs_search_post
  property_count: 6
  slug: databento-body-docs-search-combo-v0-docs-search-post
- name: Body_docs_search_combo_v3_v0_docs_search_v3_post
  property_count: 4
  slug: databento-body-docs-search-combo-v3-v0-docs-search-v3-post
- name: Body_login_v0_auth_login_post
  property_count: 6
  slug: databento-body-login-v0-auth-login-post
- name: Body_post_get_billable_size_v0_metadata_get_billable_size_post
  property_count: 8
  slug: databento-body-post-get-billable-size-v0-metadata-get-billable-size-post
- name: Body_post_get_cost_v0_metadata_get_cost_post
  property_count: 9
  slug: databento-body-post-get-cost-v0-metadata-get-cost-post
- name: Body_post_get_range_v0_timeseries_get_range_post
  property_count: 14
  slug: databento-body-post-get-range-v0-timeseries-get-range-post
- name: Body_post_get_record_count_v0_metadata_get_record_count_post
  property_count: 8
  slug: databento-body-post-get-record-count-v0-metadata-get-record-count-post
- name: Body_post_resolve_symbology_mappings_v0_symbology_resolve_post
  property_count: 7
  slug: databento-body-post-resolve-symbology-mappings-v0-symbology-resolve-post
- name: Body_query_adjustment_factors_range_v0_adjustment_factors_get_range_post
  property_count: 9
  slug: databento-body-query-adjustment-factors-range-v0-adjustment-factors-get-range-post
- name: Body_query_corporate_actions_range_v0_corporate_actions_get_range_post
  property_count: 12
  slug: databento-body-query-corporate-actions-range-v0-corporate-actions-get-range-post
- name: Body_query_security_master_last_v0_security_master_get_last_post
  property_count: 7
  slug: databento-body-query-security-master-last-v0-security-master-get-last-post
- name: Body_query_security_master_pit_range_v0_security_master_get_range_post
  property_count: 10
  slug: databento-body-query-security-master-pit-range-v0-security-master-get-range-post
- name: Body_register_account_v0_registration_register_post
  property_count: 6
  slug: databento-body-register-account-v0-registration-register-post
- name: Body_reset_password_v0_auth_reset_password_post
  property_count: 2
  slug: databento-body-reset-password-v0-auth-reset-password-post
- name: Body_submit_batch_request_with_basic_auth_v0_batch_submit_job_post
  property_count: 19
  slug: databento-body-submit-batch-request-with-basic-auth-v0-batch-submit-job-post
- name: BudgetChange
  property_count: 4
  slug: databento-budget-change
- name: CardEdit
  property_count: 9
  slug: databento-card-edit
- name: CreateDataLicenseSubscription
  property_count: 16
  slug: databento-create-data-license-subscription
- name: CreditDashboardView
  property_count: 8
  slug: databento-credit-dashboard-view
- name: DataLicenseSubscriptionView
  property_count: 20
  slug: databento-data-license-subscription-view
- name: DataLicenseView
  property_count: 12
  slug: databento-data-license-view
- name: DataRequestInquiry
  property_count: 4
  slug: databento-data-request-inquiry
- name: DataUsageRecord
  property_count: 9
  slug: databento-data-usage-record
- name: DatasetAvailabilityResponse
  property_count: 3
  slug: databento-dataset-availability-response
- name: DatasetDetailResponse
  property_count: 35
  slug: databento-dataset-detail-response
- name: DatasetInstrumentSearchView
  property_count: 15
  slug: databento-dataset-instrument-search-view
- name: DatasetLicensingStatus
  property_count: 3
  slug: databento-dataset-licensing-status
- name: DatasetProfileResponse
  property_count: 26
  slug: databento-dataset-profile-response
- name: DetailResponse
  property_count: 1
  slug: databento-detail-response
- name: InstrumentDescription
  property_count: 10
  slug: databento-instrument-description
- name: InstrumentDetailListView
  property_count: 7
  slug: databento-instrument-detail-list-view
- name: InvoiceDraftStateView
  property_count: 5
  slug: databento-invoice-draft-state-view
- name: LatencyHdrHistogramMessage
  property_count: 6
  slug: databento-latency-hdr-histogram-message
- name: LatencyLastUpdate
  property_count: 6
  slug: databento-latency-last-update
- name: LatencyPercentileHistory
  property_count: 5
  slug: databento-latency-percentile-history
- name: LatencyValidArguments
  property_count: 3
  slug: databento-latency-valid-arguments
- name: LiveConnectionRecord
  property_count: 9
  slug: databento-live-connection-record
- name: MonthToDateUsage
  property_count: 2
  slug: databento-month-to-date-usage
- name: OAuthClientRegistrationRequest
  property_count: 6
  slug: databento-oauth-client-registration-request
- name: OAuthClientRegistrationResponse
  property_count: 8
  slug: databento-oauth-client-registration-response
- name: OAuthGrantResponse
  property_count: 6
  slug: databento-oauth-grant-response
- name: OAuthPermissionsResponse
  property_count: 3
  slug: databento-oauth-permissions-response
- name: OAuthVerifiedAppResponse
  property_count: 3
  slug: databento-oauth-verified-app-response
- name: RelatedDatasetView
  property_count: 5
  slug: databento-related-dataset-view
- name: SalesInquiryCreate
  property_count: 7
  slug: databento-sales-inquiry-create
- name: ServiceOfferingResponse
  property_count: 15
  slug: databento-service-offering-response
- name: SessionTrackCreate
  property_count: 14
  slug: databento-session-track-create
- name: SignupWizardContact
  property_count: 12
  slug: databento-signup-wizard-contact
- name: SubscriptionActivationConfirmation
  property_count: 4
  slug: databento-subscription-activation-confirmation
- name: SubscriptionActivationPreflightCheck
  property_count: 5
  slug: databento-subscription-activation-preflight-check
- name: TeamBillingPreferenceDetailView
  property_count: 11
  slug: databento-team-billing-preference-detail-view
- name: TeamBillingPreference
  property_count: 6
  slug: databento-team-billing-preference
- name: TeamClaimTrial
  property_count: 5
  slug: databento-team-claim-trial
- name: TeamContactUpdate
  property_count: 10
  slug: databento-team-contact-update
- name: TeamContactView
  property_count: 10
  slug: databento-team-contact-view
- name: TeamInvitationIntentView
  property_count: 6
  slug: databento-team-invitation-intent-view
- name: TeamInvitationView
  property_count: 7
  slug: databento-team-invitation-view
- name: TeamMemberView
  property_count: 6
  slug: databento-team-member-view
- name: Token
  property_count: 5
  slug: databento-token
- name: UpgradeReferenceDataSubscription
  property_count: 3
  slug: databento-upgrade-reference-data-subscription
- name: UserResponse
  property_count: 9
  slug: databento-user-response
- name: WizardBillingEdit
  property_count: 6
  slug: databento-wizard-billing-edit
jsonld:
- class_count: 120
  name: Databento Context
  property_count: 347
  slug: databento-context
layout: provider
modified: '2026-09-16'
name: Databento
nav: Providers
network: true
overview: 'Databento publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Reference API, Adjustment Factors API, Analytics API, and 23 more. Tagged areas include Market Data, Financial Data, Reference Data, Historical Market Data, and Trading.


  The Databento catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Databento''s developer surface includes changelog, CLI, pricing, support, signup flow, getting-started guide, API reference, and 41 more developer resources.'
plans:
- name: Databento Plans Pricing
  plan_count: 4
  slug: databento-plans-pricing
- name: Databento Price Estimates
  plan_count: 0
  slug: databento-price-estimates
random_paper: 26
rate_limits:
- limit_count: 5
  name: Databento Rate Limits
  slug: databento-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Databento API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 15
  slug: databento-rules
scopes:
- name: Databento Scopes
  scope_count: 0
  slug: databento-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.65
  coverage:
    artifact_dirs: 46
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 52.4
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 20.0
      derived: 0
      marker_coverage: 56.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/databento/databento-2026-07-22T202314.png
security:
- kind: authentication
  name: Databento Authentication
  slug: databento-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Databento Domain Security
  slug: databento-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: batch-download-of-large-historical-extracts
  slug: databento-batch-download
  url: https://artifacts.apis.io/databento/skills/databento-batch-download.md
- name: cost-aware-historical-data-pull
  slug: databento-cost-aware-historical-pull
  url: https://artifacts.apis.io/databento/skills/databento-cost-aware-historical-pull.md
- name: resolve-symbology-and-enrich-with-reference-data
  slug: databento-symbology-and-reference
  url: https://artifacts.apis.io/databento/skills/databento-symbology-and-reference.md
slug: databento
tags:
- Market Data
- Financial Data
- Reference Data
- Historical Market Data
- Trading
website: https://databento.com
---
