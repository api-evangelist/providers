---
access_model:
  confidence: medium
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
    dynamic_client_registration: true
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 336
  human_in_the_loop: 2
  name: ArthurAI Agentic Access
  operation_count: 674
  slug: arthurai-agentic-access
  summary_line: 674 operations · 336 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: The GenAI Engine API from ArthurAI — provides engine configuration, usage, settings, feedback, and related endpoints.
  name: ArthurAI GenAI Engine API
  slug: arthurai-genai-engine-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Agent Discovery API from ArthurAI — 2 operation(s) for agent discovery.
  name: ArthurAI Agent Discovery API
  phrasing_intents:
  - id: execute_agent_polling_api_v1_tasks__task_id__agent_polling_execute_post
    intent: Trigger a task's agent polling
    question: Can I force an agent to poll a single task right now?
  - id: execute_all_agent_polling_api_v1_agent_polling_execute_all_post
    intent: Run a full agent discovery and polling cycle
    question: How do I discover new GCP agents and enqueue trace-fetch jobs for every task?
  phrasing_ops: 2
  slug: arthurai-agent-discovery-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Agentic Experiments API from ArthurAI — 4 operation(s) for agentic experiments.
  name: ArthurAI Agentic Experiments API
  phrasing_intents:
  - id: list_agentic_experiments_api_v1_tasks__task_id__agentic_experiments_get
    intent: List agentic experiments for a task
    question: Which agentic experiments have been run on a given task?
  - id: create_agentic_experiment_api_v1_tasks__task_id__agentic_experiments_post
    intent: Create and run an agentic experiment
    question: How do I run an agentic experiment on a task?
  - id: get_agentic_experiment_api_v1_agentic_experiments__experiment_id__get
    intent: Get an agentic experiment
    question: What did a specific agentic experiment return?
  - id: delete_agentic_experiment_api_v1_agentic_experiments__experiment_id__delete
    intent: Delete an agentic experiment
    question: How do I delete an agentic experiment?
  - id: get_agentic_experiment_test_cases_api_v1_agentic_experiments__experiment_id__test_cases_get
    intent: List test cases of an agentic experiment
    question: Which test cases did an agentic experiment run?
  - id: attach_notebook_to_agentic_experiment_api_v1_agentic_experiments__experiment_id__notebook_patch
    intent: Attach a notebook to an agentic experiment
    question: How do I attach an agentic notebook to an experiment?
  phrasing_ops: 6
  slug: arthurai-agentic-experiments-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Agentic Notebooks API from ArthurAI — 4 operation(s) for agentic notebooks.
  name: ArthurAI Agentic Notebooks API
  phrasing_intents:
  - id: create_agentic_notebook_api_v1_tasks__task_id__agentic_notebooks_post
    intent: Create an agentic notebook
    question: How do I organize experiments for a task with an agentic notebook?
  - id: list_agentic_notebooks_api_v1_tasks__task_id__agentic_notebooks_get
    intent: List agentic notebooks for a task
    question: Which agentic notebooks exist for a given task?
  - id: get_agentic_notebook_api_v1_agentic_notebooks__notebook_id__get
    intent: Get an agentic notebook
    question: What is the current state and experiment history of an agentic notebook?
  - id: update_agentic_notebook_api_v1_agentic_notebooks__notebook_id__put
    intent: Rename or redescribe an agentic notebook
    question: Can I rename an agentic notebook without touching its experiments?
  - id: delete_agentic_notebook_api_v1_agentic_notebooks__notebook_id__delete
    intent: Delete an agentic notebook
    question: Does deleting an agentic notebook also delete its experiments?
  - id: get_agentic_notebook_state_api_v1_agentic_notebooks__notebook_id__state_get
    intent: Get an agentic notebook's draft state
    question: What draft configuration is currently set on an agentic notebook?
  - id: set_agentic_notebook_state_api_v1_agentic_notebooks__notebook_id__state_put
    intent: Set an agentic notebook's draft state
    question: How do I change the draft configuration of an agentic notebook?
  - id: get_agentic_notebook_history_api_v1_agentic_notebooks__notebook_id__history_get
    intent: List experiments run from an agentic notebook
    question: Which experiments were run from a particular agentic notebook?
  phrasing_ops: 8
  slug: arthurai-agentic-notebooks-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Agents V1 API from ArthurAI — 12 operation(s) for agents v1.
  name: ArthurAI Agents V1 API
  phrasing_intents:
  - id: list_unregistered_agents_for_organization
    intent: List unregistered agents across the organization
    question: Which agents in my organization have not been registered yet?
  - id: get_unregistered_agents_summary_for_organization
    intent: Summarize unregistered agents across the organization
    question: How many unregistered agents does my organization have in total?
  - id: list_unregistered_agent_engines_for_organization
    intent: List engines that found unregistered agents
    question: Which engines found unregistered agents across the organization?
  - id: list_unregistered_agent_discovery_sources_for_organization
    intent: List discovery sources that reported unregistered agents
    question: Which discovery sources reported unregistered agents in my organization?
  - id: mute_unregistered_agents_for_organization
    intent: Mute unregistered agents across the organization
    question: How do I mute unregistered agents across every workspace in my organization?
  - id: unmute_unregistered_agents_for_organization
    intent: Unmute unregistered agents across the organization
    question: How do I unmute unregistered agents across all workspaces?
  - id: list_agent_llm_models_for_organization
    intent: List registered agent LLM models across the organization
    question: What LLM models are registered across my organization's workspaces?
  - id: list_agent_tools_for_organization
    intent: List registered agent tools across the organization
    question: Which tools are registered across my organization's workspaces?
  phrasing_ops: 26
  slug: arthurai-agents-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Alert Rules V1 API from ArthurAI — 5 operation(s) for alert rules v1.
  name: ArthurAI Alert Rules V1 API
  phrasing_intents:
  - id: get_model_alert_rules
    intent: List alert rules for a model
    question: Which alert rules are set up on a particular model?
  - id: post_model_alert_rule
    intent: Create an alert rule on a model
    question: How do I alert when a model metric crosses a threshold?
  - id: get_model_alert_rules_timeline
    intent: Get a model's alert rule health streaks
    question: How healthy have my model's alert rules been over the last week?
  - id: post_alert_rule_query_validation
    intent: Validate an alert rule query on a model
    question: Will my alert rule SQL query actually run on a model?
  - id: get_alert_rules_in_workspace
    intent: List alert rules across a workspace
    question: Which alert rules exist across every model in my workspace?
  - id: post_alert_rule_query_validation_static
    intent: Validate an alert rule query without a model
    question: Can I check an alert rule SQL query for syntax and allowed tables without a model?
  - id: get_alert_rule
    intent: Get an alert rule by ID
    question: What threshold and query does a specific alert rule use?
  - id: patch_alert_rule
    intent: Update an alert rule
    question: Can I change the threshold or notification webhooks on an existing alert rule?
  phrasing_ops: 9
  slug: arthurai-alert-rules-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Alerts V1 API from ArthurAI — 5 operation(s) for alerts v1.
  name: ArthurAI Alerts V1 API
  phrasing_intents:
  - id: get_model_alerts
    intent: List a model's alerts
    question: What alerts are firing for one model?
  - id: post_model_alerts
    intent: Create alerts for a model
    question: How do I create new alerts for a model?
  - id: post_model_alert_logs
    intent: Record alert rule evaluation logs for a model
    question: How do I record that an alert rule evaluated on a model?
  - id: get_model_alert_logs
    intent: List a model's alert rule evaluation logs
    question: Did my model's alert rules fire in a given time window?
  - id: get_alerts_in_workspace
    intent: List all alerts across a workspace
    question: Which alerts are firing across every model in my workspace?
  - id: get_grouped_alerts_in_workspace
    intent: Group workspace alerts by alert rule
    question: Can I see which alert rules fired most in my workspace?
  - id: get_alert
    intent: Get one alert
    question: How do I look up a single alert by ID?
  phrasing_ops: 7
  slug: arthurai-alerts-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for API keys management
  name: ArthurAI API Keys API
  phrasing_intents:
  - id: get_all_active_api_keys_auth_api_keys__get
    intent: List active API keys
    question: Which API keys are currently active?
  - id: create_api_key_auth_api_keys__post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: get_api_key_auth_api_keys__api_key_id__get
    intent: Get an API key
    question: How do I look up one API key by its ID?
  - id: deactivate_api_key_auth_api_keys_deactivate__api_key_id__delete
    intent: Deactivate an API key
    question: How do I deactivate an API key?
  phrasing_ops: 4
  slug: arthurai-api-keys-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Authorization V1 API from ArthurAI — 9 operation(s) for authorization v1.
  name: ArthurAI Authorization V1 API
  phrasing_intents:
  - id: post_workspace_role_binding
    intent: Assign a role to a user or group in a workspace
    question: How do I give a user a role in a workspace?
  - id: list_workspace_role_bindings
    intent: List role bindings in a workspace
    question: Who has which roles in a particular workspace?
  - id: list_roles
    intent: List roles in the organization
    question: What roles are available organization-wide?
  - id: post_org_role_binding
    intent: Assign a role to a user or group at the organization level
    question: How do I give a user a role across the whole organization?
  - id: list_org_role_bindings
    intent: List organization role bindings
    question: Which users and groups hold roles at the organization level?
  - id: post_project_role_binding
    intent: Assign a role to a user or group in a project
    question: How do I give a user a role in a project?
  - id: list_project_role_bindings
    intent: List role bindings in a project
    question: Who has which roles in a specific project?
  - id: list_user_role_bindings
    intent: List all roles a user holds
    question: What roles does a particular user hold across the organization?
  phrasing_ops: 12
  slug: arthurai-authorization-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Chatbot API from ArthurAI — 2 operation(s) for chatbot.
  name: ArthurAI Chatbot API
  phrasing_intents:
  - id: stream_chatbot_api_v1_tasks__task_id__chatbot_stream_post
    intent: Send a message to the chatbot and stream its response
    question: How does the chatbot call Arthur Engine endpoints on my behalf?
  - id: get_chatbot_config_api_v1_chatbot_config_get
    intent: Get the chatbot's model and endpoint settings
    question: Which model and provider does the chatbot use?
  - id: update_chatbot_config_api_v1_chatbot_config_put
    intent: Update the chatbot's model and prompt
    question: How do I change the chatbot's model provider and name?
  phrasing_ops: 3
  slug: arthurai-chatbot-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Configuration API from ArthurAI — 1 operation(s) for configuration.
  name: ArthurAI Configuration API
  phrasing_intents:
  - id: get_configuration_api_v2_configuration_get
    intent: Get the application configuration
    question: What chat task ID and default currency is the app configured with?
  - id: update_configuration_api_v2_configuration_post
    intent: Update the application configuration
    question: How do I change the default currency for chat tasks?
  phrasing_ops: 2
  slug: arthurai-configuration-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Connector Schemas V1 API from ArthurAI — 2 operation(s) for connector schemas v1.
  name: ArthurAI Connector Schemas V1 API
  phrasing_intents:
  - id: get_connector_types
    intent: List supported connector types
    question: Which connector types does Arthur support?
  - id: get_connector_schema_by_type
    intent: Get a connector type's schema
    question: What fields does a connector schema expect for a given type?
  phrasing_ops: 2
  slug: arthurai-connector-schemas-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Connectors V1 API from ArthurAI — 4 operation(s) for connectors v1.
  name: ArthurAI Connectors V1 API
  phrasing_intents:
  - id: get_connector
    intent: Get a connector
    question: How do I look up one connector by ID?
  - id: patch_connector
    intent: Update a connector
    question: Can I rename a connector or mark it temporary?
  - id: delete_connector
    intent: Delete a connector
    question: How do I remove a connector I no longer need?
  - id: get_sensitive_connector
    intent: Get a connector with sensitive fields unmasked
    question: How do I see the unmasked credentials of a connector?
  - id: put_connector_check_results
    intent: Record a connector connection check result
    question: How do I mark a connector connection check as failed?
  - id: get_connectors
    intent: List a project's data connectors
    question: Which data connectors are attached to my project?
  - id: post_connector
    intent: Create a connector
    question: How do I create a new connector for a data plane?
  phrasing_ops: 7
  slug: arthurai-connectors-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Continuous Eval Test Runs API from ArthurAI — 3 operation(s) for continuous eval test runs.
  name: ArthurAI Continuous Eval Test Runs API
  phrasing_intents:
  - id: create_test_run_api_v1_continuous_evals__eval_id__test_runs_post
    intent: Run a continuous eval against traces
    question: How do I test a continuous eval against specific traces?
  - id: list_test_runs_api_v1_continuous_evals__eval_id__test_runs_get
    intent: List test runs for a continuous eval
    question: Which test runs have been run for a continuous eval?
  - id: get_test_run_api_v1_continuous_evals_test_runs__test_run_id__get
    intent: Check a test run's status
    question: Has my continuous eval test run finished?
  - id: delete_test_run_api_v1_continuous_evals_test_runs__test_run_id__delete
    intent: Delete a test run
    question: How do I delete a continuous eval test run and its results?
  - id: get_test_run_results_api_v1_continuous_evals_test_runs__test_run_id__results_get
    intent: Get per-trace results of a test run
    question: What score and reason did each trace get in a test run?
  phrasing_ops: 5
  slug: arthurai-continuous-eval-test-runs-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Continuous Evals API from ArthurAI — 6 operation(s) for continuous evals.
  name: ArthurAI Continuous Evals API
  phrasing_intents:
  - id: get_continuous_eval_by_id_api_v1_continuous_evals__eval_id__get
    intent: Get a continuous evaluation
    question: How do I look up the configuration of one continuous evaluation?
  - id: update_continuous_eval_api_v1_continuous_evals__eval_id__patch
    intent: Update a continuous evaluation
    question: Can I rename or disable a continuous evaluation?
  - id: delete_continuous_eval_api_v1_continuous_evals__eval_id__delete
    intent: Delete a continuous evaluation
    question: How do I delete a continuous evaluation?
  - id: list_continuous_evals_api_v1_tasks__task_id__continuous_evals_get
    intent: List continuous evaluations on a task
    question: Which continuous evaluations are running on my task?
  - id: create_continuous_eval_api_v1_tasks__task_id__continuous_evals_post
    intent: Create a continuous evaluation
    question: How do I set up a continuous evaluation for a task?
  - id: list_continuous_eval_run_results_api_v1_tasks__task_id__continuous_evals_results_get
    intent: List continuous evaluation run results
    question: What were the scores of my continuous evaluations over time?
  - id: get_continuous_eval_variables_and_mappings_api_v1_tasks__task_id__continuous_evals_transforms__transform_id__llm_evals__eval_name__versions__eval_version__variables_get
    intent: Get continuous eval variable mappings
    question: Which transform variables map to which eval variables in a continuous evaluation?
  - id: rerun_continuous_eval_api_v1_continuous_evals_results__run_id__rerun_post
    intent: Rerun a failed continuous eval run
    question: How do I retry a continuous evaluation that failed?
  phrasing_ops: 9
  slug: arthurai-continuous-evals-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Custom Aggregation Tests V1 API from ArthurAI — 3 operation(s) for custom aggregation tests v1.
  name: ArthurAI Custom Aggregation Tests V1 API
  phrasing_intents:
  - id: post_custom_aggregation_test
    intent: Test a custom aggregation function
    question: How do I test a custom aggregation function I built?
  - id: get_custom_aggregation_tests_for_workspace
    intent: List custom aggregation tests in a workspace
    question: Which custom aggregation tests have I defined in my workspace?
  - id: delete_custom_aggregation_test
    intent: Delete a custom aggregation test
    question: How do I remove a custom aggregation test I no longer need?
  - id: get_custom_aggregation_test
    intent: Get a custom aggregation test
    question: What SQL and arguments does a custom aggregation test use?
  - id: post_custom_aggregation_test_results
    intent: Upload results of a custom aggregation test
    question: How do I upload the actual metric values a custom aggregation test produced?
  - id: get_custom_aggregation_test_results
    intent: Get results of a custom aggregation test
    question: Did my custom aggregation test pass, and what did it return?
  phrasing_ops: 6
  slug: arthurai-custom-aggregation-tests-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Custom Aggregations V1 API from ArthurAI — 3 operation(s) for custom aggregations v1.
  name: ArthurAI Custom Aggregations V1 API
  phrasing_intents:
  - id: post_custom_aggregation
    intent: Create a custom aggregation
    question: How do I define a new custom aggregation from a DuckDB SQL query?
  - id: get_custom_aggregations_for_workspace
    intent: List custom aggregations in a workspace
    question: Which custom aggregations have I built in this workspace?
  - id: validate_custom_aggregation
    intent: Validate a custom aggregation before creating it
    question: Can I check a custom aggregation for errors before saving it?
  - id: put_custom_aggregation
    intent: Replace a custom aggregation
    question: How do I overwrite a custom aggregation's SQL and metadata?
  - id: delete_custom_aggregation
    intent: Delete a custom aggregation
    question: How do I remove a custom aggregation I no longer need?
  - id: get_custom_aggregation
    intent: Get a custom aggregation by ID
    question: What SQL and metadata does a custom aggregation return?
  - id: patch_custom_aggregation
    intent: Rename or redescribe a custom aggregation
    question: Can I rename a custom aggregation without touching its SQL?
  phrasing_ops: 7
  slug: arthurai-custom-aggregations-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Data Plane Associations V1 API from ArthurAI — 4 operation(s) for data plane associations v1.
  name: ArthurAI Data Plane Associations V1 API
  phrasing_intents:
  - id: post_data_plane_association
    intent: Associate a data plane with a project
    question: How do I connect a data plane to a project?
  - id: get_workspace_data_plane_associations
    intent: List data plane associations for a workspace
    question: Which data planes are associated with my workspace?
  - id: get_project_data_plane_associations
    intent: List data plane associations for a project
    question: Which data planes is a given project associated with?
  - id: get_data_plane_project_associations
    intent: List projects using a data plane
    question: What projects are using a particular data plane?
  - id: delete_data_plane_association
    intent: Remove a data plane association
    question: How do I detach a data plane from a project?
  phrasing_ops: 5
  slug: arthurai-data-plane-associations-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Data Planes V1 API from ArthurAI — 4 operation(s) for data planes v1.
  name: ArthurAI Data Planes V1 API
  phrasing_intents:
  - id: post_data_plane
    intent: Create a data plane
    question: How do I create a new data plane in a workspace?
  - id: get_data_planes
    intent: List a workspace's data planes
    question: Which data planes exist in my workspace?
  - id: list_organization_data_planes
    intent: List all data planes across the organization
    question: Can I see every data plane across all workspaces in my organization?
  - id: get_organization_data_planes
    intent: Check if the organization has any data plane
    question: Does my organization have at least one data plane?
  - id: delete_data_plane
    intent: Delete a data plane
    question: How do I delete a data plane I no longer need?
  - id: patch_data_plane
    intent: Update a data plane's name, description or infrastructure
    question: Can I rename a data plane or change its description?
  - id: get_data_plane
    intent: Get a data plane by ID
    question: What infrastructure and capabilities does a specific data plane have?
  - id: get_infrastructures
    intent: List supported data plane infrastructure values
    question: Which cloud infrastructures can data planes run on?
  phrasing_ops: 9
  slug: arthurai-data-planes-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Data Retrieval V1 API from ArthurAI — 4 operation(s) for data retrieval v1.
  name: ArthurAI Data Retrieval V1 API
  phrasing_intents:
  - id: post_data_retrieval_operation
    intent: Request raw data from a dataset
    question: How do I pull raw data out of a dataset for a time range?
  - id: get_data_retrieval_data
    intent: Get raw data from a dataset operation
    question: Has the raw data operation finished, and what did it return?
  - id: put_data_retrieval_data
    intent: Return raw data to a dataset operation
    question: How do I hand back the raw data a dataset operation fetched?
  - id: delete_data_retrieval_data
    intent: Delete raw data from a dataset operation
    question: How do I clear the raw data a dataset operation fetched?
  - id: post_available_data_retrieval_operation
    intent: Start a raw data operation
    question: How do I pull raw data for a time range from an available dataset?
  - id: get_available_data_retrieval_data
    intent: Get data from a raw data operation
    question: Is the raw data returned by a data operation ready?
  - id: put_available_data_retrieval_data
    intent: Send retrieved raw data back
    question: How do I upload the raw data I pulled back to the dataset endpoint?
  - id: delete_available_data_retrieval_data
    intent: Delete raw data from memory
    question: How do I clear raw data stored in memory after a data operation?
  phrasing_ops: 8
  slug: arthurai-data-retrieval-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Datasets API from ArthurAI — 9 operation(s) for datasets.
  name: ArthurAI Datasets API
  phrasing_intents:
  - id: create_dataset_api_v2_tasks__task_id__datasets_post
    intent: Register a new dataset for a task
    question: How do I register a new dataset for a data generation task?
  - id: update_dataset_api_v2_datasets__dataset_id__patch
    intent: Rename or redescribe a dataset
    question: Can I rename an existing dataset?
  - id: delete_dataset_api_v2_datasets__dataset_id__delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: get_dataset_api_v2_datasets__dataset_id__get
    intent: Get a dataset
    question: What name and description does a dataset have?
  - id: get_datasets_api_v2_tasks__task_id__datasets_search_get
    intent: Search a task's datasets
    question: Which datasets exist for a data generation task?
  - id: create_dataset_version_api_v2_datasets__dataset_id__versions_post
    intent: Create a dataset version with adds, deletes and updates
    question: How do I create a new version of a dataset by adding, deleting and updating rows?
  - id: get_dataset_versions_api_v2_datasets__dataset_id__versions_get
    intent: List a dataset's versions
    question: What versions exist for a dataset?
  - id: get_dataset_version_api_v2_datasets__dataset_id__versions__version_number__get
    intent: Get a dataset version
    question: What does a specific dataset version contain?
  phrasing_ops: 12
  slug: arthurai-datasets-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Datasets V1 API from ArthurAI — 9 operation(s) for datasets v1.
  name: ArthurAI Datasets V1 API
  phrasing_intents:
  - id: get_connector_datasets
    intent: List configured datasets for a connector
    question: Which datasets have been configured on a given connector?
  - id: post_connector_dataset
    intent: Create a dataset on a connector
    question: How do I add a new dataset to a connector?
  - id: get_connector_available_datasets
    intent: List available datasets for a connector
    question: What datasets are available to a connector, before any are configured?
  - id: put_connector_available_datasets
    intent: Replace a connector's available datasets
    question: How do I overwrite all available datasets a connector can see?
  - id: post_available_dataset
    intent: Add an available dataset to a connector
    question: How do I register a new available dataset on a connector so it can be configured later?
  - id: get_dataset
    intent: Get a configured dataset
    question: What are the details of one configured dataset?
  - id: patch_dataset
    intent: Update a configured dataset
    question: How do I rename a dataset I already configured?
  - id: delete_dataset
    intent: Delete a configured dataset
    question: How do I delete a dataset I configured?
  phrasing_ops: 15
  slug: arthurai-datasets-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints to validate prompt and response on default rules
  name: ArthurAI Default Validation API
  phrasing_intents:
  - id: default_validate_prompt_api_v2_validate_prompt_post
    intent: Validate a prompt against default rules
    question: How do I check a prompt against the default prompt rules?
  - id: default_validate_response_api_v2_validate_response__inference_id__post
    intent: Validate a generated response against default rules
    question: How do I validate a model's generated response against default rules?
  phrasing_ops: 2
  slug: arthurai-default-validation-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Demo API from ArthurAI — 2 operation(s) for demo.
  name: ArthurAI Demo API
  phrasing_intents:
  - id: upload_certificate_api_v2_demo_certificate_post
    intent: Upload a demo completion certificate
    question: How do I upload a demo completion certificate PNG for storage?
  - id: get_certificate_api_v2_demo_certificate__cert_id__get
    intent: Get a stored demo certificate
    question: How do I retrieve a demo completion certificate I uploaded?
  phrasing_ops: 2
  slug: arthurai-demo-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Engine Config API from ArthurAI — 1 operation(s) for engine config.
  name: ArthurAI Engine Config API
  phrasing_intents:
  - id: get_engine_config_api_v2_engine_config_get
    intent: Get the frontend engine config
    question: What engine-level configuration does the frontend use?
  phrasing_ops: 1
  slug: arthurai-engine-config-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Feature Flags V1 API from ArthurAI — 1 operation(s) for feature flags v1.
  name: ArthurAI Feature Flags V1 API
  phrasing_intents:
  - id: get_feature_flags
    intent: List feature flags
    question: Which feature flags are turned on in my environment?
  phrasing_ops: 1
  slug: arthurai-feature-flags-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints to manage user feedback on inferences
  name: ArthurAI Feedback API
  phrasing_intents:
  - id: post_feedback_api_v2_feedback__inference_id__post
    intent: Rate a model's inference
    question: How do I tell Arthur whether a model's response was right or wrong?
  - id: query_feedback_api_v2_feedback_query_get
    intent: Query user feedback on inferences
    question: Which users gave feedback on a particular inference?
  phrasing_ops: 2
  slug: arthurai-feedback-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Groups V1 API from ArthurAI — 4 operation(s) for groups v1.
  name: ArthurAI Groups V1 API
  phrasing_intents:
  - id: search_group_memberships
    intent: Find which users belong to which groups
    question: Which users are members of a particular group?
  - id: get_groups
    intent: List the organization's groups
    question: What groups exist in my organization?
  - id: post_group
    intent: Create a group
    question: How do I create a new group for my users?
  - id: get_group
    intent: Get a group by ID
    question: How do I look up one group's details from its ID?
  - id: patch_group
    intent: Update a group's name or description
    question: Can I rename an existing group?
  - id: delete_group
    intent: Delete a group
    question: How do I delete a group I no longer need?
  - id: get_group_users
    intent: List the users in a group
    question: Who are the members of a given group?
  - id: assign_users_to_group
    intent: Add users to a group
    question: How do I add a user to a group?
  phrasing_ops: 9
  slug: arthurai-groups-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Health API from ArthurAI — 1 operation(s) for health.
  name: ArthurAI Health API
  phrasing_intents:
  - id: Health_check_api_health_get
    intent: Check the API is healthy
    question: Is the Arthur API up and responding right now?
  phrasing_ops: 1
  slug: arthurai-health-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for querying past inferences
  name: ArthurAI Inferences API
  phrasing_intents:
  - id: query_inferences_api_v2_inferences_query_get
    intent: Query past inferences
    question: Which inferences ran on a particular task?
  phrasing_ops: 1
  slug: arthurai-inferences-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Jobs V1 API from ArthurAI — 7 operation(s) for jobs v1.
  name: ArthurAI Jobs V1 API
  phrasing_intents:
  - id: get_job
    intent: Get a job by ID
    question: How do I look up a single job's details by its ID?
  - id: update_job
    intent: Change a job's max retry attempts
    question: How do I change how many times a job is retried after it fails?
  - id: put_job_state
    intent: Update a job's state
    question: How do I record a job's state change for a particular run?
  - id: get_job_runs
    intent: List a job's runs
    question: How do I see every run of a job?
  - id: post_job_logs
    intent: Append logs to a job run
    question: How do I add new log lines to a job run?
  - id: get_job_logs
    intent: Get a job run's logs
    question: How do I read the logs for one run of a job?
  - id: post_job_errors
    intent: Append errors to a job run
    question: How do I add new error records to a job run?
  - id: get_job_errors
    intent: Get a job run's errors
    question: How do I see the errors recorded for a job run?
  phrasing_ops: 11
  slug: arthurai-jobs-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The LLMEvals API from ArthurAI — 8 operation(s) for llmevals.
  name: ArthurAI LLMEvals API
  phrasing_intents:
  - id: get_llm_eval_api_v1_tasks__task_id__llm_evals__eval_name__versions__eval_version__get
    intent: Get one version of an LLM evaluation
    question: How do I fetch a specific version of an LLM evaluation?
  - id: soft_delete_llm_eval_version_api_v1_tasks__task_id__llm_evals__eval_name__versions__eval_version__delete
    intent: Delete one version of an LLM evaluation
    question: How do I delete a single version of an LLM evaluation?
  - id: get_all_llm_eval_versions_api_v1_tasks__task_id__llm_evals__eval_name__versions_get
    intent: List all versions of an LLM evaluation
    question: What versions exist for an LLM evaluation?
  - id: get_all_llm_evals_api_v1_tasks__task_id__llm_evals_get
    intent: List all LLM evaluations for a task
    question: Which LLM evaluations exist for my task?
  - id: run_saved_llm_eval_api_v1_tasks__task_id__llm_evals__eval_name__versions__eval_version__completions_post
    intent: Run a saved LLM evaluation
    question: How do I run a saved LLM evaluation?
  - id: save_llm_eval_api_v1_tasks__task_id__llm_evals__eval_name__post
    intent: Save an LLM evaluation
    question: How do I save a new LLM evaluation?
  - id: delete_llm_eval_api_v1_tasks__task_id__llm_evals__eval_name__delete
    intent: Delete an LLM evaluation
    question: How do I delete an entire LLM evaluation?
  - id: get_llm_eval_by_tag_api_v1_tasks__task_id__llm_evals__eval_name__versions_tags__tag__get
    intent: Get an LLM eval version by tag
    question: Which version of an eval is tagged with a given name?
  phrasing_ops: 10
  slug: arthurai-llmevals-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Metric Functions V1 API from ArthurAI — 1 operation(s) for metric functions v1.
  name: ArthurAI Metric Functions V1 API
  phrasing_intents:
  - id: get_metric_functions_aggregations
    intent: List metric function aggregations
    question: Which aggregations can I use in metric functions?
  phrasing_ops: 1
  slug: arthurai-metric-functions-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Metrics V1 API from ArthurAI — 3 operation(s) for metrics v1.
  name: ArthurAI Metrics V1 API
  phrasing_intents:
  - id: get_model_metrics_versions
    intent: List a model's metric versions
    question: Which metric versions have been recorded for my model?
  - id: post_model_metrics_version
    intent: Create a metric version for a model
    question: How do I create a new version for metrics on a model?
  - id: post_model_metrics_by_version
    intent: Upload metrics for a model version
    question: How do I upload metrics for a specific version of a model?
  - id: post_model_metrics_query
    intent: Query a model's metrics
    question: How do I query a model's metrics over a time range?
  phrasing_ops: 4
  slug: arthurai-metrics-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The ML Evals API from ArthurAI — 1 operation(s) for ml evals.
  name: ArthurAI ML Evals API
  phrasing_intents:
  - id: save_ml_eval_api_v2_tasks__task_id__ml_evals__eval_name__post
    intent: Save an ML evaluation
    question: How do I save a machine learning evaluation for a task?
  phrasing_ops: 1
  slug: arthurai-ml-evals-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for model provider management
  name: ArthurAI Model Providers API
  phrasing_intents:
  - id: set_model_provider_api_v1_model_providers__provider__put
    intent: Configure a model provider
    question: How do I set the API key for a model provider?
  - id: delete_model_provider_api_v1_model_providers__provider__delete
    intent: Disable a model provider
    question: How do I disable a model provider?
  - id: get_model_providers_api_v1_model_providers_get
    intent: List model providers
    question: Which model providers are configured?
  - id: get_model_providers_available_models_api_v1_model_providers__provider__available_models_get
    intent: List models a provider offers
    question: What models does a provider offer?
  phrasing_ops: 4
  slug: arthurai-model-providers-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Models V1 API from ArthurAI — 7 operation(s) for models v1.
  name: ArthurAI Models V1 API
  phrasing_intents:
  - id: patch_model
    intent: Update a model's name, description or datasets
    question: How do I rename a model or change its description?
  - id: get_model
    intent: Get a model by ID
    question: How do I look up a model's details when I know its ID?
  - id: delete_model
    intent: Delete a model
    question: How do I delete a model I no longer use?
  - id: get_model_governance_view
    intent: Get a model's governance view
    question: Can I see a model's identity and audit context without its metric or dataset config?
  - id: put_model_metric_config
    intent: Set a model's metric configuration
    question: How do I define which aggregations a model's metrics use?
  - id: put_model_metrics_schedule
    intent: Schedule a model's metrics job
    question: How do I schedule a model's metrics job to run on a cron?
  - id: delete_model_metrics_schedule
    intent: Delete a model's metrics schedule
    question: How do I stop a model's metrics job from running by removing its schedule?
  - id: get_models_in_workspace
    intent: List models in a workspace
    question: Which models exist across all projects in my workspace?
  phrasing_ops: 12
  slug: arthurai-models-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for managing experiment notebooks
  name: ArthurAI Notebooks API
  phrasing_intents:
  - id: create_notebook_api_v1_tasks__task_id__notebooks_post
    intent: Create a notebook for a task
    question: How do I create a notebook to organize experiments in a task?
  - id: list_notebooks_api_v1_tasks__task_id__notebooks_get
    intent: List a task's notebooks
    question: Which notebooks exist for a given task?
  - id: get_notebook_api_v1_notebooks__notebook_id__get
    intent: Get a notebook's details
    question: What state and experiment history does a notebook have?
  - id: update_notebook_api_v1_notebooks__notebook_id__put
    intent: Rename or redescribe a notebook
    question: Can I rename a notebook without touching its experiments?
  - id: delete_notebook_api_v1_notebooks__notebook_id__delete
    intent: Delete a notebook
    question: Can I delete a notebook but keep its experiments?
  - id: get_notebook_state_api_v1_notebooks__notebook_id__state_get
    intent: Get a notebook's draft configuration
    question: What draft configuration is a notebook currently holding?
  - id: set_notebook_state_api_v1_notebooks__notebook_id__state_put
    intent: Set a notebook's draft configuration
    question: How do I set the draft configuration of a notebook?
  - id: get_notebook_history_api_v1_notebooks__notebook_id__history_get
    intent: List a notebook's experiments
    question: Which experiments ran from a notebook?
  phrasing_ops: 8
  slug: arthurai-notebooks-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The OAuth V1 API from ArthurAI — 1 operation(s) for oauth v1.
  name: ArthurAI OAuth V1 API
  phrasing_intents:
  - id: get_openid_configuration
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration for Arthur's auth server?
  phrasing_ops: 1
  slug: arthurai-oauth-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Organizations V1 API from ArthurAI — 1 operation(s) for organizations v1.
  name: ArthurAI Organizations V1 API
  phrasing_intents:
  - id: get_users_organization
    intent: Get my organization
    question: Which organization is my Arthur account a member of?
  - id: delete_organization
    intent: Delete my organization
    question: How do I delete the organization I belong to?
  - id: patch_organization
    intent: Rename my organization
    question: Can I change the name of my organization?
  phrasing_ops: 3
  slug: arthurai-organizations-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Policies V1 API from ArthurAI — 22 operation(s) for policies v1.
  name: ArthurAI Policies V1 API
  phrasing_intents:
  - id: list_model_policy_assignments
    intent: List a model's policy assignments
    question: Which policies are assigned to a particular model?
  - id: check_model_compliance
    intent: Run a compliance check on a model
    question: How do I check whether a model is compliant over a time window?
  - id: list_model_attestations
    intent: List a model's attestations
    question: What attestations have been recorded for a model?
  - id: list_workspace_policy_assignments
    intent: List a workspace's policy assignments
    question: Which policies are assigned in a workspace?
  - id: list_workspace_policy_assignment_chain_statuses
    intent: List in-progress compliance checks in a workspace
    question: Is any compliance check running for a workspace's policy assignments?
  - id: list_workspace_compliance
    intent: Get per-rule compliance across a workspace
    question: What is the compliance status of each rule across all models in a workspace?
  - id: check_workspace_policies_compliance
    intent: Run compliance checks across a workspace
    question: How do I run compliance checks on every model with policy assignments in a workspace?
  - id: list_organization_policy_assignments
    intent: List organization-wide policy assignments
    question: Which policies are assigned across the whole organization?
  phrasing_ops: 37
  slug: arthurai-policies-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Projects V1 API from ArthurAI — 2 operation(s) for projects v1.
  name: ArthurAI Projects V1 API
  phrasing_intents:
  - id: post_project
    intent: Create a project in a workspace
    question: How do I create a new project inside a workspace?
  - id: get_projects
    intent: List projects in a workspace
    question: Which projects exist in my Arthur workspace?
  - id: get_project
    intent: Get a project by ID
    question: What are the details of one project?
  - id: delete_project
    intent: Delete a project
    question: How do I delete a project?
  - id: patch_project
    intent: Rename or redescribe a project
    question: Can I rename an existing project?
  phrasing_ops: 5
  slug: arthurai-projects-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for managing prompt experiments
  name: ArthurAI Prompt Experiments API
  phrasing_intents:
  - id: list_prompt_experiments_api_v1_tasks__task_id__prompt_experiments_get
    intent: List prompt experiments for a task
    question: Which prompt experiments have I run on a given task?
  - id: create_prompt_experiment_api_v1_tasks__task_id__prompt_experiments_post
    intent: Create and run a prompt experiment
    question: How do I run a prompt experiment on a task with several prompt versions?
  - id: get_prompt_experiment_api_v1_prompt_experiments__experiment_id__get
    intent: Get a prompt experiment's results
    question: What were the summary results of a prompt experiment?
  - id: delete_prompt_experiment_api_v1_prompt_experiments__experiment_id__delete
    intent: Delete a prompt experiment
    question: How do I delete a prompt experiment and its data?
  - id: get_experiment_test_cases_api_v1_prompt_experiments__experiment_id__test_cases_get
    intent: List a prompt experiment's test case results
    question: Which test cases did a prompt experiment run on?
  - id: get_prompt_version_results_api_v1_prompt_experiments__experiment_id__prompts__prompt_key__results_get
    intent: Get results for one prompt in an experiment
    question: How did a single prompt perform within a prompt experiment?
  - id: attach_notebook_to_experiment_api_v1_prompt_experiments__experiment_id__notebook_patch
    intent: Attach a notebook to a prompt experiment
    question: How do I attach a notebook to an existing prompt experiment?
  phrasing_ops: 7
  slug: arthurai-prompt-experiments-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Prompts API from ArthurAI — 12 operation(s) for prompts.
  name: ArthurAI Prompts API
  phrasing_intents:
  - id: get_agentic_prompt_api_v1_tasks__task_id__prompts__prompt_name__versions__prompt_version__get
    intent: Get one version of an agentic prompt
    question: How do I fetch a specific version of an agentic prompt?
  - id: delete_agentic_prompt_version_api_v1_tasks__task_id__prompts__prompt_name__versions__prompt_version__delete
    intent: Delete one version of an agentic prompt
    question: How do I delete a single version of an agentic prompt?
  - id: get_all_agentic_prompts_api_v1_tasks__task_id__prompts_get
    intent: List agentic prompts in a task
    question: Which agentic prompts are saved in my task?
  - id: get_all_agentic_prompt_versions_api_v1_tasks__task_id__prompts__prompt_name__versions_get
    intent: List versions of an agentic prompt
    question: What versions exist for an agentic prompt?
  - id: run_agentic_prompt_api_v1_completions_post
    intent: Run an unsaved agentic prompt
    question: How do I send a chat to an agentic prompt without saving it?
  - id: render_unsaved_agentic_prompt_api_v1_prompt_renders_post
    intent: Render an unsaved agentic prompt with variables
    question: How do I preview an agentic prompt's messages with variable values filled in?
  - id: get_unsaved_prompt_variables_list_api_v1_prompt_variables_post
    intent: List variables an unsaved agentic prompt needs
    question: What variables does an agentic prompt need before I can render it?
  - id: run_saved_agentic_prompt_api_v1_tasks__task_id__prompts__prompt_name__versions__prompt_version__completions_post
    intent: Run a saved agentic prompt version
    question: How do I run a saved agentic prompt version with my own variables?
  phrasing_ops: 14
  slug: arthurai-prompts-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for managing RAG experiments
  name: ArthurAI RAG Experiments API
  phrasing_intents:
  - id: list_rag_experiments_api_v1_tasks__task_id__rag_experiments_get
    intent: List RAG experiments for a task
    question: Which RAG experiments have I run on a given task?
  - id: create_rag_experiment_api_v1_tasks__task_id__rag_experiments_post
    intent: Run a RAG experiment
    question: How do I test different RAG configurations on a dataset?
  - id: get_rag_experiment_api_v1_rag_experiments__experiment_id__get
    intent: Get a RAG experiment
    question: What summary results did my RAG experiment produce?
  - id: delete_rag_experiment_api_v1_rag_experiments__experiment_id__delete
    intent: Delete a RAG experiment
    question: How do I delete a RAG experiment and its data?
  - id: get_rag_experiment_test_cases_api_v1_rag_experiments__experiment_id__test_cases_get
    intent: List test case results of a RAG experiment
    question: How did my RAG experiment perform on each test case?
  - id: get_rag_config_results_api_v1_rag_experiments__experiment_id__rag_configs__rag_config_key__results_get
    intent: Get results for one RAG config in an experiment
    question: How did a single RAG configuration perform in my experiment?
  - id: attach_notebook_to_rag_experiment_api_v1_rag_experiments__experiment_id__notebook_patch
    intent: Attach a notebook to a RAG experiment
    question: How do I attach a RAG notebook to an existing experiment?
  phrasing_ops: 7
  slug: arthurai-rag-experiments-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The RAG Notebooks API from ArthurAI — 4 operation(s) for rag notebooks.
  name: ArthurAI RAG Notebooks API
  phrasing_intents:
  - id: create_rag_notebook_api_v1_tasks__task_id__rag_notebooks_post
    intent: Create a RAG notebook
    question: How do I organize experiments into a RAG notebook?
  - id: list_rag_notebooks_api_v1_tasks__task_id__rag_notebooks_get
    intent: List RAG notebooks for a task
    question: Which RAG notebooks exist for a retrieval task?
  - id: get_rag_notebook_api_v1_rag_notebooks__notebook_id__get
    intent: Get a RAG notebook's details
    question: What state and experiment history does a RAG notebook have?
  - id: update_rag_notebook_api_v1_rag_notebooks__notebook_id__put
    intent: Rename or redescribe a RAG notebook
    question: How do I rename a RAG notebook?
  - id: delete_rag_notebook_api_v1_rag_notebooks__notebook_id__delete
    intent: Delete a RAG notebook
    question: How do I delete a RAG notebook?
  - id: get_rag_notebook_state_api_v1_rag_notebooks__notebook_id__state_get
    intent: Get a RAG notebook's draft state
    question: What draft configuration is a RAG notebook currently holding?
  - id: set_rag_notebook_state_api_v1_rag_notebooks__notebook_id__state_put
    intent: Set a RAG notebook's draft state
    question: How do I set the draft state of a RAG notebook?
  - id: get_rag_notebook_history_api_v1_rag_notebooks__notebook_id__history_get
    intent: List experiments run from a RAG notebook
    question: Which experiments were run from a RAG notebook?
  phrasing_ops: 8
  slug: arthurai-rag-notebooks-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for RAG provider management
  name: ArthurAI RAG Providers API
  phrasing_intents:
  - id: create_rag_provider_api_v1_tasks__task_id__rag_providers_post
    intent: Register a RAG provider connection
    question: How do I connect a new RAG provider to my retrieval task?
  - id: get_rag_providers_api_v1_tasks__task_id__rag_providers_get
    intent: List RAG provider connections for a task
    question: Which RAG provider connections are configured for my retrieval task?
  - id: get_rag_provider_api_v1_rag_providers__provider_id__get
    intent: Get a RAG provider connection
    question: What authentication method does a specific RAG provider connection use?
  - id: update_rag_provider_api_v1_rag_providers__provider_id__patch
    intent: Update a RAG provider connection
    question: Can I change the authentication config of an existing RAG provider connection?
  - id: delete_rag_provider_api_v1_rag_providers__provider_id__delete
    intent: Delete a RAG provider connection
    question: How do I remove a RAG provider connection from a task?
  - id: list_rag_provider_collections_api_v1_rag_providers__provider_id__collections_get
    intent: List vector collections on a RAG provider
    question: Which vector database collections does my RAG provider support?
  - id: test_rag_provider_connection_api_v1_tasks__task_id__rag_providers_test_connection_post
    intent: Test a RAG provider connection
    question: How do I verify a new RAG provider connection works before saving it?
  - id: execute_similarity_text_search_api_v1_rag_providers__provider_id__similarity_text_search_post
    intent: Run a vector similarity text search
    question: How do I find documents similar to a query using vector similarity?
  phrasing_ops: 10
  slug: arthurai-rag-providers-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for RAG setting management
  name: ArthurAI RAG Settings API
  phrasing_intents:
  - id: create_rag_search_settings
    intent: Create a RAG search settings configuration
    question: How do I add a new RAG search configuration to a task?
  - id: get_task_rag_search_settings_api_v1_tasks__task_id__rag_search_settings_get
    intent: List a task's RAG search settings
    question: Which RAG search settings configurations are attached to a task?
  - id: get_rag_search_setting
    intent: Get a RAG search settings configuration
    question: What settings does a particular RAG search configuration use?
  - id: delete_rag_search_setting
    intent: Delete a RAG search settings configuration
    question: How do I remove a RAG search settings configuration?
  - id: update_rag_search_settings_api_v1_rag_search_settings__setting_configuration_id__patch
    intent: Update a RAG search settings configuration
    question: Can I rename a RAG search settings configuration?
  - id: create_rag_search_settings_version
    intent: Create a version of a RAG settings configuration
    question: How do I add a new version to an existing RAG search settings configuration?
  - id: get_rag_search_setting_configuration_versions_api_v1_rag_search_settings__setting_configuration_id__versions_get
    intent: List versions of a RAG settings configuration
    question: What versions exist for a RAG search settings configuration?
  - id: get_rag_search_setting_version
    intent: Get one version of a RAG settings configuration
    question: What does a specific version of a RAG search settings configuration contain?
  phrasing_ops: 11
  slug: arthurai-rag-settings-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Registration V1 API from ArthurAI — 1 operation(s) for registration v1.
  name: ArthurAI Registration V1 API
  phrasing_intents:
  - id: post_sign_up_user
    intent: Sign up a new user and create default resources
    question: How do I register a new user and get them an invitation email?
  phrasing_ops: 1
  slug: arthurai-registration-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Roles V1 API from ArthurAI — 1 operation(s) for roles v1.
  name: ArthurAI Roles V1 API
  phrasing_intents:
  - id: get_role
    intent: Get a role by ID
    question: How do I look up a role's details from its ID?
  phrasing_ops: 1
  slug: arthurai-roles-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints to manage rules
  name: ArthurAI Rules API
  phrasing_intents:
  - id: get_default_rules_api_v2_default_rules_get
    intent: List default rules
    question: What default rules are currently applied to all tasks?
  - id: create_default_rule_api_v2_default_rules_post
    intent: Create a default rule
    question: How do I block prompt injection across all tasks?
  - id: archive_default_rule_api_v2_default_rules__rule_id__delete
    intent: Archive a default rule
    question: How do I retire a default rule I no longer use?
  - id: search_rules_api_v2_rules_search_post
    intent: Search default and task rules
    question: Which rules are enabled for prompts but not responses?
  phrasing_ops: 4
  slug: arthurai-rules-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for secrets management
  name: ArthurAI Secrets API
  phrasing_intents:
  - id: rotate_secrets_api_v1_secrets_rotation_post
    intent: Rotate the secret store key
    question: How do I rotate the secret store key so old secrets stay decryptable?
  phrasing_ops: 1
  slug: arthurai-secrets-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Sessions API from ArthurAI — 3 operation(s) for sessions.
  name: ArthurAI Sessions API
  phrasing_intents:
  - id: list_sessions_metadata_api_v1_traces_sessions_get
    intent: List session metadata for tasks
    question: Which sessions ran a given set of tasks?
  - id: get_session_traces_api_v1_traces_sessions__session_id__get
    intent: Get the traces in a session
    question: What traces were recorded in a session?
  - id: compute_session_metrics_api_v1_traces_sessions__session_id__metrics_get
    intent: Compute missing metrics for a session
    question: How do I compute metrics for a session that are missing?
  phrasing_ops: 3
  slug: arthurai-sessions-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Settings API from ArthurAI — 1 operation(s) for settings.
  name: ArthurAI Settings API
  phrasing_intents:
  - id: get_display_settings_api_v2_display_settings_get
    intent: Get display settings
    question: What default currency does the cost display use?
  phrasing_ops: 1
  slug: arthurai-settings-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Spans API from ArthurAI — 8 operation(s) for spans.
  name: ArthurAI Spans API
  phrasing_intents:
  - id: query_spans_v1_traces_query_get
    intent: Query traces by task
    question: How do I find traces from a specific task?
  - id: query_spans_with_metrics_v1_traces_metrics__get
    intent: Query traces and compute metrics
    question: Can I get trace metrics computed while querying them?
  - id: query_spans_by_type_v1_spans_query_get
    intent: Query spans of a given type
    question: How do I list only the LLM spans from a task?
  - id: compute_span_metrics_v1_span__span_id__metrics_get
    intent: Compute metrics for one span
    question: How do I compute metrics for a single span?
  - id: list_spans_metadata_api_v1_traces_spans_get
    intent: List lightweight span metadata
    question: Can I get just the metadata for spans matching a filter?
  - id: get_unregistered_root_spans_api_v1_traces_spans_unregistered_get
    intent: List root spans without task IDs
    question: How do I find root spans that were not registered to a task?
  - id: get_span_by_id_api_v1_traces_spans__span_id__get
    intent: Get a single span
    question: How do I fetch one span by its ID?
  - id: compute_span_metrics_api_v1_traces_spans__span_id__metrics_get
    intent: Compute missing metrics for a span
    question: How do I compute missing metrics for a span on demand?
  phrasing_ops: 8
  slug: arthurai-spans-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Stateless Validation API from ArthurAI — 1 operation(s) for stateless validation.
  name: ArthurAI Stateless Validation API
  phrasing_intents:
  - id: stateless_validate_api_v2_validate_post
    intent: Validate text against inline rules
    question: Can I check a model's output for hallucinations without saving anything?
  phrasing_ops: 1
  slug: arthurai-stateless-validation-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints to validate prompt and response for a task
  name: ArthurAI Task Based Validation API
  phrasing_intents:
  - id: validate_prompt_endpoint_api_v2_tasks__task_id__validate_prompt_post
    intent: Validate a prompt against a task's rules
    question: How do I check whether a prompt matches the rules of a task?
  - id: validate_response_endpoint_api_v2_tasks__task_id__validate_response__inference_id__post
    intent: Validate a model's response to a prompt
    question: How do I check whether a model's response is valid for a prompt?
  phrasing_ops: 2
  slug: arthurai-task-based-validation-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints to manage tasks and their rules
  name: ArthurAI Tasks API
  phrasing_intents:
  - id: get_all_tasks_api_v2_tasks_get
    intent: List all tasks (deprecated)
    question: Is the old /api/v2/tasks list still supported?
  - id: create_task_api_v2_tasks_post
    intent: Create a task
    question: How do I register a new task for my agents?
  - id: archive_task_api_v2_tasks__task_id__delete
    intent: Archive a task
    question: How do I archive a task?
  - id: get_task_api_v2_tasks__task_id__get
    intent: Get a task
    question: What are the details of one task?
  - id: unarchive_task_api_v2_tasks__task_id__unarchive_post
    intent: Unarchive a task
    question: Can I bring back an archived task?
  - id: get_agent_tasks_api_v2_agent_tasks_get
    intent: List agentic tasks
    question: Which of my tasks are agentic?
  - id: redirect_to_tasks_api_v2_task_post
    intent: Redirect to the tasks endpoint
    question: Where does the old /api/v2/task redirect to?
  - id: search_tasks_api_v2_tasks_search_post
    intent: Search tasks
    question: How do I find tasks by name or agentic status?
  phrasing_ops: 15
  slug: arthurai-tasks-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Tasks V1 API from ArthurAI — 7 operation(s) for tasks v1.
  name: ArthurAI Tasks V1 API
  phrasing_intents:
  - id: patch_task
    intent: Enable, disable or archive rules on a model's task
    question: Can I disable some rules on a model's task without touching the others?
  - id: delete_task
    intent: Delete a model's task and its platform model
    question: How do I delete a model's task and its corresponding platform model?
  - id: get_task_state_cache
    intent: Get a model's cached task state
    question: What does the control plane currently cache for a model's task state?
  - id: sync_task
    intent: Fetch the latest task state for a model
    question: How do I pull the latest task state for a model from the platform?
  - id: put_task_state_cache
    intent: Upload task state to the control plane cache
    question: How do I cache a fresh copy of a model's task state in the control plane?
  - id: put_task_connection_info
    intent: Upload task connection info
    question: How do I upload the connection information for a model's task?
  - id: get_task_connection_info
    intent: Get a model's task connection info
    question: What connection information does the control plane hold for a model's task?
  - id: delete_connection_info
    intent: Delete a model's task connection info
    question: How do I clear the connection information for a model's task?
  phrasing_ops: 11
  slug: arthurai-tasks-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Tenant Signup API from ArthurAI — 1 operation(s) for tenant signup.
  name: ArthurAI Tenant Signup API
  phrasing_intents:
  - id: create_tenant_signup_api_v2_tenant_signup_post
    intent: Sign up a new tenant organization
    question: How do I sign up a new organization for the demo?
  phrasing_ops: 1
  slug: arthurai-tenant-signup-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Traces API from ArthurAI — 8 operation(s) for traces.
  name: ArthurAI Traces API
  phrasing_intents:
  - id: receive_traces_v1_traces_post
    intent: Receive OpenInference traces over v1
    question: How do I send OpenInference traces to Arthur over the v1 API?
  - id: receive_traces_api_v1_traces_post
    intent: Receive OpenInference traces over the legacy API
    question: How do I send OpenInference traces to Arthur over the legacy API?
  - id: list_traces_metadata_api_v1_traces_get
    intent: List trace metadata for browsing
    question: Can I browse my traces by task or tool without loading every span?
  - id: get_traces_overview_api_v1_traces_overview_post
    intent: Get trace counts, tokens and success rates per task
    question: What is the success rate of each task over a time window?
  - id: get_traces_timeseries_api_v1_traces_overview_timeseries_post
    intent: Get time-series trace metrics for one task
    question: How did one task's trace count and cost trend over time?
  - id: get_trace_by_id_api_v1_traces__trace_id__get
    intent: Get a complete trace with its spans
    question: Can I see the full trace tree of one trace with its spans?
  - id: compute_trace_metrics_api_v1_traces__trace_id__metrics_get
    intent: Compute missing metrics for a trace
    question: Can I compute missing metrics for a trace on demand?
  - id: get_annotation_by_id_api_v1_traces_annotations__annotation_id__get
    intent: Get a trace annotation by id
    question: Can I fetch one trace annotation by its id?
  phrasing_ops: 11
  slug: arthurai-traces-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Transforms API from ArthurAI — 6 operation(s) for transforms.
  name: ArthurAI Transforms API
  phrasing_intents:
  - id: list_transforms_for_task_api_v1_tasks__task_id__traces_transforms_get
    intent: List a task's transforms
    question: Which transforms have been defined for a particular task?
  - id: create_transform_for_task_api_v1_tasks__task_id__traces_transforms_post
    intent: Create a transform for a task
    question: How do I define a new transform that extracts values from a task's traces?
  - id: get_transform_api_v1_traces_transforms__transform_id__get
    intent: Get a transform
    question: What does a specific transform extract and how is it defined?
  - id: update_transform_api_v1_traces_transforms__transform_id__patch
    intent: Update a transform
    question: Can I change the definition of an existing transform?
  - id: delete_transform_api_v1_traces_transforms__transform_id__delete
    intent: Delete a transform
    question: Can I delete a transform that is still used by a continuous eval?
  - id: get_transform_dependents_api_v1_traces_transforms__transform_id__dependents_get
    intent: List resources that depend on a transform
    question: Which continuous evals, agentic experiments or notebooks use a given transform?
  - id: list_transform_versions_api_v1_traces_transforms__transform_id__versions_get
    intent: List a transform's versions
    question: What version snapshots exist for a transform?
  - id: get_transform_version_api_v1_traces_transforms__transform_id__versions__version_id__get
    intent: Get a transform version
    question: Can I inspect the definition of one specific version of a transform?
  phrasing_ops: 10
  slug: arthurai-transforms-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Upsolve V1 API from ArthurAI — 1 operation(s) for upsolve v1.
  name: ArthurAI Upsolve V1 API
  phrasing_intents:
  - id: post_tenant
    intent: Get a JWT for Upsolve AI dashboards
    question: How do I get a JWT to open the Upsolve AI dashboard?
  phrasing_ops: 1
  slug: arthurai-upsolve-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: Endpoints for retrieving token usage
  name: ArthurAI Usage API
  phrasing_intents:
  - id: get_token_usage_api_v2_usage_tokens_get
    intent: Get token usage
    question: How many tokens did my account use today?
  phrasing_ops: 1
  slug: arthurai-usage-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The User Management API from ArthurAI — 1 operation(s) for user management.
  name: ArthurAI User Management API
  phrasing_intents:
  - id: get_me_users_me_get
    intent: Get the current user's identity and roles
    question: Which roles and organization scope does the logged-in user have?
  phrasing_ops: 1
  slug: arthurai-user-management-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Users API from ArthurAI — 2 operation(s) for users.
  name: ArthurAI Users API
  phrasing_intents:
  - id: list_users_metadata_api_v1_traces_users_get
    intent: List user metadata across traces
    question: Which users have traces for a given task?
  - id: get_user_details_api_v1_traces_users__user_id__get
    intent: Get a user's session and trace metadata
    question: What sessions and traces belong to one user?
  phrasing_ops: 2
  slug: arthurai-users-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Users V1 API from ArthurAI — 8 operation(s) for users v1.
  name: ArthurAI Users V1 API
  phrasing_intents:
  - id: get_organization_users
    intent: List users in the organization
    question: Who are the users in my Arthur organization?
  - id: post_organization_user
    intent: Create a user with a password
    question: How do I add a new user to my organization with a password?
  - id: post_organization_user_invite
    intent: Invite a user by email
    question: How do I invite someone to my organization by email?
  - id: get_organization_user_invites
    intent: List pending user invitations
    question: Which user invitations are still pending in my organization?
  - id: resend_organization_user_invite
    intent: Resend a pending user invitation
    question: How do I resend an invitation to someone who hasn't accepted it?
  - id: post_organization_service_account
    intent: Create a service account
    question: How do I create a service account for my organization?
  - id: get_users_me
    intent: Get my own user metadata
    question: What metadata is stored for the user I'm signed in as?
  - id: accept_my_invites
    intent: Accept pending user invitations
    question: How do I accept the invitations waiting for me?
  phrasing_ops: 12
  slug: arthurai-users-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Webhooks V1 API from ArthurAI — 3 operation(s) for webhooks v1.
  name: ArthurAI Webhooks V1 API
  phrasing_intents:
  - id: post_webhook
    intent: Create a webhook in a workspace
    question: How do I send Arthur events to my own endpoint?
  - id: get_workspace_webhooks
    intent: List a workspace's webhooks
    question: Which webhooks are configured in my Arthur workspace?
  - id: post_test_webhook
    intent: Test a webhook in a workspace
    question: Can I fire a test event to a webhook before saving it?
  - id: get_organization_webhooks
    intent: List webhooks across the organization
    question: Which webhooks exist across all my workspaces?
  - id: get_webhook
    intent: Get a webhook
    question: What URL and body does a specific webhook use?
  - id: patch_webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 7
  slug: arthurai-webhooks-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Workspaces V1 API from ArthurAI — 3 operation(s) for workspaces v1.
  name: ArthurAI Workspaces V1 API
  phrasing_intents:
  - id: get_workspace
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: patch_workspace
    intent: Rename a workspace
    question: Can I rename a workspace?
  - id: delete_workspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: workspace_get_statistics
    intent: Get workspace statistics
    question: How many projects and users are in a workspace?
  - id: post_workspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: get_workspaces
    intent: List workspaces
    question: Which workspaces exist in my organization?
  phrasing_ops: 6
  slug: arthurai-workspaces-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Dashboards V1 API from ArthurAI — 3 operation(s) for dashboards v1.
  name: ArthurAI Dashboards V1 API
  phrasing_intents:
  - id: workspace_create_dashboard
    intent: Create a custom dashboard
    question: How do I create a new dashboard that shows metrics from several models?
  - id: workspace_list_dashboards
    intent: List dashboards in a workspace
    question: Which dashboards exist in my workspace?
  - id: get_dashboard
    intent: Get a dashboard
    question: How do I see the charts and settings of one dashboard?
  - id: update_dashboard
    intent: Update a dashboard's members or visibility
    question: Can I change which models a dashboard includes?
  - id: delete_dashboard
    intent: Delete a dashboard
    question: How do I remove a dashboard I no longer need?
  - id: get_dashboard_upsolve_token
    intent: Get an Upsolve JWT for a dashboard
    question: How do I get a token to query a dashboard's data in Upsolve?
  phrasing_ops: 6
  slug: arthurai-dashboards-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Discovery Runs V1 API from ArthurAI — 4 operation(s) for discovery runs v1.
  name: ArthurAI Discovery Runs V1 API
  phrasing_intents:
  - id: put_discovery_run_outcome
    intent: Record the outcome of a discovery run
    question: Did my discovery job run find any devices?
  - id: list_discovery_runs
    intent: List discovery scan attempts
    question: Which discovery scans have run across my organization?
  - id: get_discovery_run
    intent: Get a discovery scan attempt
    question: What did one discovery run find and how many errors did it report?
  - id: list_discovery_source_runs
    intent: List discovery attempts for a source
    question: What discovery runs have been attempted against a particular source?
  phrasing_ops: 4
  slug: arthurai-discovery-runs-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: The Discovery Sources V1 API from ArthurAI — 14 operation(s) for discovery sources v1.
  name: ArthurAI Discovery Sources V1 API
  phrasing_intents:
  - id: list_discovery_source_types
    intent: List discovery source types
    question: Which vendors can I connect to as discovery sources?
  - id: get_discovery_source_type
    intent: Get a discovery source type
    question: What fields does a particular vendor's discovery source type expect?
  - id: create_discovery_source
    intent: Create a discovery source
    question: How do I connect a new discovery source to my organization?
  - id: list_discovery_sources
    intent: List discovery sources
    question: Which discovery sources are connected to my organization?
  - id: get_discovery_source
    intent: Get a discovery source
    question: What are the current settings of one discovery source?
  - id: update_discovery_source
    intent: Update a discovery source
    question: Can I rename a discovery source or change its credentials?
  - id: delete_discovery_source
    intent: Delete a discovery source
    question: How do I remove a discovery source from my organization?
  - id: test_discovery_source
    intent: Test a discovery source connection
    question: Can I test a discovery source's connection before saving its configs?
  phrasing_ops: 20
  slug: arthurai-discovery-sources-v1-api
- baseURL: https://platform.arthur.ai/api
  baseurl_source: declared
  description: 'Endpoints to run guardrail rules against a prompt and its response. Task validation (`/tasks/{task_id}/validate_prompt`, `/tasks/{task_id}/validate_response/{inference_id}`) scores against the task''s '
  name: ArthurAI Validation API
  slug: arthurai-validation-api
artifact_total: 389
asyncapis:
- description: ''
  name: Arthurai Webhooks
  slug: arthurai-webhooks
collections:
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery API
  slug: open-arthurai-agent-discovery-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Agentic Experiments API
  slug: open-arthurai-agentic-experiments-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Agentic Notebooks API
  slug: open-arthurai-agentic-notebooks-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Agents V1 API
  slug: open-arthurai-agents-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Alert Rules V1 API
  slug: open-arthurai-alert-rules-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Alerts V1 API
  slug: open-arthurai-alerts-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery API Keys API
  slug: open-arthurai-api-keys-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Authorization V1 API
  slug: open-arthurai-authorization-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Chatbot API
  slug: open-arthurai-chatbot-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Configuration API
  slug: open-arthurai-configuration-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Connector Schemas V1 API
  slug: open-arthurai-connector-schemas-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Connectors V1 API
  slug: open-arthurai-connectors-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Continuous Eval Test Runs API
  slug: open-arthurai-continuous-eval-test-runs-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Continuous Evals API
  slug: open-arthurai-continuous-evals-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Custom Aggregation Tests V1 API
  slug: open-arthurai-custom-aggregation-tests-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Custom Aggregations V1 API
  slug: open-arthurai-custom-aggregations-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Data Plane Associations V1 API
  slug: open-arthurai-data-plane-associations-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Data Planes V1 API
  slug: open-arthurai-data-planes-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Data Retrieval V1 API
  slug: open-arthurai-data-retrieval-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Datasets API
  slug: open-arthurai-datasets-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Datasets V1 API
  slug: open-arthurai-datasets-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Default Validation API
  slug: open-arthurai-default-validation-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Demo API
  slug: open-arthurai-demo-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Engine Config API
  slug: open-arthurai-engine-config-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Feature Flags V1 API
  slug: open-arthurai-feature-flags-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Feedback API
  slug: open-arthurai-feedback-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Groups V1 API
  slug: open-arthurai-groups-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Health API
  slug: open-arthurai-health-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Inferences API
  slug: open-arthurai-inferences-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Jobs V1 API
  slug: open-arthurai-jobs-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery LLMEvals API
  slug: open-arthurai-llmevals-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Metric Functions V1 API
  slug: open-arthurai-metric-functions-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Metrics V1 API
  slug: open-arthurai-metrics-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery ML Evals API
  slug: open-arthurai-ml-evals-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Model Providers API
  slug: open-arthurai-model-providers-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Models V1 API
  slug: open-arthurai-models-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Notebooks API
  slug: open-arthurai-notebooks-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery OAuth V1 API
  slug: open-arthurai-oauth-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Organizations V1 API
  slug: open-arthurai-organizations-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Policies V1 API
  slug: open-arthurai-policies-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Projects V1 API
  slug: open-arthurai-projects-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Prompt Experiments API
  slug: open-arthurai-prompt-experiments-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Prompts API
  slug: open-arthurai-prompts-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery RAG Experiments API
  slug: open-arthurai-rag-experiments-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery RAG Notebooks API
  slug: open-arthurai-rag-notebooks-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery RAG Providers API
  slug: open-arthurai-rag-providers-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery RAG Settings API
  slug: open-arthurai-rag-settings-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Registration V1 API
  slug: open-arthurai-registration-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Roles V1 API
  slug: open-arthurai-roles-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Rules API
  slug: open-arthurai-rules-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Secrets API
  slug: open-arthurai-secrets-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Sessions API
  slug: open-arthurai-sessions-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Settings API
  slug: open-arthurai-settings-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Spans API
  slug: open-arthurai-spans-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Stateless Validation API
  slug: open-arthurai-stateless-validation-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Task Based Validation API
  slug: open-arthurai-task-based-validation-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Tasks API
  slug: open-arthurai-tasks-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Tasks V1 API
  slug: open-arthurai-tasks-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Tenant Signup API
  slug: open-arthurai-tenant-signup-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Traces API
  slug: open-arthurai-traces-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Transforms API
  slug: open-arthurai-transforms-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Upsolve V1 API
  slug: open-arthurai-upsolve-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Usage API
  slug: open-arthurai-usage-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery User Management API
  slug: open-arthurai-user-management-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Users API
  slug: open-arthurai-users-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Users V1 API
  slug: open-arthurai-users-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Webhooks V1 API
  slug: open-arthurai-webhooks-v1-api
- collection_type: open
  name: Arthur GenAI Engine Agent Discovery Workspaces V1 API
  slug: open-arthurai-workspaces-v1-api
common:
- group: operate
  href: https://artifacts.apis.io/arthurai/changelog/arthurai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arthurai-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.arthur.ai/changelog
- group: agent
  href: https://artifacts.apis.io/arthurai/agentic-access/arthurai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arthurai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arthurai/finops/arthurai-finops.yml
  title: ''
  type: FinOps
  url: finops/arthurai-finops.yml
- group: design
  href: https://artifacts.apis.io/arthurai/rules/arthurai-rules.yml
  title: ''
  type: Spectral
  url: rules/arthurai-rules.yml
- group: design
  href: https://artifacts.apis.io/arthurai/json-ld/arthurai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arthurai-context.jsonld
- group: design
  href: https://artifacts.apis.io/arthurai/vocabulary/arthurai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arthurai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arthurai/llms/arthurai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arthurai-llms.txt
- group: other
  href: https://artifacts.apis.io/arthurai/hosts/arthurai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arthurai-hosts.yml
- group: build
  href: https://artifacts.apis.io/arthurai/integrations/arthurai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arthurai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arthurai/vendors/arthurai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arthurai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.arthur.ai/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.arthur.ai/team
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arthur.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/arthurai/plans/arthurai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arthurai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/arthurai/capabilities/arthurai-capability-edges.yml
  title: ArthurAI Business Capability Map
  type: CapabilityMap
  url: capabilities/arthurai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.arthur.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arthur.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arthur.ai
- group: docs
  title: ''
  type: APIReference
  url: https://platform.arthur.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arthur.ai/docs/welcome-to-arthur-quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.arthur.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arthur-ai
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/ZuJuZJucyG
- group: start
  title: ''
  type: SignUp
  url: https://engine.platform.arthur.ai/welcome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arthur.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arthur.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arthur.ai
- group: agent
  href: https://artifacts.apis.io/arthurai/llms/arthur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arthur-llms.txt
- group: build
  href: https://artifacts.apis.io/arthurai/packages/arthurai-packages.yml
  title: ''
  type: Packages
  url: packages/arthurai-packages.yml
- group: build
  href: https://artifacts.apis.io/arthurai/packages/arthurai-packages.yml
  title: ''
  type: SDKs
  url: packages/arthurai-packages.yml
- group: agent
  href: https://artifacts.apis.io/arthurai/well-known/arthurai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arthurai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/arthurai/mcp/arthurai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arthurai-mcp.yml
- group: other
  href: https://artifacts.apis.io/arthurai/overlays/arthurai-scope-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthurai-scope-overlay.yaml
- group: design
  href: https://artifacts.apis.io/arthurai/conformance/arthurai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arthurai-conformance.yml
- group: design
  href: https://artifacts.apis.io/arthurai/errors/arthurai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arthurai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arthurai/lifecycle/arthurai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arthurai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/arthurai/lifecycle/arthurai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arthurai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arthurai/conventions/arthurai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arthurai-conventions.yml
- group: design
  href: https://artifacts.apis.io/arthurai/data-model/arthurai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arthurai-data-model.yml
- group: design
  href: https://artifacts.apis.io/arthurai/asyncapi/arthurai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arthurai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/arthurai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/arthurai/security/arthurai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arthurai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arthurai/scopes/arthurai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arthurai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/arthurai/authentication/arthurai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arthurai-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/arthurai/terms/arthurai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arthurai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arthurai/privacy/arthurai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arthurai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arthurai/eligibility/arthurai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arthurai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arthurai/ai-preferences/arthurai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arthurai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arthurai/data-license/arthurai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arthurai-data-license.yml
created: '2026-07-17'
description: 'Arthur is an enterprise AI governance and observability platform — an "AI control plane" to detect, govern, and improve AI across an organization. It provides agent discovery across OTEL/MCP/network/cloud APIs, end-to-end agentic tracing and observability, LLM-as-a-judge evaluations, guardrail rules that validate prompts and responses, and organization-wide monitoring policies. Arthur exposes two public REST APIs: Arthur Scope (observability, connectors, datasets, metrics, alerts, and policy governance) authenticated with OAuth2, and the Arthur GenAI Engine (tasks, guardrail rules, prompt and response validation, inferences, and feedback) authenticated with a bearer API key. Deployable as SaaS, hybrid, or on-premises, with first-party Python SDKs and an official Claude Code onboarding skill.'
finops:
- has_sources: true
  method: derived
  name: ArthurAI Finops
  primary_unit: subscription
  service_category: ''
  slug: arthurai-finops
  template: false
image: https://www.arthur.ai/favicon.ico
json_schemas:
- name: AgentRegistrationResponse
  property_count: 13
  slug: arthurai-agent-registration-response
- name: AgentResponse
  property_count: 30
  slug: arthurai-agent-response
- name: AgenticAnnotationAnalyticsResponse
  property_count: 2
  slug: arthurai-agentic-annotation-analytics-response
- name: AgenticAnnotationRequest
  property_count: 2
  slug: arthurai-agentic-annotation-request
- name: AgenticAnnotationResponse
  property_count: 15
  slug: arthurai-agentic-annotation-response
- name: AgenticExperimentDetail
  property_count: 17
  slug: arthurai-agentic-experiment-detail
- name: AgenticExperimentListResponse
  property_count: 5
  slug: arthurai-agentic-experiment-list-response
- name: AgenticExperimentSummary
  property_count: 14
  slug: arthurai-agentic-experiment-summary
- name: AgenticNotebookDetail
  property_count: 8
  slug: arthurai-agentic-notebook-detail
- name: AgenticNotebookListResponse
  property_count: 5
  slug: arthurai-agentic-notebook-list-response
- name: AgenticNotebookStateResponse
  property_count: 5
  slug: arthurai-agentic-notebook-state-response
- name: AgenticPromptRunResponse
  property_count: 6
  slug: arthurai-agentic-prompt-run-response
- name: AgenticPrompt
  property_count: 11
  slug: arthurai-agentic-prompt
- name: AgenticTestCaseListResponse
  property_count: 5
  slug: arthurai-agentic-test-case-list-response
- name: AlertRule
  property_count: 15
  slug: arthurai-alert-rule
- name: AlertRuleSQLValidationResp
  property_count: 4
  slug: arthurai-alert-rule-sqlvalidation-resp
- name: AlertRuleTimelineList
  property_count: 5
  slug: arthurai-alert-rule-timeline-list
- name: Alert
  property_count: 16
  slug: arthurai-alert
- name: ApiKeyResponse
  property_count: 8
  slug: arthurai-api-key-response
- name: ApplicationConfigurationResponse
  property_count: 6
  slug: arthurai-application-configuration-response
- name: ApplicationConfigurationUpdateRequest
  property_count: 5
  slug: arthurai-application-configuration-update-request
- name: AttestationRecord
  property_count: 9
  slug: arthurai-attestation-record
- name: AvailableDataset
  property_count: 12
  slug: arthurai-available-dataset
- name: BaseCompletionRequest
  property_count: 1
  slug: arthurai-base-completion-request
- name: Body_upload_certificate_api_v2_demo_certificate_post
  property_count: 1
  slug: arthurai-body-upload-certificate-api-v2-demo-certificate-post
- name: BuiltinValidationRequest
  property_count: 4
  slug: arthurai-builtin-validation-request
- name: BuiltinValidationResponse
  property_count: 1
  slug: arthurai-builtin-validation-response
- name: CertificateUploadResponse
  property_count: 2
  slug: arthurai-certificate-upload-response
- name: ChatbotConfigResponse
  property_count: 4
  slug: arthurai-chatbot-config-response
- name: ChatbotConfigUpdateRequest
  property_count: 3
  slug: arthurai-chatbot-config-update-request
- name: ChatbotRequest
  property_count: 2
  slug: arthurai-chatbot-request
- name: CompletionRequest
  property_count: 6
  slug: arthurai-completion-request
- name: ConnectionCheckResult
  property_count: 2
  slug: arthurai-connection-check-result
- name: ConnectorCheckResult
  property_count: 2
  slug: arthurai-connector-check-result
- name: ConnectorSpecSchema
  property_count: 6
  slug: arthurai-connector-spec-schema
- name: ConnectorSpec
  property_count: 11
  slug: arthurai-connector-spec
- name: ContinuousEvalCreateRequest
  property_count: 9
  slug: arthurai-continuous-eval-create-request
- name: ContinuousEvalResponse
  property_count: 13
  slug: arthurai-continuous-eval-response
- name: ContinuousEvalTestRunResponse
  property_count: 12
  slug: arthurai-continuous-eval-test-run-response
- name: ContinuousEvalVariableMappingResponse
  property_count: 3
  slug: arthurai-continuous-eval-variable-mapping-response
- name: CreateAgenticExperimentRequest
  property_count: 8
  slug: arthurai-create-agentic-experiment-request
- name: CreateAgenticNotebookRequest
  property_count: 3
  slug: arthurai-create-agentic-notebook-request
- name: CreateAgenticPromptRequest
  property_count: 5
  slug: arthurai-create-agentic-prompt-request
- name: CreateEvalRequest
  property_count: 4
  slug: arthurai-create-eval-request
- name: CreateMLEvalRequest
  property_count: 2
  slug: arthurai-create-mleval-request
- name: CreateNotebookRequest
  property_count: 3
  slug: arthurai-create-notebook-request
- name: CreatePromptExperimentRequest
  property_count: 7
  slug: arthurai-create-prompt-experiment-request
- name: CreateRagExperimentRequest
  property_count: 6
  slug: arthurai-create-rag-experiment-request
- name: CreateRagNotebookRequest
  property_count: 3
  slug: arthurai-create-rag-notebook-request
- name: CreateTestRunRequest
  property_count: 1
  slug: arthurai-create-test-run-request
- name: CreatedAlerts
  property_count: 2
  slug: arthurai-created-alerts
- name: CustomAggregationSpecSchema
  property_count: 8
  slug: arthurai-custom-aggregation-spec-schema
- name: CustomAggregationTestSpec
  property_count: 15
  slug: arthurai-custom-aggregation-test-spec
- name: DataPlaneAssociation
  property_count: 7
  slug: arthurai-data-plane-association
- name: DataPlane
  property_count: 10
  slug: arthurai-data-plane
- name: DataRetrievalOperation
  property_count: 4
  slug: arthurai-data-retrieval-operation
- name: DatasetResponse
  property_count: 8
  slug: arthurai-dataset-response
- name: Dataset
  property_count: 12
  slug: arthurai-dataset
- name: DatasetVersionResponse
  property_count: 9
  slug: arthurai-dataset-version-response
- name: DefaultModelProvider
  property_count: 2
  slug: arthurai-default-model-provider
- name: DemoTaskSignupResponse
  property_count: 4
  slug: arthurai-demo-task-signup-response
- name: DiscoverAndPollResponse
  property_count: 3
  slug: arthurai-discover-and-poll-response
- name: DisplaySettingsResponse
  property_count: 3
  slug: arthurai-display-settings-response
- name: EngineConfigResponse
  property_count: 1
  slug: arthurai-engine-config-response
- name: EnrichedTaskResponse
  property_count: 13
  slug: arthurai-enriched-task-response
- name: EvalRunResponse
  property_count: 3
  slug: arthurai-eval-run-response
- name: Eval
  property_count: 11
  slug: arthurai-eval
- name: ExecutePollingResponse
  property_count: 2
  slug: arthurai-execute-polling-response
- name: ExtendedRole
  property_count: 11
  slug: arthurai-extended-role
- name: FeedbackRequest
  property_count: 4
  slug: arthurai-feedback-request
- name: Group
  property_count: 8
  slug: arthurai-group
- name: HealthStatus
  property_count: 3
  slug: arthurai-health-status
- name: InferenceFeedbackResponse
  property_count: 8
  slug: arthurai-inference-feedback-response
- name: InfiniteResourceList[AlertGroup]
  property_count: 2
  slug: arthurai-infinite-resource-list-alert-group
- name: InfiniteResourceList[Alert]
  property_count: 2
  slug: arthurai-infinite-resource-list-alert
- name: InfiniteResourceList[Job]
  property_count: 2
  slug: arthurai-infinite-resource-list-job
- name: InfrastructureList
  property_count: 1
  slug: arthurai-infrastructure-list
- name: JobDequeueParameters
  property_count: 2
  slug: arthurai-job-dequeue-parameters
- name: JobRun
  property_count: 6
  slug: arthurai-job-run
- name: Job
  property_count: 20
  slug: arthurai-job
- name: ListAgenticAnnotationsResponse
  property_count: 2
  slug: arthurai-list-agentic-annotations-response
- name: ListContinuousEvalTestRunsResponse
  property_count: 2
  slug: arthurai-list-continuous-eval-test-runs-response
- name: ListRagSearchSettingConfigurationVersionsResponse
  property_count: 2
  slug: arthurai-list-rag-search-setting-configuration-versions-response
- name: ListRagSearchSettingConfigurationsResponse
  property_count: 2
  slug: arthurai-list-rag-search-setting-configurations-response
- name: LLMEvalsVersionListResponse
  property_count: 2
  slug: arthurai-llmevals-version-list-response
- name: LLMGetAllMetadataListResponse
  property_count: 2
  slug: arthurai-llmget-all-metadata-list-response
- name: MeResponse
  property_count: 4
  slug: arthurai-me-response
- name: MetricsUploadResult
  property_count: 4
  slug: arthurai-metrics-upload-result
- name: MetricsUpload
  property_count: 1
  slug: arthurai-metrics-upload
- name: MetricsVersion
  property_count: 6
  slug: arthurai-metrics-version
- name: ModelGovernanceView
  property_count: 13
  slug: arthurai-model-governance-view
- name: ModelProviderEvalDefaults
  property_count: 3
  slug: arthurai-model-provider-eval-defaults
- name: ModelProviderWhitelist
  property_count: 3
  slug: arthurai-model-provider-whitelist
- name: ModelReasoningOptions
  property_count: 4
  slug: arthurai-model-reasoning-options
- name: Model
  property_count: 16
  slug: arthurai-model
- name: MuteUnregisteredAgentsRequest
  property_count: 4
  slug: arthurai-mute-unregistered-agents-request
- name: NewApiKeyRequest
  property_count: 2
  slug: arthurai-new-api-key-request
- name: NewDatasetVersionRequest
  property_count: 4
  slug: arthurai-new-dataset-version-request
- name: NewMetricRequest
  property_count: 4
  slug: arthurai-new-metric-request
- name: NewRuleRequest
  property_count: 5
  slug: arthurai-new-rule-request
- name: NewTraceTransformRequest
  property_count: 3
  slug: arthurai-new-trace-transform-request
- name: NotebookDetail
  property_count: 8
  slug: arthurai-notebook-detail
- name: NotebookListResponse
  property_count: 5
  slug: arthurai-notebook-list-response
- name: NotebookState
  property_count: 5
  slug: arthurai-notebook-state-output
- name: OrganizationBulkUnregisteredAgentsResponse
  property_count: 3
  slug: arthurai-organization-bulk-unregistered-agents-response
- name: Organization
  property_count: 4
  slug: arthurai-organization
- name: PatchAlertRule
  property_count: 8
  slug: arthurai-patch-alert-rule
- name: PatchConnectorSpec
  property_count: 3
  slug: arthurai-patch-connector-spec
- name: PatchCustomAggregationSpecSchema
  property_count: 2
  slug: arthurai-patch-custom-aggregation-spec-schema
- name: PatchDataPlane
  property_count: 4
  slug: arthurai-patch-data-plane
- name: PatchDataset
  property_count: 3
  slug: arthurai-patch-dataset
- name: PatchGroup
  property_count: 2
  slug: arthurai-patch-group
- name: PatchJob
  property_count: 1
  slug: arthurai-patch-job
- name: PatchModel
  property_count: 4
  slug: arthurai-patch-model
- name: PatchOrganization
  property_count: 1
  slug: arthurai-patch-organization
- name: PatchProject
  property_count: 2
  slug: arthurai-patch-project
- name: PatchTaskRequest
  property_count: 4
  slug: arthurai-patch-task-request
- name: PermissionsRequest
  property_count: 1
  slug: arthurai-permissions-request
- name: PolicyAlertRule
  property_count: 13
  slug: arthurai-policy-alert-rule
- name: PolicyAssignmentDetail
  property_count: 13
  slug: arthurai-policy-assignment-detail
- name: PolicyAssignment
  property_count: 13
  slug: arthurai-policy-assignment
- name: PolicyAttestationRule
  property_count: 8
  slug: arthurai-policy-attestation-rule
- name: Policy
  property_count: 13
  slug: arthurai-policy
- name: PostAlertLogs
  property_count: 1
  slug: arthurai-post-alert-logs
- name: PostAlertRule
  property_count: 8
  slug: arthurai-post-alert-rule
- name: PostConnectorSpec
  property_count: 5
  slug: arthurai-post-connector-spec
- name: PostCustomAggregationSpecSchema
  property_count: 5
  slug: arthurai-post-custom-aggregation-spec-schema
- name: PostDataPlaneAssociation
  property_count: 2
  slug: arthurai-post-data-plane-association
- name: PostDataPlane
  property_count: 4
  slug: arthurai-post-data-plane
- name: PostDataRetrievalOperation
  property_count: 4
  slug: arthurai-post-data-retrieval-operation
- name: PostDataset
  property_count: 6
  slug: arthurai-post-dataset
- name: PostGroup
  property_count: 3
  slug: arthurai-post-group
- name: PostLinkTaskRequest
  property_count: 3
  slug: arthurai-post-link-task-request
- name: PostMetricsQuery
  property_count: 5
  slug: arthurai-post-metrics-query
- name: PostMetricsVersions
  property_count: 2
  slug: arthurai-post-metrics-versions
- name: PostModel
  property_count: 5
  slug: arthurai-post-model
- name: PostProject
  property_count: 2
  slug: arthurai-post-project
- name: PostRoleBinding
  property_count: 3
  slug: arthurai-post-role-binding
- name: PostTaskRequest
  property_count: 5
  slug: arthurai-post-task-request
- name: PostUpsolveTenant
  property_count: 3
  slug: arthurai-post-upsolve-tenant
- name: Project
  property_count: 8
  slug: arthurai-project
- name: PromptCompletionRequest
  property_count: 3
  slug: arthurai-prompt-completion-request
- name: PromptExperimentDetail
  property_count: 17
  slug: arthurai-prompt-experiment-detail
- name: PromptExperimentListResponse
  property_count: 5
  slug: arthurai-prompt-experiment-list-response
- name: PromptExperimentSummary
  property_count: 14
  slug: arthurai-prompt-experiment-summary
- name: PromptValidationRequest
  property_count: 3
  slug: arthurai-prompt-validation-request
- name: PromptVersionResultListResponse
  property_count: 5
  slug: arthurai-prompt-version-result-list-response
- name: PutAvailableDataset
  property_count: 6
  slug: arthurai-put-available-dataset
- name: PutCustomAggregationSpecSchema
  property_count: 3
  slug: arthurai-put-custom-aggregation-spec-schema
- name: PutModelMetricsSchedule
  property_count: 3
  slug: arthurai-put-model-metrics-schedule
- name: PutModelProviderCredentials
  property_count: 11
  slug: arthurai-put-model-provider-credentials
- name: PutModelProviderEvalDefaults
  property_count: 2
  slug: arthurai-put-model-provider-eval-defaults
- name: PutRetrievedData
  property_count: 1
  slug: arthurai-put-retrieved-data
- name: PutTaskStateCacheRequest
  property_count: 4
  slug: arthurai-put-task-state-cache-request
- name: QueryFeedbackResponse
  property_count: 5
  slug: arthurai-query-feedback-response
- name: QueryInferencesResponse
  property_count: 2
  slug: arthurai-query-inferences-response
- name: QuerySpansResponse
  property_count: 2
  slug: arthurai-query-spans-response
- name: QueryTracesWithMetricsResponse
  property_count: 2
  slug: arthurai-query-traces-with-metrics-response
- name: RagConfigResultListResponse
  property_count: 5
  slug: arthurai-rag-config-result-list-response
- name: RagExperimentDetail
  property_count: 16
  slug: arthurai-rag-experiment-detail
- name: RagExperimentListResponse
  property_count: 5
  slug: arthurai-rag-experiment-list-response
- name: RagExperimentSummary
  property_count: 14
  slug: arthurai-rag-experiment-summary
- name: RagNotebookDetail
  property_count: 8
  slug: arthurai-rag-notebook-detail
- name: RagNotebookListResponse
  property_count: 5
  slug: arthurai-rag-notebook-list-response
- name: RagNotebookStateResponse
  property_count: 4
  slug: arthurai-rag-notebook-state-response
- name: RagProviderConfigurationRequest
  property_count: 3
  slug: arthurai-rag-provider-configuration-request
- name: RagProviderConfigurationResponse
  property_count: 7
  slug: arthurai-rag-provider-configuration-response
- name: RagProviderConfigurationUpdateRequest
  property_count: 3
  slug: arthurai-rag-provider-configuration-update-request
- name: RagSearchSettingConfigurationNewVersionRequest
  property_count: 2
  slug: arthurai-rag-search-setting-configuration-new-version-request
- name: RagSearchSettingConfigurationRequest
  property_count: 5
  slug: arthurai-rag-search-setting-configuration-request
- name: RagSearchSettingConfigurationResponse
  property_count: 10
  slug: arthurai-rag-search-setting-configuration-response
- name: RagSearchSettingConfigurationVersionResponse
  property_count: 7
  slug: arthurai-rag-search-setting-configuration-version-response
- name: RagTestCaseListResponse
  property_count: 5
  slug: arthurai-rag-test-case-list-response
- name: RegisterUnregisteredAgentRequest
  property_count: 3
  slug: arthurai-register-unregistered-agent-request
- name: RegisterUser
  property_count: 2
  slug: arthurai-register-user
- name: ResourceList[AggregationSpecSchema]
  property_count: 2
  slug: arthurai-resource-list-aggregation-spec-schema
- name: ResourceList[AlertLog]
  property_count: 2
  slug: arthurai-resource-list-alert-log
- name: ResourceList[AlertRule]
  property_count: 2
  slug: arthurai-resource-list-alert-rule
- name: ResourceList[AvailableDataset]
  property_count: 2
  slug: arthurai-resource-list-available-dataset
- name: ResourceList[ConnectorSpec]
  property_count: 2
  slug: arthurai-resource-list-connector-spec
- name: ResourceList[ConnectorType]
  property_count: 2
  slug: arthurai-resource-list-connector-type
- name: ResourceList[CustomAggregationSpecSchema]
  property_count: 2
  slug: arthurai-resource-list-custom-aggregation-spec-schema
- name: ResourceList[DataPlaneAssociation]
  property_count: 2
  slug: arthurai-resource-list-data-plane-association
- name: ResourceList[DataPlane]
  property_count: 2
  slug: arthurai-resource-list-data-plane
- name: ResourceList[GroupMembership]
  property_count: 2
  slug: arthurai-resource-list-group-membership
- name: ResourceList[Group]
  property_count: 2
  slug: arthurai-resource-list-group
- name: ResourceList[JobError]
  property_count: 2
  slug: arthurai-resource-list-job-error
- name: ResourceList[MetricsVersion]
  property_count: 2
  slug: arthurai-resource-list-metrics-version
- name: ResourceList[Model]
  property_count: 2
  slug: arthurai-resource-list-model
- name: ResourceList[Permission]
  property_count: 2
  slug: arthurai-resource-list-permission
- name: ResourceList[Project]
  property_count: 2
  slug: arthurai-resource-list-project
- name: ResourceList[RoleBinding]
  property_count: 2
  slug: arthurai-resource-list-role-binding
- name: ResourceList[Role]
  property_count: 2
  slug: arthurai-resource-list-role
- name: ResourceList[User]
  property_count: 2
  slug: arthurai-resource-list-user
- name: ResponseValidationRequest
  property_count: 3
  slug: arthurai-response-validation-request
- name: RoleBinding
  property_count: 8
  slug: arthurai-role-binding
- name: RuleResponse
  property_count: 10
  slug: arthurai-rule-response
- name: SearchRagProviderCollectionsResponse
  property_count: 2
  slug: arthurai-search-rag-provider-collections-response
- name: SearchRagProviderConfigurationsResponse
  property_count: 2
  slug: arthurai-search-rag-provider-configurations-response
- name: SearchRulesRequest
  property_count: 5
  slug: arthurai-search-rules-request
- name: SearchRulesResponse
  property_count: 2
  slug: arthurai-search-rules-response
- name: SearchTasksRequest
  property_count: 5
  slug: arthurai-search-tasks-request
- name: SensitiveDataPlane
  property_count: 12
  slug: arthurai-sensitive-data-plane
- name: SessionListResponse
  property_count: 3
  slug: arthurai-session-list-response
- name: SessionTracesResponse
  property_count: 4
  slug: arthurai-session-traces-response
- name: SpanListResponse
  property_count: 3
  slug: arthurai-span-list-response
- name: SpanWithMetricsResponse
  property_count: 24
  slug: arthurai-span-with-metrics-response
- name: SyntheticDataConversationRequest
  property_count: 8
  slug: arthurai-synthetic-data-conversation-request
- name: SyntheticDataGenerationRequest
  property_count: 6
  slug: arthurai-synthetic-data-generation-request
- name: SyntheticDataGenerationResponse
  property_count: 5
  slug: arthurai-synthetic-data-generation-response
- name: TaskConnectionInfo
  property_count: 4
  slug: arthurai-task-connection-info
- name: TaskReadResponse
  property_count: 6
  slug: arthurai-task-read-response
- name: TaskResponse
  property_count: 11
  slug: arthurai-task-response
- name: TenantSignupRequest
  property_count: 3
  slug: arthurai-tenant-signup-request
- name: TestCaseListResponse
  property_count: 5
  slug: arthurai-test-case-list-response
- name: TokenUsageResponse
  property_count: 3
  slug: arthurai-token-usage-response
- name: TraceListResponse
  property_count: 3
  slug: arthurai-trace-list-response
- name: TraceOverviewRequest
  property_count: 3
  slug: arthurai-trace-overview-request
- name: TraceResponse
  property_count: 13
  slug: arthurai-trace-response
- name: TraceTimeSeriesRequest
  property_count: 4
  slug: arthurai-trace-time-series-request
- name: TraceTransformResponse
  property_count: 7
  slug: arthurai-trace-transform-response
- name: TraceTransformUpdateRequest
  property_count: 3
  slug: arthurai-trace-transform-update-request
- name: TraceTransformVersionResponse
  property_count: 5
  slug: arthurai-trace-transform-version-response
- name: TraceUserMetadataResponse
  property_count: 15
  slug: arthurai-trace-user-metadata-response
- name: TransformDependents
  property_count: 3
  slug: arthurai-transform-dependents
- name: TransformExtractionResponseList
  property_count: 3
  slug: arthurai-transform-extraction-response-list
- name: UnregisteredAgentsSummary
  property_count: 4
  slug: arthurai-unregistered-agents-summary
- name: UnregisteredRootSpansResponse
  property_count: 2
  slug: arthurai-unregistered-root-spans-response
- name: UnsavedPromptRenderingRequest
  property_count: 2
  slug: arthurai-unsaved-prompt-rendering-request
- name: UpdateAgenticNotebookRequest
  property_count: 2
  slug: arthurai-update-agentic-notebook-request
- name: UpdateContinuousEvalRequest
  property_count: 8
  slug: arthurai-update-continuous-eval-request
- name: UpdateNotebookRequest
  property_count: 2
  slug: arthurai-update-notebook-request
- name: UpdateRagNotebookRequest
  property_count: 2
  slug: arthurai-update-rag-notebook-request
- name: UpsolveToken
  property_count: 3
  slug: arthurai-upsolve-token
- name: ValidationResult
  property_count: 4
  slug: arthurai-validation-result
- name: ValidationResults
  property_count: 1
  slug: arthurai-validation-results
jsonld:
- class_count: 120
  name: Arthurai Context
  property_count: 195
  slug: arthurai-context
layout: provider
modified: '2026-07-18'
name: ArthurAI
nav: Providers
network: true
overview: 'ArthurAI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including Agent Discovery API, Agentic Experiments API, Agentic Notebooks API, and 70 more. Tagged areas include Company, Artificial Intelligence, AI Governance, AI Observability, and LLM Evaluation.


  The ArthurAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ArthurAI''s developer surface includes changelog, pricing, documentation, API reference, getting-started guide, engineering blog, support, and 43 more developer resources.'
plans:
- name: ArthurAI Plans Pricing
  plan_count: 3
  slug: arthurai-plans-pricing
- name: ArthurAI Price Estimates
  plan_count: 0
  slug: arthurai-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ArthurAI API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 21
  slug: arthurai-rules
scopes:
- name: ArthurAI Scopes
  scope_count: 191
  slug: arthurai-scopes
  summary_line: 191 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 65.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.8
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 64.5
    discoverability: 82.1
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 95.8
      total: 72
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/arthurai/arthurai-2026-07-25T201328.png
security:
- kind: authentication
  name: ArthurAI Authentication
  slug: arthurai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ArthurAI Domain Security
  slug: arthurai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: guardrail-a-genai-task-with-arthur-engine
  slug: arthurai-guardrail-genai-task
  url: https://artifacts.apis.io/arthurai/skills/arthurai-guardrail-genai-task.md
- name: enforce-org-wide-monitoring-with-arthur-policies
  slug: arthurai-org-policy-governance
  url: https://artifacts.apis.io/arthurai/skills/arthurai-org-policy-governance.md
slug: arthurai
tags:
- Company
- Artificial Intelligence
- AI Governance
- AI Observability
- LLM Evaluation
- Model Monitoring
- Guardrails
- MLOps
website: https://www.arthur.ai
---
