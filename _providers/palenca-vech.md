---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 33.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The admin API from Palenca (Vech) — 4 operation(s) for admin.
  name: Palenca (Vech) admin API
  phrasing_intents:
  - id: get_widget_admin_widgets__widget_id__get
    intent: Get a company widget
    question: What are the settings of a widget I created for my company?
  - id: update_company_widget_admin_widgets__widget_id__patch
    intent: Update a company widget
    question: How do I change the primary color of a widget?
  - id: create_company_widget_admin_companies__company_id__widgets_post
    intent: Create a widget for a company
    question: How do I create a widget for a company?
  - id: create_company_admin_companies_post
    intent: Create a company and its widget
    question: How do I create a company and attach a widget to it?
  - id: update_company_admin_companies__company_id__patch
    intent: Update a company's details
    question: How do I change a company's website or logo?
  phrasing_ops: 5
  slug: palenca-vech-admin-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Check Platform Health API from Palenca (Vech) — 1 operation(s) for check platform health.
  name: Palenca (Vech) Check Platform Health API
  phrasing_intents:
  - id: check_platform_health_check_platform_health_post
    intent: Check the platform's health
    question: Is the platform up and responding?
  phrasing_ops: 1
  slug: palenca-vech-check-platform-health-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console API from Palenca (Vech) — 27 operation(s) for console.
  name: Palenca (Vech) console API
  phrasing_intents:
  - id: get_company_console_companies__company_id__get
    intent: Get a company's details
    question: What details are stored for a company in the Palenca console?
  - id: update_company_console_companies__company_id__patch
    intent: Update a company's details
    question: How do I change a company's display name or website?
  - id: create_company_console_companies_post
    intent: Create a company
    question: How do I add a new company to the console?
  - id: get_widget_console_companies__company_id__widgets__widget_id__get
    intent: Get a company widget
    question: What settings does a company's widget have?
  - id: update_company_widget_console_companies__company_id__widgets__widget_id__put
    intent: Update a company widget
    question: How do I change a company's widget settings?
  - id: get_widget_id_console_companies__company_id__widgets_accounts__account_id__get
    intent: Get a widget ID for an account
    question: How do I get the widget ID for a specific account?
  - id: list_company_widgets_console_companies__company_id__widgets_get
    intent: List a company's widgets
    question: Which widgets does a company have?
  - id: create_company_widget_console_companies__company_id__widgets_post
    intent: Create a company widget
    question: How do I add a new widget to a company?
  phrasing_ops: 32
  slug: palenca-vech-console-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Ping API from Palenca (Vech) — 1 operation(s) for ping.
  name: Palenca (Vech) Ping API
  phrasing_intents:
  - id: ping_ping_get
    intent: Ping the Palenca service
    question: Is the Palenca service up and responding?
  phrasing_ops: 1
  slug: palenca-vech-ping-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Pong API from Palenca (Vech) — 1 operation(s) for pong.
  name: Palenca (Vech) Pong API
  phrasing_intents:
  - id: pong_pong_get
    intent: Ping the server
    question: Is the server up?
  phrasing_ops: 1
  slug: palenca-vech-pong-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Version API from Palenca (Vech) — 1 operation(s) for version.
  name: Palenca (Vech) Version API
  phrasing_intents:
  - id: version_version_get
    intent: Get the API version
    question: Which version of the Palenca API is this?
  phrasing_ops: 1
  slug: palenca-vech-version-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Accounts API from Palenca (Vech) — 47 operation(s) for accounts.
  name: Palenca (Vech) Accounts API
  phrasing_intents:
  - id: clean_save_account_v1_accounts__account_id__clean_save_post
    intent: Save cleaned Uber account data
    question: How do I save the cleaned Uber account data for a driver?
  - id: clean_save_account_uber_direct_api_v1_accounts__account_id__clean_save_uber_direct_api_post
    intent: Save Uber Direct API account data
    question: How do I save Uber Direct API account data for a driver?
  - id: clean_save_account_uber_webscraping_v1_accounts__account_id__clean_save_uber_webscraping_post
    intent: Save Uber webscraping account data
    question: How do I save Uber webscraping account data for a driver?
  - id: clean_save_account_earnings_v1_accounts__account_id__clean_save_earnings_post
    intent: Save cleaned Uber earnings
    question: How do I save cleaned Uber earnings for a driver?
  - id: clean_save_account_events_v1_accounts__account_id__clean_save_events_post
    intent: Save cleaned Uber events
    question: How do I save cleaned Uber events for a driver?
  - id: refresh_accounts_logins_v1_accounts_refresh_post
    intent: Refresh logins for several accounts
    question: How do I refresh logins for a batch of Uber accounts?
  - id: refresh_account_login_v1_accounts__account_id__refresh_login_post
    intent: Refresh a single account's login
    question: How do I refresh the login for one Uber account?
  - id: refresh_account_v1_accounts__account_id__refresh_post
    intent: Refresh an Uber account
    question: How do I refresh an Uber account's data?
  phrasing_ops: 50
  slug: palenca-vech-accounts-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The argyle API from Palenca (Vech) — 18 operation(s) for argyle.
  name: Palenca (Vech) Argyle API
  phrasing_intents:
  - id: create_argyle_account_v1_argyle_create_token_post
    intent: Create an Argyle account
    question: How do I create an Argyle account for a user?
  - id: refresh_argyle_token_v1_argyle_refresh_token_post
    intent: Refresh an Argyle user's token
    question: How do I refresh an Argyle user's token?
  - id: webhook_argyle_v1_argyle_argyle_webhook_post
    intent: Receive an Argyle webhook
    question: How do I receive Argyle webhook events?
  - id: webhook_argyle_90_days_v1_argyle_argyle_webhook_90_days_post
    intent: Receive Argyle webhook events every 90 days
    question: How do I receive Argyle webhook events on a 90-day schedule?
  - id: process_webhook_v1_argyle_process_webhook_post
    intent: Process an Argyle webhook
    question: How do I process an Argyle webhook event?
  - id: analyze_event_duplicates_v1_argyle_analyze_event_duplicates_post
    intent: Analyze duplicate Argyle events
    question: Are there duplicate events in my Argyle data?
  - id: cleanup_duplicate_events_v1_argyle_cleanup_duplicate_events_post
    intent: Clean up duplicate Argyle events
    question: How do I remove duplicate events from Argyle?
  - id: clean_save_by_account_id_v1_argyle_clean_save_by_account_id_post
    intent: Save and clean Argyle account data
    question: Can I clean up Argyle connection account data by its ID?
  phrasing_ops: 18
  slug: palenca-vech-argyle-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The companies API from Palenca (Vech) — 5 operation(s) for companies.
  name: Palenca (Vech) Companies API
  phrasing_intents:
  - id: get_company_from_api_key_v1_companies_from_api_key_get
    intent: Find the company behind an API key
    question: Which company is my API key registered to?
  - id: list_companies_v1_companies_get
    intent: List all companies
    question: Which companies are registered in Palenca?
  - id: create_company_v1_companies_post
    intent: Create a company
    question: How do I register a new company?
  - id: search_company_v1_companies_search_post
    intent: Search companies
    question: Can I search companies by name?
  - id: get_company_v1_companies__company_id__get
    intent: Get a company
    question: What details are stored for one company?
  - id: get_company_widgets_v1_companies__company_id__widgets_get
    intent: Get a company's widgets
    question: What widgets are configured for a company?
  phrasing_ops: 6
  slug: palenca-vech-companies-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The consents API from Palenca (Vech) — 2 operation(s) for consents.
  name: Palenca (Vech) Consents API
  phrasing_intents:
  - id: get_consents_by_gov_id_v1_consents__gov_id__get
    intent: Get a government ID holder's consents
    question: What consents has a particular government ID holder given?
  - id: search_consents_v1_consents_search_post
    intent: Search consent records
    question: How do I find consent records matching certain criteria?
  phrasing_ops: 2
  slug: palenca-vech-consents-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/accounts API from Palenca (Vech) — 11 operation(s) for console/accounts.
  name: Palenca (Vech) Console/accounts API
  phrasing_intents:
  - id: get_account_console_companies__company_id__accounts__account_id__get
    intent: Get an account
    question: What is the status of a specific account?
  - id: list_accounts_console_companies__company_id__accounts_get
    intent: List accounts
    question: Which accounts belong to a company?
  - id: get_profile_console_companies__company_id__accounts__account_id__profile_get
    intent: Get an account's profile
    question: What profile information is stored for an account?
  - id: get_employment_console_companies__company_id__accounts__account_id__employment_get
    intent: Get an account's employment
    question: What employment record is on file for an account?
  - id: get_earnings_without_duplicates_console_companies__company_id__accounts__account_id__earnings_get
    intent: Get an account's earnings
    question: How much has an account earned?
  - id: list_logins_console_companies__company_id__logins_get
    intent: List a company's login attempts
    question: Which login attempts have been made against a company?
  - id: get_logins_console_companies__company_id__accounts__account_id__logins_get
    intent: Get an account's login attempts
    question: What login attempts were made against an account?
  - id: refresh_account_console_companies_accounts__account_id__refresh_post
    intent: Refresh an account
    question: How do I refresh an account's data?
  phrasing_ops: 11
  slug: palenca-vech-console-accounts-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/companies API from Palenca (Vech) — 2 operation(s) for console/companies.
  name: Palenca (Vech) Console/companies API
  phrasing_intents:
  - id: get_company_console_companies__company_id__get
    intent: Get a company's details
    question: What are the details of a company in Palenca?
  - id: update_company_console_companies__company_id__patch
    intent: Update a company's details
    question: How do I change a company's logo or website?
  - id: create_company_console_companies_post
    intent: Create a company
    question: How do I add a new company to Palenca?
  phrasing_ops: 3
  slug: palenca-vech-console-companies-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/insights API from Palenca (Vech) — 4 operation(s) for console/insights.
  name: Palenca (Vech) Console/insights API
  phrasing_intents:
  - id: send_platform_benchmarks_console_insights_graphs_benchmarks_post
    intent: Send platform benchmark data
    question: How do I send country-level platform benchmarks for a country?
  - id: get_account_salary_progression_over_time_console_insights_graphs_employment_salary_progression_post
    intent: Get an account's salary progression over time
    question: How has one account's salary changed over time?
  - id: get_account_earning_detail_console_insights_graphs_gig_earning_detail_post
    intent: Get an account's gig earning detail
    question: What are the detailed earnings breakdowns for a gig worker account?
  - id: compute_extended_insights_console_insights_extended_post
    intent: Compute extended insights for a company
    question: How do I compute extended insights for a company?
  phrasing_ops: 4
  slug: palenca-vech-console-insights-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/status API from Palenca (Vech) — 1 operation(s) for console/status.
  name: Palenca (Vech) Console/status API
  phrasing_intents:
  - id: get_status_console_status__status_details__get
    intent: Get console status details
    question: Is the Palenca console up and running?
  phrasing_ops: 1
  slug: palenca-vech-console-status-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/webhooks API from Palenca (Vech) — 6 operation(s) for console/webhooks.
  name: Palenca (Vech) Console/webhooks API
  phrasing_intents:
  - id: list_webhook_topics_console_webhooks_events_get
    intent: List webhook topics
    question: Which webhook topics can I subscribe to?
  - id: list_webhooks_console_companies__company_id__webhooks_get
    intent: List a company's webhooks
    question: Which webhooks are configured for my company?
  - id: create_webhook_console_companies__company_id__webhooks_post
    intent: Create a webhook
    question: How do I send webhook events to a Connect flow URL?
  - id: update_webhook_console_companies__company_id__webhooks__webhook_id__put
    intent: Update a webhook's URL or events
    question: Can I change the URL a webhook posts to?
  - id: delete_webhook_console_companies__company_id__webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: update_webhook_status_console_companies__company_id__webhooks__webhook_id__status_put
    intent: Activate or deactivate a webhook
    question: Can I temporarily pause a webhook without deleting it?
  - id: get_webhook_console_companies__company_id__webhooks__webhook_id__logs_get
    intent: List a webhook's delivery logs
    question: Did my webhook successfully deliver events?
  - id: retry_webhook_events_console_companies__company_id__webhooks__webhook_id__logs__log_id__retry_post
    intent: Retry a failed webhook delivery
    question: How do I resend a webhook event that failed?
  phrasing_ops: 8
  slug: palenca-vech-console-webhooks-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The console/widgets API from Palenca (Vech) — 3 operation(s) for console/widgets.
  name: Palenca (Vech) Console/widgets API
  phrasing_intents:
  - id: get_widget_console_companies__company_id__widgets__widget_id__get
    intent: Get a company widget
    question: What does a company's widget look like?
  - id: update_company_widget_console_companies__company_id__widgets__widget_id__put
    intent: Update a company widget
    question: How do I change a widget's label or colors?
  - id: get_widget_id_console_companies__company_id__widgets_accounts__account_id__get
    intent: Get a widget ID for an account
    question: Which widget ID is linked to my account?
  - id: list_company_widgets_console_companies__company_id__widgets_get
    intent: List a company's widgets
    question: What widgets does my company have?
  - id: create_company_widget_console_companies__company_id__widgets_post
    intent: Create a company widget
    question: How do I create a new widget for my company?
  phrasing_ops: 5
  slug: palenca-vech-console-widgets-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The countries API from Palenca (Vech) — 2 operation(s) for countries.
  name: Palenca (Vech) Countries API
  phrasing_intents:
  - id: list_countries_v1_countries_get
    intent: List countries
    question: Which countries are active in Palenca?
  - id: update_country_v1_countries__country_id__patch
    intent: Activate or deactivate a country
    question: How do I deactivate a country?
  phrasing_ops: 2
  slug: palenca-vech-countries-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The cpf API from Palenca (Vech) — 1 operation(s) for cpf.
  name: Palenca (Vech) Cpf API
  phrasing_intents:
  - id: validate_cpf_v1_cpf_validate_post
    intent: Validate a Brazilian CPF
    question: Is this Brazilian CPF number valid?
  phrasing_ops: 1
  slug: palenca-vech-cpf-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The cron-jobs API from Palenca (Vech) — 3 operation(s) for cron-jobs.
  name: Palenca (Vech) Cron Jobs API
  phrasing_intents:
  - id: update_balances_v1_cron_jobs_balances_post
    intent: Run the daily balances cron job
    question: How do I kick off the daily balances cron job for a country?
  - id: update_balances_v1_cron_jobs_cutoffs_post
    intent: Update payment cutoffs for a country
    question: How often are balances updated for a country?
  - id: retry_get_weeks_v1_cron_jobs_imss_retry_weeks_post
    intent: Retry the IMSS weeks fetch
    question: How do I retry the IMSS weeks fetch cron job?
  phrasing_ops: 3
  slug: palenca-vech-cron-jobs-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Employment File API from Palenca (Vech) — 1 operation(s) for employment file.
  name: Palenca (Vech) Employment File API
  phrasing_intents:
  - id: read_employment_file_v1_employment_file_post
    intent: Read an employment history file
    question: How do I read an employment history file from a file upload?
  phrasing_ops: 1
  slug: palenca-vech-employment-file-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Employment Files API from Palenca (Vech) — 1 operation(s) for employment files.
  name: Palenca (Vech) Employment Files API
  phrasing_intents:
  - id: create_employment_file_v1_employment_files_post
    intent: Create an employment file
    question: How do I upload an employment file for a worker?
  phrasing_ops: 1
  slug: palenca-vech-employment-files-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Employments History API from Palenca (Vech) — 1 operation(s) for employments history.
  name: Palenca (Vech) Employments History API
  phrasing_intents:
  - id: create_employment_history_v1_employments_history_post
    intent: Record a job seeker's employment history
    question: How do I record a job seeker's work history for a loan application?
  phrasing_ops: 1
  slug: palenca-vech-employments-history-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The finsus API from Palenca (Vech) — 1 operation(s) for finsus.
  name: Palenca (Vech) Finsus API
  phrasing_intents:
  - id: finsus_notification_v1_hola_majo_finsus_notification_post
    intent: Send a Finsus notification
    question: How do I send a notification to Finsus?
  phrasing_ops: 1
  slug: palenca-vech-finsus-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The Get Earnings API from Palenca (Vech) — 1 operation(s) for get earnings.
  name: Palenca (Vech) Get Earnings API
  phrasing_intents:
  - id: get_daily_earnings_v1_get_earnings_post
    intent: Get daily earnings for a platform
    question: How much did I earn on a given day?
  phrasing_ops: 1
  slug: palenca-vech-get-earnings-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The groups API from Palenca (Vech) — 6 operation(s) for groups.
  name: Palenca (Vech) Groups API
  phrasing_intents:
  - id: get_groups_v1_groups_get
    intent: List groups
    question: Which groups have been set up in Palenca?
  - id: create_group_v1_groups_post
    intent: Create a group
    question: How do I create a new group?
  - id: add_company_in_group_v1_groups__group_id__companies_post
    intent: Add a company to a group
    question: How do I add a company to an existing group?
  - id: read_company_in_group_v1_groups__group_id__companies__company_id__get
    intent: Get a company in a group
    question: What details are stored for one company in a group?
  - id: delete_company_in_group_v1_groups__group_id__companies__company_id__delete
    intent: Remove a company from a group
    question: How do I remove a company from a group?
  - id: edit_company_in_group_v1_groups__group_id__companies__company_id__patch
    intent: Edit a company in a group
    question: How do I change a company's details in a group?
  - id: get_group_v1_groups__group_id__get
    intent: Get a group
    question: What are the details of one group?
  - id: delete_group_v1_groups__group_id__delete
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 10
  slug: palenca-vech-groups-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The health API from Palenca (Vech) — 1 operation(s) for health.
  name: Palenca (Vech) Health API
  phrasing_intents:
  - id: get_platform_health_v1_health__platform_code__get
    intent: Check a platform's health
    question: Is a given platform up and responding?
  phrasing_ops: 1
  slug: palenca-vech-health-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The imss API from Palenca (Vech) — 3 operation(s) for imss.
  name: Palenca (Vech) Imss API
  phrasing_intents:
  - id: manage_employment_email_flow_v1_imss_email_post
    intent: Send an IMSS email to a worker
    question: How do I send an IMSS email to a worker's account?
  - id: trigger_imss_web_scraping_process_v1_imss_web_scraping_post
    intent: Start an IMSS web scraping job
    question: Can I kick off a web scraping job for an IMSS worker?
  - id: retry_login_v1_imss_retry_login__account_id__post
    intent: Retry an IMSS login for an account
    question: How do I retry the login for an IMSS worker account?
  phrasing_ops: 3
  slug: palenca-vech-imss-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The insights API from Palenca (Vech) — 7 operation(s) for insights.
  name: Palenca (Vech) Insights API
  phrasing_intents:
  - id: send_report_content_v1_insights_reports__account_id__post
    intent: Send a report to an account
    question: How do I send a report to a specific account?
  - id: compute_buro_insights_v1_insights__account_id__extended_get
    intent: Compute extended bureau insights for an account
    question: Can I get extended bureau insights for an account?
  - id: compute_buro_insights_for_pdf_v1_insights__account_id__extended_pdf_get
    intent: Compute bureau insights as a PDF
    question: Can I get bureau insights as a PDF?
  - id: send_platform_benchmarks_console_insights_graphs_benchmarks_post
    intent: Send platform benchmark data
    question: How do I send platform benchmark data for a country?
  - id: get_account_salary_progression_over_time_console_insights_graphs_employment_salary_progression_post
    intent: Get salary progression over time
    question: How has an account's salary changed over time?
  - id: get_account_earning_detail_console_insights_graphs_gig_earning_detail_post
    intent: Get gig earning detail
    question: How much does a gig worker earn over time?
  - id: compute_extended_insights_console_insights_extended_post
    intent: Compute extended insights for a company
    question: Can I compute extended insights for a company?
  phrasing_ops: 7
  slug: palenca-vech-insights-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The insights-report API from Palenca (Vech) — 3 operation(s) for insights-report.
  name: Palenca (Vech) Insights Report API
  phrasing_intents:
  - id: send_report_content_v1_insights_reports__account_id__post
    intent: Send content for an insights report
    question: How do I send the content for an insights report to Palenca?
  - id: compute_buro_insights_v1_insights__account_id__extended_get
    intent: Get extended bureau insights
    question: What bureau insights does Palenca compute for an account?
  - id: compute_buro_insights_for_pdf_v1_insights__account_id__extended_pdf_get
    intent: Get bureau insights as a PDF
    question: Can I get bureau insights as a PDF?
  phrasing_ops: 3
  slug: palenca-vech-insights-report-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/accounts API from Palenca (Vech) — 5 operation(s) for internal/accounts.
  name: Palenca (Vech) Internal/accounts API
  phrasing_intents:
  - id: retrieve_account_by_id_v1_internal_accounts__account_id__get
    intent: Get an internal account
    question: How do I look up an internal account by its ID?
  - id: retrieve_account_employment_by_account_id_v1_internal_accounts__account_id__employment_get
    intent: Get an internal account's employment details
    question: What employment history is stored for an internal account?
  - id: store_profile_insights_v1_internal_accounts__account_id__employment_post
    intent: Save profile insights for an internal account
    question: How do I save profile insights for an internal account?
  - id: retrieve_accounts_by_user_id_v1_internal_companies__company_id__users__user_id__accounts_get
    intent: List internal accounts for a company user
    question: Which internal accounts belong to a company user?
  - id: retry_account_v1_internal_companies__company_id__accounts__account_id__retry_post
    intent: Retry an internal account
    question: How do I retry an internal account that failed?
  - id: update_account_last_login_v1_internal_accounts__account_id__last_login_patch
    intent: Record an internal account's last login
    question: How do I record that an internal account logged in?
  phrasing_ops: 6
  slug: palenca-vech-internal-accounts-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal API from Palenca (Vech) — 20 operation(s) for internal.
  name: Palenca (Vech) Internal API
  phrasing_intents:
  - id: retrieve_account_by_id_v1_internal_accounts__account_id__get
    intent: Get an internal account
    question: How do I look up an internal account by its ID?
  - id: retrieve_account_employment_by_account_id_v1_internal_accounts__account_id__employment_get
    intent: Get an account's employment profile
    question: What employment information is stored for an internal account?
  - id: store_profile_insights_v1_internal_accounts__account_id__employment_post
    intent: Store an account's employment profile insights
    question: How do I save profile insights for an account's employment?
  - id: retrieve_accounts_by_user_id_v1_internal_companies__company_id__users__user_id__accounts_get
    intent: List accounts a user has access to
    question: Which accounts does a given user have access to in a company?
  - id: retry_account_v1_internal_companies__company_id__accounts__account_id__retry_post
    intent: Retry an account creation
    question: How do I retry an account creation that failed?
  - id: update_account_last_login_v1_internal_accounts__account_id__last_login_patch
    intent: Record an account's last login
    question: How do I record when an account last logged in?
  - id: store_insights_v1_internal_insights_accounts__account_id__post
    intent: Save insights for an account
    question: How do I store insights for an account?
  - id: debug_insights_v1_internal_insights_companies__company_id__accounts__account_id__debug_get
    intent: Debug insights for an account
    question: Why are insights missing for an account?
  phrasing_ops: 23
  slug: palenca-vech-internal-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/bulks API from Palenca (Vech) — 2 operation(s) for internal/bulks.
  name: Palenca (Vech) Internal/bulks API
  phrasing_intents:
  - id: list_employment_files_by_bulk_id_v1_internal_bulks__bulk_id__employment_files_get
    intent: List employment files in a bulk
    question: Which employment files were included in a bulk upload?
  - id: delete_bulk_account_by_identifier_v1_internal_bulks__bulk_id__identifier__identifier__delete
    intent: Remove an account from a bulk
    question: How do I remove an account from a bulk upload by its identifier?
  phrasing_ops: 2
  slug: palenca-vech-internal-bulks-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/companies API from Palenca (Vech) — 2 operation(s) for internal/companies.
  name: Palenca (Vech) Internal/companies API
  phrasing_intents:
  - id: get_companies_v1_internal_companies_get
    intent: List internal companies
    question: Which internal companies are registered in Palenca?
  - id: update_company_v1_internal_companies__company_id__patch
    intent: Update a company's widget customization
    question: How do I change a company's widget customization?
  phrasing_ops: 2
  slug: palenca-vech-internal-companies-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/groups API from Palenca (Vech) — 2 operation(s) for internal/groups.
  name: Palenca (Vech) Internal/groups API
  phrasing_intents:
  - id: get_companies_groups_v1_internal_groups_get
    intent: List internal companies groups
    question: Which internal groups of companies exist?
  - id: create_companies_group_v1_internal_groups_post
    intent: Create an internal companies group
    question: How do I create a group of companies for internal use?
  - id: get_companies_group_v1_internal_groups__group_id__get
    intent: Get an internal companies group
    question: What are the details of one company group?
  - id: update_companies_group_v1_internal_groups__group_id__put
    intent: Update an internal companies group
    question: How do I rename or reassign a company group?
  phrasing_ops: 4
  slug: palenca-vech-internal-groups-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/indriver API from Palenca (Vech) — 1 operation(s) for internal/indriver.
  name: Palenca (Vech) Internal/indriver API
  phrasing_intents:
  - id: reprocess_indriver_events_v1_internal_indriver_reprocess_events_post
    intent: Reprocess inDriver events for a month
    question: Can I reprocess inDriver events for accounts created in a given month?
  phrasing_ops: 1
  slug: palenca-vech-internal-indriver-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/insights API from Palenca (Vech) — 2 operation(s) for internal/insights.
  name: Palenca (Vech) Internal/insights API
  phrasing_intents:
  - id: store_insights_v1_internal_insights_accounts__account_id__post
    intent: Store insights for an account
    question: How do I store insights for a single account?
  - id: debug_insights_v1_internal_insights_companies__company_id__accounts__account_id__debug_get
    intent: Debug insights for an account
    question: How do I debug insights for one account?
  phrasing_ops: 2
  slug: palenca-vech-internal-insights-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The internal/status-history API from Palenca (Vech) — 1 operation(s) for internal/status-history.
  name: Palenca (Vech) Internal/status History API
  phrasing_intents:
  - id: save_status_history_bulk_v1_internal_status_history_bulk_post
    intent: Save status history entries in bulk
    question: How do I record many status history entries at once?
  phrasing_ops: 1
  slug: palenca-vech-internal-status-history-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The link API from Palenca (Vech) — 1 operation(s) for link.
  name: Palenca (Vech) Link API
  phrasing_intents:
  - id: authorize_link_v1_link_authorize_post
    intent: Authorize a link for a connect flow
    question: How do I authorize a link for a connect flow?
  phrasing_ops: 1
  slug: palenca-vech-link-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The logins API from Palenca (Vech) — 5 operation(s) for logins.
  name: Palenca (Vech) Logins API
  phrasing_intents:
  - id: manual_logins_v1_logins_manual_incomplete_get
    intent: List manual login attempts
    question: Which manual login attempts have not been completed yet?
  - id: get_login_v1_logins__login_id__get
    intent: Get a manual login attempt
    question: What happened in a specific manual login attempt?
  - id: get_logins_for_account_v1_accounts__account_id__logins_get
    intent: List manual logins for an account
    question: Which manual login attempts belong to a given account?
  - id: send_login_webhook_v1_logins__login_id__send_webhook_post
    intent: Send a webhook for a login attempt
    question: Can I trigger a webhook to notify a system about a manual login attempt?
  - id: list_users_v1_logins_search_post
    intent: Search manual login attempts
    question: Which manual login attempts happened between two dates?
  phrasing_ops: 5
  slug: palenca-vech-logins-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The platforms API from Palenca (Vech) — 4 operation(s) for platforms.
  name: Palenca (Vech) Platforms API
  phrasing_intents:
  - id: list_platforms_v1_platforms_get
    intent: List platforms
    question: Which platforms are available in Palenca?
  - id: create_platform_v1_platforms_post
    intent: Create a platform
    question: How do I add a new platform with a code, name and logo?
  - id: get_platforms_status_v1_platforms_status_get
    intent: Check platform availability by country
    question: Is a platform available in a given country?
  - id: get_platform_v1_platforms__platform_id__get
    intent: Get a platform
    question: How do I look up one platform by its ID?
  - id: update_platform_v1_platforms__platform_id__patch
    intent: Update a platform
    question: How do I deactivate a platform?
  - id: search_platforms_v1_platforms_search_post
    intent: Search platforms
    question: How do I find platforms by a search term?
  phrasing_ops: 6
  slug: palenca-vech-platforms-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The rappi-income-distribution API from Palenca (Vech) — 1 operation(s) for rappi-income-distribution.
  name: Palenca (Vech) Rappi Income Distribution API
  phrasing_intents:
  - id: recover_rappi_income_distribution_custom_range_v1_rappi_income_distribution_recover_custom_range_post
    intent: Recover Rappi income distribution for a date range
    question: Can I recover Rappi income distribution data for a custom date range?
  phrasing_ops: 1
  slug: palenca-vech-rappi-income-distribution-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The rappi-start-location-recovery API from Palenca (Vech) — 1 operation(s) for rappi-start-location-recovery.
  name: Palenca (Vech) Rappi Start Location Recovery API
  phrasing_intents:
  - id: recover_rappi_start_location_last_two_weeks_v1_rappi_start_location_recover_last_two_weeks_post
    intent: Recover missing Rappi start locations
    question: How do I recover the start location for Rappi deliveries with missing coordinates?
  phrasing_ops: 1
  slug: palenca-vech-rappi-start-location-recovery-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The status-history API from Palenca (Vech) — 1 operation(s) for status-history.
  name: Palenca (Vech) Status History API
  phrasing_intents:
  - id: get_status_history_v1_status_history_get
    intent: Get status history for the last N days
    question: What has been the status history of my account over the last few days?
  phrasing_ops: 1
  slug: palenca-vech-status-history-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The uber-direct-api API from Palenca (Vech) — 5 operation(s) for uber-direct-api.
  name: Palenca (Vech) Uber Direct API
  phrasing_intents:
  - id: create_uber_account_v1_uber_direct_api_create_token_post
    intent: Create an Uber account for a driver
    question: How do I create an Uber account for a driver through Uber Direct?
  - id: exchange_code_v1_uber_direct_api_exchange_code_get
    intent: Exchange an Uber Direct authorization code
    question: How do I turn an Uber Direct authorization code into an access token?
  - id: clean_save_account_v1_uber_direct_api__account_id__clean_save_post
    intent: Clean up and save an Uber account
    question: How do I clean up an Uber account that was created without logging in?
  - id: refresh_account_without_login_v1_uber_direct_api__account_id__refresh_account_without_login_post
    intent: Refresh an Uber account without logging in
    question: How do I refresh an Uber account that was created without logging in?
  - id: process_batch_job_v1_uber_direct_api__account_id__process_batch_job_post
    intent: Get the next Uber Direct batch job for an account
    question: How do I fetch the next Uber Direct job to process for an account?
  phrasing_ops: 5
  slug: palenca-vech-uber-direct-api-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The uber-income-distribution API from Palenca (Vech) — 1 operation(s) for uber-income-distribution.
  name: Palenca (Vech) Uber Income Distribution API
  phrasing_intents:
  - id: recover_uber_income_distribution_custom_range_v1_uber_income_distribution_recover_custom_range_post
    intent: Recover Uber income distribution for a date range
    question: Can I recover Uber income distribution data for a custom date range?
  phrasing_ops: 1
  slug: palenca-vech-uber-income-distribution-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The users API from Palenca (Vech) — 7 operation(s) for users.
  name: Palenca (Vech) Users API
  phrasing_intents:
  - id: create_user_v1_users_post
    intent: Create a user
    question: How do I create a new user record?
  - id: retrieve_user_v1_users__user_id__get
    intent: Get a user
    question: What details are stored for a user?
  - id: delete_user_v1_users__user_id__delete
    intent: Delete a user
    question: How do I delete a user?
  - id: list_users_v1_users_search_post
    intent: List users by date range
    question: Which users were created between two dates?
  - id: retrieve_user_accounts_v1_users__user_id__accounts_get
    intent: List a user's accounts
    question: What accounts belong to a user?
  - id: create_user_and_account_v1_users_accounts_post
    intent: Create a user and account together
    question: How do I create a user and their account in one call?
  - id: get_users_earnings_aggregated_v1_users_earnings_aggregated_post
    intent: Get aggregated earnings for users
    question: What are a user's total earnings for a period?
  - id: store_user_consent_v1_users_consent_post
    intent: Record a user's consent
    question: How do I record a user's consent to a widget?
  phrasing_ops: 8
  slug: palenca-vech-users-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The webhooks API from Palenca (Vech) — 3 operation(s) for webhooks.
  name: Palenca (Vech) Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1_webhooks_get
    intent: List webhooks
    question: Which webhooks have I registered for my account?
  - id: create_webhook_v1_webhooks_post
    intent: Register a webhook endpoint
    question: How do I send Connect flow events to my own endpoint?
  - id: retrieve_webhook_v1_webhooks__webhook_id__get
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: update_webhook_v1_webhooks__webhook_id__put
    intent: Update a webhook
    question: How do I deactivate a webhook without deleting it?
  - id: delete_webhook_v1_webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: send_webhook_timeout_v1_webhooks_timeout_post
    intent: Trigger a webhook timeout
    question: How do I test what happens when a webhook times out?
  phrasing_ops: 6
  slug: palenca-vech-webhooks-api
- baseURL: https://api.palenca.com
  baseurl_source: declared
  description: The widgets API from Palenca (Vech) — 3 operation(s) for widgets.
  name: Palenca (Vech) Widgets API
  phrasing_intents:
  - id: get_widgets_v1_widgets_get
    intent: List widgets
    question: Which widgets have I created?
  - id: create_widget_v1_widgets_post
    intent: Create a widget
    question: How do I create a widget for my app?
  - id: get_widget_v1_widgets__widget_id__get
    intent: Get a widget
    question: What are the settings of one widget?
  - id: update_widget_v1_widgets__widget_id__put
    intent: Update a widget
    question: How do I change the primary color of an existing widget?
  - id: get_widget_setup_v1_widgets__widget_id__setup_get
    intent: Get a widget's setup
    question: What setup steps does a widget need before it's live?
  phrasing_ops: 5
  slug: palenca-vech-widgets-api
artifact_total: 102
asyncapis:
- description: ''
  name: Palenca Vech Webhooks
  slug: palenca-vech-webhooks
collections:
- collection_type: open
  name: Palenca accounts API
  slug: open-palenca-vech-accounts-api
- collection_type: open
  name: Palenca accounts admin API
  slug: open-palenca-vech-admin-api
- collection_type: open
  name: Palenca accounts argyle API
  slug: open-palenca-vech-argyle-api
- collection_type: open
  name: Palenca accounts Check Platform Health API
  slug: open-palenca-vech-check-platform-health-api
- collection_type: open
  name: Palenca accounts companies API
  slug: open-palenca-vech-companies-api
- collection_type: open
  name: Palenca accounts consents API
  slug: open-palenca-vech-consents-api
- collection_type: open
  name: Palenca accounts console/accounts API
  slug: open-palenca-vech-console-accounts-api
- collection_type: open
  name: Palenca accounts console API
  slug: open-palenca-vech-console-api
- collection_type: open
  name: Palenca accounts console/companies API
  slug: open-palenca-vech-console-companies-api
- collection_type: open
  name: Palenca accounts console/insights API
  slug: open-palenca-vech-console-insights-api
- collection_type: open
  name: Palenca accounts console/status API
  slug: open-palenca-vech-console-status-api
- collection_type: open
  name: Palenca accounts console/webhooks API
  slug: open-palenca-vech-console-webhooks-api
- collection_type: open
  name: Palenca accounts console/widgets API
  slug: open-palenca-vech-console-widgets-api
- collection_type: open
  name: Palenca accounts countries API
  slug: open-palenca-vech-countries-api
- collection_type: open
  name: Palenca accounts cpf API
  slug: open-palenca-vech-cpf-api
- collection_type: open
  name: Palenca accounts cron-jobs API
  slug: open-palenca-vech-cron-jobs-api
- collection_type: open
  name: Palenca accounts finsus API
  slug: open-palenca-vech-finsus-api
- collection_type: open
  name: Palenca accounts groups API
  slug: open-palenca-vech-groups-api
- collection_type: open
  name: Palenca accounts health API
  slug: open-palenca-vech-health-api
- collection_type: open
  name: Palenca accounts imss API
  slug: open-palenca-vech-imss-api
- collection_type: open
  name: Palenca accounts insights API
  slug: open-palenca-vech-insights-api
- collection_type: open
  name: Palenca accounts insights-report API
  slug: open-palenca-vech-insights-report-api
- collection_type: open
  name: Palenca accounts internal/accounts API
  slug: open-palenca-vech-internal-accounts-api
- collection_type: open
  name: Palenca accounts internal API
  slug: open-palenca-vech-internal-api
- collection_type: open
  name: Palenca accounts internal/bulks API
  slug: open-palenca-vech-internal-bulks-api
- collection_type: open
  name: Palenca accounts internal/companies API
  slug: open-palenca-vech-internal-companies-api
- collection_type: open
  name: Palenca accounts internal/groups API
  slug: open-palenca-vech-internal-groups-api
- collection_type: open
  name: Palenca accounts internal/indriver API
  slug: open-palenca-vech-internal-indriver-api
- collection_type: open
  name: Palenca accounts internal/insights API
  slug: open-palenca-vech-internal-insights-api
- collection_type: open
  name: Palenca accounts internal/status-history API
  slug: open-palenca-vech-internal-status-history-api
- collection_type: open
  name: Palenca accounts link API
  slug: open-palenca-vech-link-api
- collection_type: open
  name: Palenca accounts logins API
  slug: open-palenca-vech-logins-api
- collection_type: open
  name: Palenca accounts Ping API
  slug: open-palenca-vech-ping-api
- collection_type: open
  name: Palenca accounts platforms API
  slug: open-palenca-vech-platforms-api
- collection_type: open
  name: Palenca accounts Pong API
  slug: open-palenca-vech-pong-api
- collection_type: open
  name: Palenca accounts rappi-income-distribution API
  slug: open-palenca-vech-rappi-income-distribution-api
- collection_type: open
  name: Palenca accounts rappi-start-location-recovery API
  slug: open-palenca-vech-rappi-start-location-recovery-api
- collection_type: open
  name: Palenca accounts status-history API
  slug: open-palenca-vech-status-history-api
- collection_type: open
  name: Palenca accounts uber-direct-api API
  slug: open-palenca-vech-uber-direct-api-api
- collection_type: open
  name: Palenca accounts uber-income-distribution API
  slug: open-palenca-vech-uber-income-distribution-api
- collection_type: open
  name: Palenca accounts users API
  slug: open-palenca-vech-users-api
- collection_type: open
  name: Palenca accounts v1 API
  slug: open-palenca-vech-v1-api
- collection_type: open
  name: Palenca accounts Version API
  slug: open-palenca-vech-version-api
- collection_type: open
  name: Palenca accounts webhooks API
  slug: open-palenca-vech-webhooks-api
- collection_type: open
  name: Palenca accounts widgets API
  slug: open-palenca-vech-widgets-api
common:
- group: other
  href: https://artifacts.apis.io/palenca-vech/capabilities/palenca-vech-capability-edges.yml
  title: Palenca (Vech) Business Capability Map
  type: CapabilityMap
  url: capabilities/palenca-vech-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/palenca-vech/overlays/palenca-vech-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/palenca-vech-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://palenca.com
- group: docs
  href: https://artifacts.apis.io/palenca-vech/openapi/_original/palenca-vech-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/palenca-vech-openapi.json
- group: operate
  href: https://artifacts.apis.io/palenca-vech/rate-limits/palenca-vech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/palenca-vech-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/palenca-vech/errors/palenca-vech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/palenca-vech-problem-types.yml
- group: start
  href: https://artifacts.apis.io/palenca-vech/sandbox/palenca-vech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/palenca-vech-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/palenca-vech/mcp/palenca-vech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/palenca-vech-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.palenca.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.palenca.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.palenca.com/reference/create_user_v1_users_post
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.palenca.com/docs/getting-started-1
- group: auth
  href: https://artifacts.apis.io/palenca-vech/authentication/palenca-vech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palenca-vech-authentication.yml
- group: agent
  href: https://artifacts.apis.io/palenca-vech/llms/palenca-vech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palenca-vech-llms.txt
- group: design
  href: https://artifacts.apis.io/palenca-vech/conventions/palenca-vech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/palenca-vech-conventions.yml
- group: design
  href: https://artifacts.apis.io/palenca-vech/lifecycle/palenca-vech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/palenca-vech-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.palenca.com
- group: design
  href: https://artifacts.apis.io/palenca-vech/conformance/palenca-vech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palenca-vech-conformance.yml
- group: auth
  href: https://artifacts.apis.io/palenca-vech/conformance/palenca-vech-conformance.yml
  title: ''
  type: Compliance
  url: conformance/palenca-vech-conformance.yml
- group: auth
  href: https://artifacts.apis.io/palenca-vech/security/palenca-vech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/palenca-vech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/palenca-vech/security/palenca-vech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palenca-vech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palenca-vech/security/palenca-vech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/palenca-vech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palenca-vech/security/palenca-vech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palenca-vech-domain-security.yml
- group: design
  href: https://artifacts.apis.io/palenca-vech/asyncapi/palenca-vech-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/palenca-vech-webhooks.yml
- group: design
  href: https://artifacts.apis.io/palenca-vech/components/palenca-vech-components.yml
  title: ''
  type: Components
  url: components/palenca-vech-components.yml
- group: agent
  href: https://artifacts.apis.io/palenca-vech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/palenca-vech/well-known/palenca-vech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palenca-vech-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.palenca.com
- group: operate
  title: ''
  type: Support
  url: https://www.palenca.com/mx/contacto
- group: start
  title: ''
  type: SignUp
  url: https://console.palenca.com/sign/up
- group: start
  title: ''
  type: Login
  url: https://console.palenca.com/sign/in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.palenca.com/landing/files/tc_palenca_es.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets.palenca.com/landing/files/privacy-end-users-spanish.pdf
- group: commercial
  href: https://artifacts.apis.io/palenca-vech/terms/palenca-vech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palenca-vech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palenca-vech/privacy/palenca-vech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palenca-vech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palenca-vech/compliance/palenca-vech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/palenca-vech-compliance.yml
- group: other
  href: https://artifacts.apis.io/palenca-vech/eligibility/palenca-vech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palenca-vech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/palenca-vech/data-license/palenca-vech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palenca-vech-data-license.yml
created: '2026-07-17'
description: Palenca is a Latin American income and employment verification API (headquartered in Mexico, backed by 500 Global). Through a single REST API and an embeddable Widget, workers securely connect their gig-economy platform (Uber, Rappi, DiDi, inDriver, iFood, PedidosYa) and formal-economy sources (IMSS, ISSSTE, CDT/Carteira de Trabalho) to share verified income, earnings, employment history, and account data with fintechs, banks, and lenders. Palenca serves Mexico and Brazil, exposes users, accounts, logins, earnings, consents, insights, and webhooks resources, and ships a JS/CDN/ES6 widget and mobile SDKs for end-user account linking.
image: https://www.palenca.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Palenca (Vech)
nav: Providers
network: true
overview: 'Palenca (Vech) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including admin API, Check Platform Health API, console API, and 45 more. Tagged areas include Company, Income Verification, Employment Verification, Fintech, and Gig Economy.


  The Palenca (Vech) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Palenca (Vech)''s developer surface includes sandbox, documentation, API reference, getting-started guide, authentication, engineering blog, support, and 31 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 1
  name: Palenca (Vech) Rate Limits
  slug: palenca-vech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Palenca (Vech) API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 6
  slug: palenca-vech-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 18.8
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.28
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 54.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/palenca-vech/palenca-vech-2026-08-07T191315.png
security:
- kind: authentication
  name: Palenca (Vech) Authentication
  slug: palenca-vech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Palenca (Vech) Domain Security
  slug: palenca-vech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Palenca (Vech) Vulnerability Disclosure
  slug: palenca-vech-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Palenca (Vech) Trust Center
  slug: palenca-vech-trust-center
  summary_line: ISO/IEC 27001
skill_count: 2
skills:
- name: palenca-manage-webhooks
  slug: palenca-vech-manage-webhooks
  url: https://artifacts.apis.io/palenca-vech/skills/palenca-vech-manage-webhooks.md
- name: palenca-verify-worker-income
  slug: palenca-vech-verify-worker-income
  url: https://artifacts.apis.io/palenca-vech/skills/palenca-vech-verify-worker-income.md
slug: palenca-vech
tags:
- Company
- Income Verification
- Employment Verification
- Fintech
- Gig Economy
- Latin America
- Identity
website: https://palenca.com
---
