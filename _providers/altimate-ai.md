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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 419
  human_in_the_loop: 1
  name: Altimate AI Agentic Access
  operation_count: 1270
  slug: altimate-ai-agentic-access
  summary_line: 1270 operations · 419 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The ACCOUNT_COSTS API from Altimate AI — 4 operation(s) for account_costs.
  name: Altimate AI ACCOUNT_COSTS API
  phrasing_intents:
  - id: get_accounts_account_costs_accounts_get
    intent: List accounts with costs
    question: Which accounts have costs tracked in Altimate AI?
  - id: get_total_costs_account_costs_total_get
    intent: Get total costs for accounts
    question: What is the total cost across all my accounts?
  - id: get_chart_account_costs_chart_get
    intent: Get a cost chart for accounts
    question: Can I see a cost chart for my accounts?
  - id: get_table_account_costs_table_get
    intent: Get a cost table for accounts
    question: Can I export a table of account costs?
  phrasing_ops: 4
  slug: altimate-ai-account-costs-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The ade-bench API from Altimate AI — 7 operation(s) for ade-bench.
  name: Altimate AI Ade Bench API
  phrasing_intents:
  - id: list_runs_api_ade_bench_runs_get
    intent: List benchmark runs
    question: Which agent and model were used in each of my ADE benchmark runs?
  - id: get_run_api_ade_bench_runs__run_id__get
    intent: Get a benchmark run
    question: What are the metadata details of one benchmark run?
  - id: delete_run_api_ade_bench_runs__run_id__delete
    intent: Delete a benchmark run
    question: Can I delete a benchmark run and all its data?
  - id: get_run_results_api_ade_bench_runs__run_id__results_get
    intent: Get full results of a run
    question: What accuracy and pass@k did my benchmark run achieve?
  - id: list_trials_api_ade_bench_runs__run_id__trials_get
    intent: List trials in a run
    question: Which trials were run in a benchmark run?
  - id: get_trial_api_ade_bench_runs__run_id__trials__trial_name__get
    intent: Get one trial's results
    question: What did a specific trial in my benchmark run return?
  - id: get_filter_options_api_ade_bench_filters_get
    intent: Get filter options for runs
    question: Which agents and models have I benchmarked?
  - id: get_task_progress_api_ade_bench_progress_get
    intent: Get task progress across runs
    question: What's the overall task progress across my benchmark runs?
  phrasing_ops: 8
  slug: altimate-ai-ade-bench-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AGENTS API from Altimate AI — 3 operation(s) for agents.
  name: Altimate AI AGENTS API
  phrasing_intents:
  - id: list_models_agents_v1_models_get
    intent: List available agent models
    question: Which agent models can I use for my agentic workflows?
  - id: create_chat_completion_agents_v1_chat_completions_post
    intent: Send a chat message to an agent model
    question: How do I send a message to an agent model and get a response back?
  - id: create_embeddings_agents_v1_embeddings_post
    intent: Create vector embeddings
    question: How do I turn text into embeddings for retrieval?
  phrasing_ops: 3
  slug: altimate-ai-agents-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AI_PLAYGROUND API from Altimate AI — 22 operation(s) for ai_playground.
  name: Altimate AI AI_PLAYGROUND API
  phrasing_intents:
  - id: view_shared_session_playground_share_shared__share_id__get
    intent: View a shared playground session
    question: How do I open a shared AI Playground session link?
  - id: create_share_playground_share_post
    intent: Create a share link for a session
    question: How do I share a playground session with a few colleagues?
  - id: list_shares_playground_share_get
    intent: List my share links
    question: Which playground sessions have I shared with others?
  - id: list_shares_for_session_playground_share_session__session_id__get
    intent: List share links for a session
    question: What share links exist for a particular playground session?
  - id: get_share_playground_share__share_id__get
    intent: Get a share link's details
    question: How do I see the access type and expiry of a share link?
  - id: delete_share_playground_share__share_id__delete
    intent: Delete a share link
    question: How do I revoke a share link I created?
  - id: share_to_slack_playground_share_slack_post
    intent: Share a session to Slack
    question: How do I post a playground session to a Slack channel?
  - id: get_sessions_playground_sessions_get
    intent: List my playground sessions
    question: What AI Playground sessions do I have?
  phrasing_ops: 27
  slug: altimate-ai-ai-playground-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AI_SERVICES API from Altimate AI — 5 operation(s) for ai_services.
  name: Altimate AI AI_SERVICES API
  phrasing_intents:
  - id: get_ai_services_summary_ai_services_summary_get
    intent: Summarize AI service costs across a date range
    question: How much have my AI services cost me this month?
  - id: get_ai_service_graph_ai_services__service_type__graph_get
    intent: Get a cost graph for an AI service
    question: Can I see the cost trend of a particular AI service over time?
  - id: get_ai_service_usage_ai_services__service_type__usage_get
    intent: List usage rows for an AI service
    question: Which users consumed a given AI service and how much did each cost?
  - id: get_ai_service_filter_values_ai_services__service_type__filter_values_get
    intent: Get distinct filter values for an AI service column
    question: Which model names are available for filtering an AI service's usage?
  - id: get_ai_service_breakdown_ai_services__service_type__breakdown_get
    intent: Break down an AI service's costs by dimension
    question: How are my AI service costs split by user, model or function?
  - id: get_conversations_ai_services__service_type__conversations_get
    intent: List conversations for a conversational AI service
    question: What conversations have been run on my conversational AI service?
  - id: get_conversation_trace_ai_services__service_type__conversations__conversation_id__trace_get
    intent: Get the trace waterfall for a conversation
    question: What happened in each turn of a specific conversation?
  - id: get_trace_query_ai_services__service_type__trace_query_get
    intent: Get a Snowflake query for a billed request
    question: Can I run the query behind a billed request in my own Snowflake?
  phrasing_ops: 9
  slug: altimate-ai-ai-services-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AI_STUDIO API from Altimate AI — 22 operation(s) for ai_studio.
  name: Altimate AI AI_STUDIO API
  phrasing_intents:
  - id: view_shared_session_studio_share_shared__share_id__get
    intent: View a shared playground session
    question: How do I open a shared Studio session link someone sent me?
  - id: create_share_studio_share_post
    intent: Create a share link for a session
    question: How do I share a Studio session with a few colleagues?
  - id: list_shares_studio_share_get
    intent: List my share links
    question: Which share links have I created for my Studio sessions?
  - id: list_shares_for_session_studio_share_session__session_id__get
    intent: List share links for a session
    question: What share links exist for a particular Studio session?
  - id: get_share_studio_share__share_id__get
    intent: Get a share link's details
    question: What access type and expiration does a specific share link have?
  - id: delete_share_studio_share__share_id__delete
    intent: Delete a share link
    question: How do I revoke a share link I created?
  - id: share_to_slack_studio_share_slack_post
    intent: Share a session to Slack
    question: Can I post a Studio session link into a Slack channel?
  - id: get_sessions_studio_sessions_get
    intent: List my Studio sessions
    question: What AI playground sessions do I have?
  phrasing_ops: 27
  slug: altimate-ai-ai-studio-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The ALERTS_V1 API from Altimate AI — 15 operation(s) for alerts_v1.
  name: Altimate AI ALERTS_V1 API
  phrasing_intents:
  - id: list_rules_api_v1_alerts_rules_get
    intent: List alert and report rules
    question: Which alert and report rules are set up in Altimate?
  - id: create_api_v1_alerts_rules_post
    intent: Create an alert or report rule
    question: How do I create a new alert or report rule?
  - id: rules_summary_api_v1_alerts_rules_summary_get
    intent: Summarize alert and report rules
    question: How many alert and report rules exist?
  - id: rules_filters_api_v1_alerts_rules_filters_get
    intent: Get filter values for rules
    question: What filter values are available for alert and report rules?
  - id: get_api_v1_alerts_rules__rule_id__get
    intent: Get an alert or report rule
    question: How do I view one alert or report rule?
  - id: update_api_v1_alerts_rules__rule_id__post
    intent: Update an alert or report rule
    question: How do I change the metric config of an existing rule?
  - id: delete_api_v1_alerts_rules__rule_id__delete
    intent: Delete an alert rule and its runs
    question: Can I remove an alert rule I no longer send?
  - id: clone_api_v1_alerts_rules__rule_id__clone_post
    intent: Clone an alert rule
    question: Can I copy an alert rule to a new one?
  phrasing_ops: 23
  slug: altimate-ai-alerts-v1-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AUDIT_TRAIL API from Altimate AI — 2 operation(s) for audit_trail.
  name: Altimate AI AUDIT_TRAIL API
  phrasing_intents:
  - id: post_audit_trail_batch_datamates_audit_create_batch_post
    intent: Send a batch of audit events
    question: How do I push a batch of audit trail events for a datamate?
  - id: get_audit_aggregations_datamates_audit__datamate_id__aggregations_get
    intent: Aggregate a datamate's audit trail
    question: How do I get aggregated audit events for a datamate?
  phrasing_ops: 2
  slug: altimate-ai-audit-trail-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The AUTH API from Altimate AI — 11 operation(s) for auth.
  name: Altimate AI AUTH API
  phrasing_intents:
  - id: auth_login_auth_login_post
    intent: Log in with email and password
    question: How do I sign a user in with their email and password?
  - id: google_staff_login_auth_google_login_post
    intent: Sign in staff with a Google Workspace token
    question: How do I let a staff member sign in with their Google Workspace account?
  - id: supertokens_user_info_auth_supertokens_user_info_get
    intent: Get the current user's Supertoken info
    question: What Supertoken session info does the current user have?
  - id: register_new_user_sso_auth_register_sso_post
    intent: Register a new user from SSO
    question: How do I register a new user who signed in through SSO?
  - id: social_login_exchange_auth_social_exchange_post
    intent: Exchange a social login token for a session
    question: How does the instance subdomain turn a social login token into a session?
  - id: social_connect_token_auth_social_connect_token_post
    intent: Mint a social connect token
    question: How do I mint a short-lived login token for an authenticated user?
  - id: company_info_auth_company_info_get
    intent: Get company information
    question: What company information is available to the current user?
  - id: group_tenants_auth_group_tenants_post
    intent: Group tenants together
    question: How do I group several tenants into one account?
  phrasing_ops: 16
  slug: altimate-ai-auth-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Auth Health API from Altimate AI — 1 operation(s) for auth health.
  name: Altimate AI Auth Health API
  phrasing_intents:
  - id: auth_health_check_auth_health_get
    intent: Check authentication health
    question: Is the authentication service up and responding?
  phrasing_ops: 1
  slug: altimate-ai-auth-health-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Business Intelligence API from Altimate AI — 15 operation(s) for business intelligence.
  name: Altimate AI Business Intelligence API
  phrasing_intents:
  - id: fetch_dashboards_business_intelligence_dashboards_get
    intent: List dashboards
    question: Which dashboards exist in my Tableau site?
  - id: bi_summary_business_intelligence_summary_get
    intent: Summarize business intelligence
    question: What does the business intelligence summary show for a date range?
  - id: get_dashboard_details_business_intelligence_dashboards_get_by_id_get
    intent: Get a dashboard's details
    question: What are the details of a specific dashboard?
  - id: stream_dashboard_insight_summary_business_intelligence_dashboards_insights_summary_stream_post
    intent: Stream a dashboard's insight summary
    question: Can I stream a summary of insights for a dashboard view?
  - id: stream_dashboard_insight_business_intelligence_dashboards_insights_stream_post
    intent: Stream a dashboard's insights
    question: Can I stream the individual insights behind a dashboard view?
  - id: get_bi_report_filters_business_intelligence_filters_get
    intent: List filters for business intelligence reports
    question: What filters can I use on business intelligence reports?
  - id: get_dashboard_access_activity_endpoint_business_intelligence_dashboards_access_activity_get
    intent: Get daily dashboard access counts
    question: How many times has a dashboard been accessed each day over the last 30 days?
  - id: get_dashboard_refresh_activity_endpoint_business_intelligence_dashboards_refresh_activity_get
    intent: Get daily dashboard refresh counts
    question: How often have the visuals in a dashboard refreshed each day over the last 30 days?
  phrasing_ops: 15
  slug: altimate-ai-business-intelligence-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The clickhouse-rbac API from Altimate AI — 1 operation(s) for clickhouse-rbac.
  name: Altimate AI Clickhouse Rbac API
  phrasing_intents:
  - id: get_clickhouse_rbac_api_clickhouse_rbac_get
    intent: Get ClickHouse RBAC roles, settings and policies
    question: Which roles and settings does ClickHouse have?
  phrasing_ops: 1
  slug: altimate-ai-clickhouse-rbac-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The COACH API from Altimate AI — 3 operation(s) for coach.
  name: Altimate AI COACH API
  phrasing_intents:
  - id: submit_training_doc_coach_training_post
    intent: Submit a training doc for a task
    question: How do I add a new training doc for a task?
  - id: read_training_docs_coach_training_get
    intent: Read coach training documents
    question: What training docs are available for a given task label?
  - id: confirm_training_doc_coach_training_confirm_post
    intent: Confirm a training doc
    question: How do I confirm a training doc so it can be used?
  - id: update_training_doc_coach_training__train_doc_uid__patch
    intent: Update a training doc
    question: How do I change the content of a training doc?
  - id: delete_training_doc_coach_training__train_doc_uid__delete
    intent: Delete a training doc
    question: How do I remove a training doc?
  phrasing_ops: 5
  slug: altimate-ai-coach-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The COMPANY API from Altimate AI — 6 operation(s) for company.
  name: Altimate AI COMPANY API
  phrasing_intents:
  - id: company_get_all_companies__get
    intent: List all companies
    question: Which companies are registered in the root domain?
  - id: company_add_companies__post
    intent: Add a company
    question: How do I add a new company to the root domain?
  - id: company_get_one_companies__company_uuid__get
    intent: Get a company
    question: What details are stored for one company?
  - id: company_edit_companies__company_uuid__patch
    intent: Edit a company
    question: Can I rename a company or change its country?
  - id: company_delete_companies__company_uuid__delete
    intent: Delete a company
    question: How do I delete a company from the root domain?
  - id: company_available_companies_available__company__get
    intent: Check if a company name is available
    question: Is a company name still available for registration?
  - id: company_register_companies_register_post
    intent: Register a company
    question: How do I sign up a new company with name, email and password?
  - id: company_register_social_companies_register_social_post
    intent: Register a company from a social login
    question: How does a Google-authenticated user get a new company provisioned?
  phrasing_ops: 10
  slug: altimate-ai-company-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The COMPUTE_POOLS API from Altimate AI — 6 operation(s) for compute_pools.
  name: Altimate AI COMPUTE_POOLS API
  phrasing_intents:
  - id: compute_pools_summary_compute_pools_summary_get
    intent: Summarize compute pool usage over a date range
    question: How much compute did my pools use last month?
  - id: compute_pool_daily_cost_compute_pools__pool_name__daily_cost_get
    intent: Get daily cost of one compute pool
    question: How much did a single compute pool cost each day?
  - id: compute_pools_metadata_with_cost_compute_pools_metadata_get
    intent: List compute pools with cost metadata
    question: Which compute pools have cost metadata?
  - id: compute_pools_daily_cost_graph_compute_pools_daily_cost_get
    intent: Get a daily cost graph for all compute pools
    question: Can I get a daily cost graph for every compute pool?
  - id: compute_pool_overview_compute_pools__pool_name__overview_get
    intent: Get an overview of a compute pool
    question: What is the overall picture of a compute pool?
  - id: compute_pool_entries_compute_pools__pool_name__entries_get
    intent: List entries in a compute pool
    question: What entries are in a compute pool?
  phrasing_ops: 6
  slug: altimate-ai-compute-pools-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The connections API from Altimate AI — 3 operation(s) for connections.
  name: Altimate AI Connections API
  phrasing_intents:
  - id: list_connections_connections__get
    intent: List my connections
    question: Which connections have I set up?
  - id: create_new_connection_connections__post
    intent: Create a connection
    question: How do I add a new connection to my account?
  - id: update_existing_connection_connections__connection_id__patch
    intent: Update a connection
    question: Can I rename an existing connection?
  - id: remove_connection_connections__connection_id__delete
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: test_connection_endpoint_connections_test_post
    intent: Test connection details
    question: Can I check that my connection config works before saving it?
  phrasing_ops: 5
  slug: altimate-ai-connections-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The CONTRACT API from Altimate AI — 10 operation(s) for contract.
  name: Altimate AI CONTRACT API
  phrasing_intents:
  - id: create_contract_in_registry_registries__registry_id__contracts__post
    intent: Create a contract in a registry
    question: How do I register a new contract in a registry?
  - id: get_contracts_by_registry_registries__registry_id__contracts__get
    intent: List contracts in a registry
    question: Which contracts exist in one of my registries?
  - id: validate_contract_definition_dry_run_registries__registry_id__contracts_definitions_validate_post
    intent: Dry-run validate a contract definition
    question: Can I check a contract definition for errors without saving it?
  - id: get_contracts_by_registry_and_id_registries__registry_id__contracts__contract_id__get
    intent: Get a contract by id in a registry
    question: How do I fetch one contract from a registry by its id?
  - id: delete_contract_from_registry_by_id_registries__registry_id__contracts__contract_id__delete
    intent: Delete a contract from a registry
    question: How do I remove a contract from a registry?
  - id: validate_registries__registry_id__contracts__contract_id__validate_post
    intent: Validate data against a contract
    question: How do I check whether some data conforms to a contract?
  - id: schedule_validation_registries__registry_id__contracts__contract_id__schedule_validation_post
    intent: Schedule a contract validation
    question: How do I schedule a contract validation to run later?
  - id: get_contract_configuration_for_profile_registries__registry_id__contracts__contract_id__configurations_get
    intent: Get a contract's metric configuration
    question: What metric configuration does a contract use?
  phrasing_ops: 13
  slug: altimate-ai-contract-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The CONTRACTS_DASHBOARDS API from Altimate AI — 2 operation(s) for contracts_dashboards.
  name: Altimate AI CONTRACTS_DASHBOARDS API
  phrasing_intents:
  - id: contracts_summary_contracts_summary_get
    intent: Summarize contracts
    question: How many contracts do we have in total?
  - id: active_contracts_contracts_active_get
    intent: List active contracts
    question: Which contracts are currently active?
  phrasing_ops: 2
  slug: altimate-ai-contracts-dashboards-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Copilot API from Altimate AI — 16 operation(s) for copilot.
  name: Altimate AI Copilot API
  phrasing_intents:
  - id: get_tables_copilot_tables_get
    intent: List copilot tables
    question: Which tables can I analyze with the copilot?
  - id: get_session_history_copilot_session_get
    intent: Get copilot session history
    question: What has the copilot chat history recorded?
  - id: analyze_query_v2_copilot_quickchat_query_analysis_v2__query_id__post
    intent: Analyze a query with full results
    question: Can I get full optimization results for a query?
  - id: analyze_table_v2_copilot_quickchat_table_analysis_v2__table_name__post
    intent: Analyze a table with full results
    question: Can I get full optimization results for a table?
  - id: analyze_query_v2_copilot_quickchat_query_analysis_v2_plain__query_id__post
    intent: Analyze a query, plain text
    question: Can I get plain-text analysis of a query?
  - id: analyze_table_v2_copilot_quickchat_table_analysis_v2_plain__table_name__post
    intent: Analyze a table, plain text
    question: Can I get plain-text analysis of a table?
  - id: analyze_query_static_endpoint_copilot_quickchat_query_static_analysis_post
    intent: Analyze a query without executing it
    question: Can I check a query for issues without running it?
  - id: get_table_metadata_endpoint_copilot_quickchat_table_metadata_post
    intent: Get table metadata and statistics
    question: What statistics and clustering does a table have?
  phrasing_ops: 9
  slug: altimate-ai-copilot-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The CREDITS_USAGE API from Altimate AI — 8 operation(s) for credits_usage.
  name: Altimate AI CREDITS_USAGE API
  phrasing_intents:
  - id: get_my_usage_credits_my_usage_table_data_get
    intent: List my own credit usage
    question: How much credit has my own account used?
  - id: get_my_usage_trends_credits_my_usage_trends_get
    intent: Get my credit usage trends
    question: How many credits has my account used over time?
  - id: get_org_usage_credits_org_usage_trends_get
    intent: Show org-wide credit usage trends over time
    question: How is credit usage trending across the whole organization over time?
  - id: get_org_usage_transactions_credits_org_usage_table_data_get
    intent: List organization credit transactions
    question: Who spent what credit across the organization?
  - id: get_org_usage_transactions_group_by_user_credits_org_usage_table_data_by_users_get
    intent: Group org credit transactions by user
    question: How much credit did each team member use?
  - id: get_org_usage_transactions_aggregated_by_task_credits_org_usage_table_data_aggregated_by_task_get
    intent: Aggregate org credit usage by task
    question: Which tasks used the most credit?
  - id: get_plans_credits_plans_get
    intent: Get credits plans and subscription
    question: What credits plan is my account on?
  - id: export_usage_csv_credits_export_csv_get
    intent: Export credit usage as CSV
    question: Can I download my credit usage as a CSV?
  phrasing_ops: 8
  slug: altimate-ai-credits-usage-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The CUSTOM_TAGS API from Altimate AI — 5 operation(s) for custom_tags.
  name: Altimate AI CUSTOM_TAGS API
  phrasing_intents:
  - id: create_custom_tag_custom_tags__post
    intent: Create a custom tag
    question: How do I create a custom tag for my data?
  - id: get_custom_tags_custom_tags__get
    intent: List custom tags
    question: What custom tags are defined in my Altimate AI account?
  - id: get_custom_tag_custom_tags__tag_rk__get
    intent: Get a custom tag
    question: What type and description does a custom tag have?
  - id: delete_custom_tag_custom_tags__tag_rk__delete
    intent: Delete a custom tag
    question: How do I remove a custom tag I no longer use?
  - id: update_custom_tag_custom_tags__tag_rk__patch
    intent: Update a custom tag
    question: Can I rename a custom tag or change its type?
  - id: create_tag_association_custom_tags_associate_post
    intent: Tag an entity with a custom tag
    question: How do I tag a column so it shows up in my data explorer?
  - id: get_entity_tags_custom_tags_entity__get
    intent: List tags on an entity
    question: Which tags are applied to a given column?
  - id: delete_tag_association_custom_tags_associate__tag_rk__delete
    intent: Remove a tag from an entity
    question: How do I untag a column?
  phrasing_ops: 8
  slug: altimate-ai-custom-tags-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Dashboards API from Altimate AI — 17 operation(s) for dashboards.
  name: Altimate AI Dashboards API
  phrasing_intents:
  - id: fetch_dashboards_business_intelligence_dashboards_get
    intent: List business intelligence dashboards
    question: Which Tableau dashboards exist across my sites?
  - id: bi_summary_business_intelligence_summary_get
    intent: Get a business intelligence summary
    question: What does the business intelligence summary show for a date range?
  - id: get_dashboard_details_business_intelligence_dashboards_get_by_id_get
    intent: Get a business intelligence dashboard's details
    question: How do I see the details of one Tableau dashboard?
  - id: stream_dashboard_insight_summary_business_intelligence_dashboards_insights_summary_stream_post
    intent: Stream a dashboard's insight summary
    question: Can I stream a summary of insights for a dashboard view?
  - id: stream_dashboard_insight_business_intelligence_dashboards_insights_stream_post
    intent: Stream insights for a dashboard view
    question: How do I stream the individual insights for a dashboard view?
  - id: get_bi_report_filters_business_intelligence_filters_get
    intent: List business intelligence report filters
    question: What filters are available for business intelligence reports?
  - id: get_dashboard_access_activity_endpoint_business_intelligence_dashboards_access_activity_get
    intent: Get a dashboard's access activity
    question: How many times has a dashboard been accessed each day?
  - id: get_dashboard_refresh_activity_endpoint_business_intelligence_dashboards_refresh_activity_get
    intent: Get a dashboard's refresh activity
    question: How often has a dashboard been refreshed each day?
  phrasing_ops: 17
  slug: altimate-ai-dashboards-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DATA_AVAILABILITY API from Altimate AI — 1 operation(s) for data_availability.
  name: Altimate AI DATA_AVAILABILITY API
  phrasing_intents:
  - id: get_data_availability_data_availability__page__get
    intent: Get the latest data available for a page
    question: When is the most recent data available for a page?
  phrasing_ops: 1
  slug: altimate-ai-data-availability-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Access Rules API from Altimate AI — 1 operation(s) for databricks access rules.
  name: Altimate AI Databricks Access Rules API
  phrasing_intents:
  - id: get_access_rule_options_api_v1_databricks_access_rules_options_get
    intent: List workspaces grantable in access rules
    question: Which Databricks accounts and workspaces can I grant access to in an access rule?
  phrasing_ops: 1
  slug: altimate-ai-databricks-access-rules-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks AI Studio API from Altimate AI — 1 operation(s) for databricks ai studio.
  name: Altimate AI Databricks AI Studio API
  phrasing_intents:
  - id: get_databricks_initial_questions_api_v1_databricks_datapilot_initial_questions_get
    intent: Get AI Studio questions for a Databricks resource
    question: What questions does AI Studio suggest for a Databricks cluster?
  phrasing_ops: 1
  slug: altimate-ai-databricks-ai-studio-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DATABRICKS API from Altimate AI — 139 operation(s) for databricks.
  name: Altimate AI DATABRICKS API
  slug: altimate-ai-databricks-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Clusters API from Altimate AI — 15 operation(s) for databricks clusters.
  name: Altimate AI Databricks Clusters API
  phrasing_intents:
  - id: get_cluster_filters_api_v1_databricks_clusters_filters_get
    intent: Get filter options for Databricks clusters
    question: What distinct values can I filter Databricks clusters by?
  - id: get_cluster_name_filters_api_v1_databricks_clusters_filters_cluster_names_get
    intent: Get distinct cluster names for filtering
    question: Which cluster names match a prefix?
  - id: get_cluster_workspace_filters_api_v1_databricks_clusters_filters_workspaces_get
    intent: Get distinct workspaces for filtering
    question: Which workspaces contain clusters I can filter by?
  - id: get_clusters_api_v1_databricks_clusters_get
    intent: List all Databricks clusters with utilization
    question: Which Databricks clusters are running and what are their utilization metrics?
  - id: get_oversized_clusters_api_v1_databricks_clusters_oversized_get
    intent: Find clusters that may be oversized
    question: Which clusters are underutilized and might be oversized?
  - id: get_clusters_cost_trends_api_v1_databricks_clusters_cost_trends_get
    intent: Get cluster cost trends by compute type
    question: How have cluster costs trended over time broken down by compute type?
  - id: get_cluster_detail_api_v1_databricks_clusters__cluster_id__get
    intent: Get details for one Databricks cluster
    question: What configuration does a specific Databricks cluster have?
  - id: get_cluster_utilization_api_v1_databricks_clusters__cluster_id__utilization_get
    intent: Get utilization metrics for a cluster
    question: How much CPU and memory is a cluster actually using?
  phrasing_ops: 20
  slug: altimate-ai-databricks-clusters-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Connections API from Altimate AI — 4 operation(s) for databricks connections.
  name: Altimate AI Databricks Connections API
  phrasing_intents:
  - id: test_connection_api_v1_databricks_connections_test_post
    intent: Test Databricks connection credentials
    question: How do I check that my Databricks connection credentials still work?
  - id: create_connection_api_v1_databricks_connections_post
    intent: Create a Databricks connection
    question: How do I add a new Databricks connection for my tenant?
  - id: list_connections_api_v1_databricks_connections_get
    intent: List Databricks connections
    question: Which Databricks connections are configured for my tenant?
  - id: get_connection_api_v1_databricks_connections__connection_id__get
    intent: Get a Databricks connection
    question: What credentials and settings does a specific Databricks connection use?
  - id: update_connection_api_v1_databricks_connections__connection_id__put
    intent: Update a Databricks connection
    question: How do I change the credentials on an existing Databricks connection?
  - id: delete_connection_api_v1_databricks_connections__connection_id__delete
    intent: Delete a Databricks connection
    question: How do I remove a Databricks connection I no longer use?
  - id: list_connection_workspaces_api_v1_databricks_connections__connection_id__workspaces_get
    intent: List workspaces under a Databricks connection
    question: Which Databricks workspaces does a given connection authenticate against?
  - id: validate_connection_api_v1_databricks_connections__connection_id__validate_post
    intent: Re-validate a Databricks connection
    question: How do I re-check a Databricks connection's credentials after changing them?
  phrasing_ops: 9
  slug: altimate-ai-databricks-connections-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Cost API from Altimate AI — 19 operation(s) for databricks cost.
  name: Altimate AI Databricks Cost API
  phrasing_intents:
  - id: get_workspaces_api_v1_databricks_cost_workspaces_get
    intent: List Databricks workspaces
    question: Which Databricks workspaces does my tenant have access to?
  - id: get_cost_overview_api_v1_databricks_cost_overview_get
    intent: Get a Databricks cost summary
    question: What are my total DBUs and estimated cost for a period?
  - id: get_cost_trends_api_v1_databricks_cost_trends_get
    intent: Get Databricks cost trends over time
    question: How has my Databricks spend trended day by day or week by week?
  - id: get_cost_trends_by_product_api_v1_databricks_cost_trends_by_product_get
    intent: Get cost trends by product over time
    question: How is spend on SQL, Jobs and AI/ML trending over time?
  - id: get_cost_trends_by_product_estimate_api_v1_databricks_cost_trends_by_product_estimate_get
    intent: Get projected cost trends by product
    question: What will my SQL and Jobs spend look like by the end of the year?
  - id: get_cost_breakdown_by_sku_api_v1_databricks_cost_breakdown_sku_get
    intent: Break down Databricks spend by SKU
    question: Which Databricks SKU types cost the most?
  - id: get_cost_breakdown_by_workspace_api_v1_databricks_cost_breakdown_workspace_get
    intent: Break down Databricks spend by workspace
    question: How much does each of my workspaces cost?
  - id: get_cost_breakdown_by_product_api_v1_databricks_cost_breakdown_product_get
    intent: Break down Databricks spend by product
    question: How much of my Databricks spend goes to SQL versus AI/ML?
  phrasing_ops: 19
  slug: altimate-ai-databricks-cost-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Insights API from Altimate AI — 2 operation(s) for databricks insights.
  name: Altimate AI Databricks Insights API
  phrasing_intents:
  - id: get_overview_api_v1_databricks_insights_overview_get
    intent: Get a Databricks environment overview
    question: What is the compute, job and query health of my Databricks workspace?
  - id: get_workspace_activity_api_v1_databricks_insights_workspace_activity_get
    intent: Get activity by Databricks workspace
    question: How active are my workspaces over the last 30 days?
  phrasing_ops: 2
  slug: altimate-ai-databricks-insights-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Jobs API from Altimate AI — 29 operation(s) for databricks jobs.
  name: Altimate AI Databricks Jobs API
  phrasing_intents:
  - id: get_failing_jobs_api_v1_databricks_jobs_failing_get
    intent: List jobs with high failure rates
    question: Which of my Databricks jobs have the highest failure rates?
  - id: get_recent_failures_api_v1_databricks_jobs_recent_failures_get
    intent: List recent Databricks job failures
    question: What Databricks jobs failed in the last day?
  - id: get_job_detail_api_v1_databricks_jobs__job_id__get
    intent: Get a Databricks job's details
    question: How do I see the full details of a Databricks job?
  - id: get_single_job_run_trends_api_v1_databricks_jobs__job_id__trends_get
    intent: Get a job's run trends over time
    question: How have a Databricks job's runs trended over time?
  - id: get_job_auto_tune_savings_trends_api_v1_databricks_jobs__job_id__auto_tune_savings_trends_get
    intent: Get a job's auto-tune savings trends
    question: How much has auto-tuning saved a Databricks job over time?
  - id: get_job_auto_tune_infra_cost_trends_api_v1_databricks_jobs__job_id__auto_tune_infra_cost_trends_get
    intent: Get a job's infra-mode cost trends
    question: How has a Databricks job's cloud cost trended in infra mode?
  - id: get_job_tasks_api_v1_databricks_jobs__job_id__task_runs_get
    intent: Get a job's task-level summary
    question: Which tasks in a Databricks job ran most recently?
  - id: get_job_task_run_detail_api_v1_databricks_jobs__job_id__task_runs_detail_get
    intent: Get detailed runs for one task in a job
    question: What were the run-by-run results of a single task in a Databricks job?
  phrasing_ops: 20
  slug: altimate-ai-databricks-jobs-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Opportunities API from Altimate AI — 9 operation(s) for databricks opportunities.
  name: Altimate AI Databricks Opportunities API
  phrasing_intents:
  - id: get_opportunities_summary_api_v1_databricks_opportunities_summary_get
    intent: Summarize Databricks opportunity types
    question: What opportunity types exist across my workspaces and how many of each?
  - id: get_oversized_clusters_api_v1_databricks_opportunities_oversized_clusters_get
    intent: Find clusters that may be oversized
    question: Which clusters are using more CPU or memory than their workload needs?
  - id: get_serverless_candidates_api_v1_databricks_opportunities_serverless_candidates_get
    intent: Find warehouses that could go serverless
    question: Which SQL warehouses could save money by migrating to serverless?
  - id: get_high_failure_jobs_api_v1_databricks_opportunities_high_failure_jobs_get
    intent: Find jobs with high failure rates
    question: Which scheduled jobs fail too often?
  - id: get_expensive_queries_api_v1_databricks_opportunities_expensive_queries_get
    intent: Find expensive queries to optimize
    question: Which queries cost the most in compute time or bytes read?
  - id: get_idle_clusters_api_v1_databricks_opportunities_idle_clusters_get
    intent: Find idle clusters
    question: Which clusters have been sitting idle for hours?
  - id: get_opportunities_by_resource_api_v1_databricks_opportunities_by_resource_get
    intent: Get opportunities for one resource
    question: What opportunities exist for a single cluster, job or warehouse?
  - id: get_databricks_resource_redirection_api_v1_databricks_opportunities_redirection_get
    intent: Get a Databricks URL for an opportunity
    question: How do I open a Databricks resource from an opportunity?
  phrasing_ops: 9
  slug: altimate-ai-databricks-opportunities-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Queries API from Altimate AI — 18 operation(s) for databricks queries.
  name: Altimate AI Databricks Queries API
  phrasing_intents:
  - id: get_query_cost_trends_by_user_api_v1_databricks_queries_trends_cost_by_user_get
    intent: Show Databricks query cost trends per user
    question: How much has each user spent on Databricks queries over time?
  - id: get_queries_api_v1_databricks_queries_get
    intent: List Databricks queries
    question: Which Databricks queries ran in a date range?
  - id: get_slow_queries_api_v1_databricks_queries_slow_get
    intent: List slow Databricks queries
    question: Which Databricks queries took longer than a threshold?
  - id: get_spill_queries_api_v1_databricks_queries_spills_get
    intent: List queries that spilled to disk
    question: Which Databricks queries spilled data to disk?
  - id: get_full_scan_queries_api_v1_databricks_queries_full_scans_get
    intent: List queries that read large amounts of data
    question: Which Databricks queries read a lot of data?
  - id: get_failed_queries_api_v1_databricks_queries_failed_get
    intent: List failed Databricks queries
    question: Which Databricks queries failed?
  - id: get_statement_type_breakdown_api_v1_databricks_queries_breakdown_statement_type_get
    intent: Break down Databricks queries by statement type
    question: What share of Databricks queries are SELECT, INSERT, etc.?
  - id: get_user_query_breakdown_api_v1_databricks_queries_breakdown_user_get
    intent: Break down Databricks queries by user
    question: Which users ran the most Databricks queries?
  phrasing_ops: 9
  slug: altimate-ai-databricks-queries-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Savings API from Altimate AI — 5 operation(s) for databricks savings.
  name: Altimate AI Databricks Savings API
  phrasing_intents:
  - id: get_autonomous_savings_api_v1_databricks_savings_autonomous_get
    intent: Get Databricks autonomous savings
    question: How much autonomous savings does Databricks have?
  - id: get_assisted_savings_api_v1_databricks_savings_assisted_get
    intent: Get Databricks assisted savings
    question: How much potential savings could Databricks realize from its opportunities?
  - id: get_tracked_assisted_savings_api_v1_databricks_savings_assisted_tracked_get
    intent: Get tracked assisted savings
    question: How much assisted savings actually came from implemented opportunities?
  - id: get_overall_savings_api_v1_databricks_savings_overall_get
    intent: Get overall savings summary
    question: What is my total realized Databricks savings?
  - id: get_savings_timeseries_api_v1_databricks_savings_timeseries_get
    intent: Get per-day Databricks autonomous savings
    question: How did Databricks autonomous savings trend day by day?
  - id: get_overall_savings_estimate_api_v1_databricks_savings_overall_estimate_get
    intent: Get projected Databricks savings
    question: How much could Databricks save over the next year?
  phrasing_ops: 6
  slug: altimate-ai-databricks-savings-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Users API from Altimate AI — 8 operation(s) for databricks users.
  name: Altimate AI Databricks Users API
  phrasing_intents:
  - id: get_service_principal_config_api_v1_databricks_users_service_principal_config_get
    intent: Get the service principal classification config
    question: Which prefixes and regexes classify service principals in my tenant?
  - id: upsert_service_principal_config_api_v1_databricks_users_service_principal_config_put
    intent: Set the service principal classification config
    question: How do I classify service principals by prefix or regex?
  phrasing_ops: 2
  slug: altimate-ai-databricks-users-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Databricks Warehouses API from Altimate AI — 14 operation(s) for databricks warehouses.
  name: Altimate AI Databricks Warehouses API
  phrasing_intents:
  - id: get_warehouse_filters_api_v1_databricks_warehouses_filters_get
    intent: Get filter options for SQL warehouses
    question: Which filter values can I use to narrow down my SQL warehouses?
  - id: get_serverless_candidates_api_v1_databricks_warehouses_serverless_candidates_get
    intent: Find warehouses eligible for serverless migration
    question: Which of my SQL warehouses could be migrated to serverless?
  - id: get_warehouse_state_history_api_v1_databricks_warehouses__warehouse_id__state_history_get
    intent: Get a warehouse's state change history
    question: When did my SQL warehouse start and stop over a period?
  - id: get_warehouse_cost_api_v1_databricks_warehouses__warehouse_id__cost_get
    intent: Get a warehouse's cost data
    question: How much has my SQL warehouse cost me over a date range?
  - id: get_warehouse_auto_tune_savings_trends_api_v1_databricks_warehouses__warehouse_id__auto_tune_savings_trends_get
    intent: Get per-day auto-tune savings trends
    question: How much auto-tune savings has my warehouse realized each day?
  - id: get_warehouse_auto_tune_savings_summary_api_v1_databricks_warehouses__warehouse_id__auto_tune_savings_summary_get
    intent: Get auto-tune savings summary
    question: What is the range of auto-tune savings my warehouse has realized?
  - id: get_warehouse_running_stats_trends_api_v1_databricks_warehouses__warehouse_id__running_stats_trends_get
    intent: Get daily active and idle time trends
    question: How much active and idle time has my warehouse had each day?
  - id: get_warehouse_query_metrics_timeline_api_v1_databricks_warehouses__warehouse_id__query_metrics_timeline_get
    intent: Get a warehouse's query metrics timeline
    question: What is the latency, queueing and cache hit rate for my warehouse over time?
  phrasing_ops: 15
  slug: altimate-ai-databricks-warehouses-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Datamate Integrations API from Altimate AI — 3 operation(s) for datamate integrations.
  name: Altimate AI Datamate Integrations API
  phrasing_intents:
  - id: get_custom_datamate_integrations_paginated_datamate_integrations_custom_get
    intent: List custom Datamate integrations
    question: Which custom Datamate integrations have I built?
  - id: create_custom_datamate_integration_datamate_integrations_custom_post
    intent: Create a custom Datamate integration
    question: How do I build a custom Datamate integration for my tools?
  - id: update_custom_datamate_integration_datamate_integrations_custom__integration_id__post
    intent: Update a custom Datamate integration
    question: How do I change the inputs of an existing custom Datamate integration?
  - id: delete_custom_datamate_integration_datamate_integrations_custom__integration_id__delete
    intent: Delete a custom Datamate integration
    question: How do I remove a custom Datamate integration?
  - id: get_datamate_integrations_datamate_integrations__get
    intent: List available Datamate integrations
    question: What Datamate integrations are available to me?
  phrasing_ops: 5
  slug: altimate-ai-datamate-integrations-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Datamates API from Altimate AI — 6 operation(s) for datamates.
  name: Altimate AI Datamates API
  phrasing_intents:
  - id: get_datamates_datamates__get
    intent: List my datamates
    question: Which datamates do I have?
  - id: create_datamate_datamates__post
    intent: Create a datamate
    question: How do I create a new datamate?
  - id: get_datamates_with_stats_datamates_summary_get
    intent: Summarize all datamates
    question: What are the stats across all my datamates?
  - id: get_datamate_summary_datamates__datamate_id__summary_get
    intent: Summarize a datamate
    question: What does one datamate know about itself?
  - id: get_datamate_knowledge_bases_datamates__datamate_id__knowledge_bases_get
    intent: List a datamate's knowledge bases
    question: Which knowledge bases does a datamate have?
  - id: get_datamate_knowledge_engine_description_datamates__datamate_id__knowledge_engine_description_get
    intent: Get a datamate's knowledge engine description
    question: How do I write an MCP tool description for a datamate?
  - id: update_datamate_datamates__datamate_id__patch
    intent: Update a datamate
    question: Can I rename a datamate?
  - id: delete_datamate_datamates__datamate_id__delete
    intent: Delete a datamate
    question: How do I delete a datamate?
  phrasing_ops: 10
  slug: altimate-ai-datamates-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT API from Altimate AI — 16 operation(s) for dbt.
  name: Altimate AI DBT API
  phrasing_intents:
  - id: dbt_docs_gen_dbt_v1__post
    intent: Generate dbt docs for a model
    question: How do I generate dbt documentation for a model?
  - id: get_column_level_lineage_dbt_v1_lineage_post
    intent: Get column-level lineage for a model
    question: Which upstream models feed a given column in my dbt model?
  - id: dbt_quick_explain_query_dbt_v1_query_explain_post
    intent: Explain a compiled SQL query
    question: How does a compiled SQL query execute under a given adapter?
  - id: get_model_from_sql_dbt_v1_sqltomodel_post
    intent: Parse SQL into a dbt model
    question: How do I turn a raw SQL query into a dbt model?
  - id: get_secure_signed_url_dbt_v1_signed_url_get
    intent: Get a secure signed URL for a file
    question: How do I get a secure download link for a file from a dbt Core integration?
  - id: post_download_secure_signed_url_dbt_v1_download_signed_url_post
    intent: Download a file from a signed URL
    question: How do I download a file from an S3 path using a signed URL?
  - id: verify_file_upload_dbt_v1_verify_upload_post
    intent: Verify a file upload
    question: How do I confirm a file upload was received?
  - id: fetch_artifact_url_dbt_v1_fetch_artifact_url_get
    intent: Fetch an artifact URL for a dbt integration
    question: Where do I get the artifact URL for a dbt Core integration?
  phrasing_ops: 17
  slug: altimate-ai-dbt-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_CLOUD API from Altimate AI — 11 operation(s) for dbt_cloud.
  name: Altimate AI DBT_CLOUD API
  phrasing_intents:
  - id: create_connection_api_v1_dbt_cloud_connections_post
    intent: Create a dbt Cloud connection
    question: How do I connect a new dbt Cloud account so Altimate AI can sync its runs?
  - id: list_connections_api_v1_dbt_cloud_connections_get
    intent: List dbt Cloud connections
    question: Which dbt Cloud connections are configured in Altimate AI?
  - id: get_connection_api_v1_dbt_cloud_connections__connection_id__get
    intent: Get a dbt Cloud connection
    question: What projects and environments does a particular dbt Cloud connection have?
  - id: delete_connection_api_v1_dbt_cloud_connections__connection_id__delete
    intent: Delete a dbt Cloud connection
    question: How do I remove a dbt Cloud connection and everything tied to it?
  - id: update_connection_api_v1_dbt_cloud_connections__connection_id__patch
    intent: Update a dbt Cloud connection
    question: Can I rotate the API token on an existing dbt Cloud connection?
  - id: refresh_connection_api_v1_dbt_cloud_connections__connection_id__refresh_post
    intent: Refresh a dbt Cloud connection
    question: How do I sync new projects and environments I added in dbt Cloud?
  - id: update_project_api_v1_dbt_cloud_projects__project_id__patch
    intent: Enable or disable sync for a dbt Cloud project
    question: Can I stop syncing a single dbt Cloud project without deleting the connection?
  - id: update_environment_api_v1_dbt_cloud_environments__environment_id__patch
    intent: Enable or disable sync for a dbt Cloud environment
    question: Can I pause sync for just one environment of a dbt Cloud connection?
  phrasing_ops: 14
  slug: altimate-ai-dbt-cloud-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_CONFIG API from Altimate AI — 8 operation(s) for dbt_config.
  name: Altimate AI DBT_CONFIG API
  phrasing_intents:
  - id: dbt_configs_get_dbtconfig__get
    intent: List dbt configuration files
    question: Which dbt config files are available in my DataPilot workspace?
  - id: dbt_config_add_dbtconfig__post
    intent: Create a dbt configuration file
    question: How do I add a new dbt config file with its schema?
  - id: dbt_configs_get_dbtconfig__config_id__get
    intent: Get one dbt configuration file
    question: How do I view the details of a single dbt config file?
  - id: dbt_config_update_dbtconfig__config_id__patch
    intent: Update a dbt configuration file
    question: How do I change the description or config of an existing dbt config file?
  - id: dbt_config_delete_dbtconfig__config_id__delete
    intent: Delete a dbt configuration file
    question: How do I remove a dbt config file?
  - id: dbt_config_get_filters_dbtconfig_filters_list_get
    intent: List dbt config filters
    question: What filters can I apply to dbt config files?
  - id: dbt_config_get_checks_dbtconfig_checks_list_get
    intent: List dbt config checks
    question: Which checks are configured for my dbt config files?
  - id: dbt_config_get_filters_dbtconfig_checks_filters_get
    intent: List filters available for DBT config checks
    question: Which filters can I apply when checking DBT configuration?
  phrasing_ops: 11
  slug: altimate-ai-dbt-config-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_DOCS_SHARE API from Altimate AI — 11 operation(s) for dbt_docs_share.
  name: Altimate AI DBT_DOCS_SHARE API
  phrasing_intents:
  - id: share_docs_dbt_dbt_docs_share__post
    intent: Create a shareable link to dbt docs
    question: How do I share a dbt docs page with a link?
  - id: share_docs_dbt_dbt_docs_share__get
    intent: List shareable links to dbt docs
    question: Which dbt docs have shareable links?
  - id: get_all_share_docs_dbt_dbt_docs_share_all_get
    intent: List all shareable links to dbt docs
    question: What shareable links exist across all my dbt docs?
  - id: delete_share_dbt_dbt_docs_share__share_id__delete
    intent: Delete a shareable link to dbt docs
    question: How do I revoke a shared link to my dbt docs?
  - id: get_docs_share_dbt_dbt_docs_share__share_id__get
    intent: Get one shareable link to dbt docs
    question: How do I look up a single shared dbt docs link?
  - id: share_doc_filters_dbt_dbt_docs_share_filters_get
    intent: Get filters for DBT docs sharing
    question: What sharing filters are available for this tenant's DBT docs?
  - id: verify_file_upload_dbt_dbt_docs_share_verify_upload__post
    intent: Verify a file upload for a shared link
    question: How do I confirm a file upload for a shared dbt docs link?
  - id: get_docs_share_by_project_dbt_dbt_docs_share__project_name__get
    intent: Get the shareable link for a project
    question: How do I get the shareable link for one dbt docs project?
  phrasing_ops: 13
  slug: altimate-ai-dbt-docs-share-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_HEALTH_CHECKS API from Altimate AI — 2 operation(s) for dbt_health_checks.
  name: Altimate AI DBT_HEALTH_CHECKS API
  phrasing_intents:
  - id: list_latest_health_checks_dbt_health_checks_latest_get
    intent: Get the most recent DBT health check per environment
    question: What was the most recent DBT health check run for each environment?
  - id: list_health_checks_dbt_health_checks_get
    intent: List DBT health check runs
    question: Which DBT health checks have run over a date range?
  phrasing_ops: 2
  slug: altimate-ai-dbt-health-checks-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_MODELS API from Altimate AI — 9 operation(s) for dbt_models.
  name: Altimate AI DBT_MODELS API
  phrasing_intents:
  - id: get_all_dbt_models__get
    intent: List DBT models
    question: Which DBT models exist in my data warehouse?
  - id: get_node_by_rk_dbt_models_items_post
    intent: Get a DBT model by ID
    question: How do I fetch one DBT model by its ID?
  - id: get_filters_dbt_models_filters_get
    intent: List table filters for DBT models
    question: What table filters can I apply when querying DBT models?
  - id: post_upstream_tables_dbt_models_upstream_post
    intent: List upstream tables of a model
    question: Which tables feed into a given DBT model?
  - id: post_downstream_tables_dbt_models_downstream_post
    intent: List downstream tables of a model
    question: Which tables are built from a given DBT model?
  - id: post_connected_columns_dbt_models_connected_post
    intent: Get columns connected to a model
    question: Which columns in a table connect to other tables?
  - id: get_terminal_node_dbt_models_terminal_get
    intent: Find a terminal DBT model
    question: How do I find a DBT model that has no downstream tables?
  - id: get_table_schema_response_dbt_models_schema_get
    intent: Get a DBT model's schema
    question: What does the schema of a DBT model look like?
  phrasing_ops: 9
  slug: altimate-ai-dbt-models-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_V2 API from Altimate AI — 6 operation(s) for dbt_v2.
  name: Altimate AI DBT_V2 API
  phrasing_intents:
  - id: get_column_level_lineage_dbt_v2_lineage_post
    intent: Get column-level lineage for a dbt model
    question: How do I trace the lineage of a single column in my dbt model?
  - id: dbt_docs_gen_dbt_v2__post
    intent: Generate dbt docs for a model
    question: Can I generate documentation for a dbt model with column descriptions?
  - id: query_analysis_dbt_v2_query_analysis__post
    intent: Analyze a SQL query against a model
    question: How do I get a query analysis for a SQL statement against a dbt model?
  - id: generate_follow_up_questions_dbt_v2_follow_up_questions__post
    intent: Generate follow-up questions for a DBT model
    question: What follow-up questions should I ask a data engineer about a DBT model?
  - id: generate_dbt_test_dbt_v2_dbt_test__post
    intent: Generate a dbt test for a column
    question: How do I generate a dbt test for a column based on a user request?
  - id: dbt_bulk_test_gen_dbt_v2_bulk_test_gen_post
    intent: Start bulk test generation for a session
    question: Can I kick off bulk test generation for a session?
  phrasing_ops: 6
  slug: altimate-ai-dbt-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_V3 API from Altimate AI — 8 operation(s) for dbt_v3.
  name: Altimate AI DBT_V3 API
  phrasing_intents:
  - id: get_column_level_lineage_dbt_v3_lineage_post
    intent: Get column-level lineage for a dbt model
    question: How do I see which upstream models feed a given column in my dbt model?
  - id: get_sql_lineage_dbt_v3_sql_lineage_post
    intent: Get SQL-level lineage for compiled SQL
    question: How do I trace the source tables behind a compiled SQL query?
  - id: validate_credentials_dbt_v3_validate_credentials_get
    intent: Validate dbt credentials
    question: Are my dbt credentials valid for the current tenant?
  - id: share_query_result_dbt_v3_query_result_share_post
    intent: Share a compiled SQL query result
    question: How do I share a compiled SQL query result as a CSV with attributes?
  - id: list_query_result_dbt_v3_query_result_list_get
    intent: List compiled SQL query results
    question: What compiled SQL query results have I saved?
  - id: get_query_result_by_id_dbt_v3_query_result_list__item_id__get
    intent: Get a compiled SQL query result
    question: How do I fetch one compiled SQL query result by ID?
  - id: delete_query_result_dbt_v3_query_result_list__item_id__delete
    intent: Delete a compiled SQL query result
    question: How do I delete a saved compiled SQL query result?
  - id: patch_query_result_dbt_v3_query_result_list__item_id__patch
    intent: Rename or share a query result
    question: How do I rename a compiled SQL query result?
  phrasing_ops: 10
  slug: altimate-ai-dbt-v3-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DBT_V4 API from Altimate AI — 4 operation(s) for dbt_v4.
  name: Altimate AI DBT_V4 API
  phrasing_intents:
  - id: get_column_level_lineage_dbt_v4_lineage_post
    intent: Get column-level lineage for a dbt model
    question: How do I see which upstream models feed a particular column in my dbt model?
  - id: post_bulk_docs_prop_credits_dbt_v4_bulk_docs_prop_credits_post
    intent: Post bulk property credit docs
    question: How do I submit a batch of property credit documents for processing?
  - id: post_export_lineage_dbt_v4_export_lineage_post
    intent: Export lineage data to a record
    question: How do I save lineage data as a new export record?
  - id: get_export_lineage_dbt_v4_export_lineage_get
    intent: List exported lineage records
    question: What lineage exports have been saved for my tenant?
  - id: delete_export_lineage_dbt_v4_export_lineage__item_id__delete
    intent: Delete an exported lineage record
    question: How do I remove a saved lineage export?
  - id: get_export_lineage_by_id_dbt_v4_export_lineage__item_id__get
    intent: Get an exported lineage record
    question: How do I fetch one saved lineage export by its ID?
  phrasing_ops: 6
  slug: altimate-ai-dbt-v4-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DEBUG_SQL API from Altimate AI — 1 operation(s) for debug_sql.
  name: Altimate AI DEBUG_SQL API
  phrasing_intents:
  - id: fetch_debug_sql_by_term_type_debug_sql__term_violation_id__get
    intent: Get the debug SQL for a term violation
    question: What SQL was generated for a term violation that failed?
  phrasing_ops: 1
  slug: altimate-ai-debug-sql-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DEFINITIONS API from Altimate AI — 1 operation(s) for definitions.
  name: Altimate AI DEFINITIONS API
  phrasing_intents:
  - id: get_definitions_definitions__get
    intent: Get table schema templates
    question: What templates exist for a given table schema and data store type?
  phrasing_ops: 1
  slug: altimate-ai-definitions-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DEMO API from Altimate AI — 2 operation(s) for demo.
  name: Altimate AI DEMO API
  phrasing_intents:
  - id: create_demo_session_demo_create_demo_session_post
    intent: Create a demo session
    question: How do I get a temporary session ID for a demo user?
  - id: authenticate_demo_session_demo_authenticate_post
    intent: Authenticate a demo session
    question: How do I log in as the demo user with a session ID?
  phrasing_ops: 2
  slug: altimate-ai-demo-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Embeddings API from Altimate AI — 1 operation(s) for embeddings.
  name: Altimate AI Embeddings API
  phrasing_intents:
  - id: create_embeddings_agents_v1_embeddings_post
    intent: Create embeddings for text
    question: How do I turn a prompt into vector embeddings with AWS Bedrock?
  phrasing_ops: 1
  slug: altimate-ai-embeddings-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The ENTITY_DETECTION API from Altimate AI — 1 operation(s) for entity_detection.
  name: Altimate AI ENTITY_DETECTION API
  phrasing_intents:
  - id: detect_entities_entity_detection_detect_post
    intent: Detect named entities in text
    question: How do I find people, companies and locations mentioned in a text?
  phrasing_ops: 1
  slug: altimate-ai-entity-detection-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The EVENTS API from Altimate AI — 9 operation(s) for events.
  name: Altimate AI EVENTS API
  phrasing_intents:
  - id: fetch_timeline_events_events__get
    intent: List timeline events across all contracts
    question: What timeline events have happened across every contract?
  - id: fetch_timeline_events_by_contract_id_events__contract_id__get
    intent: List timeline events for one contract
    question: What timeline events happened on a single contract?
  - id: fetch_validation_events_events_validations__get
    intent: List validation events across all contracts
    question: Which validation events failed across all contracts?
  - id: fetch_validation_events_by_contract_id_events_validations__contract_id__get
    intent: List validation events for one contract
    question: What validation events failed on a single contract?
  - id: get_sync_history_events_sync_history__data_store_id__get
    intent: Get sync history for a data store
    question: Did the sync for a data store succeed?
  - id: get_execution_history_events_execution_history__get
    intent: Get execution history
    question: What has been executed across all contracts recently?
  - id: get_analytics_history_events_analytics_history__get
    intent: Get analytics history for a period
    question: What analytics history is available for a given period?
  - id: fetch_alert_events_by_alert_id_events_alerts__get
    intent: List alert events for an alert
    question: What alert events were triggered by a specific alert?
  phrasing_ops: 10
  slug: altimate-ai-events-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The EXPERIMENTATION API from Altimate AI — 5 operation(s) for experimentation.
  name: Altimate AI EXPERIMENTATION API
  phrasing_intents:
  - id: get_experiments_experimentation__get
    intent: List AI experiments
    question: Which AI experiments are currently running?
  - id: create_experiment_experimentation__post
    intent: Create an AI experiment
    question: How do I set up a new AI experiment with a hypothesis and instructions?
  - id: get_experiment_by_id_experimentation__item_id__get
    intent: Get an AI experiment
    question: What are the details of one AI experiment?
  - id: update_experiment_experimentation__item_id__patch
    intent: Update an AI experiment
    question: How do I change the status of an existing experiment?
  - id: get_experiment_summary_experimentation_metadata_summary_get
    intent: Get an AI experiment summary
    question: What is the overall summary of my AI experiments?
  - id: update_experiment_status_experimentation__item_id__status_patch
    intent: Change an experiment's status
    question: How do I mark an experiment as completed?
  - id: get_schema_metadata_experimentation_schema_metadata_get
    intent: Get experiment schema metadata
    question: What fields does an experiment record require?
  phrasing_ops: 7
  slug: altimate-ai-experimentation-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The EXTERNAL API from Altimate AI — 2 operation(s) for external.
  name: Altimate AI EXTERNAL API
  phrasing_intents:
  - id: stripe_payment_webhook_external_stripe_webhook_post
    intent: Handle Stripe payment webhooks
    question: How do I verify a Stripe payment webhook signature?
  - id: calendly_webhook_external_calendly_webhook_post
    intent: Grant feedback-call credits for Calendly invites
    question: How do I give feedback-call credits when a Calendly invitee is created?
  phrasing_ops: 2
  slug: altimate-ai-external-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The FEEDBACKS API from Altimate AI — 7 operation(s) for feedbacks.
  name: Altimate AI FEEDBACKS API
  phrasing_intents:
  - id: term_feeedback_feedbacks_term_post
    intent: Give feedback on a term generation
    question: How do I tell the AI whether a generated term was good or bad?
  - id: rule_feedback_feedbacks_rule_post
    intent: Record a feedback comment on a CLM rule
    question: Can I leave a comment on a content model rule?
  - id: feedback_feedbacks__post
    intent: Give general feedback on a session
    question: How do I rate an AI session and say how much time it saved?
  - id: get_ai_feedback_feedbacks_ai_get
    intent: Get AI feedback
    question: What feedback has the AI given me so far?
  - id: post_ai_feedback_feedbacks_ai_post
    intent: Submit AI feedback
    question: How do I submit a rating for an AI response?
  - id: post_oneway_feedback_feedbacks_ai_fb_post
    intent: Submit one-way feedback to the AI
    question: How do I send one-way feedback to the AI without waiting for a reply?
  - id: post_studio_feedback_feedbacks_studio_post
    intent: Submit feedback for a Studio session
    question: How do I give feedback on a Studio session?
  - id: post_playground_feedback_feedbacks_playground_post
    intent: Submit feedback for an AI Playground session
    question: How do I give feedback on an AI Playground session?
  phrasing_ops: 8
  slug: altimate-ai-feedbacks-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The GLOBAL_CONFIG API from Altimate AI — 4 operation(s) for global_config.
  name: Altimate AI GLOBAL_CONFIG API
  phrasing_intents:
  - id: get_global_config_global_config__get
    intent: Get global query tag and cost attribution config
    question: What global query tags and cost attribution settings are configured?
  - id: add_query_tag_global_config__post
    intent: Add a query tag to global config
    question: How do I add a new query tag to the global configuration?
  - id: upsert_cost_attribution_global_config_cost_attribution_post
    intent: Enable or change cost attribution mode
    question: How do I turn on cost attribution for queries?
  - id: get_email_domain_allowlist_global_config_recipient_email_domain_allowlist_get
    intent: Get the recipient email domain allowlist
    question: Which email domains are on the recipient allowlist?
  - id: add_email_domain_global_config_recipient_email_domain_allowlist_post
    intent: Add an email domain to the allowlist
    question: How do I allow emails from a new domain?
  - id: update_email_domain_status_global_config_recipient_email_domain_allowlist_patch
    intent: Pause or reactivate an email domain
    question: How do I pause a domain on the allowlist?
  - id: delete_email_domain_global_config_recipient_email_domain_allowlist__domain__delete
    intent: Remove an email domain from the allowlist
    question: How do I stop allowing emails from a domain?
  phrasing_ops: 7
  slug: altimate-ai-global-config-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The GOVERNANCE API from Altimate AI — 8 operation(s) for governance.
  name: Altimate AI GOVERNANCE API
  phrasing_intents:
  - id: get_users_governance_users_get
    intent: List governance users
    question: Which users are governed in Altimate AI?
  - id: get_roles_governance_roles_get
    intent: List governance roles
    question: What governance roles exist?
  - id: get_summary_governance_summary_get
    intent: Get governance summary
    question: What does the governance summary show?
  - id: get_users_cost_governance_users_cost_get
    intent: Get a user's governance cost
    question: How much does a particular user cost in governance?
  - id: get_roles_cost_governance_roles_cost_get
    intent: Get a role's governance cost
    question: What is the governance cost of a role?
  - id: get_filters_governance_filters_get
    intent: List governance filters
    question: What governance filters are available?
  - id: get_users_detailed_governance_users_details__user_name__get
    intent: Get detailed governance user
    question: What are the governance details for a user?
  - id: get_roles_detailed_governance_roles_details__role_name__get
    intent: Get detailed governance role
    question: What are the governance details for a role?
  phrasing_ops: 8
  slug: altimate-ai-governance-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Health API from Altimate AI — 1 operation(s) for health.
  name: Altimate AI Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: altimate-ai-health-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The IMPERSONATE API from Altimate AI — 1 operation(s) for impersonate.
  name: Altimate AI IMPERSONATE API
  phrasing_intents:
  - id: impersonate_impersonate_post
    intent: Impersonate a user
    question: How do I log in as another user for testing?
  phrasing_ops: 1
  slug: altimate-ai-impersonate-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The INGESTION API from Altimate AI — 3 operation(s) for ingestion.
  name: Altimate AI INGESTION API
  phrasing_intents:
  - id: request_ingestion_url_ingestion_request_post
    intent: Request an ingestion URL
    question: How do I get a URL to upload data into a dataset?
  - id: mark_ingestion_complete_ingestion_complete_post
    intent: Mark ingestion as complete
    question: How do I mark a data ingestion task as finished?
  - id: get_latest_state_ingestion_latest_state_get
    intent: Get the latest ingestion state
    question: What is the latest state of an ingestion task for a dataset?
  phrasing_ops: 3
  slug: altimate-ai-ingestion-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Knowledge Bases API from Altimate AI — 6 operation(s) for knowledge bases.
  name: Altimate AI Knowledge Bases API
  phrasing_intents:
  - id: fork_template_knowledge_bases_fork_template_post
    intent: Create a knowledge base from a template
    question: How do I create a new knowledge base from a template?
  - id: get_templates_knowledge_bases_templates_get
    intent: List knowledge base templates
    question: What knowledge base templates are available?
  - id: list_knowledge_bases_knowledge_bases__get
    intent: List my knowledge bases
    question: Which knowledge bases do I have?
  - id: create_kb_knowledge_bases__post
    intent: Create a knowledge base
    question: How do I create a new knowledge base from scratch?
  - id: get_kb_knowledge_bases__kb_id__get
    intent: Get a knowledge base
    question: How do I view the content of one knowledge base?
  - id: update_kb_knowledge_bases__kb_id__patch
    intent: Update a knowledge base
    question: How do I change the content of an existing knowledge base?
  - id: delete_kb_knowledge_bases__kb_id__delete
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: get_private_kb_knowledge_bases_private__public_id__get
    intent: Get a knowledge base by public ID
    question: How do I access a knowledge base using its public ID?
  phrasing_ops: 9
  slug: altimate-ai-knowledge-bases-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Knowledge Bases V2 API from Altimate AI — 9 operation(s) for knowledge bases v2.
  name: Altimate AI Knowledge Bases V2 API
  phrasing_intents:
  - id: upload_with_kb_creation_knowledge_bases_v2_upload_post
    intent: Create a knowledge base from a file or markdown
    question: How do I create a new knowledge base from a PDF or Markdown file?
  - id: fork_template_v2_knowledge_bases_v2_fork_template_post
    intent: Create a knowledge base from a template
    question: How do I copy a template into a new knowledge base?
  - id: upload_to_existing_kb_knowledge_bases_v2__kb_id__upload_post
    intent: Upload a document to an existing knowledge base
    question: How do I add a new version of a document to a knowledge base?
  - id: get_knowledge_base_detail_knowledge_bases_v2__kb_id__get
    intent: Get a knowledge base's details and processing status
    question: Is my knowledge base still processing its documents?
  - id: delete_knowledge_base_knowledge_bases_v2__kb_id__delete
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: get_knowledge_base_documents_knowledge_bases_v2__kb_id__documents_get
    intent: List all document versions of a knowledge base
    question: What document versions exist in a knowledge base?
  - id: retry_document_processing_knowledge_bases_v2__kb_id__documents__doc_id__retry_post
    intent: Retry processing a failed document
    question: A document failed to process; can I retry it?
  - id: get_document_chunks_knowledge_bases_v2__kb_id__documents__doc_id__chunks_get
    intent: Get the chunks of a document
    question: What are the individual chunks of a document?
  phrasing_ops: 10
  slug: altimate-ai-knowledge-bases-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The langfuse API from Altimate AI — 2 operation(s) for langfuse.
  name: Altimate AI Langfuse API
  phrasing_intents:
  - id: get_clickhouse_queries_api_langfuse_queries_get
    intent: Get ClickHouse queries from Langfuse
    question: Which ClickHouse queries did my agents run in Langfuse last month?
  - id: get_prompts_api_langfuse_prompts_get
    intent: Get prompt configurations from Langfuse
    question: What prompt configurations are stored in Langfuse?
  phrasing_ops: 2
  slug: altimate-ai-langfuse-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Lineage API from Altimate AI — 13 operation(s) for lineage.
  name: Altimate AI Lineage API
  phrasing_intents:
  - id: post_upstream_tables_lineage_upstream_post
    intent: Get a table's upstream tables
    question: Which tables feed a given table?
  - id: post_downstream_tables_lineage_downstream_post
    intent: Get a table's downstream tables
    question: Which tables use a given table as upstream?
  - id: post_connected_columns_lineage_connected_post
    intent: Get connected columns (legacy endpoint)
    question: Which columns are connected to a given column?
  - id: post_connected_columns_v2_lineage_v2_connected_post
    intent: Get connected columns (v2 endpoint)
    question: Which columns are connected to a given column using the v2 column connection endpoint?
  - id: export_final_columns_lineage_export_final_columns_get
    intent: Export final column lineage
    question: What are the final columns downstream of a column?
  - id: export_final_tables_lineage_export_final_tables_get
    intent: Export a table's upstream and downstream lineage
    question: What is the full lineage of a table, upstream and downstream?
  - id: get_terminal_node_response_lineage_terminal_get
    intent: Get the amundsen table for a table
    question: What amundsen table does a given table map to?
  - id: get_terminal_node_schema_response_lineage_schema_get
    intent: Get the amundsen table schema for a table
    question: What is the amundsen schema of a given table?
  phrasing_ops: 13
  slug: altimate-ai-lineage-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The MASK API from Altimate AI — 1 operation(s) for mask.
  name: Altimate AI MASK API
  phrasing_intents:
  - id: get_mask_info_mask__get
    intent: Get a tenant's mask data
    question: How do I read the mask data stored for a tenant?
  - id: save_mask_info_mask__post
    intent: Save a tenant's mask data
    question: How do I store mask data for a tenant?
  phrasing_ops: 2
  slug: altimate-ai-mask-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The MEMORY API from Altimate AI — 6 operation(s) for memory.
  name: Altimate AI MEMORY API
  phrasing_intents:
  - id: add_memory_datamates_memory__post
    intent: Add a memory to the system
    question: How do I add a new memory to the Datamates memory system?
  - id: update_memory_datamates_memory__memory_id__patch
    intent: Update an existing memory
    question: How do I edit a memory that already exists?
  - id: delete_memory_datamates_memory__memory_id__delete
    intent: Delete a memory
    question: How do I delete one specific memory from the system?
  - id: search_memory_datamates_memory_search_get
    intent: Search memories in the datamates system
    question: Can I search memories and include sources that are hidden by default?
  - id: list_memories_datamates_memory_list_get
    intent: List all memories
    question: What memories are stored in the system?
  - id: delete_all_memories_datamates_memory_all_delete
    intent: Delete all memories
    question: How do I clear every memory from the system?
  - id: batch_delete_memories_datamates_memory_batch_delete
    intent: Delete many memories at once
    question: Can I delete several memories in one request?
  phrasing_ops: 7
  slug: altimate-ai-memory-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The METRICS API from Altimate AI — 1 operation(s) for metrics.
  name: Altimate AI METRICS API
  phrasing_intents:
  - id: get_metrics_list_metrics__get
    intent: List supported metrics
    question: Which metrics does the profile service support?
  phrasing_ops: 1
  slug: altimate-ai-metrics-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Models API from Altimate AI — 1 operation(s) for models.
  name: Altimate AI Models API
  phrasing_intents:
  - id: list_models_agents_v1_models_get
    intent: List agent models
    question: Which agent models are available?
  - id: v2.model.list
    intent: List available models
    question: What models are available, newest first?
  phrasing_ops: 2
  slug: altimate-ai-models-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The NEWSLETTER API from Altimate AI — 1 operation(s) for newsletter.
  name: Altimate AI NEWSLETTER API
  phrasing_intents:
  - id: add_newsletter_contact_newsletter__get
    intent: Add a contact to the newsletter
    question: How do I add a new subscriber to the newsletter?
  phrasing_ops: 1
  slug: altimate-ai-newsletter-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The NOTEBOOK API from Altimate AI — 7 operation(s) for notebook.
  name: Altimate AI NOTEBOOK API
  phrasing_intents:
  - id: get_notebook_list_notebook_list_get
    intent: List my personal notebooks
    question: Which of my personal notebooks match a tag?
  - id: get_notebook_pages_notebook__get
    intent: List pages in a notebook
    question: How do I page through the pages of a notebook?
  - id: add_notebook_notebook__post
    intent: Create a personal notebook
    question: How do I create a new personal notebook?
  - id: update_notebook_notebook__notebook_id__put
    intent: Update a personal notebook
    question: How do I rename or change the data in a personal notebook?
  - id: remove_notebook_notebook__notebook_id__delete
    intent: Delete a personal notebook
    question: How do I delete a personal notebook?
  - id: update_privacy_notebook_notebook_privacy__altimate_notebook_id__put
    intent: Change a notebook's privacy
    question: How do I make a notebook private or public?
  - id: get_notebook_tags_notebook_tags_get
    intent: List all tags used on my notebooks
    question: What tags have I saved for my notebooks?
  - id: get_pre_configured_notebook_list_notebook_preconfigured_list_get
    intent: List pre-configured notebooks
    question: Which pre-configured notebooks are available?
  phrasing_ops: 9
  slug: altimate-ai-notebook-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The NOTIFICATION API from Altimate AI — 4 operation(s) for notification.
  name: Altimate AI NOTIFICATION API
  phrasing_intents:
  - id: get_notification__get
    intent: List my configured notifications
    question: What notifications have I set up so far?
  - id: create_or_update_notification__post
    intent: Create or update a notification
    question: How do I register a webhook to receive notifications?
  - id: send_slack_notification_notification_send_slack_post
    intent: Send a Slack notification
    question: How do I post a custom message to a Slack webhook?
  - id: get_all_slack_channels_notification_slack_channels_get
    intent: List Slack channels for notifications
    question: Which Slack channels can I send notifications to?
  - id: send_slack_notification_for_datamate_access_notification_send_datamate_request_post
    intent: Request Datamate access by Slack
    question: How do I notify a Slack channel about a Datamate access request?
  phrasing_ops: 5
  slug: altimate-ai-notification-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The OPPORTUNITIES API from Altimate AI — 19 operation(s) for opportunities.
  name: Altimate AI OPPORTUNITIES API
  phrasing_intents:
  - id: get_opportunities_data_opportunities__get
    intent: List opportunities for a date range
    question: Which opportunities were created or updated between two dates?
  - id: put_opportunities_data_opportunities__post
    intent: Update opportunities across databases
    question: How do I bulk update opportunities in both PostgreSQL and ClickHouse?
  - id: get_implemented_opportunities_data_opportunities_implemented_get
    intent: List opportunities marked implemented
    question: Which opportunities have already been marked implemented?
  - id: get_priority_opportunities_data_opportunities_priority_get
    intent: Get the top priority opportunities
    question: What are the top priority opportunities for my tenant?
  - id: get_opportunity_detail_data_opportunities_detail_get
    intent: Get one opportunity with comments
    question: What are the details and comments on a specific opportunity?
  - id: list_opportunity_comments_opportunities_comments_get
    intent: List comments on an opportunity
    question: What comments have been left on an opportunity?
  - id: create_opportunity_comment_opportunities_comments_post
    intent: Comment on an opportunity
    question: How do I add a comment to an opportunity?
  - id: edit_opportunity_comment_opportunities_comments__comment_id__put
    intent: Edit an opportunity comment
    question: Can I edit a comment I already left on an opportunity?
  phrasing_ops: 34
  slug: altimate-ai-opportunities-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PAYMENT API from Altimate AI — 16 operation(s) for payment.
  name: Altimate AI PAYMENT API
  phrasing_intents:
  - id: create_checkout_session_payment_checkout_post
    intent: Start a checkout session for a plan
    question: How do I start a checkout session for a paid plan?
  - id: get_user_credits_payment_credits_get
    intent: Get a user's credit balance
    question: How many credits does my account have left?
  - id: update_user_credits_post_checkout_payment_checkout_update_post
    intent: Update credits after a checkout session
    question: How do I record credits once a checkout session completes?
  - id: downgrade_subscription_payment_downgrade_post
    intent: Downgrade a subscription
    question: How do I downgrade a user's subscription plan?
  - id: downgrade_subscription_feedback_payment_downgrade_feedback_post
    intent: Submit feedback on a downgrade
    question: How do I send feedback after downgrading a subscription?
  - id: cancel_scheduled_downgrade_payment_downgrade_cancel_post
    intent: Cancel a scheduled downgrade
    question: How do I stop a subscription downgrade that is already scheduled?
  - id: get_all_plans_payment_plans__tenure__get
    intent: List available payment plans for a tenure
    question: What subscription plans are offered for monthly tenure?
  - id: subscribe_to_free_plan_payment_create_post
    intent: Subscribe to the free plan
    question: How do I sign up for the free plan?
  phrasing_ops: 16
  slug: altimate-ai-payment-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PERMISSION API from Altimate AI — 3 operation(s) for permission.
  name: Altimate AI PERMISSION API
  phrasing_intents:
  - id: role_get_all_permissions__get
    intent: List custom permission roles
    question: Which custom permission roles have been defined in my workspace?
  - id: role_add_permissions__post
    intent: Create a custom permission role
    question: How do I create a custom role with its own set of permissions?
  - id: permissions_get_all_permissions_all_get
    intent: List all permission roles
    question: What are all the permission roles across every workspace?
  - id: role_get_one_permissions__role_uuid__get
    intent: Get a custom permission role
    question: What permissions does a specific custom role grant?
  - id: role_edit_permissions__role_uuid__patch
    intent: Update a custom permission role
    question: Can I change the permissions of an existing custom role?
  - id: role_delete_permissions__role_uuid__delete
    intent: Delete a custom permission role
    question: How do I delete a custom role I no longer need?
  - id: permission.list
    intent: List pending AI permission requests
    question: Which AI assistant permission requests are still pending?
  - id: permission.reply
    intent: Approve or deny an AI permission request
    question: How do I approve a permission request from the AI assistant?
  phrasing_ops: 8
  slug: altimate-ai-permission-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PREDICTION API from Altimate AI — 1 operation(s) for prediction.
  name: Altimate AI PREDICTION API
  phrasing_intents:
  - id: predict_query_time_predict_query_time_estimate_post
    intent: Predict how long a query will take
    question: How long will a given SQL query take to run?
  phrasing_ops: 1
  slug: altimate-ai-prediction-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PRESET API from Altimate AI — 2 operation(s) for preset.
  name: Altimate AI PRESET API
  phrasing_intents:
  - id: get_presets_preset__get
    intent: List presets
    question: What presets are available for my tenant?
  - id: create_preset_preset__post
    intent: Create a preset
    question: How do I save a reusable preset for my app?
  - id: get_preset_preset__preset_id__get
    intent: Get a preset
    question: What does a specific preset contain?
  - id: update_preset_preset__preset_id__patch
    intent: Update a preset
    question: Can I change the data in an existing preset?
  - id: delete_preset_preset__preset_id__delete
    intent: Delete a preset
    question: How do I remove a preset?
  phrasing_ops: 5
  slug: altimate-ai-preset-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PROJECT_GOVERNANCE API from Altimate AI — 5 operation(s) for project_governance.
  name: Altimate AI PROJECT_GOVERNANCE API
  phrasing_intents:
  - id: create_check_project_governance_check_validate_post
    intent: Validate a governance check
    question: How do I validate a governance check before storing it?
  - id: store_check_project_governance_check_post
    intent: Store a governance check
    question: How do I save a governance check for later use?
  - id: get_checks_project_governance_checks_get
    intent: List governance checks
    question: What governance checks have I stored?
  - id: update_check_project_governance_check__id__patch
    intent: Update a governance check
    question: How do I rename or re-describe an existing governance check?
  - id: delete_check_project_governance_check__id__delete
    intent: Delete a governance check
    question: How do I remove a governance check I no longer need?
  - id: run_checks_project_governance_check_run_post
    intent: Run governance checks on a project
    question: How do I run governance checks on a project's manifest?
  phrasing_ops: 6
  slug: altimate-ai-project-governance-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PROMPT_ENHANCER API from Altimate AI — 1 operation(s) for prompt_enhancer.
  name: Altimate AI PROMPT_ENHANCER API
  phrasing_intents:
  - id: enhance_prompt_endpoint_prompt_enhancer_enhance_prompt_post
    intent: Enhance a prompt for an agent
    question: Can I get a better version of a user question tailored to a specific agent?
  phrasing_ops: 1
  slug: altimate-ai-prompt-enhancer-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PROMPT_LIBRARY API from Altimate AI — 4 operation(s) for prompt_library.
  name: Altimate AI PROMPT_LIBRARY API
  phrasing_intents:
  - id: get_all_prompts_prompts__get
    intent: List prompts across teams
    question: Which prompts are available to me across all my teams?
  - id: create_prompt_prompts__post
    intent: Create a new prompt
    question: How do I save a new prompt so my team can use it?
  - id: get_unique_tags_prompts_tags_get
    intent: List tags used across prompts
    question: What tags are used on prompts across my teams?
  - id: get_starter_prompts_prompts_starter_get
    intent: Get starter prompts for an entity
    question: What starter prompts exist for a given entity type?
  - id: get_prompt_by_id_prompts__prompt_id__get
    intent: Get a prompt by ID
    question: How do I look up one prompt by its ID?
  - id: update_prompt_prompts__prompt_id__post
    intent: Update a prompt (POST form)
    question: Is there a POST form for editing a prompt?
  - id: update_prompt_prompts__prompt_id__put
    intent: Update a prompt
    question: How do I edit an existing prompt's text or tags?
  - id: delete_prompt_prompts__prompt_id__delete
    intent: Delete a prompt
    question: How do I delete a prompt I no longer need?
  phrasing_ops: 8
  slug: altimate-ai-prompt-library-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Public Knowledge Bases API from Altimate AI — 1 operation(s) for public knowledge bases.
  name: Altimate AI Public Knowledge Bases API
  phrasing_intents:
  - id: get_public_kb_knowledge_bases_public__public_id__get
    intent: Get a public knowledge base
    question: How do I read a public knowledge base by its public ID?
  phrasing_ops: 1
  slug: altimate-ai-public-knowledge-bases-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PUBLIC_PROMPT_LIBRARY API from Altimate AI — 2 operation(s) for public_prompt_library.
  name: Altimate AI PUBLIC_PROMPT_LIBRARY API
  phrasing_intents:
  - id: create_public_prompt_public_prompts_post
    intent: Create a public prompt
    question: How do I publish a prompt so anyone can use it?
  - id: delete_public_prompt_public_prompts__prompt_id__delete
    intent: Delete a public prompt
    question: How do I remove a public prompt I published?
  phrasing_ops: 2
  slug: altimate-ai-public-prompt-library-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The PUBLIC_SNIPPETS API from Altimate AI — 4 operation(s) for public_snippets.
  name: Altimate AI PUBLIC_SNIPPETS API
  phrasing_intents:
  - id: get_snippets_public_snippets_get
    intent: List public code snippets
    question: Which SQL snippets are stored in the public snippets library?
  - id: create_snippet_endpoint_public_snippets_post
    intent: Create a public code snippet
    question: How do I add a new SQL example to the public snippets library?
  - id: get_snippets_filters_public_snippets_filters_get
    intent: List public snippet filter options
    question: What database types and tags can I filter public snippets by?
  - id: execute_snippet_endpoint_public_snippets_execute_post
    intent: Run a SQL snippet against a tenant's datastore
    question: Can a public user run a SQL snippet against a company's own datastore?
  - id: get_snippet_public_snippets__snippet_id__get
    intent: Get one public snippet
    question: How do I fetch a single public snippet by its ID?
  - id: update_snippet_endpoint_public_snippets__snippet_id__patch
    intent: Update a public snippet
    question: Can I edit the description of a public snippet?
  - id: delete_snippet_endpoint_public_snippets__snippet_id__delete
    intent: Delete a public snippet
    question: How do I remove a snippet from the public snippets library?
  phrasing_ops: 7
  slug: altimate-ai-public-snippets-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The QUERIES API from Altimate AI — 18 operation(s) for queries.
  name: Altimate AI QUERIES API
  phrasing_intents:
  - id: get_all_queries_query__get
    intent: List saved queries
    question: Which queries have been saved in my workspace?
  - id: get_last_fetch_time_query_last_fetched_time_get
    intent: Get when the data feed was last fetched
    question: When was the data feed last refreshed?
  - id: download_all_queries_query_download_get
    intent: Download all saved queries
    question: Can I export every saved query as a file?
  - id: get_query_query_items__query_id__get
    intent: Get a saved query
    question: What is the SQL of a specific saved query?
  - id: get_all_filters_query_filters__get
    intent: List saved query filters
    question: What filters have I saved for my queries?
  - id: upsert_custom_query_tag_query_custom__query_id__post
    intent: Add or replace a custom tag on a query
    question: Can I add a custom tag to a saved query?
  - id: get_all_query_groups_query_groups_get
    intent: List query groups
    question: What query groups exist in my workspace?
  - id: get_query_group_details_query_groups__query_hash__get
    intent: Get a query group's details
    question: What queries are in a given query group?
  phrasing_ops: 19
  slug: altimate-ai-queries-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The QUERIES_V2 API from Altimate AI — 63 operation(s) for queries_v2.
  name: Altimate AI QUERIES_V2 API
  phrasing_intents:
  - id: get_all_queries_query_v2__get
    intent: List queries run in a date range
    question: Which queries were run between two dates?
  - id: get_query_query_v2_items__query_id__get
    intent: Get one query's details
    question: What was the SQL and result of a specific query?
  - id: get_all_filters_query_v2_filters__get
    intent: List query filters
    question: What filter values are available for queries?
  - id: get_custom_tag_values_query_v2_filters_custom_tag_values__get
    intent: Get distinct values for a custom tag
    question: What values exist for a custom tag like dbt_snowflake_query_tags_version?
  - id: get_sql_lineage_query_v2_sql_lineage__query_id__get
    intent: Get the SQL lineage of a query
    question: Which tables does a given query read from?
  - id: get_sql_lineage_group_query_v2_sql_lineage_group__query_hash__get
    intent: Get the SQL lineage group for a query hash
    question: What is the lineage of all queries sharing a hash?
  - id: get_latest_query_for_query_group_by_hash_query_v2_group_latest_query__query_hash__get
    intent: Get the latest query in a query group
    question: What was the most recent query in a query group?
  - id: get_latest_query_for_query_group_by_hash_query_v2_indices__query_hash__post
    intent: Find the latest query in a group by span IDs
    question: Can I find the latest query in a group using span IDs?
  phrasing_ops: 62
  slug: altimate-ai-queries-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The QUERY_BOOKMARK API from Altimate AI — 5 operation(s) for query_bookmark.
  name: Altimate AI QUERY_BOOKMARK API
  phrasing_intents:
  - id: get_query_bookmark_list_query_bookmark_list_get
    intent: List saved query bookmarks
    question: Which saved queries have I bookmarked?
  - id: get_query_bookmark_pages_query_bookmark__get
    intent: Paginate the query bookmark list
    question: Can I page through my saved queries?
  - id: add_query_bookmark_query_bookmark__post
    intent: Bookmark a compiled SQL query
    question: How do I save a SQL query as a bookmark?
  - id: remove_query_bookmark_query_bookmark__query_bookmark_id__delete
    intent: Delete a query bookmark
    question: How do I delete a saved query bookmark?
  - id: update_privacy_query_bookmark_query_bookmark_privacy__altimate_bookmark_query_id__put
    intent: Change a bookmark's privacy
    question: Can I change a bookmark from private to shared?
  - id: get_bookmark_tags_query_bookmark_tags_get
    intent: List bookmark tags
    question: What tags are used on bookmarks in this tenant?
  phrasing_ops: 6
  slug: altimate-ai-query-bookmark-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The RECOMMENDATIONS API from Altimate AI — 4 operation(s) for recommendations.
  name: Altimate AI RECOMMENDATIONS API
  phrasing_intents:
  - id: generate_rules_recommendations_rules__post
    intent: Generate rule recommendations for a data store
    question: Can I get rule recommendations for a data store by its column IDs?
  - id: generate_terms_recommendations_terms__post
    intent: Generate term recommendations for a rule
    question: Can I generate term recommendations from a rule and data store type?
  - id: generate_purpose_recommendations_purpose__data_store_id__post
    intent: Generate a purpose recommendation for a data store
    question: Can I get a purpose recommendation for a data store?
  - id: generate_description_recommendations_description__resource_id__post
    intent: Generate a description recommendation for a resource
    question: Can I get a description recommendation for a resource?
  phrasing_ops: 4
  slug: altimate-ai-recommendations-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The REFERRAL API from Altimate AI — 1 operation(s) for referral.
  name: Altimate AI REFERRAL API
  phrasing_intents:
  - id: list_codes_referral_codes_get
    intent: List referral codes with usage stats
    question: Which referral codes have been used most?
  - id: create_code_referral_codes_post
    intent: Create a referral code
    question: How do I generate a referral code for my affiliate program?
  phrasing_ops: 2
  slug: altimate-ai-referral-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The REGISTRY API from Altimate AI — 4 operation(s) for registry.
  name: Altimate AI REGISTRY API
  phrasing_intents:
  - id: get_registry_registries__get
    intent: List registries
    question: Which registries are stored in the registry database?
  - id: create_registry_registries__post
    intent: Create a registry
    question: How do I add a new registry to the database?
  - id: get_registry_by_id_registries_id__registry_id__get
    intent: Get a registry by id
    question: What are the details of one registry?
  - id: get_registry_by_name_registries_name__registry_name__get
    intent: Get a registry by name
    question: How do I find a registry by its name?
  - id: update_registry_registries__registry_id__put
    intent: Update a registry
    question: Can I rename an existing registry?
  - id: delete_registry_registries__registry_id__delete
    intent: Delete a registry
    question: How do I delete a registry?
  phrasing_ops: 6
  slug: altimate-ai-registry-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The RESOURCES API from Altimate AI — 2 operation(s) for resources.
  name: Altimate AI RESOURCES API
  phrasing_intents:
  - id: create_resource_data_stores__data_store_id__resources_post
    intent: Create a resource in a data store
    question: How do I add a new resource to a data store?
  - id: get_resource_data_stores__data_store_id__resources_get
    intent: List resources in a data store
    question: Which resources are stored in a given data store?
  - id: update_resource_data_stores__data_store_id__resources_put
    intent: Update a resource in a data store
    question: How do I change the schema of an existing resource in a data store?
  - id: add_metadata_data_stores__data_store_id__resources__resource_id__metadata_post
    intent: Add metadata to a resource
    question: How do I attach metadata columns to an existing resource?
  phrasing_ops: 4
  slug: altimate-ai-resources-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SCHEDULER API from Altimate AI — 2 operation(s) for scheduler.
  name: Altimate AI SCHEDULER API
  phrasing_intents:
  - id: fetch_scheduler_script_scheduler__contract_id__get
    intent: Get a contract's scheduler script
    question: How do I read the scheduler script for a contract?
  - id: contract_scheduler_toggle_scheduler__contract_id__post
    intent: Toggle a contract's scheduler
    question: How do I turn a contract's scheduler on or off?
  - id: datastore_sync_scheduler_toggle_scheduler_sync__data_store_id__post
    intent: Toggle a datastore sync scheduler
    question: How do I toggle the sync scheduler for a datastore?
  phrasing_ops: 3
  slug: altimate-ai-scheduler-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SDK API from Altimate AI — 3 operation(s) for sdk.
  name: Altimate AI SDK API
  phrasing_intents:
  - id: available_credits_sdk_available_credits_post
    intent: Check credit availability for a dataset type
    question: Do I have enough credits left to run a batch of Altimate queries?
  - id: count_credits_sdk_count_credits_post
    intent: Register credit usage for a successful operation
    question: How do I deduct credits after a successful operation?
  - id: report_failure_sdk_failures_post
    intent: Report a lineage failure to S3
    question: How do I store a failed query execution for reproduction?
  phrasing_ops: 3
  slug: altimate-ai-sdk-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Semantic Metrics API from Altimate AI — 3 operation(s) for semantic metrics.
  name: Altimate AI Semantic Metrics API
  phrasing_intents:
  - id: list_metrics_copilot_semantic_metrics_list_get
    intent: List semantic metrics
    question: Which semantic metrics and dimensions are available?
  - id: get_details_copilot_semantic_metrics_details_post
    intent: Get semantic metric definitions
    question: What dimensions and measures make up a semantic metric?
  - id: execute_query_copilot_semantic_metrics_query_post
    intent: Query semantic metrics
    question: How do I run a semantic metric query scoped to my team?
  phrasing_ops: 3
  slug: altimate-ai-semantic-metrics-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SHARE API from Altimate AI — 10 operation(s) for share.
  name: Altimate AI SHARE API
  phrasing_intents:
  - id: view_shared_session_studio_share_shared__share_id__get
    intent: View a shared studio session
    question: How do I open a shared playground session link?
  - id: create_share_studio_share_post
    intent: Create a studio share link
    question: How do I share a playground session with a few people?
  - id: list_shares_studio_share_get
    intent: List studio share links
    question: Which share links have I created for my playground sessions?
  - id: list_shares_for_session_studio_share_session__session_id__get
    intent: List studio share links for a session
    question: What share links exist for one playground session?
  - id: get_share_studio_share__share_id__get
    intent: Get a studio share link
    question: How do I see the details of a share link?
  - id: delete_share_studio_share__share_id__delete
    intent: Delete a studio share link
    question: How do I revoke a playground session share link?
  - id: share_to_slack_studio_share_slack_post
    intent: Share a studio session to Slack
    question: How do I post a playground session to Slack?
  - id: view_shared_session_playground_share_shared__share_id__get
    intent: View a shared playground session
    question: Can someone open a shared playground session without logging in?
  phrasing_ops: 14
  slug: altimate-ai-share-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SMART_CONTRACTS API from Altimate AI — 1 operation(s) for smart_contracts.
  name: Altimate AI SMART_CONTRACTS API
  phrasing_intents:
  - id: get_templates_templates__post
    intent: Get smart contract templates for a data store
    question: What smart contract templates are available for a given table schema and data store type?
  phrasing_ops: 1
  slug: altimate-ai-smart-contracts-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SSO Group Mappings API from Altimate AI — 9 operation(s) for sso group mappings.
  name: Altimate AI SSO Group Mappings API
  phrasing_intents:
  - id: list_targets_sso_group_mappings_targets_get
    intent: List SSO mapping target teams and roles
    question: Which teams and roles can I map SSO groups to?
  - id: get_config_sso_group_mappings_config_get
    intent: Get the SSO team sync config
    question: What SSO team sync settings are configured?
  - id: update_config_sso_group_mappings_config_put
    intent: Configure SSO team sync settings
    question: How do I map groups from my SSO provider into teams?
  - id: list_mappings_sso_group_mappings_mappings_get
    intent: List SSO group mappings
    question: Which SSO groups are mapped to teams and roles?
  - id: create_mapping_sso_group_mappings_mappings_post
    intent: Map an external SSO group to a target
    question: How do I map an external SSO group to a team or role?
  - id: update_mapping_sso_group_mappings_mappings__mapping_id__put
    intent: Update an SSO group mapping
    question: How do I deactivate an SSO group mapping?
  - id: delete_mapping_sso_group_mappings_mappings__mapping_id__delete
    intent: Delete an SSO group mapping
    question: How do I remove an SSO group mapping?
  - id: preview_mappings_sso_group_mappings_preview_post
    intent: Preview how external groups would map
    question: How would a set of external SSO groups resolve to teams and roles?
  phrasing_ops: 12
  slug: altimate-ai-sso-group-mappings-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SUMMARY API from Altimate AI — 6 operation(s) for summary.
  name: Altimate AI SUMMARY API
  phrasing_intents:
  - id: get_graph_summary__post
    intent: Get a period summary graph
    question: How do I get a summary graph for a time period?
  - id: get_comparison_summary_comparison_post
    intent: Compare two period summaries
    question: Can I compare two periods side by side?
  - id: get_insights_summary_insights_get
    intent: List period insights
    question: What insights are available for a period?
  - id: get_side_panel_insights_summary_side_panel_get
    intent: Get side panel insights
    question: What does the side panel show for a period?
  - id: get_config_summary_config_get
    intent: Get the pricing summary config
    question: What does the pricing summary configuration look like for my tenant?
  - id: post_config_summary_config_post
    intent: Set the summary config
    question: How do I change the summary configuration?
  - id: get_experimentation_savings_summary_experimentation_savings_get
    intent: Get experimentation savings summary
    question: How much money did our experiments save?
  phrasing_ops: 7
  slug: altimate-ai-summary-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SUMMARY_V2 API from Altimate AI — 31 operation(s) for summary_v2.
  name: Altimate AI SUMMARY_V2 API
  phrasing_intents:
  - id: get_overall_summary_summary_v2_cost_overall_get
    intent: Get total cloud spend across all services
    question: How much did I spend across every service last month?
  - id: get_overall_savings_cumulated_summary_v2_cost_total_get
    intent: Get total savings across all services
    question: How much have I saved overall across all services?
  - id: get_compute_summary_summary_v2_cost_compute_get
    intent: Get compute cost summary
    question: How much did compute cost me this month?
  - id: get_storage_summary_summary_v2_cost_storage_get
    intent: Get storage cost summary
    question: How much did storage cost me?
  - id: get_serverless_summary_summary_v2_cost_serverless_get
    intent: Get serverless cost summary
    question: How much did my serverless functions cost?
  - id: get_cloud_services_summary_summary_v2_cost_cloud_services_get
    intent: Get cloud services cost summary
    question: How much did my cloud services cost?
  - id: get_ai_services_summary_summary_v2_cost_ai_services_get
    intent: Get AI services cost summary
    question: How much did my AI services cost?
  - id: get_other_summary_summary_v2_cost_other_get
    intent: Get uncategorized billing items
    question: What are the uncategorized billing items in my bill?
  phrasing_ops: 28
  slug: altimate-ai-summary-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SUPERTOKENS API from Altimate AI — 7 operation(s) for supertokens.
  name: Altimate AI SUPERTOKENS API
  phrasing_intents:
  - id: list_tenants_supertokens__get
    intent: List SuperTokens tenants
    question: Which tenants exist in my SuperTokens account?
  - id: create_supertokens_tenant_supertokens_create_tenant_post
    intent: Create a SuperTokens tenant
    question: How do I add a new tenant to SuperTokens?
  - id: update_tenant_thirdparty_supertokens_update_tenant_thirdparty_post
    intent: Update a tenant's OIDC identity provider
    question: How do I trust an OIDC identity provider for a tenant?
  - id: update_tenant_thirdparty_custom_supertokens_update_tenant_thirdparty_custom_post
    intent: Update a tenant's custom third-party config
    question: How do I configure a tenant with my own custom identity provider?
  - id: update_tenant_saml_supertokens_update_tenant_saml_post
    intent: Update a tenant's SAML config
    question: How do I configure SAML single sign-on for a tenant?
  - id: delete_tenant_thirdparty_supertokens_delete_tenant_thirdparty_delete
    intent: Remove a tenant's identity provider
    question: How do I stop a tenant from trusting an identity provider?
  - id: configure_sso_supertokens_configure__provider__post
    intent: Configure SSO for a tenant
    question: How do I set up single sign-on for my tenant?
  phrasing_ops: 7
  slug: altimate-ai-supertokens-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SYNC API from Altimate AI — 1 operation(s) for sync.
  name: Altimate AI SYNC API
  phrasing_intents:
  - id: sync_data_store_sync__data_store_id__post
    intent: Sync a data store's metadata
    question: How do I sync the metadata of a data store in the database?
  - id: sync.start
    intent: Start sync loops for workspaces
    question: How do I kick off sync loops for workspaces with active sessions?
  - id: sync.replay
    intent: Validate and replay a sync event history
    question: Can I replay a full sync event history to validate it?
  - id: sync.steal
    intent: Steal a session into the current workspace
    question: How do I move a session into the current workspace through sync?
  - id: sync.history.list
    intent: List sync events for aggregates
    question: What sync events have happened for each aggregate?
  phrasing_ops: 5
  slug: altimate-ai-sync-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Tableau API from Altimate AI — 1 operation(s) for tableau.
  name: Altimate AI Tableau API
  phrasing_intents:
  - id: get_tableau_projects_business_intelligence_tableau_projects_post
    intent: List Tableau projects
    question: How do I list projects on a Tableau server with a personal access token?
  phrasing_ops: 1
  slug: altimate-ai-tableau-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The TABLES API from Altimate AI — 30 operation(s) for tables.
  name: Altimate AI TABLES API
  phrasing_intents:
  - id: get_all_tables__get
    intent: List tables across databases
    question: Which tables exist in my Altimate data platform?
  - id: get_table_by_id_tables_items__table_id__get
    intent: Get a table by ID
    question: How do I look up a table when I know its ID?
  - id: get_filter_tables_filters_get
    intent: Get table filters
    question: What filters are available for table search?
  - id: update_table_schema_metadata_tables_column__column_id__patch
    intent: Update a column's description
    question: How do I add a description to a column?
  - id: update_table_metadata_tables__table_id__patch
    intent: Update a table's purpose
    question: How do I record the business purpose of a table?
  - id: get_column_badges_for_filter_tables_columns_tags__get
    intent: Get column tag badges for filtering
    question: What column tag badges can I use to filter tables?
  - id: upsert_custom_table_tag_tables_custom__table_id__post
    intent: Add a custom tag to a table
    question: How do I tag a table with a custom reason?
  - id: get_table_insights_tables_insights__table_id__get
    intent: Get a table's insights
    question: What insights are available for a table?
  phrasing_ops: 32
  slug: altimate-ai-tables-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The TEAMS API from Altimate AI — 5 operation(s) for teams.
  name: Altimate AI TEAMS API
  phrasing_intents:
  - id: upload_team_rule_file_teams_team_rule_file_post
    intent: Upload a team rule file
    question: How do I upload a team rule file for my tenant?
  - id: upload_user_team_file_teams_user_team_file_post
    intent: Upload a user team file
    question: How do I upload a user team file?
  - id: get_cost_teams_cost_graph_get
    intent: Get team cost over time
    question: What is the cost of my teams over time?
  - id: get_cost_period_comparison_teams_cost_period_comparison_get
    intent: Compare team cost across periods
    question: How does team cost compare between two periods?
  - id: get_filters_teams_filters_get
    intent: Get team cost filters
    question: What filters can I apply to team cost?
  phrasing_ops: 5
  slug: altimate-ai-teams-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Test Email API from Altimate AI — 1 operation(s) for test email.
  name: Altimate AI Test Email API
  phrasing_intents:
  - id: test_email_test_email_post
    intent: Send a test email
    question: How do I send a test email to a recipient?
  phrasing_ops: 1
  slug: altimate-ai-test-email-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The USER API from Altimate AI — 12 operation(s) for user.
  name: Altimate AI USER API
  phrasing_intents:
  - id: user_get_all_users__get
    intent: List users in a company
    question: How do I list all users in a company?
  - id: user_download_all_users_download_get
    intent: Download a CSV of users
    question: Can I export all users as a CSV?
  - id: user_tz_edit_users_profile_patch
    intent: Set my time zone
    question: How do I set my own time zone?
  - id: get_me_users_me_get
    intent: Get my own user profile
    question: Who am I logged in as?
  - id: user_get_all_users_chat_get
    intent: List users for the chat sidebar
    question: Which users appear in the chat sidebar?
  - id: invite_user_users_invite_post
    intent: Invite a new user to a company
    question: How do I invite a new person to my company?
  - id: user_onboard_users_onboard_post
    intent: Complete onboarding for a new user
    question: How do I finish onboarding a new user?
  - id: get_role_users_get_role_get
    intent: Get the current user's role
    question: What role do I hold in the company?
  phrasing_ops: 14
  slug: altimate-ai-user-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The USER_GROUP API from Altimate AI — 19 operation(s) for user_group.
  name: Altimate AI USER_GROUP API
  phrasing_intents:
  - id: group_get_all_groups__get
    intent: List user groups
    question: Which user groups exist in my tenant?
  - id: group_get_all_unpaginated_groups_get_all_get
    intent: List all user groups without pagination
    question: Can I get every user group in one unpaginated response?
  - id: group_get_one_groups__group_id__get
    intent: Get a user group
    question: What are the details of one user group?
  - id: group_edit_groups__group_id__patch
    intent: Edit a user group
    question: Can I rename a user group or change its description?
  - id: group_delete_groups__group_id__delete
    intent: Delete a user group
    question: How do I delete a user group?
  - id: group_rule_delete_groups__group_id__rules__rule_id__delete
    intent: Delete a group rule
    question: How do I remove a rule from a user group?
  - id: upload_file_groups_group_rule_file_post
    intent: Upload a group rule file
    question: How do I upload a file to be used as a group rule?
  - id: upload_ownership_rule_file_groups_ownership_rule_file_post
    intent: Upload an ownership rule file
    question: Can I upload a file to define ownership rules?
  phrasing_ops: 23
  slug: altimate-ai-user-group-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The user-group-rules API from Altimate AI — 2 operation(s) for user-group-rules.
  name: Altimate AI User Group Rules API
  phrasing_intents:
  - id: get_user_group_rules_stats_api_user_group_rules_stats_get
    intent: Get user group rules statistics
    question: How many user group rules exist per entity type and match type?
  - id: get_tenants_api_user_group_rules_stats_tenants_get
    intent: List tenants with user group rules
    question: Which tenants have user group rules data?
  phrasing_ops: 2
  slug: altimate-ai-user-group-rules-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Users API from Altimate AI — 5 operation(s) for users.
  name: Altimate AI Users API
  phrasing_intents:
  - id: fetch_user_reports_business_intelligence_users_get
    intent: List users with activity and creation insights
    question: Which users created the most dashboards and workbooks?
  - id: fetch_user_summary_business_intelligence_users_summary_get
    intent: Summarize user statistics
    question: How many users are active in the last 30 days?
  - id: get_bi_user_filters_business_intelligence_users_filters_get
    intent: List filter options for user reports
    question: What license types can I filter users by?
  - id: fetch_user_by_rk_business_intelligence_users_get_by_rk_get
    intent: Look up a user by user_rk
    question: How do I look up a user when I only have their user_rk?
  - id: download_users_csv_business_intelligence_users_download_get
    intent: Download all users as CSV
    question: Can I export every user's data as a CSV?
  phrasing_ops: 5
  slug: altimate-ai-users-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The VIOLATIONS API from Altimate AI — 4 operation(s) for violations.
  name: Altimate AI VIOLATIONS API
  phrasing_intents:
  - id: get_summary_violations_summary_get
    intent: Summarize violations
    question: How many policy violations are there in total?
  - id: get_all_violations__get
    intent: List all policy violations
    question: Which policy violations have been recorded?
  - id: get_one_violations_id__violation_id__get
    intent: Get one policy violation
    question: What are the details of a specific violation?
  - id: snooze_validation_for_violation_violations__violation_id__snooze__snoozed_till__post
    intent: Snooze a policy violation
    question: Can I snooze a policy violation for 24 hours?
  phrasing_ops: 4
  slug: altimate-ai-violations-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The WAREHOUSE API from Altimate AI — 24 operation(s) for warehouse.
  name: Altimate AI WAREHOUSE API
  phrasing_intents:
  - id: get_all_warehouses_warehouse__get
    intent: List warehouses
    question: Which Snowflake warehouses are available to me?
  - id: get_all_filters_warehouse_filters__get
    intent: Get warehouse filter options
    question: What filters can I apply to the warehouse list?
  - id: get_warehouse_warehouse_instance__instance_id__warehouse_rk__warehouse_rk___get
    intent: Get a warehouse
    question: What are the details of a specific warehouse?
  - id: get_warehouse_cost_warehouse_cost_instance__instance_id__warehouse_rk__warehouse_rk___get
    intent: Get a warehouse's cost (legacy)
    question: How much does a warehouse cost under the older cost endpoint?
  - id: get_warehouse_cost_v2_warehouse_cost_instance__instance_id__warehouse_rk__warehouse_rk__v2__get
    intent: Get a warehouse's cost (v2)
    question: What does a warehouse cost over a date range?
  - id: get_warehouses_cost_v2_warehouse_cost_v2__get
    intent: Get storage cost per warehouse
    question: What did each warehouse cost to store data last month?
  - id: get_warehouse_cluster_utilization_warehouse_cluster_utilization_instance__instance_id__warehouse_rk__warehouse_rk___get
    intent: Get warehouse cluster utilization
    question: How busy is a warehouse's cluster?
  - id: get_warehouse_running_stats_trends_warehouse_running_stats_trends_instance__instance_id__warehouse_rk__warehouse_rk___get
    intent: Get warehouse active/idle time trends
    question: What does a warehouse's active and idle time look like over time?
  phrasing_ops: 24
  slug: altimate-ai-warehouse-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The WAREHOUSE_SCHEDULE API from Altimate AI — 10 operation(s) for warehouse_schedule.
  name: Altimate AI WAREHOUSE_SCHEDULE API
  phrasing_intents:
  - id: create_schedule_warehouse_schedules__post
    intent: Schedule a warehouse block
    question: Can I book a manual time block for my warehouse instance?
  - id: get_schedules_warehouse_schedules__get
    intent: List warehouse schedules
    question: Which warehouse schedules are in effect for a date range?
  - id: bulk_approve_schedules_warehouse_schedules_bulk_approve_post
    intent: Bulk approve schedules in a date range
    question: How do I approve all pending schedules for a warehouse in one date range?
  - id: approve_recommendations_warehouse_schedules_approve_recommendations_post
    intent: Approve pending recommendations (legacy)
    question: Can I still approve pending recommendations with the older endpoint?
  - id: create_series_warehouse_schedules_series_post
    intent: Create a recurring schedule series
    question: How do I create a recurring series of warehouse shifts?
  - id: list_series_warehouse_schedules_series_get
    intent: List recurring schedule series
    question: Which recurring schedule series exist for a warehouse?
  - id: preview_series_warehouse_schedules_series_preview_post
    intent: Preview a recurring series before creating it
    question: Will a recurring series I'm about to create conflict with existing schedules?
  - id: cancel_series_warehouse_schedules_series__series_id__cancel_post
    intent: Cancel a recurring series
    question: How do I stop a recurring series from creating future occurrences?
  phrasing_ops: 17
  slug: altimate-ai-warehouse-schedule-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The WORKFLOW_AGENT API from Altimate AI — 8 operation(s) for workflow_agent.
  name: Altimate AI WORKFLOW_AGENT API
  phrasing_intents:
  - id: post_heartbeat_api_v1_workflow_agent_heartbeat_post
    intent: Report an agent's heartbeat and capacity
    question: How does my agent report its health and capacity to the workflow server?
  - id: acknowledge_command_api_v1_workflow_agent_commands__command_id__ack_post
    intent: Acknowledge a command execution result
    question: How does an agent report that a command it was given has finished?
  - id: pull_config_api_v1_workflow_agent_config__namespace__get
    intent: Pull configuration for a namespace
    question: How does an agent fetch the configuration for one namespace?
  - id: pull_all_configs_api_v1_workflow_agent_config_get
    intent: Pull all agent configurations
    question: How does an agent fetch every config namespace at once?
  - id: pull_pending_commands_api_v1_workflow_agent_commands_get
    intent: Pull pending commands
    question: What does an agent call to fetch commands waiting for it?
  - id: report_session_api_v1_workflow_agent_sessions_post
    intent: Report a session
    question: How does an agent report a new session to the workflow server?
  - id: report_message_api_v1_workflow_agent_messages_post
    intent: Send a message to a workflow session
    question: How do I add a message to an agent's workflow conversation?
  - id: sync_cron_jobs_api_v1_workflow_agent_cron_sync_post
    intent: Sync cron job state
    question: How does an agent sync its cron job schedule with the server?
  phrasing_ops: 8
  slug: altimate-ai-workflow-agent-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The WORKFLOW_DASHBOARD API from Altimate AI — 16 operation(s) for workflow_dashboard.
  name: Altimate AI WORKFLOW_DASHBOARD API
  phrasing_intents:
  - id: get_agents_api_v1_workflow_dashboard_agents_get
    intent: List workflow agents
    question: Which AI agents are set up in the workflow dashboard?
  - id: create_new_agent_api_v1_workflow_dashboard_agents_post
    intent: Create a workflow agent
    question: How do I create a new AI agent for the workflow dashboard?
  - id: update_existing_agent_api_v1_workflow_dashboard_agents__agent_id__put
    intent: Update a workflow agent
    question: How do I rename or reconfigure an existing agent?
  - id: seed_agents_api_v1_workflow_dashboard_agents_seed_post
    intent: Sync the canonical agent roster
    question: How do I reload the official agent roster from altimate-workflow-agents?
  - id: get_sessions_api_v1_workflow_dashboard_sessions_get
    intent: List workflow sessions
    question: What workflow sessions are open in the dashboard?
  - id: create_new_session_api_v1_workflow_dashboard_sessions_post
    intent: Create a workflow session
    question: How do I open a new workflow session?
  - id: get_session_detail_api_v1_workflow_dashboard_sessions__session_id__get
    intent: Get a workflow session
    question: What are the details of one workflow session?
  - id: update_existing_session_api_v1_workflow_dashboard_sessions__session_id__put
    intent: Update a workflow session
    question: How do I change a session's title or assignee?
  phrasing_ops: 20
  slug: altimate-ai-workflow-dashboard-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The WORKLOAD API from Altimate AI — 2 operation(s) for workload.
  name: Altimate AI WORKLOAD API
  phrasing_intents:
  - id: get_workload_attributes_workload_attributes_get
    intent: List workload attributes
    question: Which attributes can I group or filter workloads by?
  - id: get_workload_attribute_values_workload_attributes__attribute_key__values_get
    intent: List values of a workload attribute
    question: What values exist for a given workload attribute, like project or app?
  phrasing_ops: 2
  slug: altimate-ai-workload-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The APPS_V2 API from Altimate AI — 14 operation(s) for apps_v2.
  name: Altimate AI APPS V2 API
  phrasing_intents:
  - id: list_internal_tenants_api_v2_freshness_internal_tenants_get
    intent: List internal tenants for the freshness selector
    question: Which internal tenants can the freshness dashboard selector inspect?
  - id: get_internal_freshness_detail_api_v2_freshness_internal_detail_get
    intent: Get freshness grains for one internal tenant
    question: How fresh are the grains for a single internal tenant?
  - id: list_datasets_endpoint_api_v2_datasets_get
    intent: List datasets visible to the requesting tenant
    question: Which datasets does the requesting tenant's platform show?
  - id: get_dataset_endpoint_api_v2_datasets__name__get
    intent: Get a single dataset's descriptor
    question: What does the descriptor of one dataset look like?
  - id: query_dataset_endpoint_api_v2_datasets__name__query_post
    intent: Query a dataset for a date range
    question: How do I query a dataset for a specific date range?
  - id: export_dataset_endpoint_api_v2_datasets__name__export_post
    intent: Export a dataset as CSV
    question: How do I export a dataset's full result as a CSV download?
  - id: list_charts_endpoint_api_v2_charts_get
    intent: List charts visible to the requesting tenant
    question: Which charts does the requesting tenant's platform show?
  - id: query_chart_endpoint_api_v2_charts__name__query_post
    intent: Query a chart's underlying dataset
    question: How do I run a chart's underlying dataset query?
  phrasing_ops: 14
  slug: altimate-ai-apps-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The COMPUTE_POOLS_V2 API from Altimate AI — 1 operation(s) for compute_pools_v2.
  name: Altimate AI COMPUTE POOLS V2 API
  phrasing_intents:
  - id: compute_pool_utilization_compute_pools_v2__pool_name__utilization_get
    intent: Get CPU and memory utilization for a pool
    question: What is the CPU and memory utilization of one compute pool over a date range?
  phrasing_ops: 1
  slug: altimate-ai-compute-pools-v2-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The CONNECTION_EDIT API from Altimate AI — 2 operation(s) for connection_edit.
  name: Altimate AI CONNECTION EDIT API
  phrasing_intents:
  - id: get_connection_edit_capabilities_connection_edit_capabilities_get
    intent: List connection types I can edit
    question: Which connection types can my team edit?
  - id: get_connection_edit_form_connection_edit__connection_type___connection_id__get
    intent: Edit a connection's fields
    question: How do I change the fields of an existing connection?
  phrasing_ops: 2
  slug: altimate-ai-connection-edit-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The DatamateProjectBindings API from Altimate AI — 4 operation(s) for datamateprojectbindings.
  name: Altimate AI Datamate Project Bindings API
  phrasing_intents:
  - id: create_and_bind_datamate_project_bindings__post
    intent: Create a workspace and bind a project to it
    question: How do I create a new Datamate workspace and bind my project to it in one transaction?
  - id: unbind_project_datamate_project_bindings__delete
    intent: Unbind a project from its workspace
    question: How do I detach a project from its workspace without deleting the workspace?
  - id: bind_existing_datamate_project_bindings_bind_post
    intent: Attach a project to an existing workspace
    question: How do I attach my project to a workspace I already have access to?
  - id: rebind_by_remote_datamate_project_bindings_by_remote_put
    intent: Move a remote binding to a different workspace
    question: How do I move an existing remote binding to another workspace?
  - id: get_binding_for_remote_datamate_project_bindings_by_remote_get
    intent: Check if a remote is already bound to a workspace
    question: Is my project's git remote already linked to a workspace?
  - id: rebind_by_path_datamate_project_bindings_by_path_put
    intent: Rebind a project path to a different datamate
    question: How do I rebind an unversioned project path to another datamate?
  - id: get_binding_for_path_datamate_project_bindings_by_path_get
    intent: Look up the datamate bound to a project path
    question: Which datamate does a given project path bind to?
  phrasing_ops: 7
  slug: altimate-ai-datamateprojectbindings-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The FRESHNESS API from Altimate AI — 2 operation(s) for freshness.
  name: Altimate AI FRESHNESS API
  phrasing_intents:
  - id: get_all_freshness_freshness_get
    intent: Get freshness for all datasets
    question: How fresh are all the datasets my tenant ingests?
  - id: get_page_freshness_freshness__page__get
    intent: Get freshness for a UI page
    question: How fresh are the datasets a UI page depends on?
  phrasing_ops: 2
  slug: altimate-ai-freshness-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The INTERNAL_FEATURE_FLAGS API from Altimate AI — 3 operation(s) for internal_feature_flags.
  name: Altimate AI INTERNAL FEATURE FLAGS API
  phrasing_intents:
  - id: list_tenants_internal_feature_flags_tenants_get
    intent: List tenants with feature flags
    question: Which tenants have feature flags set up?
  - id: get_tenant_flags_internal_feature_flags_tenants__tenant_name__get
    intent: Get a tenant's feature flags
    question: What feature flags are enabled for one tenant?
  - id: update_tenant_flags_internal_feature_flags_tenants__tenant_name__patch
    intent: Change a tenant's feature flags
    question: How do I turn a feature on or off for one tenant?
  - id: get_tenant_flag_history_internal_feature_flags_tenants__tenant_name__history_get
    intent: Get a tenant's flag change history
    question: Who changed a tenant's feature flags and when?
  phrasing_ops: 4
  slug: altimate-ai-internal-feature-flags-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The INTERNAL_PROMPT_LIBRARY API from Altimate AI — 2 operation(s) for internal_prompt_library.
  name: Altimate AI INTERNAL PROMPT LIBRARY API
  phrasing_intents:
  - id: list_prompts_internal_prompts_get
    intent: List global and tenant prompts
    question: Which global and tenant prompts are in the prompt library?
  - id: create_prompt_internal_prompts_post
    intent: Create a global or tenant prompt
    question: How do I add a new prompt to the library?
  - id: delete_prompt_internal_prompts__prompt_id__delete
    intent: Soft-delete a prompt
    question: How do I remove a prompt from the library?
  phrasing_ops: 3
  slug: altimate-ai-internal-prompt-library-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The INTERNAL_RUNTIME_CONFIG API from Altimate AI — 4 operation(s) for internal_runtime_config.
  name: Altimate AI INTERNAL RUNTIME CONFIG API
  phrasing_intents:
  - id: list_configs_internal_configs_get
    intent: List all config keys with defaults and overrides
    question: Which config keys are registered and what are their defaults?
  - id: update_global_configs_internal_configs_global_patch
    intent: Update global config values
    question: How do I change a global config value for the whole runtime?
  - id: update_tenant_configs_internal_configs_tenants__tenant_name__patch
    intent: Update one tenant's config overrides
    question: How do I change the config overrides for a single tenant?
  - id: get_config_history_internal_configs_history_get
    intent: Get config change history
    question: Who changed what config and when?
  phrasing_ops: 4
  slug: altimate-ai-internal-runtime-config-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The LEARNED_LESSONS API from Altimate AI — 11 operation(s) for learned_lessons.
  name: Altimate AI LEARNED LESSONS API
  phrasing_intents:
  - id: sync_lessons_datamates__datamate_id__lessons_sync_post
    intent: Pull lessons and tombstones for a datamate
    question: How do I pull the latest lessons and tombstones for a datamate in one snapshot?
  - id: get_lesson_settings_datamates__datamate_id__lessons_settings_get
    intent: Get a datamate's lesson settings
    question: Which repos get served the lessons in a datamate?
  - id: update_lesson_settings_datamates__datamate_id__lessons_settings_patch
    intent: Update a datamate's lesson settings
    question: How do I make every repo in a datamate see its own lessons?
  - id: list_lessons_datamates__datamate_id__lessons_get
    intent: List a datamate's lessons
    question: What lessons are live in a datamate?
  - id: list_own_submissions_datamates__datamate_id__lessons_submissions_get
    intent: List my lesson proposals
    question: Which lesson proposals have I submitted?
  - id: submit_lessons_datamates__datamate_id__lessons_batch_post
    intent: Submit lesson proposals
    question: How do I submit a batch of lesson proposals?
  - id: record_lesson_usage_datamates__datamate_id__lessons_usage_post
    intent: Record lesson usage
    question: How do I record that a lesson was delivered?
  - id: list_lesson_events_datamates__datamate_id__lessons__public_id__events_get
    intent: List events for a lesson
    question: What happened to a particular lesson over time?
  phrasing_ops: 12
  slug: altimate-ai-learned-lessons-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SKILLS API from Altimate AI — 7 operation(s) for skills.
  name: Altimate AI SKILLS API
  phrasing_intents:
  - id: list_skills_skills_get
    intent: List my skills
    question: Which skills have I uploaded to Altimate?
  - id: create_custom_skill_skills_post
    intent: Upload a custom skill bundle
    question: How do I upload a skill bundle I wrote myself?
  - id: browse_skill_catalog_skills_catalog_get
    intent: Browse the public skill catalog
    question: What skills are published in the public data-engineering-skills repo?
  - id: import_catalog_skills_skills_catalog_import_post
    intent: Import catalog skills into my library
    question: How do I copy skills from the public catalog into my own library?
  - id: get_custom_skill_skills__public_id__get
    intent: Get a custom skill
    question: How do I read the metadata and SKILL.md of one skill I uploaded?
  - id: update_custom_skill_skills__public_id__patch
    intent: Update a custom skill
    question: How do I rename or change the description of a skill I uploaded?
  - id: delete_custom_skill_skills__public_id__delete
    intent: Delete a custom skill
    question: How do I delete a skill I uploaded?
  - id: get_custom_skill_file_skills__public_id__files__path__get
    intent: Read one file from a custom skill
    question: How do I read a single file from a skill's bundle, like references/patterns.md?
  phrasing_ops: 12
  slug: altimate-ai-skills-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The SPACES API from Altimate AI — 6 operation(s) for spaces.
  name: Altimate AI SPACES API
  phrasing_intents:
  - id: generate_guest_token_spaces_guest_token_post
    intent: Mint a guest token for a Superset dashboard
    question: How do I give a guest a read-only token for a Superset dashboard?
  - id: trigger_sync_tenant_dashboards_spaces_dashboards_sync_post
    intent: Sync my tenant's dashboards from Superset
    question: How do I sync my own tenant's Superset dashboards into Spaces?
  - id: get_tenant_dashboards_spaces_dashboards_get
    intent: List my tenant's synced dashboards
    question: Which dashboards have been synced from Superset into my Spaces?
  - id: get_dashboard_by_id_spaces_dashboards__dashboard_id__get
    intent: Get a dashboard by id
    question: How do I look up a Metabase or Superset dashboard by its ID?
  - id: trigger_sync_all_dashboards_spaces_dashboards_sync_all_post
    intent: Sync dashboards for all tenants
    question: How do I sync Superset dashboards for every tenant at once?
  - id: has_dashboard_tag_spaces_has_tag_get
    intent: Check if a tag exists on any dashboard
    question: Does any of my tenant's dashboards carry a given tag?
  phrasing_ops: 6
  slug: altimate-ai-spaces-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental command routes.
  name: Altimate AI Commands API
  phrasing_intents:
  - id: v2.command.list
    intent: List registered commands
    question: Which commands are currently registered?
  phrasing_ops: 1
  slug: altimate-ai-commands-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi config routes.
  name: Altimate AI Config API
  phrasing_intents:
  - id: config.get
    intent: Get the OpenCode configuration
    question: What shell, log level and default agent does OpenCode use?
  - id: config.update
    intent: Update the OpenCode configuration
    question: How do I change the default agent or model OpenCode uses?
  - id: config.providers
    intent: List configured AI providers
    question: Which AI providers are configured and what models do they default to?
  phrasing_ops: 3
  slug: altimate-ai-config-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Control plane routes.
  name: Altimate AI Control API
  phrasing_intents:
  - id: auth.set
    intent: Set authentication credentials for a provider
    question: How do I store my API key for a provider so I can call it?
  - id: auth.remove
    intent: Remove authentication credentials for a provider
    question: How do I clear the stored credentials for a provider?
  - id: app.log
    intent: Write a log entry to the server logs
    question: How do I write a log message to the server logs?
  phrasing_ops: 3
  slug: altimate-ai-control-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Control-plane orchestration routes.
  name: Altimate AI Control Plane API
  phrasing_intents:
  - id: experimental.controlPlane.moveSession
    intent: Move a session to another project directory
    question: How do I move a session to a different project directory?
  phrasing_ops: 1
  slug: altimate-ai-controlplane-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Instance event stream route.
  name: Altimate AI Event API
  phrasing_intents:
  - id: event.subscribe
    intent: Subscribe to events
    question: How do I get the events from a directory or workspace?
  phrasing_ops: 1
  slug: altimate-ai-event-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi read-only routes.
  name: Altimate AI Experimental API
  phrasing_intents:
  - id: experimental.capabilities.get
    intent: List experimental features on OpenCode
    question: Which experimental features are enabled on my OpenCode server?
  - id: experimental.console.get
    intent: Get active Console org metadata
    question: Which Console org is my OpenCode session using right now?
  - id: experimental.console.listOrgs
    intent: List switchable Console orgs
    question: Which Console orgs can I switch between in my OpenCode session?
  - id: experimental.console.switchOrg
    intent: Switch the active Console org
    question: How do I switch my OpenCode session to a different Console org?
  - id: tool.list
    intent: List tools for a provider and model
    question: What tools are available for a specific OpenAI model?
  - id: tool.ids
    intent: List all tool IDs
    question: Which tool IDs exist, including dynamically registered ones?
  - id: worktree.list
    intent: List sandbox worktrees
    question: What sandbox worktrees exist for my current project?
  - id: worktree.create
    intent: Create a sandbox worktree
    question: How do I create a new git worktree for my project?
  phrasing_ops: 13
  slug: altimate-ai-experimental-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi file routes.
  name: Altimate AI File API
  phrasing_intents:
  - id: find.text
    intent: Search a project for text
    question: How do I find a line of text across all files in my project?
  - id: find.files
    intent: Find files or directories by name
    question: How do I find a file by name in my project?
  - id: find.symbols
    intent: Find functions, classes and variables
    question: How do I find a function or class by name?
  - id: file.list
    intent: List files and directories
    question: What files and directories are in a path?
  - id: file.read
    intent: Read a file's content
    question: How do I read the content of a file?
  - id: file.status
    intent: Get the git status of all files
    question: What files are staged, modified or untracked in my project?
  phrasing_ops: 6
  slug: altimate-ai-file-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental location-scoped filesystem routes.
  name: Altimate AI Filesystem API
  phrasing_intents:
  - id: v2.fs.read
    intent: Read a file
    question: How do I read a file from the filesystem?
  - id: v2.fs.list
    intent: List a directory's children
    question: What files and folders are in a directory?
  - id: v2.fs.find
    intent: Find files by name
    question: How do I search for files by name?
  phrasing_ops: 3
  slug: altimate-ai-filesystem-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Global server routes.
  name: Altimate AI Global API
  phrasing_intents:
  - id: global.health
    intent: Check the OpenCode server health
    question: Is the OpenCode server up and responding?
  - id: global.event
    intent: Subscribe to global OpenCode events
    question: How do I subscribe to global events from OpenCode over server-sent events?
  - id: global.config.get
    intent: Get the global OpenCode configuration
    question: What global settings are currently configured in OpenCode?
  - id: global.config.update
    intent: Update the global OpenCode configuration
    question: How do I change the global log level or shell settings in OpenCode?
  - id: global.dispose
    intent: Dispose all OpenCode instances
    question: How do I clean up and dispose every OpenCode instance?
  - id: global.upgrade
    intent: Upgrade OpenCode to a version
    question: How do I upgrade OpenCode to the latest version?
  phrasing_ops: 6
  slug: altimate-ai-global-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi instance read routes.
  name: Altimate AI Instance API
  phrasing_intents:
  - id: instance.dispose
    intent: Dispose of the OpenCode instance
    question: How do I clean up and dispose of the OpenCode instance I'm running?
  - id: path.get
    intent: Get the current working directory
    question: What directory is the OpenCode instance running in?
  - id: vcs.get
    intent: Get the current VCS branch
    question: Which git branch is the OpenCode instance on?
  - id: vcs.status
    intent: List changed files in the working tree
    question: Which files have changed in the OpenCode working tree?
  - id: vcs.diff
    intent: Get the git diff for the working tree
    question: What has changed in the OpenCode working tree compared to the default branch?
  - id: vcs.diff.raw
    intent: Get a raw patch of uncommitted changes
    question: Can I get the raw patch for changes I haven't committed yet?
  - id: vcs.apply
    intent: Apply a raw patch to the working tree
    question: How do I apply a raw patch to the OpenCode working tree?
  - id: command.list
    intent: List all OpenCode commands
    question: What commands does the OpenCode system support?
  phrasing_ops: 12
  slug: altimate-ai-instance-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Integration discovery and authentication routes.
  name: Altimate AI Integrations API
  phrasing_intents:
  - id: v2.integration.list
    intent: List available integrations
    question: Which integrations are available to connect?
  - id: v2.integration.get
    intent: Get one integration
    question: How do I look up a single integration and its auth methods?
  - id: v2.integration.connect.key
    intent: Connect an integration with a key
    question: How do I authenticate an integration with an API key?
  - id: v2.integration.connect.oauth
    intent: Start an OAuth connection
    question: How do I begin an OAuth connection to an integration?
  - id: v2.integration.attempt.status
    intent: Check an OAuth connection attempt
    question: Has my OAuth connection attempt finished?
  - id: v2.integration.attempt.cancel
    intent: Cancel an OAuth connection attempt
    question: How do I cancel an OAuth attempt before it finishes?
  - id: v2.integration.attempt.complete
    intent: Complete an OAuth connection
    question: How do I finish an OAuth connection with a code?
  phrasing_ops: 7
  slug: altimate-ai-integrations-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi MCP routes.
  name: Altimate AI MCP API
  phrasing_intents:
  - id: mcp.status
    intent: Check MCP server status
    question: Are all my MCP servers up and responding?
  - id: mcp.add
    intent: Add an MCP server
    question: How do I add a new MCP server to my workspace?
  - id: mcp.auth.start
    intent: Start OAuth for an MCP server
    question: How do I begin the OAuth flow for an MCP server?
  - id: mcp.auth.remove
    intent: Remove OAuth from an MCP server
    question: How do I revoke the OAuth credentials of an MCP server?
  - id: mcp.auth.callback
    intent: Complete OAuth for an MCP server
    question: How do I finish MCP authentication with an authorization code?
  - id: mcp.auth.authenticate
    intent: Start OAuth and open the browser
    question: Can the agent start MCP OAuth and open the browser automatically?
  - id: mcp.connect
    intent: Connect an MCP server
    question: How do I connect an MCP server so it starts sending context?
  - id: mcp.disconnect
    intent: Disconnect an MCP server
    question: How do I disconnect an MCP server?
  phrasing_ops: 8
  slug: altimate-ai-mcp-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental message routes.
  name: Altimate AI Messages API
  phrasing_intents:
  - id: v2.session.messages
    intent: List projected messages for a session
    question: What messages are projected for a session?
  phrasing_ops: 1
  slug: altimate-ai-messages-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi surface for selected instance routes.
  name: Altimate AI opencode HttpApi API
  phrasing_intents:
  - id: v2.health.get
    intent: Check server health
    question: Is the server up and ready to accept requests?
  - id: v2.location.get
    intent: Resolve a location
    question: What location does the server resolve to?
  - id: v2.agent.list
    intent: List registered agents
    question: Which agents are currently registered?
  - id: v2.credential.update
    intent: Update a stored credential label
    question: Can I rename a stored credential?
  - id: v2.credential.remove
    intent: Remove a stored credential
    question: How do I delete a stored integration credential?
  phrasing_ops: 5
  slug: altimate-ai-opencode-httpapi-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental permission routes.
  name: Altimate AI Permissions API
  phrasing_intents:
  - id: v2.permission.request.list
    intent: List pending permission requests
    question: Which permission requests are still pending for a location?
  - id: v2.permission.saved.list
    intent: List saved permissions
    question: What permissions have I saved for a project?
  - id: v2.permission.saved.remove
    intent: Remove a saved permission
    question: How do I delete a permission I saved?
  - id: v2.session.permission.list
    intent: List pending permission requests for a session
    question: Which permission requests does a session own?
  - id: v2.session.permission.reply
    intent: Reply to a pending permission request
    question: How do I approve or deny a pending permission request?
  phrasing_ops: 5
  slug: altimate-ai-permissions-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi project routes.
  name: Altimate AI Project API
  phrasing_intents:
  - id: project.list
    intent: List my OpenCode projects
    question: Which projects have I opened in OpenCode?
  - id: project.current
    intent: Get the active project
    question: Which project is OpenCode currently working with?
  - id: project.initGit
    intent: Initialize git for the current project
    question: How do I create a git repo for the project I'm working on?
  - id: project.update
    intent: Rename or reconfigure a project
    question: How do I rename a project or change its icon?
  - id: project.directories
    intent: List a project's known directories
    question: Which local directories does a project know about?
  phrasing_ops: 5
  slug: altimate-ai-project-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Project copy management routes.
  name: Altimate AI Project Copy API
  phrasing_intents:
  - id: experimental.projectCopy.generateName
    intent: Suggest a name for a copied project
    question: Can I get a short name suggestion for a copy of my project?
  - id: v2.projectCopy.create
    intent: Copy a project to a directory
    question: How do I copy a project into a directory?
  - id: v2.projectCopy.remove
    intent: Remove a copied project
    question: How do I delete a copied project?
  - id: v2.projectCopy.refresh
    intent: Refresh a copied project
    question: How do I refresh a copied project?
  phrasing_ops: 4
  slug: altimate-ai-projectcopy-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi provider routes.
  name: Altimate AI Provider API
  phrasing_intents:
  - id: provider.list
    intent: List AI providers
    question: Which AI providers are available to connect?
  - id: provider.auth
    intent: List auth methods for providers
    question: What authentication methods does each AI provider support?
  - id: provider.oauth.authorize
    intent: Start OAuth for a provider
    question: How do I begin connecting an AI provider with OAuth?
  - id: provider.oauth.callback
    intent: Complete OAuth for a provider
    question: What happens after I authorize a provider in the OAuth flow?
  phrasing_ops: 4
  slug: altimate-ai-provider-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental provider routes.
  name: Altimate AI Providers API
  phrasing_intents:
  - id: v2.provider.list
    intent: List active AI providers
    question: Which AI providers are available to my clients?
  - id: v2.provider.get
    intent: Get an AI provider's settings
    question: What endpoint and availability does a specific provider have?
  phrasing_ops: 2
  slug: altimate-ai-providers-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: PTY websocket route.
  name: Altimate AI Pty API
  phrasing_intents:
  - id: pty.shells
    intent: List available shells
    question: Which shell commands can I run in a new session?
  - id: pty.list
    intent: List active PTY sessions
    question: Which pseudo-terminal sessions are running right now?
  - id: pty.create
    intent: Create a PTY session
    question: How do I start a new pseudo-terminal session to run shell commands?
  - id: pty.get
    intent: Get a PTY session
    question: What is the status and exit code of a specific PTY session?
  - id: pty.update
    intent: Update a PTY session
    question: Can I rename a running PTY session or resize its viewport?
  - id: pty.remove
    intent: Terminate a PTY session
    question: How do I kill and remove a pseudo-terminal session?
  - id: pty.connectToken
    intent: Create a PTY WebSocket connection ticket
    question: How do I get a short-lived ticket to open a WebSocket to a PTY session?
  - id: v2.pty.list
    intent: List PTY sessions for a location
    question: Can I list PTY sessions for a specific location, including ones that have exited?
  phrasing_ops: 15
  slug: altimate-ai-pty-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Question routes.
  name: Altimate AI Question API
  phrasing_intents:
  - id: question.list
    intent: List pending question requests
    question: Which questions are waiting for answers across my sessions?
  - id: question.reply
    intent: Answer a pending question request
    question: How do I answer the questions an AI assistant sent me?
  - id: question.reject
    intent: Reject a pending question request
    question: Can I decline a question request from the AI assistant?
  phrasing_ops: 3
  slug: altimate-ai-question-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Location-scoped project references.
  name: Altimate AI Reference API
  phrasing_intents:
  - id: v2.reference.list
    intent: List reference data for a location
    question: What reference data is available in a given location?
  phrasing_ops: 1
  slug: altimate-ai-reference-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi session routes.
  name: Altimate AI Session API
  phrasing_intents:
  - id: session.list
    intent: List OpenCode sessions
    question: Which AI sessions have I worked on recently?
  - id: session.create
    intent: Create an AI session
    question: How do I start a new session with an AI agent?
  - id: session.status
    intent: Get the status of all sessions
    question: Which of my sessions are active, idle or completed?
  - id: session.get
    intent: Get an OpenCode session
    question: What are the details of one specific session?
  - id: session.delete
    intent: Delete an OpenCode session
    question: How do I permanently delete a session and its messages?
  - id: session.update
    intent: Update an OpenCode session
    question: Can I rename a session or change its metadata?
  - id: session.children
    intent: List child sessions
    question: Which sessions were forked from a parent session?
  - id: session.todo
    intent: Get a session's todo list
    question: What tasks and action items are in a session?
  phrasing_ops: 27
  slug: altimate-ai-session-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental session question routes.
  name: Altimate AI session questions API
  phrasing_intents:
  - id: v2.question.request.list
    intent: List pending question requests
    question: Which question requests are still pending for a location?
  - id: v2.session.question.list
    intent: List a session's pending questions
    question: What questions are pending for a session?
  - id: v2.session.question.reply
    intent: Answer a pending question request
    question: How do I answer a pending question request in a session?
  - id: v2.session.question.reject
    intent: Reject a pending question request
    question: How do I reject a pending question request?
  phrasing_ops: 4
  slug: altimate-ai-session-questions-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental session routes.
  name: Altimate AI Sessions API
  phrasing_intents:
  - id: v2.session.list
    intent: List chat sessions
    question: Which chat sessions have I worked on in a project?
  - id: v2.session.create
    intent: Create a chat session
    question: How do I start a new chat session with an agent?
  - id: v2.session.get
    intent: Get a chat session
    question: What are the details of one chat session?
  - id: v2.session.prompt
    intent: Send a message to a session
    question: How do I send a message to an existing chat session?
  - id: v2.session.compact
    intent: Compact a chat session
    question: How do I shrink a long chat session?
  - id: v2.session.wait
    intent: Wait for a session to finish
    question: How do I wait until a session's agent loop is idle?
  - id: v2.session.context
    intent: Get a session's active context
    question: What messages are in a session's active context?
  phrasing_ops: 7
  slug: altimate-ai-sessions-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi TUI routes.
  name: Altimate AI Tui API
  phrasing_intents:
  - id: tui.appendPrompt
    intent: Append a prompt to the TUI
    question: How do I add a new line to the prompt in the TUI?
  - id: tui.openHelp
    intent: Open the TUI help dialog
    question: Where can a user find help in the TUI?
  - id: tui.openSessions
    intent: Open the TUI sessions dialog
    question: How do I see my TUI session history?
  - id: tui.openThemes
    intent: Open the TUI themes dialog
    question: How do I change the theme in the TUI?
  - id: tui.openModels
    intent: Open the TUI models dialog
    question: How do I choose which model the TUI uses?
  - id: tui.submitPrompt
    intent: Submit the TUI prompt
    question: How do I send the prompt I typed in the TUI?
  - id: tui.clearPrompt
    intent: Clear the TUI prompt
    question: How do I clear everything I typed in the TUI prompt?
  - id: tui.executeCommand
    intent: Execute a TUI command
    question: How do I run a command in the TUI?
  phrasing_ops: 13
  slug: altimate-ai-tui-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: Experimental HttpApi workspace routes.
  name: Altimate AI Workspace API
  phrasing_intents:
  - id: experimental.workspace.adapter.list
    intent: List workspace adapters
    question: Which adapters are available for my project's workspaces?
  - id: experimental.workspace.list
    intent: List workspaces
    question: What workspaces exist in my project?
  - id: experimental.workspace.create
    intent: Create a workspace
    question: How do I create a new workspace for my project?
  - id: experimental.workspace.syncList
    intent: Register missing workspaces from adapters
    question: How do I register workspaces that my adapters found but aren't in the project?
  - id: experimental.workspace.status
    intent: Check workspace connection status
    question: Are my workspaces connected?
  - id: experimental.workspace.remove
    intent: Remove a workspace
    question: How do I remove a workspace?
  - id: experimental.workspace.warp
    intent: Move a session into a workspace
    question: How do I move a session's changes into a workspace?
  phrasing_ops: 7
  slug: altimate-ai-workspace-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Chat Completions API from Altimate AI, for chat completions.
  name: Altimate AI Chat Completions API
  phrasing_intents:
  - id: create_chat_completion_agents_v1_chat_completions_post
    intent: Get an AI chat completion
    question: How do I send a chat message to an AI agent and get a reply?
  phrasing_ops: 1
  slug: altimate-ai-chat-completions-api
- baseURL: https://api.myaltimate.com
  baseurl_source: declared
  description: The Datastore API from Altimate AI, for datastore.
  name: Altimate AI Datastore API
  phrasing_intents:
  - id: get_data_stores_data_stores__get
    intent: List data stores
    question: Which data stores are configured in my Altimate AI account?
  - id: create_data_store_data_stores__post
    intent: Create a data store
    question: How do I add a new data store connection to my account?
  - id: get_data_store_data_stores__data_store_id__get
    intent: Get a data store
    question: What type and connection info does one data store have?
  - id: update_data_store_data_stores__data_store_id__put
    intent: Replace a data store's definition
    question: How do I overwrite a data store's full definition?
  - id: edit_data_store_data_stores__data_store_id__patch
    intent: Edit a data store's credentials
    question: How do I rotate the password on a Snowflake or Tableau data store?
  - id: delete_data_store_data_stores__data_store_id__delete
    intent: Delete a data store
    question: How do I remove a data store connection?
  - id: get_data_store_types_data_stores_types__get
    intent: List data store types
    question: What data store types can I create?
  - id: validate_data_store_data_stores__data_store_id__validate_get
    intent: Validate a data store connection
    question: Is my data store connection valid?
  phrasing_ops: 13
  slug: altimate-ai-datastore-api
artifact_total: 573
asyncapis:
- description: ''
  name: Altimate Ai Webhooks
  slug: altimate-ai-webhooks
collections:
- collection_type: open
  name: Fast ACCOUNT_COSTS API
  slug: open-altimate-ai-account-costs-api
- collection_type: open
  name: Fast ACCOUNT_COSTS ade-bench API
  slug: open-altimate-ai-ade-bench-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AGENTS API
  slug: open-altimate-ai-agents-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AI_PLAYGROUND API
  slug: open-altimate-ai-ai-playground-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AI_SERVICES API
  slug: open-altimate-ai-ai-services-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AI_STUDIO API
  slug: open-altimate-ai-ai-studio-api
- collection_type: open
  name: Fast ACCOUNT_COSTS ALERTS_V1 API
  slug: open-altimate-ai-alerts-v1-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AUDIT_TRAIL API
  slug: open-altimate-ai-audit-trail-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AUTH API
  slug: open-altimate-ai-auth-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Auth Health API
  slug: open-altimate-ai-auth-health-api
- collection_type: open
  name: Fast ACCOUNT_COSTS AZURE_DATABRICKS_CONNECTIONS API
  slug: open-altimate-ai-azure-databricks-connections-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Business Intelligence API
  slug: open-altimate-ai-business-intelligence-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Chat API
  slug: open-altimate-ai-chat-api
- collection_type: open
  name: Fast ACCOUNT_COSTS clickhouse-rbac API
  slug: open-altimate-ai-clickhouse-rbac-api
- collection_type: open
  name: Fast ACCOUNT_COSTS COACH API
  slug: open-altimate-ai-coach-api
- collection_type: open
  name: Fast ACCOUNT_COSTS COMPANY API
  slug: open-altimate-ai-company-api
- collection_type: open
  name: Fast ACCOUNT_COSTS COMPUTE_POOLS API
  slug: open-altimate-ai-compute-pools-api
- collection_type: open
  name: Fast ACCOUNT_COSTS connections API
  slug: open-altimate-ai-connections-api
- collection_type: open
  name: Fast ACCOUNT_COSTS CONTRACT API
  slug: open-altimate-ai-contract-api
- collection_type: open
  name: Fast ACCOUNT_COSTS CONTRACTS_DASHBOARDS API
  slug: open-altimate-ai-contracts-dashboards-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Copilot API
  slug: open-altimate-ai-copilot-api
- collection_type: open
  name: Fast ACCOUNT_COSTS CREDITS_USAGE API
  slug: open-altimate-ai-credits-usage-api
- collection_type: open
  name: Fast ACCOUNT_COSTS CUSTOM_TAGS API
  slug: open-altimate-ai-custom-tags-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Dashboards API
  slug: open-altimate-ai-dashboards-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DATA_AVAILABILITY API
  slug: open-altimate-ai-data-availability-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DATA_STORE API
  slug: open-altimate-ai-data-store-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Access Rules API
  slug: open-altimate-ai-databricks-access-rules-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks AI/ML Services API
  slug: open-altimate-ai-databricks-ai-ml-services-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks AI Studio API
  slug: open-altimate-ai-databricks-ai-studio-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DATABRICKS API
  slug: open-altimate-ai-databricks-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Clusters API
  slug: open-altimate-ai-databricks-clusters-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Connections API
  slug: open-altimate-ai-databricks-connections-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Cost API
  slug: open-altimate-ai-databricks-cost-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Insights API
  slug: open-altimate-ai-databricks-insights-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Jobs API
  slug: open-altimate-ai-databricks-jobs-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Opportunities API
  slug: open-altimate-ai-databricks-opportunities-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Queries API
  slug: open-altimate-ai-databricks-queries-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Savings API
  slug: open-altimate-ai-databricks-savings-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Spark API
  slug: open-altimate-ai-databricks-spark-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Users API
  slug: open-altimate-ai-databricks-users-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Databricks Warehouses API
  slug: open-altimate-ai-databricks-warehouses-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Datamate Integrations API
  slug: open-altimate-ai-datamate-integrations-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Datamates API
  slug: open-altimate-ai-datamates-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT API
  slug: open-altimate-ai-dbt-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_CLOUD API
  slug: open-altimate-ai-dbt-cloud-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_CONFIG API
  slug: open-altimate-ai-dbt-config-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_DOCS_SHARE API
  slug: open-altimate-ai-dbt-docs-share-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_HEALTH_CHECKS API
  slug: open-altimate-ai-dbt-health-checks-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_MODELS API
  slug: open-altimate-ai-dbt-models-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_V2 API
  slug: open-altimate-ai-dbt-v2-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_V3 API
  slug: open-altimate-ai-dbt-v3-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DBT_V4 API
  slug: open-altimate-ai-dbt-v4-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DEBUG_SQL API
  slug: open-altimate-ai-debug-sql-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DEFINITIONS API
  slug: open-altimate-ai-definitions-api
- collection_type: open
  name: Fast ACCOUNT_COSTS DEMO API
  slug: open-altimate-ai-demo-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Embeddings API
  slug: open-altimate-ai-embeddings-api
- collection_type: open
  name: Fast ACCOUNT_COSTS ENTITY_DETECTION API
  slug: open-altimate-ai-entity-detection-api
- collection_type: open
  name: Fast ACCOUNT_COSTS EVALS API
  slug: open-altimate-ai-evals-api
- collection_type: open
  name: Fast ACCOUNT_COSTS EVENTS API
  slug: open-altimate-ai-events-api
- collection_type: open
  name: Fast ACCOUNT_COSTS EXPERIMENTATION API
  slug: open-altimate-ai-experimentation-api
- collection_type: open
  name: Fast ACCOUNT_COSTS EXTERNAL API
  slug: open-altimate-ai-external-api
- collection_type: open
  name: Fast ACCOUNT_COSTS FEEDBACKS API
  slug: open-altimate-ai-feedbacks-api
- collection_type: open
  name: Fast ACCOUNT_COSTS GLOBAL_CONFIG API
  slug: open-altimate-ai-global-config-api
- collection_type: open
  name: Fast ACCOUNT_COSTS GOVERNANCE API
  slug: open-altimate-ai-governance-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Health API
  slug: open-altimate-ai-health-api
- collection_type: open
  name: Fast ACCOUNT_COSTS IMPERSONATE API
  slug: open-altimate-ai-impersonate-api
- collection_type: open
  name: Fast ACCOUNT_COSTS INGESTION API
  slug: open-altimate-ai-ingestion-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Knowledge Bases API
  slug: open-altimate-ai-knowledge-bases-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Knowledge Bases V2 API
  slug: open-altimate-ai-knowledge-bases-v2-api
- collection_type: open
  name: Fast ACCOUNT_COSTS langfuse API
  slug: open-altimate-ai-langfuse-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Lineage API
  slug: open-altimate-ai-lineage-api
- collection_type: open
  name: Fast ACCOUNT_COSTS MASK API
  slug: open-altimate-ai-mask-api
- collection_type: open
  name: Fast ACCOUNT_COSTS MEMORY API
  slug: open-altimate-ai-memory-api
- collection_type: open
  name: Fast ACCOUNT_COSTS METABASE API
  slug: open-altimate-ai-metabase-api
- collection_type: open
  name: Fast ACCOUNT_COSTS METRICS API
  slug: open-altimate-ai-metrics-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Models API
  slug: open-altimate-ai-models-api
- collection_type: open
  name: Fast ACCOUNT_COSTS NEWSLETTER API
  slug: open-altimate-ai-newsletter-api
- collection_type: open
  name: Fast ACCOUNT_COSTS NOTEBOOK API
  slug: open-altimate-ai-notebook-api
- collection_type: open
  name: Fast ACCOUNT_COSTS NOTIFICATION API
  slug: open-altimate-ai-notification-api
- collection_type: open
  name: Fast ACCOUNT_COSTS OPPORTUNITIES API
  slug: open-altimate-ai-opportunities-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PAYMENT API
  slug: open-altimate-ai-payment-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PERMISSION API
  slug: open-altimate-ai-permission-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PREDICTION API
  slug: open-altimate-ai-prediction-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PRESET API
  slug: open-altimate-ai-preset-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PROJECT_GOVERNANCE API
  slug: open-altimate-ai-project-governance-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PROMPT_ENHANCER API
  slug: open-altimate-ai-prompt-enhancer-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PROMPT_LIBRARY API
  slug: open-altimate-ai-prompt-library-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Public Knowledge Bases API
  slug: open-altimate-ai-public-knowledge-bases-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PUBLIC_PROMPT_LIBRARY API
  slug: open-altimate-ai-public-prompt-library-api
- collection_type: open
  name: Fast ACCOUNT_COSTS PUBLIC_SNIPPETS API
  slug: open-altimate-ai-public-snippets-api
- collection_type: open
  name: Fast ACCOUNT_COSTS QUERIES API
  slug: open-altimate-ai-queries-api
- collection_type: open
  name: Fast ACCOUNT_COSTS QUERIES_V2 API
  slug: open-altimate-ai-queries-v2-api
- collection_type: open
  name: Fast ACCOUNT_COSTS QUERY_BOOKMARK API
  slug: open-altimate-ai-query-bookmark-api
- collection_type: open
  name: Fast ACCOUNT_COSTS RECOMMENDATIONS API
  slug: open-altimate-ai-recommendations-api
- collection_type: open
  name: Fast ACCOUNT_COSTS REFERRAL API
  slug: open-altimate-ai-referral-api
- collection_type: open
  name: Fast ACCOUNT_COSTS REGISTRY API
  slug: open-altimate-ai-registry-api
- collection_type: open
  name: Fast ACCOUNT_COSTS RESOURCES API
  slug: open-altimate-ai-resources-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SCHEDULER API
  slug: open-altimate-ai-scheduler-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SCHEDULES API
  slug: open-altimate-ai-schedules-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SDK API
  slug: open-altimate-ai-sdk-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Semantic Metrics API
  slug: open-altimate-ai-semantic-metrics-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SHARE API
  slug: open-altimate-ai-share-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SMART_CONTRACTS API
  slug: open-altimate-ai-smart-contracts-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SSO Group Mappings API
  slug: open-altimate-ai-sso-group-mappings-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SUBSCRIPTIONS API
  slug: open-altimate-ai-subscriptions-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SUMMARY API
  slug: open-altimate-ai-summary-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SUMMARY_V2 API
  slug: open-altimate-ai-summary-v2-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SUPERTOKENS API
  slug: open-altimate-ai-supertokens-api
- collection_type: open
  name: Fast ACCOUNT_COSTS SYNC API
  slug: open-altimate-ai-sync-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Tableau API
  slug: open-altimate-ai-tableau-api
- collection_type: open
  name: Fast ACCOUNT_COSTS TABLES API
  slug: open-altimate-ai-tables-api
- collection_type: open
  name: Fast ACCOUNT_COSTS TEAMS API
  slug: open-altimate-ai-teams-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Test Email API
  slug: open-altimate-ai-test-email-api
- collection_type: open
  name: Fast ACCOUNT_COSTS USER API
  slug: open-altimate-ai-user-api
- collection_type: open
  name: Fast ACCOUNT_COSTS USER_GROUP API
  slug: open-altimate-ai-user-group-api
- collection_type: open
  name: Fast ACCOUNT_COSTS user-group-rules API
  slug: open-altimate-ai-user-group-rules-api
- collection_type: open
  name: Fast ACCOUNT_COSTS Users API
  slug: open-altimate-ai-users-api
- collection_type: open
  name: Fast ACCOUNT_COSTS VIOLATIONS API
  slug: open-altimate-ai-violations-api
- collection_type: open
  name: Fast ACCOUNT_COSTS WAREHOUSE API
  slug: open-altimate-ai-warehouse-api
- collection_type: open
  name: Fast ACCOUNT_COSTS WAREHOUSE_SCHEDULE API
  slug: open-altimate-ai-warehouse-schedule-api
- collection_type: open
  name: Fast ACCOUNT_COSTS WORKFLOW_AGENT API
  slug: open-altimate-ai-workflow-agent-api
- collection_type: open
  name: Fast ACCOUNT_COSTS WORKFLOW_DASHBOARD API
  slug: open-altimate-ai-workflow-dashboard-api
- collection_type: open
  name: Fast ACCOUNT_COSTS WORKLOAD API
  slug: open-altimate-ai-workload-api
common:
- group: design
  href: https://artifacts.apis.io/altimate-ai/asyncapi/altimate-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/altimate-ai-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/altimate-ai/finops/altimate-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/altimate-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/rules/altimate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/altimate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/json-ld/altimate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altimate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/altimate-ai/vocabulary/altimate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altimate-ai-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/hosts/altimate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altimate-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/altimate-ai/integrations/altimate-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/altimate-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/vendors/altimate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altimate-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://altimate.ai/security
- group: company
  title: ''
  type: BlogRSS
  url: https://altimate.ai/blog.rss.xml
- group: operate
  href: https://artifacts.apis.io/altimate-ai/rate-limits/altimate-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/altimate-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/altimate-ai/plans/altimate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altimate-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/capabilities/altimate-ai-capability-edges.yml
  title: Altimate AI Business Capability Map
  type: CapabilityMap
  url: capabilities/altimate-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/overlays/altimate-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altimate-ai-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.altimate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.altimate.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.myaltimate.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.altimate.ai/datamates/setup/configuration/
- group: operate
  title: ''
  type: Support
  url: https://www.altimate.ai/support
- group: company
  title: ''
  type: Blog
  url: https://altimate.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AltimateAI
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/AltimateAI/altimate-code
- group: commercial
  title: ''
  type: Pricing
  url: https://altimate.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.myaltimate.com/register
- group: start
  title: ''
  type: Login
  url: https://app.myaltimate.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altimate.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altimate.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://altimate.ai/
- group: auth
  href: https://artifacts.apis.io/altimate-ai/authentication/altimate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altimate-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/altimate-ai/agentic-access/altimate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altimate-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/altimate-ai/security/altimate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altimate-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/errors/altimate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altimate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/conventions/altimate-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altimate-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/lifecycle/altimate-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altimate-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/conformance/altimate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altimate-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/altimate-ai/data-model/altimate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altimate-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/altimate-ai/well-known/altimate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altimate-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/altimate-ai/llms/altimate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altimate-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/altimate-ai/packages/altimate-ai-packages.yml
  title: ''
  type: Packages
  url: packages/altimate-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/altimate-ai/packages/altimate-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/altimate-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/altimate-ai/cli/altimate-ai-cli.yml
  title: ''
  type: CLI
  url: cli/altimate-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/altimate-ai/mcp/altimate-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altimate-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/altimate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/altimate-ai/security/altimate-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altimate-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/altimate-ai/security/altimate-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/altimate-ai-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/altimate-ai/changelog/altimate-ai-changelog.yml
  title: Altimate changelog (altimate-code / datapilot-cli)
  type: ChangeLog
  url: changelog/altimate-ai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/altimate-ai/terms/altimate-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altimate-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/privacy/altimate-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altimate-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/compliance/altimate-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altimate-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/altimate-ai/eligibility/altimate-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altimate-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/altimate-ai/data-license/altimate-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altimate-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/data-engineering-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/altimate-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/claude-consensus
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/altimate-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/altimate-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/altimate-open-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/altimate-opencode-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altimateai/vscode-dbt-power-user
created: '2026-07-17'
description: Altimate AI is an agentic data engineering platform that gives data teams AI "Datamates" — trustworthy agents that build data pipelines, migrate workloads, manage infrastructure, optimize warehouse cost, and enforce data governance across dbt, Snowflake, Databricks, Airflow and more. It is delivered through an MCP engine and IDE/agent integrations (Cursor, Claude Code, VS Code, GitHub Copilot, Windsurf, Gemini CLI), an open-source terminal harness (altimate-code), the DataPilot CLI, and the Power User for dbt extension. The platform is tech-stack agnostic, token-efficient, and open source, and exposes a large REST API at api.myaltimate.com covering queries, lineage, data contracts, governance, cost, and AI studio surfaces. SOC 2 Type II audited.
finops:
- has_sources: true
  method: derived
  name: Altimate AI Finops
  primary_unit: seat
  service_category: ''
  slug: altimate-ai-finops
  template: false
image: https://altimate.ai/og/altimate-home.jpg
json_schemas:
- name: AccessRuleOptionsResponse
  property_count: 3
  slug: altimate-ai-access-rule-options-response
- name: ActiveContractsResponse
  property_count: 1
  slug: altimate-ai-active-contracts-response
- name: AddEmailDomainRequest
  property_count: 1
  slug: altimate-ai-add-email-domain-request
- name: AddMemoryRequest
  property_count: 2
  slug: altimate-ai-add-memory-request
- name: AddPreconfiguredNotebookRequest
  property_count: 4
  slug: altimate-ai-add-preconfigured-notebook-request
- name: AddQueryTagRequest
  property_count: 1
  slug: altimate-ai-add-query-tag-request
- name: AddUpdateNotebookRequest
  property_count: 5
  slug: altimate-ai-add-update-notebook-request
- name: AIServiceBreakdownResponse
  property_count: 7
  slug: altimate-ai-aiservice-breakdown-response
- name: AIServiceGraphResponse
  property_count: 6
  slug: altimate-ai-aiservice-graph-response
- name: AIServiceUsageResponse
  property_count: 4
  slug: altimate-ai-aiservice-usage-response
- name: AllNotebookResponse
  property_count: 9
  slug: altimate-ai-all-notebook-response
- name: AllPlansResponse
  property_count: 5
  slug: altimate-ai-all-plans-response
- name: AllPreconfiguredNotebookResponse
  property_count: 7
  slug: altimate-ai-all-preconfigured-notebook-response
- name: AnalyticsHistoryResponse
  property_count: 9
  slug: altimate-ai-analytics-history-response
- name: ContractFetchResponse
  property_count: 13
  slug: altimate-ai-app-schemas-contracts-contract-fetch-response
- name: PlansResponse
  property_count: 7
  slug: altimate-ai-app-schemas-credits-plans-response
- name: OversizedClustersResponse
  property_count: 4
  slug: altimate-ai-app-schemas-databricks-opportunities-oversized-clusters-response
- name: ServerlessCandidatesResponse
  property_count: 3
  slug: altimate-ai-app-schemas-databricks-opportunities-serverless-candidates-response
- name: QuerySqlLineageResponse
  property_count: 5
  slug: altimate-ai-app-schemas-databricks-query-query-sql-lineage-response
- name: AssistedSavingsResponse
  property_count: 4
  slug: altimate-ai-app-schemas-databricks-savings-assisted-savings-response
- name: AuditTrailBatchPayload
  property_count: 1
  slug: altimate-ai-audit-trail-batch-payload
- name: AutoTuneHistoryResponse
  property_count: 5
  slug: altimate-ai-auto-tune-history-response
- name: AutoTuneStatusResponse
  property_count: 14
  slug: altimate-ai-auto-tune-status-response
- name: AutonomousSavingsResponse
  property_count: 2
  slug: altimate-ai-autonomous-savings-response
- name: BIDashboardItem
  property_count: 25
  slug: altimate-ai-bidashboard-item
- name: BIUserReportItem
  property_count: 12
  slug: altimate-ai-biuser-report-item
- name: Body_upload_to_existing_kb_knowledge_bases_v2__kb_id__upload_post
  property_count: 3
  slug: altimate-ai-body-upload-to-existing-kb-knowledge-bases-v2-kb-id-upload-post
- name: Body_upload_with_kb_creation_knowledge_bases_v2_upload_post
  property_count: 7
  slug: altimate-ai-body-upload-with-kb-creation-knowledge-bases-v2-upload-post
- name: BulkDocsPropCreditRequest
  property_count: 2
  slug: altimate-ai-bulk-docs-prop-credit-request
- name: CacheOverviewResponse
  property_count: 5
  slug: altimate-ai-cache-overview-response
- name: ChatRequest
  property_count: 17
  slug: altimate-ai-chat-request
- name: CloudCostProjectionRow
  property_count: 4
  slug: altimate-ai-cloud-cost-projection-row
- name: ClusterAutoTuneToggleRequest
  property_count: 2
  slug: altimate-ai-cluster-auto-tune-toggle-request
- name: ClusterCostResponse
  property_count: 7
  slug: altimate-ai-cluster-cost-response
- name: ClusterDetail
  property_count: 20
  slug: altimate-ai-cluster-detail
- name: ClustersCostTrendsResponse
  property_count: 5
  slug: altimate-ai-clusters-cost-trends-response
- name: CompanyCreateIn
  property_count: 3
  slug: altimate-ai-company-create-in
- name: CompanyIndexResponse
  property_count: 6
  slug: altimate-ai-company-index-response
- name: CompanyRegister
  property_count: 10
  slug: altimate-ai-company-register
- name: ComputeEfficiencyResponse
  property_count: 8
  slug: altimate-ai-compute-efficiency-response
- name: ComputePoolMetadataWithCost
  property_count: 21
  slug: altimate-ai-compute-pool-metadata-with-cost
- name: ComputePoolOverview
  property_count: 4
  slug: altimate-ai-compute-pool-overview
- name: ComputePoolsDailyGraphPoint
  property_count: 2
  slug: altimate-ai-compute-pools-daily-graph-point
- name: ComputePoolsSummary
  property_count: 4
  slug: altimate-ai-compute-pools-summary
- name: ConfirmTrainingDocRequest
  property_count: 5
  slug: altimate-ai-confirm-training-doc-request
- name: ConnectedColumnsRequest
  property_count: 5
  slug: altimate-ai-connected-columns-request
- name: ConnectionCreate
  property_count: 3
  slug: altimate-ai-connection-create
- name: ConnectionInDB
  property_count: 9
  slug: altimate-ai-connection-in-db
- name: ConnectionTest
  property_count: 3
  slug: altimate-ai-connection-test
- name: ConnectionUpdate
  property_count: 3
  slug: altimate-ai-connection-update
- name: ContractCreationRequest
  property_count: 5
  slug: altimate-ai-contract-creation-request
- name: ContractCreationResponse
  property_count: 6
  slug: altimate-ai-contract-creation-response
- name: ContractDetailResponse
  property_count: 22
  slug: altimate-ai-contract-detail-response
- name: ContractValidationResponse
  property_count: 6
  slug: altimate-ai-contract-validation-response
- name: ContractsSummary
  property_count: 4
  slug: altimate-ai-contracts-summary
- name: ConversationListResponse
  property_count: 5
  slug: altimate-ai-conversation-list-response
- name: ConversationTraceResponse
  property_count: 6
  slug: altimate-ai-conversation-trace-response
- name: CostAttributionResponse
  property_count: 2
  slug: altimate-ai-cost-attribution-response
- name: CostComparisonResponse
  property_count: 7
  slug: altimate-ai-cost-comparison-response
- name: CostOverviewResponse
  property_count: 11
  slug: altimate-ai-cost-overview-response
- name: CostTotalEstimateResponse
  property_count: 5
  slug: altimate-ai-cost-total-estimate-response
- name: CreateDatamateRequest
  property_count: 7
  slug: altimate-ai-create-datamate-request
- name: CreateEnterprisePlanRequest
  property_count: 5
  slug: altimate-ai-create-enterprise-plan-request
- name: CreatePresetRequest
  property_count: 4
  slug: altimate-ai-create-preset-request
- name: CreatePresetResponse
  property_count: 1
  slug: altimate-ai-create-preset-response
- name: CustomDatamateIntegrationModel
  property_count: 8
  slug: altimate-ai-custom-datamate-integration-model
- name: CustomTagAssociationCreate
  property_count: 2
  slug: altimate-ai-custom-tag-association-create
- name: CustomTagCreate
  property_count: 4
  slug: altimate-ai-custom-tag-create
- name: CustomTagResponse
  property_count: 9
  slug: altimate-ai-custom-tag-response
- name: CustomTagUpdate
  property_count: 4
  slug: altimate-ai-custom-tag-update
- name: DailyCostPoint
  property_count: 2
  slug: altimate-ai-daily-cost-point
- name: DashboardAsset
  property_count: 11
  slug: altimate-ai-dashboard-asset
- name: DatabricksConnectionCreateOAuthM2M
  property_count: 27
  slug: altimate-ai-databricks-connection-create-oauth-m2-m
- name: DatabricksConnectionCreatePAT
  property_count: 25
  slug: altimate-ai-databricks-connection-create-pat
- name: DatabricksConnectionResponse
  property_count: 34
  slug: altimate-ai-databricks-connection-response
- name: DatabricksConnectionTestRequestOAuthM2M
  property_count: 10
  slug: altimate-ai-databricks-connection-test-request-oauth-m2-m
- name: DatabricksConnectionUpdateOAuthM2M
  property_count: 27
  slug: altimate-ai-databricks-connection-update-oauth-m2-m
- name: DatabricksConnectionUpdatePAT
  property_count: 25
  slug: altimate-ai-databricks-connection-update-pat
- name: DatabricksOverviewResponse
  property_count: 1
  slug: altimate-ai-databricks-overview-response
- name: DatabricksServicePrincipalConfig
  property_count: 2
  slug: altimate-ai-databricks-service-principal-config
- name: DatabricksTaskRunGraphPoint
  property_count: 5
  slug: altimate-ai-databricks-task-run-graph-point
- name: DatamateIntegrationResponse
  property_count: 14
  slug: altimate-ai-datamate-integration-response
- name: DatamateSharesRequest
  property_count: 3
  slug: altimate-ai-datamate-shares-request
- name: DatamateSharesResponse
  property_count: 4
  slug: altimate-ai-datamate-shares-response
- name: DbtCloudConnectionCreateRequest
  property_count: 7
  slug: altimate-ai-dbt-cloud-connection-create-request
- name: DbtCloudConnectionResponse
  property_count: 11
  slug: altimate-ai-dbt-cloud-connection-response
- name: DbtCloudEnvironmentResponse
  property_count: 10
  slug: altimate-ai-dbt-cloud-environment-response
- name: DbtCloudProjectResponse
  property_count: 8
  slug: altimate-ai-dbt-cloud-project-response
- name: DbtCloudScheduleResponse
  property_count: 10
  slug: altimate-ai-dbt-cloud-schedule-response
- name: DbtCloudValidationResponse
  property_count: 7
  slug: altimate-ai-dbt-cloud-validation-response
- name: DbtHealthCheckListResponse
  property_count: 4
  slug: altimate-ai-dbt-health-check-list-response
- name: DBTColumnLineageRequest
  property_count: 6
  slug: altimate-ai-dbtcolumn-lineage-request
- name: DBTColumnLineageRequestV2
  property_count: 7
  slug: altimate-ai-dbtcolumn-lineage-request-v2
- name: DBTColumnLineageRequestV3
  property_count: 8
  slug: altimate-ai-dbtcolumn-lineage-request-v3
- name: DBTColumnLineageRequestV4
  property_count: 9
  slug: altimate-ai-dbtcolumn-lineage-request-v4
- name: DBTColumnLineageResponseV4
  property_count: 4
  slug: altimate-ai-dbtcolumn-lineage-response-v4
- name: DBTConfigCheckResponse
  property_count: 3
  slug: altimate-ai-dbtconfig-check-response
- name: DBTConfigChecks
  property_count: 1
  slug: altimate-ai-dbtconfig-checks
- name: DBTConfigFilterResponse
  property_count: 2
  slug: altimate-ai-dbtconfig-filter-response
- name: DBTConfigRequest
  property_count: 4
  slug: altimate-ai-dbtconfig-request
- name: DBTConfigResponse
  property_count: 7
  slug: altimate-ai-dbtconfig-response
- name: DBTDocsGenRequest
  property_count: 7
  slug: altimate-ai-dbtdocs-gen-request
- name: DBTDocsGenRequestV2
  property_count: 8
  slug: altimate-ai-dbtdocs-gen-request-v2
- name: DBTDocsGenResponse
  property_count: 4
  slug: altimate-ai-dbtdocs-gen-response
- name: DBTDocsShareGetAllResponse
  property_count: 13
  slug: altimate-ai-dbtdocs-share-get-all-response
- name: DBTDocsShareGetResponse
  property_count: 4
  slug: altimate-ai-dbtdocs-share-get-response
- name: DBTDocsShareRequest
  property_count: 3
  slug: altimate-ai-dbtdocs-share-request
- name: DBTDocsShareResponse
  property_count: 3
  slug: altimate-ai-dbtdocs-share-response
- name: DBTModelFetchResponse
  property_count: 20
  slug: altimate-ai-dbtmodel-fetch-response
- name: DBTModelFilterResponse
  property_count: 8
  slug: altimate-ai-dbtmodel-filter-response
- name: DBTQueryAnalysisRequest
  property_count: 6
  slug: altimate-ai-dbtquery-analysis-request
- name: DBTQueryFollowUpQuestionsRequest
  property_count: 3
  slug: altimate-ai-dbtquery-follow-up-questions-request
- name: DBTShareQueryItemResponse
  property_count: 10
  slug: altimate-ai-dbtshare-query-item-response
- name: DBTShareQueryRequest
  property_count: 5
  slug: altimate-ai-dbtshare-query-request
- name: DBTSQLLineageRequestV3
  property_count: 4
  slug: altimate-ai-dbtsqllineage-request-v3
- name: DBTTest
  property_count: 6
  slug: altimate-ai-dbttest
- name: DebugSQLFetchResponse
  property_count: 4
  slug: altimate-ai-debug-sqlfetch-response
- name: DeletePresetResponse
  property_count: 1
  slug: altimate-ai-delete-preset-response
- name: DemoSessionResponse
  property_count: 2
  slug: altimate-ai-demo-session-response
- name: DocumentChunksResponse
  property_count: 6
  slug: altimate-ai-document-chunks-response
- name: EditStudioOpportunityRequest
  property_count: 3
  slug: altimate-ai-edit-studio-opportunity-request
- name: EmailDomainAllowlistResponse
  property_count: 1
  slug: altimate-ai-email-domain-allowlist-response
- name: EmbeddingsRequest
  property_count: 5
  slug: altimate-ai-embeddings-request
- name: EmbeddingsResponse
  property_count: 4
  slug: altimate-ai-embeddings-response
- name: EntityAssociation
  property_count: 5
  slug: altimate-ai-entity-association
- name: EntityDetectionRequest
  property_count: 2
  slug: altimate-ai-entity-detection-request
- name: EntityDetectionResponse
  property_count: 2
  slug: altimate-ai-entity-detection-response
- name: EventDetail
  property_count: 4
  slug: altimate-ai-event-detail
- name: ExecutionHistoryResponse
  property_count: 2
  slug: altimate-ai-execution-history-response
- name: ExpensiveQueriesResponse
  property_count: 2
  slug: altimate-ai-expensive-queries-response
- name: ExperimentCreateRequest
  property_count: 8
  slug: altimate-ai-experiment-create-request
- name: ExperimentItem
  property_count: 11
  slug: altimate-ai-experiment-item
- name: ExperimentUpdateRequest
  property_count: 1
  slug: altimate-ai-experiment-update-request
- name: ExportLineageRequest
  property_count: 2
  slug: altimate-ai-export-lineage-request
- name: ExportLineageResponse
  property_count: 8
  slug: altimate-ai-export-lineage-response
- name: FeatureRequestNotificationRequest
  property_count: 1
  slug: altimate-ai-feature-request-notification-request
- name: FeebackAIResponse
  property_count: 5
  slug: altimate-ai-feeback-airesponse
- name: FeedbackRequest
  property_count: 5
  slug: altimate-ai-feedback-request
- name: FullScanQueriesResponse
  property_count: 3
  slug: altimate-ai-full-scan-queries-response
- name: GetAllDatamatesWithStatsResponse
  property_count: 2
  slug: altimate-ai-get-all-datamates-with-stats-response
- name: GetAllPresetResponse
  property_count: 1
  slug: altimate-ai-get-all-preset-response
- name: GetDatamateWithStatsResponse
  property_count: 5
  slug: altimate-ai-get-datamate-with-stats-response
- name: GetMaskDataResponse
  property_count: 1
  slug: altimate-ai-get-mask-data-response
- name: GroupedOpportunityResponse
  property_count: 10
  slug: altimate-ai-grouped-opportunity-response
- name: HighFailureJobsResponse
  property_count: 3
  slug: altimate-ai-high-failure-jobs-response
- name: IdleClustersResponse
  property_count: 3
  slug: altimate-ai-idle-clusters-response
- name: IngestionCompleteRequest
  property_count: 3
  slug: altimate-ai-ingestion-complete-request
- name: IngestionRequest
  property_count: 2
  slug: altimate-ai-ingestion-request
- name: IngestionStateResponse
  property_count: 1
  slug: altimate-ai-ingestion-state-response
- name: IngestionUrlResponse
  property_count: 3
  slug: altimate-ai-ingestion-url-response
- name: JiraTicketRequest
  property_count: 10
  slug: altimate-ai-jira-ticket-request
- name: JobRunSparkUiResponse
  property_count: 8
  slug: altimate-ai-job-run-spark-ui-response
- name: KnowledgeBaseCreateRequest
  property_count: 5
  slug: altimate-ai-knowledge-base-create-request
- name: KnowledgeBaseDetailResponse
  property_count: 28
  slug: altimate-ai-knowledge-base-detail-response
- name: KnowledgeBaseResponse
  property_count: 13
  slug: altimate-ai-knowledge-base-response
- name: KnowledgeBaseUpdateRequest
  property_count: 5
  slug: altimate-ai-knowledge-base-update-request
- name: KnowledgeBaseWithDocumentResponse
  property_count: 10
  slug: altimate-ai-knowledge-base-with-document-response
- name: KnowledgeDocumentUploadResponse
  property_count: 8
  slug: altimate-ai-knowledge-document-upload-response
- name: LangfusePromptsResponse
  property_count: 2
  slug: altimate-ai-langfuse-prompts-response
- name: LangfuseQueriesResponse
  property_count: 5
  slug: altimate-ai-langfuse-queries-response
- name: MaskDataRequest
  property_count: 1
  slug: altimate-ai-mask-data-request
- name: MaskDataResponse
  property_count: 2
  slug: altimate-ai-mask-data-response
- name: MemoryResponse
  property_count: 5
  slug: altimate-ai-memory-response
- name: MetricsFetchResponse
  property_count: 1
  slug: altimate-ai-metrics-fetch-response
- name: Models
  property_count: 2
  slug: altimate-ai-models
- name: NotebookTagResponse
  property_count: 2
  slug: altimate-ai-notebook-tag-response
- name: NotificationRequest
  property_count: 2
  slug: altimate-ai-notification-request
- name: NotificationResponse
  property_count: 1
  slug: altimate-ai-notification-response
- name: Notification
  property_count: 3
  slug: altimate-ai-notification
- name: NotificationTestRequest
  property_count: 8
  slug: altimate-ai-notification-test-request
- name: OneWayFeedbackPostRequest
  property_count: 4
  slug: altimate-ai-one-way-feedback-post-request
- name: OpportunityDetailResponse
  property_count: 29
  slug: altimate-ai-opportunity-detail-response
- name: OrgUsageResponse
  property_count: 3
  slug: altimate-ai-org-usage-response
- name: Page[AlertEventsFetchPageResponse]
  property_count: 5
  slug: altimate-ai-page-alert-events-fetch-page-response
- name: Page[AllNotebookResponse]
  property_count: 5
  slug: altimate-ai-page-all-notebook-response
- name: Page[CompanyIndexResponse]
  property_count: 5
  slug: altimate-ai-page-company-index-response
- name: Page[ComputePoolCostEntry]
  property_count: 5
  slug: altimate-ai-page-compute-pool-cost-entry
- name: Page[ContractListResponse]
  property_count: 5
  slug: altimate-ai-page-contract-list-response
- name: Page[CreditTransactionAggregatedByTask]
  property_count: 5
  slug: altimate-ai-page-credit-transaction-aggregated-by-task
- name: Page[CreditTransactionGroupedByUser]
  property_count: 5
  slug: altimate-ai-page-credit-transaction-grouped-by-user
- name: Page[CreditTransaction]
  property_count: 5
  slug: altimate-ai-page-credit-transaction
- name: Page[CreditTransactionWithUser]
  property_count: 5
  slug: altimate-ai-page-credit-transaction-with-user
- name: Page[CustomDatamateIntegrationModel]
  property_count: 5
  slug: altimate-ai-page-custom-datamate-integration-model
- name: Page[CustomTagResponse]
  property_count: 5
  slug: altimate-ai-page-custom-tag-response
- name: Page[DashboardAccessActivity]
  property_count: 5
  slug: altimate-ai-page-dashboard-access-activity
- name: Page[DashboardRefreshActivity]
  property_count: 5
  slug: altimate-ai-page-dashboard-refresh-activity
- name: Page[DBTConfigResponse]
  property_count: 5
  slug: altimate-ai-page-dbtconfig-response
- name: Page[DBTDocsShareGetAllResponse]
  property_count: 5
  slug: altimate-ai-page-dbtdocs-share-get-all-response
- name: Page[DBTModelPageResponse]
  property_count: 5
  slug: altimate-ai-page-dbtmodel-page-response
- name: Page[DBTShareQueryItem]
  property_count: 5
  slug: altimate-ai-page-dbtshare-query-item
- name: Page[ExperimentItem]
  property_count: 5
  slug: altimate-ai-page-experiment-item
- name: Page[ExportLineageResponse]
  property_count: 5
  slug: altimate-ai-page-export-lineage-response
- name: Page[GovernanceRoleResponse]
  property_count: 5
  slug: altimate-ai-page-governance-role-response
- name: Page[GovernanceUserResponse]
  property_count: 5
  slug: altimate-ai-page-governance-user-response
- name: Page[RoleSummaryResponse]
  property_count: 5
  slug: altimate-ai-page-role-summary-response
- name: Page[SyncHistoryFetchResponse]
  property_count: 5
  slug: altimate-ai-page-sync-history-fetch-response
- name: Page[ValidationEventsFetchPageResponse]
  property_count: 5
  slug: altimate-ai-page-validation-events-fetch-page-response
- name: PatchTenantInfoRequest
  property_count: 68
  slug: altimate-ai-patch-tenant-info-request
- name: PermissionResponse
  property_count: 5
  slug: altimate-ai-permission-response
- name: PlaygroundFeedbackRequest
  property_count: 3
  slug: altimate-ai-playground-feedback-request
- name: PlaygroundReportTestRequest
  property_count: 4
  slug: altimate-ai-playground-report-test-request
- name: PriorityOpportunityResponse
  property_count: 25
  slug: altimate-ai-priority-opportunity-response
- name: ProductTrendsResponse
  property_count: 4
  slug: altimate-ai-product-trends-response
- name: ProjectGovernanceRunChecksRequest
  property_count: 6
  slug: altimate-ai-project-governance-run-checks-request
- name: ProjectIntegrationDetailsResponse
  property_count: 8
  slug: altimate-ai-project-integration-details-response
- name: ProjectIntegrationResponse
  property_count: 9
  slug: altimate-ai-project-integration-response
- name: QueriesResponse
  property_count: 2
  slug: altimate-ai-queries-response
- name: QueryCostTrendsByUserResponse
  property_count: 3
  slug: altimate-ai-query-cost-trends-by-user-response
- name: QueryTimeEstimateRequest
  property_count: 3
  slug: altimate-ai-query-time-estimate-request
- name: QueryTimeEstimateResponse
  property_count: 5
  slug: altimate-ai-query-time-estimate-response
- name: ResourceOpportunitiesResponse
  property_count: 4
  slug: altimate-ai-resource-opportunities-response
- name: RoleAddIn
  property_count: 3
  slug: altimate-ai-role-add-in
- name: RoleEditIn
  property_count: 3
  slug: altimate-ai-role-edit-in
- name: RolePermissionFull
  property_count: 5
  slug: altimate-ai-role-permission-full
- name: RuleCreateRequest
  property_count: 12
  slug: altimate-ai-rule-create-request
- name: RuleRecommendationFeedbackRequest
  property_count: 2
  slug: altimate-ai-rule-recommendation-feedback-request
- name: RuleResponse
  property_count: 25
  slug: altimate-ai-rule-response
- name: RuleUpdateRequest
  property_count: 12
  slug: altimate-ai-rule-update-request
- name: RunListResponse
  property_count: 5
  slug: altimate-ai-run-list-response
- name: RunMetadataResponse
  property_count: 22
  slug: altimate-ai-run-metadata-response
- name: RunResultResponse
  property_count: 15
  slug: altimate-ai-run-result-response
- name: RunResultsResponse
  property_count: 8
  slug: altimate-ai-run-results-response
- name: SavingsOverallEstimateResponse
  property_count: 15
  slug: altimate-ai-savings-overall-estimate-response
- name: SavingsOverallResponse
  property_count: 7
  slug: altimate-ai-savings-overall-response
- name: SavingsTimeseriesResponse
  property_count: 2
  slug: altimate-ai-savings-timeseries-response
- name: SchemaMetadataItem
  property_count: 2
  slug: altimate-ai-schema-metadata-item
- name: SendSlackNotificationRequest
  property_count: 2
  slug: altimate-ai-send-slack-notification-request
- name: SendSlackNotificationResponse
  property_count: 1
  slug: altimate-ai-send-slack-notification-response
- name: ShareLinkCreateRequest
  property_count: 6
  slug: altimate-ai-share-link-create-request
- name: ShareLinkResponse
  property_count: 11
  slug: altimate-ai-share-link-response
- name: SharedSessionResponse
  property_count: 6
  slug: altimate-ai-shared-session-response
- name: SlowQueriesResponse
  property_count: 3
  slug: altimate-ai-slow-queries-response
- name: SnowflakeStageResponse
  property_count: 6
  slug: altimate-ai-snowflake-stage-response
- name: SocialExchangeIn
  property_count: 1
  slug: altimate-ai-social-exchange-in
- name: SocialRegisterIn
  property_count: 9
  slug: altimate-ai-social-register-in
- name: SocialRegisterResponse
  property_count: 4
  slug: altimate-ai-social-register-response
- name: SpillQueriesResponse
  property_count: 3
  slug: altimate-ai-spill-queries-response
- name: SQLLineageResponse
  property_count: 3
  slug: altimate-ai-sqllineage-response
- name: SQLToModelRequest
  property_count: 4
  slug: altimate-ai-sqlto-model-request
- name: SSOUserRegisterIn
  property_count: 2
  slug: altimate-ai-ssouser-register-in
- name: StandardResponse
  property_count: 1
  slug: altimate-ai-standard-response
- name: StaticQueryAnalysisRequest
  property_count: 2
  slug: altimate-ai-static-query-analysis-request
- name: StaticQueryAnalysisResponse
  property_count: 6
  slug: altimate-ai-static-query-analysis-response
- name: SubmitStudioOpportunityRequest
  property_count: 4
  slug: altimate-ai-submit-studio-opportunity-request
- name: SubmitTrainingDocRequest
  property_count: 2
  slug: altimate-ai-submit-training-doc-request
- name: TableAsset
  property_count: 11
  slug: altimate-ai-table-asset
- name: TableMetadataRequest
  property_count: 2
  slug: altimate-ai-table-metadata-request
- name: TableNodeResponse
  property_count: 12
  slug: altimate-ai-table-node-response
- name: TableSchemaResponse
  property_count: 4
  slug: altimate-ai-table-schema-response
- name: TableauProject
  property_count: 6
  slug: altimate-ai-tableau-project
- name: TableauProjectsRequest
  property_count: 6
  slug: altimate-ai-tableau-projects-request
- name: TaskProgressResponse
  property_count: 7
  slug: altimate-ai-task-progress-response
- name: TemplateResponse
  property_count: 4
  slug: altimate-ai-template-response
- name: TermGenerationFeedbackRequest
  property_count: 3
  slug: altimate-ai-term-generation-feedback-request
- name: ToggleAutoTuneRequest
  property_count: 3
  slug: altimate-ai-toggle-auto-tune-request
- name: ToggleAutoTuneResponse
  property_count: 6
  slug: altimate-ai-toggle-auto-tune-response
- name: TokenUsageResponse
  property_count: 18
  slug: altimate-ai-token-usage-response
- name: TrackedAssistedSavingsResponse
  property_count: 4
  slug: altimate-ai-tracked-assisted-savings-response
- name: TrialListResponse
  property_count: 3
  slug: altimate-ai-trial-list-response
- name: TrialResultResponse
  property_count: 21
  slug: altimate-ai-trial-result-response
- name: UpdateDatamateRequest
  property_count: 7
  slug: altimate-ai-update-datamate-request
- name: UpdateEmailDomainStatusRequest
  property_count: 2
  slug: altimate-ai-update-email-domain-status-request
- name: UpdateEnterprisePlanRequest
  property_count: 4
  slug: altimate-ai-update-enterprise-plan-request
- name: UpdatePresetRequest
  property_count: 4
  slug: altimate-ai-update-preset-request
- name: UpdatePresetResponse
  property_count: 1
  slug: altimate-ai-update-preset-response
- name: UpdateTrainingDocRequest
  property_count: 6
  slug: altimate-ai-update-training-doc-request
- name: UpsertCostAttributionRequest
  property_count: 2
  slug: altimate-ai-upsert-cost-attribution-request
- name: UserCreditsResponse
  property_count: 25
  slug: altimate-ai-user-credits-response
- name: UserImpersonateInfo
  property_count: 1
  slug: altimate-ai-user-impersonate-info
- name: UserIndexResponse
  property_count: 20
  slug: altimate-ai-user-index-response
- name: UserLoginIn
  property_count: 2
  slug: altimate-ai-user-login-in
- name: UserLoginOut
  property_count: 12
  slug: altimate-ai-user-login-out
- name: UserRegisterIn
  property_count: 3
  slug: altimate-ai-user-register-in
- name: ValidateStudioOpportunityResponse
  property_count: 4
  slug: altimate-ai-validate-studio-opportunity-response
- name: WalletResponse
  property_count: 5
  slug: altimate-ai-wallet-response
- name: WarehouseAutoTuneSavingsSummaryResponse
  property_count: 4
  slug: altimate-ai-warehouse-auto-tune-savings-summary-response
- name: WarehouseAutoTuneStatusResponse
  property_count: 13
  slug: altimate-ai-warehouse-auto-tune-status-response
- name: WarehouseAutoTuneToggleRequest
  property_count: 5
  slug: altimate-ai-warehouse-auto-tune-toggle-request
- name: WarehouseAutoTuneToggleResponse
  property_count: 7
  slug: altimate-ai-warehouse-auto-tune-toggle-response
- name: WarehouseQueryMetricsTimelineResponse
  property_count: 5
  slug: altimate-ai-warehouse-query-metrics-timeline-response
- name: WorkspaceActivityResponse
  property_count: 1
  slug: altimate-ai-workspace-activity-response
jsonld:
- class_count: 120
  name: Altimate Ai Context
  property_count: 338
  slug: altimate-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at localhost:7700 over SSE.
  name: Altimate AI MCP Server
  slug: datamate
modified: '2026-10-06'
name: Altimate AI
nav: Providers
network: true
overview: 'Altimate AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 154 APIs, including ACCOUNT_COSTS API, Ade Bench API, AGENTS API, and 151 more. Tagged areas include Company, Data, Data Engineering, Artificial Intelligence, and Agents.


  The Altimate AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Altimate AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 52 more developer resources.'
plans:
- name: Altimate AI Plans Pricing
  plan_count: 3
  slug: altimate-ai-plans-pricing
- name: Altimate AI Price Estimates
  plan_count: 0
  slug: altimate-ai-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Altimate AI Rate Limits
  slug: altimate-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Altimate AI API Rules
  rule_count: 48
  severity_counts:
    error: 24
    hint: 0
    info: 6
    warn: 18
  slug: altimate-ai-rules
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 67.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.32
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 71.2
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 79.2
      total: 154
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/altimate-ai/altimate-ai-2026-07-25T195830.png
security:
- kind: authentication
  name: Altimate AI Authentication
  slug: altimate-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Altimate AI Domain Security
  slug: altimate-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Altimate AI Trust Center
  slug: altimate-ai-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: agent-workflow
  slug: altimate-ai-agent-workflow
  url: https://artifacts.apis.io/altimate-ai/skills/altimate-ai-agent-workflow.md
- name: register-and-validate-a-data-contract
  slug: altimate-ai-data-contract-validation
  url: https://artifacts.apis.io/altimate-ai/skills/altimate-ai-data-contract-validation.md
- name: analyze-warehouse-query-cost-and-lineage
  slug: altimate-ai-query-cost-analysis
  url: https://artifacts.apis.io/altimate-ai/skills/altimate-ai-query-cost-analysis.md
slug: altimate-ai
tags:
- Company
- Data
- Data Engineering
- Artificial Intelligence
- Agents
- MCP
- dbt
- Data Governance
- Data Contracts
- Analytics Engineering
website: https://altimate.ai/
---
