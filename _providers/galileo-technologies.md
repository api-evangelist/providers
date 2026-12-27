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
    mcp_tool_quality: false
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 717
  human_in_the_loop: 12
  name: Galileo Technologies Agentic Access
  operation_count: 1325
  slug: galileo-technologies-agentic-access
  summary_line: 1325 operations · 717 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The annotation API from Galileo Technologies — 12 operation(s) for annotation.
  name: Galileo Technologies Annotation API
  phrasing_intents:
  - id: create_annotation_template_v2_projects__project_id__annotation_templates_post
    intent: Create an annotation template
    question: How do I create a new annotation template for a GenAI project?
  - id: list_annotation_templates_v2_projects__project_id__annotation_templates_get
    intent: List annotation templates in a project
    question: Which annotation templates exist in my GenAI project?
  - id: update_annotation_template_v2_projects__project_id__annotation_templates__template_id__patch
    intent: Rename or re-constrain an annotation template
    question: Can I rename an existing annotation template?
  - id: get_annotation_template_v2_projects__project_id__annotation_templates__template_id__get
    intent: Get an annotation template
    question: What criteria and constraints does a specific annotation template have?
  - id: delete_annotation_template_v2_projects__project_id__annotation_templates__template_id__delete
    intent: Delete an annotation template
    question: How do I delete an annotation template from a project?
  - id: reorder_annotation_templates_v2_projects__project_id__annotation_templates_reorder_post
    intent: Reorder annotation templates in a project
    question: How do I change the order of annotation templates in a project?
  - id: create_annotation_rating_v2_projects__project_id__annotation_templates__template_id__traces__trace_id__rating_put
    intent: Record an annotation rating for a trace
    question: How do I annotate a trace with a rating?
  - id: get_annotation_rating_v2_projects__project_id__annotation_templates__template_id__traces__trace_id__rating_get
    intent: Get an annotation rating for a trace
    question: What rating did an annotator give a trace under an annotation template?
  phrasing_ops: 26
  slug: galileo-technologies-annotation-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The annotation_queue API from Galileo Technologies — 18 operation(s) for annotation_queue.
  name: Galileo Technologies Annotation Queue API
  phrasing_intents:
  - id: create_annotation_queue_annotation_queues_post
    intent: Create an annotation queue
    question: How do I create a new annotation queue for my organization?
  - id: get_annotation_queue_annotation_queues__queue_id__get
    intent: Get an annotation queue (legacy v1)
    question: How do I see the templates and counts of an annotation queue with the older v1 endpoint?
  - id: update_annotation_queue_annotation_queues__queue_id__patch
    intent: Rename or redescribe an annotation queue
    question: Can I rename an annotation queue or change its description?
  - id: delete_annotation_queue_annotation_queues__queue_id__delete
    intent: Delete an annotation queue
    question: How do I delete an annotation queue I no longer use?
  - id: queue_details_annotation_queues__queue_id__details_get
    intent: Get an annotation queue's details
    question: How do I get the details of an annotation queue?
  - id: count_annotation_queues_annotation_queues_count_post
    intent: Count annotation queues
    question: How many annotation queues exist in my organization?
  - id: query_annotation_queues_annotation_queues_query_post
    intent: Search annotation queues (legacy v1)
    question: How do I search annotation queues with the older v1 endpoint?
  - id: reorder_queue_templates_annotation_queues__queue_id__templates_reorder_post
    intent: Reorder an annotation queue's templates
    question: How do I change the order templates appear in an annotation queue?
  phrasing_ops: 24
  slug: galileo-technologies-annotation-queue-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The annotation_queue_records API from Galileo Technologies — 13 operation(s) for annotation_queue_records.
  name: Galileo Technologies Annotation Queue Records API
  phrasing_intents:
  - id: add_records_to_annotation_queue_annotation_queues__queue_id__records_post
    intent: Add records to an annotation queue
    question: How do I add specific records to an annotation queue?
  - id: export_annotation_queue_records_annotation_queues__queue_id__records_export_post
    intent: Export records from an annotation queue
    question: Can I export records from an annotation queue to a file?
  - id: export_annotation_queue_records_url_annotation_queues__queue_id__records_export_url_post
    intent: Get a download URL for exported queue records
    question: Can I get a presigned link to download exported records from an annotation queue?
  - id: remove_records_from_annotation_queue_annotation_queues__queue_id__records_remove_post
    intent: Remove records from an annotation queue
    question: How do I take records out of an annotation queue?
  - id: partial_search_annotation_queue_records_annotation_queues__queue_id__partial_search_post
    intent: Search queue records with partial column selection
    question: Can I search an annotation queue and return only certain columns?
  - id: count_annotation_queue_records_annotation_queues__queue_id__records_count_post
    intent: Count records in an annotation queue
    question: How many records are in an annotation queue?
  - id: get_annotation_queue_record_annotation_queues__queue_id__records__record_id__get
    intent: Get one record in an annotation queue
    question: How do I fetch a single record from an annotation queue?
  - id: create_annotation_queue_record_rating_annotation_queues__queue_id__records__record_id__rating_put
    intent: Rate a record in an annotation queue
    question: How do I give a record in an annotation queue a rating?
  phrasing_ops: 14
  slug: galileo-technologies-annotation-queue-records-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The api_keys API from Galileo Technologies — 9 operation(s) for api_keys.
  name: Galileo Technologies API Keys API
  phrasing_intents:
  - id: get_api_keys_users__user_id__api_keys_get
    intent: List a user's API keys (legacy)
    question: Which API keys does a user have on the legacy v1 path?
  - id: create_api_key_users_api_keys_post
    intent: Create an API key for the current user (legacy)
    question: How do I generate a new API key for my own account on the legacy path?
  - id: delete_api_key_users_api_keys__api_key_id__delete
    intent: Delete an API key (legacy)
    question: How do I revoke an API key I no longer use on the legacy path?
  - id: get_api_keys_v2_users__user_id__api_keys_get
    intent: List a user's API keys (v2)
    question: Which API keys belong to me through the v2 user endpoint?
  - id: create_api_key_v2_users_api_keys_post
    intent: Create an API key for the current user (v2)
    question: How do I generate a new API key for my v2 user account?
  - id: delete_api_key_v2_users_api_keys__api_key_id__delete
    intent: Revoke an API key (v2)
    question: How do I revoke an API key created through the v2 user endpoint?
  - id: get_api_keys_public_v2_users__user_id__api_keys_get
    intent: List a user's API keys
    question: Which API keys has a particular user created in Galileo?
  - id: create_api_key_public_v2_users_api_keys_post
    intent: Create an API key for the current user
    question: How do I generate a new API key for my own Galileo account?
  phrasing_ops: 9
  slug: galileo-technologies-api-keys-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The assistant API from Galileo Technologies — 11 operation(s) for assistant.
  name: Galileo Technologies Assistant API
  phrasing_intents:
  - id: search_mentions_assistant_mentions_get
    intent: Autocomplete @-mentions in the assistant
    question: How do I suggest @-mentions for a project's logstreams or experiments?
  - id: get_suggested_questions_assistant_suggested_questions_get
    intent: Get suggested questions for the assistant
    question: What suggested questions does the assistant panel show for a page?
  - id: get_suggested_questions_by_page_id_assistant_suggested_questions_by_page_id_get
    intent: Get suggested questions keyed by page id
    question: Which suggested questions are defined for each assistant page?
  - id: warmup_assistant_warmup_post
    intent: Warm up the assistant for a project
    question: How do I pre-load the assistant for a logstream before the user asks a question?
  - id: upsert_background_task_assistant_background_tasks_post
    intent: Create or update an assistant background task
    question: How do I create a background task that links an assistant task to a target?
  - id: list_background_tasks_assistant_background_tasks_get
    intent: List assistant background tasks
    question: What background tasks has the assistant linked to my conversations?
  - id: get_background_task_assistant_background_tasks__task_name___target_type___target_id__get
    intent: Get an assistant background task
    question: What status does the assistant report for a background task?
  - id: list_conversations_assistant_conversations_get
    intent: List my assistant conversations
    question: Which conversations have I had with the assistant?
  phrasing_ops: 17
  slug: galileo-technologies-assistant-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The Audit Logs API from Galileo Technologies — 1 operation(s) for audit logs.
  name: Galileo Technologies Audit Logs API
  phrasing_intents:
  - id: list_audit_logs_v2_audit_logs_get
    intent: List audit logs
    question: Who changed what in the system between two timestamps?
  phrasing_ops: 1
  slug: galileo-technologies-audit-logs-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The auth API from Galileo Technologies — 46 operation(s) for auth.
  name: Galileo Technologies Auth API
  phrasing_intents:
  - id: login_email_login_post
    intent: Email login (legacy)
    question: How do I log in with username and password using the older v1 login endpoint?
  - id: login_api_key_login_api_key_post
    intent: Log in with an API key (v2)
    question: Can I authenticate against the v2 API using an API key?
  - id: login_social_login_social_post
    intent: Log in with a social ID token (v2)
    question: How do I log in with a Google or Apple ID token on the v2 API?
  - id: saml_login_saml_login_get
    intent: Get the SAML login URL (v2)
    question: Where do I send the user to begin a SAML login on the v2 API?
  - id: saml_acs_saml_acs_post
    intent: Submit a SAML assertion (v2)
    question: How does the v2 API accept the SAML assertion after the user logs in?
  - id: saml_metadata_saml_metadata_get
    intent: Get the SAML metadata (v2)
    question: Where do I get the SAML metadata for the v2 API?
  - id: logout_logout_post
    intent: Log out (v2)
    question: How do I log the current user out on the v2 API?
  - id: verify_email_verify_email_post
    intent: Verify a user's email (legacy)
    question: How do I confirm a user's email address through the old v1 verify endpoint?
  phrasing_ops: 46
  slug: galileo-technologies-auth-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The code-metric-generation API from Galileo Technologies — 2 operation(s) for code-metric-generation.
  name: Galileo Technologies Code Metric Generation API
  phrasing_intents:
  - id: create_code_metric_generation_code_metric_generations_post
    intent: Generate scorer code from a prompt
    question: How do I generate scoring code for a node type from a natural language prompt?
  - id: get_code_metric_generation_status_code_metric_generations__generation_id__status_get
    intent: Check a code metric generation status
    question: Has my code metric generation finished?
  phrasing_ops: 2
  slug: galileo-technologies-code-metric-generation-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The component_views API from Galileo Technologies — 4 operation(s) for component_views.
  name: Galileo Technologies Component Views API
  phrasing_intents:
  - id: list_views_projects__project_id__views_get
    intent: List saved views for a component
    question: Which saved views can I see for a component in my project?
  - id: create_view_projects__project_id__views_post
    intent: Create a saved view for a component
    question: How do I save a filtered view of a component?
  - id: get_view_projects__project_id__views__view_id__get
    intent: Get a saved view
    question: What filter and name does a saved view have?
  - id: update_view_projects__project_id__views__view_id__put
    intent: Update a saved view
    question: Can I change the filter of an existing view?
  - id: delete_view_projects__project_id__views__view_id__delete
    intent: Delete a saved view
    question: How do I remove a saved view?
  - id: set_view_as_default_projects__project_id__views__view_id__set_default_post
    intent: Set a view as the default
    question: How do I make a view the default one for its scope?
  - id: duplicate_view_projects__project_id__views__view_id__duplicate_post
    intent: Duplicate a saved view
    question: How do I clone a saved view into a new one?
  phrasing_ops: 7
  slug: galileo-technologies-component-views-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The custom_dashboards API from Galileo Technologies — 8 operation(s) for custom_dashboards.
  name: Galileo Technologies Custom Dashboards API
  phrasing_intents:
  - id: list_dashboards_custom_dashboards_get
    intent: List custom dashboards
    question: Which custom dashboards have I created?
  - id: create_dashboard_custom_dashboards_post
    intent: Create a custom dashboard
    question: How do I create a custom dashboard with a time range?
  - id: get_metric_columns_custom_dashboards_metric_columns_get
    intent: List metric columns for custom dashboards
    question: What metric columns can I use in custom dashboards?
  - id: get_dashboard_custom_dashboards__dashboard_id__get
    intent: Get a custom dashboard
    question: How do I view the layout and widgets of one custom dashboard?
  - id: update_dashboard_custom_dashboards__dashboard_id__put
    intent: Update a custom dashboard
    question: Can I change the name or description of an existing custom dashboard?
  - id: delete_dashboard_custom_dashboards__dashboard_id__delete
    intent: Delete a custom dashboard
    question: How do I delete a custom dashboard I no longer use?
  - id: favorite_dashboard_custom_dashboards__dashboard_id__favorite_put
    intent: Favorite a custom dashboard
    question: How do I mark a custom dashboard as a favorite?
  - id: unfavorite_dashboard_custom_dashboards__dashboard_id__favorite_delete
    intent: Unfavorite a custom dashboard
    question: How do I stop favoriting a custom dashboard?
  phrasing_ops: 14
  slug: galileo-technologies-custom-dashboards-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The data API from Galileo Technologies — 78 operation(s) for data.
  name: Galileo Technologies Data API
  phrasing_intents:
  - id: create_scorers_post
    intent: Create a scorer
    question: How do I register a new scorer to evaluate my model runs?
  - id: update_scorers__scorer_id__patch
    intent: Update a scorer
    question: How do I change the prompt on an existing scorer?
  - id: delete_scorer_scorers__scorer_id__delete
    intent: Delete a scorer
    question: How do I delete a scorer I no longer use?
  - id: get_scorer_scorers__scorer_id__get
    intent: Get a scorer
    question: What model and prompt does a given scorer use?
  - id: create_llm_scorer_version_scorers__scorer_id__version_llm_post
    intent: Add an LLM scorer version
    question: How do I add a new LLM version to an existing scorer?
  - id: validate_code_scorer_scorers_code_validate_post
    intent: Validate a code scorer
    question: How do I test a code scorer with a simple input and output?
  - id: validate_code_scorer_log_record_scorers_code_validate_log_record_post
    intent: Validate a code scorer against log records
    question: How do I validate a code scorer against actual log records from an experiment?
  - id: get_validate_code_scorer_task_result_scorers_code_validate__task_id__get
    intent: Check a code-scorer validation task
    question: Has my code-scorer validation finished?
  phrasing_ops: 102
  slug: galileo-technologies-data-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The dataset API from Galileo Technologies — 1 operation(s) for dataset.
  name: Galileo Technologies Dataset API
  phrasing_intents:
  - id: list_datasets_v1_v1_datasets_get
    intent: List datasets in an organization
    question: Which datasets can I see in my organization?
  phrasing_ops: 1
  slug: galileo-technologies-dataset-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The datasets API from Galileo Technologies — 56 operation(s) for datasets.
  name: Galileo Technologies Datasets API
  phrasing_intents:
  - id: create_dataset_datasets_post
    intent: Create a dataset
    question: How do I create a standalone dataset from a file?
  - id: list_datasets_datasets_get
    intent: List my datasets
    question: Which datasets do I have access to?
  - id: bulk_delete_datasets_datasets_bulk_delete_delete
    intent: Delete several datasets at once
    question: Can I delete many datasets in one request?
  - id: count_datasets_datasets_query_count_post
    intent: Count my datasets
    question: How many datasets can I see matching a filter?
  - id: get_dataset_datasets__dataset_id__get
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: update_dataset_datasets__dataset_id__patch
    intent: Rename or remap a dataset
    question: Can I rename a dataset?
  - id: delete_dataset_datasets__dataset_id__delete
    intent: Delete a dataset
    question: How do I delete a single dataset?
  - id: query_datasets_datasets_query_post
    intent: Search my datasets
    question: Which datasets match a filter?
  phrasing_ops: 87
  slug: galileo-technologies-datasets-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The experiment API from Galileo Technologies — 24 operation(s) for experiment.
  name: Galileo Technologies Experiment API
  phrasing_intents:
  - id: create_experiment_projects__project_id__experiments_post
    intent: Create an experiment (legacy v1)
    question: How do I create a new experiment in a project with the v1 API?
  - id: list_experiments_projects__project_id__experiments_get
    intent: List experiments (legacy v1)
    question: How do I list all experiments in a project with the v1 API?
  - id: list_experiments_paginated_projects__project_id__experiments_paginated_get
    intent: List experiments with pagination (legacy v1)
    question: How do I page through a project's experiments with the v1 API?
  - id: search_experiments_projects__project_id__experiments_search_post
    intent: Search experiments (legacy v1)
    question: How do I search a project's experiments with the v1 API?
  - id: get_experiment_projects__project_id__experiments__experiment_id__get
    intent: Get an experiment (legacy v1)
    question: How do I fetch one experiment by ID with the v1 API?
  - id: update_experiment_projects__project_id__experiments__experiment_id__put
    intent: Update an experiment (legacy v1)
    question: How do I rename an existing experiment with the v1 API?
  - id: delete_experiment_projects__project_id__experiments__experiment_id__delete
    intent: Delete an experiment (legacy v1)
    question: How do I delete an experiment with the v1 API?
  - id: experiments_available_columns_projects__project_id__experiments_available_columns_post
    intent: List experiment columns (legacy v1)
    question: Which fields can I sort or filter experiments by with the v1 API?
  phrasing_ops: 27
  slug: galileo-technologies-experiment-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The experiment_group API from Galileo Technologies — 5 operation(s) for experiment_group.
  name: Galileo Technologies Experiment Group API
  phrasing_intents:
  - id: create_experiment_group_projects__project_id__experiment_groups_post
    intent: Create an empty experiment group
    question: How do I create a new experiment group inside a project?
  - id: list_experiment_groups_projects__project_id__experiment_groups_query_post
    intent: List experiment groups in a project
    question: Which experiment groups exist in my project?
  - id: update_experiment_group_projects__project_id__experiment_groups__group_id__patch
    intent: Rename or redescribe an experiment group
    question: Can I rename an experiment group?
  - id: delete_experiment_group_projects__project_id__experiment_groups__group_id__delete
    intent: Delete an experiment group
    question: How do I delete an experiment group?
  - id: get_experiment_group_metric_settings_projects__project_id__experiment_groups__group_id__metric_settings_get
    intent: Get an experiment group's ranking weights
    question: What ranking weights does an experiment group use?
  - id: update_experiment_group_metric_settings_projects__project_id__experiment_groups__group_id__metric_settings_patch
    intent: Set an experiment group's ranking weights
    question: How do I override the project's ranking weights for one experiment group?
  - id: bulk_move_experiments_projects__project_id__experiment_move_post
    intent: Move experiments to another experiment group
    question: How do I move several experiments into a different experiment group?
  phrasing_ops: 7
  slug: galileo-technologies-experiment-group-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The experiment_tags API from Galileo Technologies — 2 operation(s) for experiment_tags.
  name: Galileo Technologies Experiment Tags API
  phrasing_intents:
  - id: get_experiment_tags_projects__project_id__experiments__experiment_id__tags_get
    intent: List tags on an experiment
    question: Which tags are attached to an experiment?
  - id: set_tag_for_experiment_projects__project_id__experiments__experiment_id__tags_post
    intent: Add a tag to an experiment
    question: How do I tag an experiment with a key and value?
  - id: get_experiment_tag_projects__project_id__experiments__experiment_id__tags__tag_id__get
    intent: Get one experiment tag
    question: What key and value does a specific experiment tag hold?
  - id: update_tag_for_experiment_projects__project_id__experiments__experiment_id__tags__tag_id__put
    intent: Update an experiment tag
    question: How do I change the value of an existing experiment tag?
  - id: delete_experiment_tag_projects__project_id__experiments__experiment_id__tags__tag_id__delete
    intent: Delete an experiment tag
    question: How do I remove a tag from an experiment?
  phrasing_ops: 5
  slug: galileo-technologies-experiment-tags-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The feedback API from Galileo Technologies — 14 operation(s) for feedback.
  name: Galileo Technologies Feedback API
  phrasing_intents:
  - id: update_feedback_template_projects__project_id__feedback_templates__template_id__patch
    intent: Rename or change a feedback template's constraints
    question: How do I rename a feedback template?
  - id: get_feedback_template_projects__project_id__feedback_templates__template_id__get
    intent: Get a feedback template
    question: How do I see the name and rating constraints of one feedback template?
  - id: delete_feedback_template_projects__project_id__feedback_templates__template_id__delete
    intent: Delete a feedback template
    question: How do I delete a feedback template?
  - id: list_feedback_templates_projects__project_id__feedback_templates_get
    intent: List feedback templates (legacy)
    question: What feedback templates exist in a project?
  - id: create_feedback_rating_projects__project_id__runs__run_id__feedback_templates__template_id__index__index__rating_put
    intent: Record a feedback rating for a sample
    question: How do I give a rating to one sample in a run?
  - id: get_feedback_rating_projects__project_id__runs__run_id__feedback_templates__template_id__index__index__rating_get
    intent: Get a feedback rating by sample index
    question: How do I read a feedback rating for one sample in a run?
  - id: delete_feedback_rating_projects__project_id__runs__run_id__feedback_templates__template_id__index__index__rating_delete
    intent: Delete a feedback rating by sample index
    question: How do I remove a feedback rating for one sample?
  - id: apply_bulk_feedback_projects__project_id__runs__run_id__ratings_post
    intent: Record many feedback ratings in one request
    question: How do I record feedback ratings for many samples in a run at once?
  phrasing_ops: 28
  slug: galileo-technologies-feedback-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The groups API from Galileo Technologies — 18 operation(s) for groups.
  name: Galileo Technologies Groups API
  phrasing_intents:
  - id: get_group_roles_group_roles_get
    intent: List roles available for groups
    question: What roles can I assign to users in a group?
  - id: create_group_groups_post
    intent: Create a group (legacy endpoint)
    question: How do I create a new group with the older groups endpoint?
  - id: list_groups_groups_get
    intent: List groups (legacy endpoint)
    question: How do I list all groups with the older groups endpoint?
  - id: delete_group_groups__group_id__delete
    intent: Delete a group (legacy endpoint)
    question: How do I delete a group with the older groups endpoint?
  - id: get_group_groups__group_id__get
    intent: Get a group (legacy endpoint)
    question: How do I look up a group's details with the older groups endpoint?
  - id: update_group_groups__group_id__patch
    intent: Update a group (legacy endpoint)
    question: How do I rename, redescribe and re-visibility a group with the older endpoint?
  - id: add_user_to_group_groups__group_id__members_post
    intent: Add a user to a group (legacy endpoint)
    question: How do I add a user to a group with the older groups endpoint?
  - id: list_group_members_groups__group_id__members_get
    intent: List members of a group (legacy endpoint)
    question: How do I list the users in a group with the older groups endpoint?
  phrasing_ops: 33
  slug: galileo-technologies-groups-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The health API from Galileo Technologies — 7 operation(s) for health.
  name: Galileo Technologies Health API
  phrasing_intents:
  - id: healthcheck_healthcheck_get
    intent: Check the service health
    question: Is the Galileo service up right now?
  - id: postgres_healthcheck_healthcheck_postgres_get
    intent: Check the PostgreSQL database health
    question: Is the PostgreSQL database reachable?
  - id: clickhouse_healthcheck_healthcheck_clickhouse_get
    intent: Check the ClickHouse data service health
    question: Is the ClickHouse data service ready?
  - id: healthcheck_v1_healthcheck_get
    intent: Check v1 service health
    question: Is the v1 API healthy?
  - id: healthcheck_v2_healthcheck_get
    intent: Check v2 service health
    question: Is the v2 API up?
  - id: healthcheck_public_v1_healthcheck_get
    intent: Check public v1 health
    question: Is the public v1 healthcheck responding?
  - id: healthcheck_public_v2_healthcheck_get
    intent: Check API server health
    question: Is the Galileo API server up right now?
  phrasing_ops: 7
  slug: galileo-technologies-health-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The integrations API from Galileo Technologies — 81 operation(s) for integrations.
  name: Galileo Technologies Integrations API
  slug: galileo-technologies-integrations-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The jobs API from Galileo Technologies — 1 operation(s) for jobs.
  name: Galileo Technologies Jobs API
  phrasing_intents:
  - id: create_job_jobs_post
    intent: Create a job for a project run
    question: How do I queue a new job for a project run?
  phrasing_ops: 1
  slug: galileo-technologies-jobs-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The llm API from Galileo Technologies — 2 operation(s) for llm.
  name: Galileo Technologies Llm API
  phrasing_intents:
  - id: prepare_finetuned_scorer_weights_upload_finetuned_scorers_weights_upload_post
    intent: Prepare a finetuned scorer weights upload
    question: How do I prepare a finetuned scorer for a LoRA task?
  - id: prepare_luna3_scorer_weights_upload_luna3_scorers_weights_upload_post
    intent: Prepare a Luna3 scorer weights upload
    question: What does the Luna3 scorer need before I upload its weights?
  - id: get_task_result_generated_scorers_task_results__task_result_id__get
    intent: Get a generated scorer task result
    question: Has my generated scorer finished?
  phrasing_ops: 3
  slug: galileo-technologies-llm-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The llm_integrations API from Galileo Technologies — 5 operation(s) for llm_integrations.
  name: Galileo Technologies Llm Integrations API
  phrasing_intents:
  - id: get_available_models_llm_integrations__llm_integration__models_get
    intent: List models supported by an LLM integration
    question: Which models does a given LLM integration support?
  - id: get_available_scorer_models_llm_integrations__llm_integration__scorer_models_get
    intent: List scorer models for an LLM integration
    question: What scorer models are available for an LLM integration?
  - id: get_recommended_models_llm_integrations_recommended_models_get
    intent: List recommended models across integrations
    question: Which models are recommended for all purposes across my LLM integrations?
  - id: get_integrations_and_model_info_llm_integrations_get
    intent: List LLM integrations and their models
    question: Which LLM integrations do I have, and what models does each support?
  - id: get_integrations_and_model_info_for_run_llm_integrations_projects__project_id__runs__run_id__get
    intent: Get LLM integrations for a run
    question: Which LLM integrations and models are available for a specific run?
  phrasing_ops: 5
  slug: galileo-technologies-llm-integrations-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The log_stream_alert_settings API from Galileo Technologies — 2 operation(s) for log_stream_alert_settings.
  name: Galileo Technologies Log Stream Alert Settings API
  phrasing_intents:
  - id: get_alert_settings_projects__project_id__log_streams__log_stream_id__alert_settings_get
    intent: Get a log stream's alert settings
    question: Which emails and webhooks are set up to get alerts for a log stream?
  - id: create_or_update_alert_settings_projects__project_id__log_streams__log_stream_id__alert_settings_post
    intent: Create or update a log stream's alert settings
    question: How do I set up alert emails for a log stream that has none yet?
  - id: update_alert_settings_projects__project_id__log_streams__log_stream_id__alert_settings_put
    intent: Replace a log stream's alert settings
    question: How do I overwrite all alert settings on a log stream at once?
  - id: patch_alert_settings_projects__project_id__log_streams__log_stream_id__alert_settings_patch
    intent: Partially update a log stream's alert settings
    question: Can I change just the alert emails on a log stream without touching the webhooks?
  - id: send_test_generic_webhook_projects__project_id__log_streams__log_stream_id__alert_settings_test_post
    intent: Send a test event to a log stream's generic webhooks
    question: How do I check that my generic webhooks are receiving alerts?
  phrasing_ops: 5
  slug: galileo-technologies-log-stream-alert-settings-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The log_stream_alerts API from Galileo Technologies — 2 operation(s) for log_stream_alerts.
  name: Galileo Technologies Log Stream Alerts API
  phrasing_intents:
  - id: create_projects__project_id__log_streams__log_stream_id__alerts_post
    intent: Create a log stream alert
    question: How do I alert on log messages from a specific log stream?
  - id: list_alerts_by_log_stream_projects__project_id__log_streams__log_stream_id__alerts_get
    intent: List alerts on a log stream
    question: Which alerts are configured on a log stream?
  - id: update_projects__project_id__log_streams__log_stream_id__alerts__alert_config_id__put
    intent: Update a log stream alert
    question: Can I change the conditions of an alert already watching a log stream?
  - id: delete_alert_projects__project_id__log_streams__log_stream_id__alerts__alert_config_id__delete
    intent: Delete a log stream alert
    question: How do I remove an alert from a log stream?
  - id: get_alert_by_id_projects__project_id__log_streams__log_stream_id__alerts__alert_config_id__get
    intent: Get an alert on a log stream
    question: What conditions and filters does a specific log stream alert have?
  - id: list_alert_history_projects__project_id__log_streams__log_stream_id__alert_history_get
    intent: List alert firings on a log stream
    question: When did a log stream alert fire recently?
  - id: get_alert_history_summary_projects__project_id__log_streams__log_stream_id__alert_history_summary_get
    intent: Summarize alert firings on a log stream
    question: How many times has each alert fired on a log stream?
  phrasing_ops: 7
  slug: galileo-technologies-log-stream-alerts-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The log_stream API from Galileo Technologies — 15 operation(s) for log_stream.
  name: Galileo Technologies Log Stream API
  phrasing_intents:
  - id: create_log_stream_projects__project_id__log_streams_post
    intent: Create a log stream
    question: How do I create a new log stream to capture model output in a project?
  - id: list_log_streams_projects__project_id__log_streams_get
    intent: List log streams (deprecated)
    question: How do I list all log streams in a project with the older non-paginated call?
  - id: list_log_streams_paginated_projects__project_id__log_streams_paginated_get
    intent: List log streams with pagination
    question: Can I page through a project's log streams with a starting token?
  - id: search_log_streams_projects__project_id__log_streams_search_post
    intent: Search a project's log streams
    question: How do I filter a project's log streams by name or other fields?
  - id: get_log_stream_projects__project_id__log_streams__log_stream_id__get
    intent: Get a log stream
    question: How do I look up one log stream by its ID?
  - id: update_log_stream_projects__project_id__log_streams__log_stream_id__put
    intent: Rename a log stream
    question: How do I rename an existing log stream?
  - id: delete_log_stream_projects__project_id__log_streams__log_stream_id__delete
    intent: Delete a log stream
    question: How do I delete a log stream I no longer need?
  - id: update_metric_settings_projects__project_id__log_streams__log_stream_id__metric_settings_patch
    intent: Update a log stream's metric settings
    question: How do I enable new scorers on a log stream?
  phrasing_ops: 27
  slug: galileo-technologies-log-stream-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The logstream-insights API from Galileo Technologies — 19 operation(s) for logstream-insights.
  name: Galileo Technologies Logstream Insights API
  phrasing_intents:
  - id: list_signals_experimental_projects__project_id__log_streams__log_stream_id__signals_get
    intent: List signals for a log stream
    question: Which signals are currently raised on my log stream?
  - id: get_signal_experimental_projects__project_id__log_streams__log_stream_id__signals__signal_id__get
    intent: Get one log stream signal
    question: What analysis and sampled occurrences does a specific signal on a log stream have?
  - id: get_logstream_insights_experimental_projects__project_id__log_streams__log_stream_id__logstream_insights_get
    intent: Get log stream insights
    question: What insights have been generated for a log stream?
  - id: create_or_update_logstream_insights_experimental_projects__project_id__log_streams__log_stream_id__logstream_insights_put
    intent: Save log stream insights
    question: How do I save insights for a log stream?
  - id: delete_logstream_insights_experimental_projects__project_id__log_streams__log_stream_id__logstream_insights_delete
    intent: Delete log stream insights
    question: How do I clear the insights stored for a log stream?
  - id: create_experiment_insights_job_experimental_projects__project_id__experiments__experiment_id__insights_create_insights_job_post
    intent: Start an experiment insights job
    question: How do I kick off an insights job for an experiment?
  - id: get_experiment_insights_job_status_experimental_projects__project_id__experiments__experiment_id__insights_job_status_get
    intent: Check an experiment insights job's status
    question: Has the insights job for my experiment finished?
  - id: get_experiment_insights_experimental_projects__project_id__experiments__experiment_id__insights_get
    intent: Get experiment insights
    question: What insights were generated for an experiment run?
  phrasing_ops: 23
  slug: galileo-technologies-logstream-insights-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The metric_roll_up API from Galileo Technologies — 2 operation(s) for metric_roll_up.
  name: Galileo Technologies Metric Roll Up API
  phrasing_intents:
  - id: create_metric_roll_up_config_scorers__scorer_id__metric_roll_up_config_post
    intent: Create or update a scorer's metric roll up config
    question: How do I roll up a scorer's metric with average and sum?
  - id: get_metric_roll_up_configs_by_scorer_scorers__scorer_id__metric_roll_up_config_get
    intent: Get a scorer's metric roll up config
    question: What metric roll up methods are configured for one scorer?
  - id: update_metric_roll_up_color_threshold_scorers__scorer_id__metric_roll_up_config_patch
    intent: Update a scorer's metric roll up color thresholds
    question: Can I change the color thresholds on an existing scorer roll up without touching the methods?
  - id: get_metric_roll_up_configs_batch_metric_roll_up_configs_get
    intent: Get metric roll up configs for several scorers
    question: Can I fetch metric roll up configs for a batch of scorers in one request?
  - id: delete_metric_roll_up_config_metric_roll_up_configs__config_id__delete
    intent: Delete a metric roll up config
    question: How do I delete a metric roll up configuration?
  phrasing_ops: 5
  slug: galileo-technologies-metric-roll-up-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The models API from Galileo Technologies — 5 operation(s) for models.
  name: Galileo Technologies Models API
  phrasing_intents:
  - id: get_all_models_prompts_models_all_get
    intent: List all query models
    question: Which models can I query against, including my own custom ones?
  - id: list_price_overrides_models_price_overrides_get
    intent: List models with price overrides
    question: Which models have had their prices overridden?
  - id: list_models_models_get
    intent: List models and their prices
    question: What models are available and how much do they cost?
  - id: get_model_prices_models__model_name__prices_get
    intent: Get a model's prices
    question: What are the input and output prices for a specific model?
  - id: upsert_model_prices_models__model_name__price_overrides_put
    intent: Set or update a model's prices
    question: How do I set a custom price for a model?
  - id: delete_model_prices_models__model_name__price_overrides_delete
    intent: Remove a model's price override
    question: How do I remove a custom price for a model?
  phrasing_ops: 6
  slug: galileo-technologies-models-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The Organization Jobs API from Galileo Technologies — 4 operation(s) for organization jobs.
  name: Galileo Technologies Organization Jobs API
  phrasing_intents:
  - id: get_org_job_status_v2_org_jobs__job_id__get
    intent: Check an organization job's status
    question: Has my organization-wide data deletion job finished?
  - id: delete_by_metadata_v2_org_jobs_delete_by_metadata_post
    intent: Delete traces or sessions by metadata
    question: How do I delete all traces in my organization that have a certain metadata value?
  - id: get_org_job_status_public_v2_org_jobs__job_id__get
    intent: Get an organization-level job status
    question: Has my organization-wide data deletion job completed?
  - id: delete_by_metadata_public_v2_org_jobs_delete_by_metadata_post
    intent: Delete traces or sessions by metadata (public)
    question: Is there a public endpoint to delete traces by metadata?
  phrasing_ops: 4
  slug: galileo-technologies-organization-jobs-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The organizations API from Galileo Technologies — 4 operation(s) for organizations.
  name: Galileo Technologies Organizations API
  phrasing_intents:
  - id: create_organization_organizations_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: query_organizations_organizations_query_post
    intent: List organizations
    question: Which organizations can I see?
  - id: update_organization_organizations__organization_id__patch
    intent: Rename an organization
    question: Can I rename an existing organization?
  - id: delete_organization_organizations__organization_id__delete
    intent: Delete an organization
    question: How do I delete an organization?
  - id: list_organization_settings_organizations_settings_get
    intent: List organization settings
    question: What settings does my organization have?
  - id: update_organization_setting_organizations_settings_put
    intent: Update an organization setting
    question: How do I change an organization setting?
  phrasing_ops: 6
  slug: galileo-technologies-organizations-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The playground_prompts API from Galileo Technologies — 4 operation(s) for playground_prompts.
  name: Galileo Technologies Playground Prompts API
  phrasing_intents:
  - id: create_playground_prompt_projects__project_id__playgrounds__playground_id__prompts_post
    intent: Add a prompt to a playground
    question: How do I add a new prompt to a playground?
  - id: update_playground_prompt_projects__project_id__playgrounds__playground_id__prompts__prompt_id__patch
    intent: Update a playground prompt
    question: How do I change the template or settings of a playground prompt?
  - id: delete_playground_prompt_projects__project_id__playgrounds__playground_id__prompts__prompt_id__delete
    intent: Delete a playground prompt
    question: How do I remove a prompt from a playground?
  - id: query_playground_prompts_projects__project_id__playgrounds__playground_id__prompts_query_post
    intent: List a playground's prompts
    question: Which prompts are in a playground?
  - id: reorder_playground_prompts_projects__project_id__playgrounds__playground_id__prompts_reorder_post
    intent: Reorder a playground's prompts
    question: How do I change the order of prompts in a playground?
  phrasing_ops: 5
  slug: galileo-technologies-playground-prompts-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The playground_snapshots API from Galileo Technologies — 3 operation(s) for playground_snapshots.
  name: Galileo Technologies Playground Snapshots API
  phrasing_intents:
  - id: query_snapshots_projects__project_id__playgrounds__playground_id__snapshots_query_post
    intent: List a playground's snapshots
    question: What snapshots exist for a playground?
  - id: delete_playground_snapshot_projects__project_id__playgrounds__playground_id__snapshots__snapshot_id__delete
    intent: Delete a playground snapshot
    question: How do I delete a snapshot from a playground?
  - id: load_playground_snapshot_projects__project_id__playgrounds__playground_id__snapshots__snapshot_id__load_post
    intent: Restore a playground from a snapshot
    question: Can I reset a playground to an earlier snapshot?
  phrasing_ops: 3
  slug: galileo-technologies-playground-snapshots-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The playgrounds API from Galileo Technologies — 5 operation(s) for playgrounds.
  name: Galileo Technologies Playgrounds API
  phrasing_intents:
  - id: create_playground_projects__project_id__playgrounds_post
    intent: Create a playground for a project
    question: How do I create a playground for a project?
  - id: get_playground_projects__project_id__playgrounds__playground_id__get
    intent: Get a playground
    question: What dataset and scorers does a playground use?
  - id: update_playground_projects__project_id__playgrounds__playground_id__patch
    intent: Update a playground's name, dataset or scorers
    question: How do I rename a playground?
  - id: delete_playground_projects__project_id__playgrounds__playground_id__delete
    intent: Delete a playground
    question: How do I delete a playground?
  - id: query_playgrounds_projects__project_id__playgrounds_query_post
    intent: List a project's playgrounds
    question: Which playgrounds exist in my project?
  - id: reset_playground_projects__project_id__playgrounds__playground_id__reset_post
    intent: Reset a playground to its initial state
    question: How do I reset a playground to its initial state?
  - id: update_playground_scratch_dataset_projects__project_id__playgrounds__playground_id__scratch_dataset_patch
    intent: Edit a playground's scratch dataset
    question: How do I add, update or remove rows in a playground's scratch dataset?
  phrasing_ops: 7
  slug: galileo-technologies-playgrounds-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The pricing API from Galileo Technologies — 4 operation(s) for pricing.
  name: Galileo Technologies Pricing API
  phrasing_intents:
  - id: list_price_overrides_models_price_overrides_get
    intent: List models with price overrides
    question: Which models in my organization have custom pricing overrides?
  - id: list_models_models_get
    intent: List models and their prices
    question: What models are available and what do they cost?
  - id: get_model_prices_models__model_name__prices_get
    intent: Get a model's prices
    question: What does a specific model cost per 1M tokens?
  - id: upsert_model_prices_models__model_name__price_overrides_put
    intent: Set or update a model's pricing
    question: How do I set a custom price for a model?
  - id: delete_model_prices_models__model_name__price_overrides_delete
    intent: Remove a model's pricing override
    question: How do I remove a custom price from a model?
  phrasing_ops: 5
  slug: galileo-technologies-pricing-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The project_settings API from Galileo Technologies — 6 operation(s) for project_settings.
  name: Galileo Technologies Project Settings API
  phrasing_intents:
  - id: update_project_settings_projects__project_id__settings_put
    intent: Update a project's settings
    question: How do I change the metric weights for a project?
  - id: get_settings_projects__project_id__settings_get
    intent: Get a project's settings
    question: What metric weights and rate limits are configured for my project?
  phrasing_ops: 2
  slug: galileo-technologies-project-settings-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The projects API from Galileo Technologies — 27 operation(s) for projects.
  name: Galileo Technologies Projects API
  phrasing_intents:
  - id: bookmark_project_projects__project_id__bookmark_put
    intent: Bookmark a project
    question: How do I save a project to my favorites?
  - id: unbookmark_project_projects__project_id__bookmark_delete
    intent: Unbookmark a project
    question: How do I remove a project from my bookmarks?
  - id: get_projects_paginated_projects_paginated_post
    intent: List projects with pagination
    question: How do I page through all my projects?
  - id: get_projects_count_projects_count_post
    intent: Count my projects
    question: How many projects do I have?
  - id: get_all_projects_projects_all_get
    intent: List all projects (deprecated)
    question: Is there an older endpoint that lists every project in the cluster?
  - id: get_projects_projects_get
    intent: List my projects (deprecated)
    question: Is there a deprecated way to list only my projects by name?
  - id: create_project_projects_post
    intent: Create a project
    question: How do I create a new project?
  - id: get_collaborator_roles_collaborator_roles_get
    intent: List project collaborator roles
    question: What roles can I assign to collaborators on a project?
  phrasing_ops: 47
  slug: galileo-technologies-projects-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The prompts API from Galileo Technologies — 97 operation(s) for prompts.
  name: Galileo Technologies Prompts API
  phrasing_intents:
  - id: get_all_models_prompts_models_all_get
    intent: List prompt scoring models
    question: Which models can I score prompts against?
  - id: create_scorers_post
    intent: Create a prompt scorer
    question: How do I create a scorer that evaluates prompt outputs?
  - id: update_scorers__scorer_id__patch
    intent: Update a prompt scorer
    question: Can I change the description or tags on an existing scorer?
  - id: delete_scorer_scorers__scorer_id__delete
    intent: Delete a prompt scorer
    question: How do I remove a prompt scorer I no longer use?
  - id: get_scorer_scorers__scorer_id__get
    intent: Get a prompt scorer
    question: What type and settings does a prompt scorer have?
  - id: create_llm_scorer_version_scorers__scorer_id__version_llm_post
    intent: Add an LLM scorer version
    question: How do I add a large language model version to a scorer?
  - id: validate_code_scorer_scorers_code_validate_post
    intent: Validate a code scorer
    question: Can I test a code scorer with a sample input and output?
  - id: validate_code_scorer_log_record_scorers_code_validate_log_record_post
    intent: Validate a code scorer against log records
    question: How do I validate a code scorer using actual log records?
  phrasing_ops: 131
  slug: galileo-technologies-prompts-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The protect API from Galileo Technologies — 7 operation(s) for protect.
  name: Galileo Technologies Protect API
  phrasing_intents:
  - id: invoke_protect_invoke_post
    intent: Invoke a guardrail stage (v1)
    question: How do I invoke a guardrail stage through the v1 Protect endpoint?
  - id: create_stage_projects__project_id__stages_post
    intent: Create a stage in a project
    question: How do I create a new stage in a project?
  - id: get_stage_projects__project_id__stages_get
    intent: Look up a stage by name or ID
    question: How do I find a stage's ID when I only know its name?
  - id: list_stages_paginated_projects__project_id__stages_paginated_get
    intent: List a project's stages
    question: Which stages exist in my project?
  - id: update_stage_projects__project_id__stages__stage_id__post
    intent: Create a new version of a central stage
    question: How do I add a new ruleset version to a central stage?
  - id: pause_stage_projects__project_id__stages__stage_id__put
    intent: Pause or unpause a stage
    question: How do I pause a stage so it stops applying guardrails?
  - id: invoke_v1_protect_invoke_post
    intent: Evaluate a payload against guardrails (v1)
    question: How do I run a payload through the v1 guardrail evaluation?
  - id: invoke_v2_protect_invoke_post
    intent: Invoke a guardrail stage (v2)
    question: How do I invoke a guardrail stage through the v2 Protect endpoint?
  phrasing_ops: 10
  slug: galileo-technologies-protect-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The provider-management-api-integrations API from Galileo Technologies — 2 operation(s) for provider-management-api-integrations.
  name: Galileo Technologies Provider Management API Integrations API
  phrasing_intents:
  - id: list_provider_management_api_integrations_provider_management_api_integrations_get
    intent: List provider management API integrations
    question: Which provider management API integrations are configured?
  - id: create_provider_management_api_integration_provider_management_api_integrations_post
    intent: Create a provider management API integration
    question: How do I add a new provider management API integration?
  - id: update_provider_management_api_integration_metadata_provider_management_api_integrations__provider_management_api_id__patch
    intent: Update a provider management API integration
    question: Can I rotate the API key on a provider management integration?
  - id: get_provider_management_api_integration_provider_management_api_integrations__provider_management_api_id__get
    intent: Get a provider management API integration
    question: What are the details of one provider management API integration?
  - id: delete_provider_management_api_integration_provider_management_api_integrations__provider_management_api_id__delete
    intent: Delete a provider management API integration
    question: How do I remove a provider management API integration?
  phrasing_ops: 5
  slug: galileo-technologies-provider-management-api-integrations-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The rows API from Galileo Technologies — 78 operation(s) for rows.
  name: Galileo Technologies Rows API
  phrasing_intents:
  - id: create_scorers_post
    intent: Create a scorer
    question: How do I create a new scorer for my evaluation metric?
  - id: update_scorers__scorer_id__patch
    intent: Update a scorer
    question: Can I rename a scorer or change its description?
  - id: delete_scorer_scorers__scorer_id__delete
    intent: Delete a scorer
    question: How do I delete a scorer I no longer use?
  - id: get_scorer_scorers__scorer_id__get
    intent: Get a scorer
    question: What type and default version does a scorer have?
  - id: create_llm_scorer_version_scorers__scorer_id__version_llm_post
    intent: Create an LLM scorer version
    question: How do I add an LLM-based version to an existing scorer?
  - id: validate_code_scorer_scorers_code_validate_post
    intent: Validate a code scorer
    question: Can I test a code scorer with a simple input and output before saving it?
  - id: validate_code_scorer_log_record_scorers_code_validate_log_record_post
    intent: Validate a code scorer against log records
    question: Can I validate a code scorer against actual experiment log records?
  - id: get_validate_code_scorer_task_result_scorers_code_validate__task_id__get
    intent: Check a code scorer validation task
    question: Has my code scorer validation finished yet?
  phrasing_ops: 102
  slug: galileo-technologies-rows-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The run_insights_settings API from Galileo Technologies — 3 operation(s) for run_insights_settings.
  name: Galileo Technologies Run Insights Settings API
  phrasing_intents:
  - id: upsert_insights_config_projects__project_id__runs__run_id__insights_settings_patch
    intent: Set insights settings for a run (legacy)
    question: How do I turn on insights for a run using the legacy v1 path?
  - id: get_settings_projects__project_id__runs__run_id__insights_settings_get
    intent: Get a run's insights settings (legacy)
    question: What insights settings are configured for a run in the legacy v1 path?
  - id: upsert_insights_config_v2_projects__project_id__runs__run_id__insights_settings_patch
    intent: Set insights settings for a run
    question: How do I enable insights for a run?
  - id: get_settings_v2_projects__project_id__runs__run_id__insights_settings_get
    intent: Get a run's insights settings
    question: What insights settings does a run have?
  - id: upsert_insights_config_public_v2_projects__project_id__runs__run_id__insights_settings_patch
    intent: Update a run's insights settings
    question: Can I turn on insights for a run I already submitted?
  - id: get_settings_public_v2_projects__project_id__runs__run_id__insights_settings_get
    intent: Get a run's insights settings
    question: What insights settings does a run use?
  phrasing_ops: 6
  slug: galileo-technologies-run-insights-settings-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The run_scorer_settings API from Galileo Technologies — 1 operation(s) for run_scorer_settings.
  name: Galileo Technologies Run Scorer Settings API
  phrasing_intents:
  - id: upsert_scorers_config_projects__project_id__runs__run_id__scorer_settings_patch
    intent: Update a run's scorer settings
    question: Can I change the scorers on a run that already has settings?
  - id: upsert_scorers_config_projects__project_id__runs__run_id__scorer_settings_post
    intent: Enable scorers on a run
    question: How do I turn on a scorer for an evaluation run?
  - id: get_settings_projects__project_id__runs__run_id__scorer_settings_get
    intent: Get a run's scorer settings
    question: Which scorers are enabled on a run and what segment filters apply?
  phrasing_ops: 3
  slug: galileo-technologies-run-scorer-settings-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The run_tags API from Galileo Technologies — 2 operation(s) for run_tags.
  name: Galileo Technologies Run Tags API
  phrasing_intents:
  - id: get_run_tags_projects__project_id__runs__run_id__tags_get
    intent: List tags on a run
    question: What tags have been applied to a specific run?
  - id: set_tag_for_run_projects__project_id__runs__run_id__tags_post
    intent: Add a tag to a run
    question: How do I tag a run with a key and value?
  - id: get_run_tag_projects__project_id__runs__run_id__tags__tag_id__get
    intent: Get one tag on a run
    question: What key and value does a specific tag on a run have?
  - id: update_tag_for_run_projects__project_id__runs__run_id__tags__tag_id__put
    intent: Update a tag on a run
    question: Can I change the value of an existing tag on a run?
  - id: delete_run_tag_projects__project_id__runs__run_id__tags__tag_id__delete
    intent: Remove a tag from a run
    question: How do I remove a tag from a run?
  phrasing_ops: 5
  slug: galileo-technologies-run-tags-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The runs API from Galileo Technologies — 4 operation(s) for runs.
  name: Galileo Technologies Runs API
  phrasing_intents:
  - id: get_project_runs_projects__project_id__runs_get
    intent: List runs in a project
    question: Which runs exist in my project?
  - id: create_run_projects__project_id__runs_post
    intent: Create a run in a project
    question: How do I start a new run in a project?
  - id: delete_runs_projects__project_id__runs_delete
    intent: Delete several runs in a project
    question: Can I delete multiple runs from a project at once?
  - id: get_run_projects__project_id__runs__run_id__get
    intent: Get a run
    question: What task type and name does a specific run have?
  - id: update_run_projects__project_id__runs__run_id__put
    intent: Rename a run
    question: Can I change a run's name after it's created?
  - id: delete_run_projects__project_id__runs__run_id__delete
    intent: Delete a run and its artifacts
    question: Does deleting a run also remove its artifacts and jobs?
  - id: get_run_link_projects__project_id__runs__run_id__link_get
    intent: Get a console link to a run
    question: Where can I open a specific run in the console?
  phrasing_ops: 7
  slug: galileo-technologies-runs-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The scorer API from Galileo Technologies — 4 operation(s) for scorer.
  name: Galileo Technologies Scorer API
  phrasing_intents:
  - id: invoke_scorers_invoke_post
    intent: Score inputs with a scorer
    question: How do I score a batch of inputs with a preset scorer?
  - id: prepare_finetuned_scorer_weights_upload_finetuned_scorers_weights_upload_post
    intent: Prepare a finetuned scorer upload
    question: How do I prepare the PEFT weights of a finetuned scorer for upload?
  - id: prepare_luna3_scorer_weights_upload_luna3_scorers_weights_upload_post
    intent: Prepare Luna3 scorer weights upload
    question: How do I prepare the Luna3 scorer weights for object-store upload?
  - id: get_task_result_generated_scorers_task_results__task_result_id__get
    intent: Get a generated scorer task result
    question: Did my generated scorer task finish?
  - id: list_scorers_v1_v1_scorers_get
    intent: List scorers in my organization
    question: Which scorers does my organization have access to?
  phrasing_ops: 5
  slug: galileo-technologies-scorer-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The scorer-feedback API from Galileo Technologies — 11 operation(s) for scorer-feedback.
  name: Galileo Technologies Scorer Feedback API
  phrasing_intents:
  - id: create_scorer_feedback_scorer_feedbacks_post
    intent: Submit feedback to correct a scorer
    question: How do I report a wrong output from a scorer?
  - id: delete_scorer_feedback_scorer_feedbacks_delete
    intent: Delete scorer feedback items
    question: How do I remove several scorer feedback items at once?
  - id: update_scorer_feedback_scorer_feedbacks__feedback_id__patch
    intent: Edit scorer feedback
    question: Can I change the corrected value on scorer feedback I already submitted?
  - id: get_scorer_feedback_scorer_feedbacks_scorer__scorer_id__get
    intent: List feedback in a scorer's active queue
    question: What feedback is waiting in the active queue for a scorer?
  - id: get_applied_scorer_version_feedback_scorer_feedbacks_scorer_version__scorer_version_id__applied_get
    intent: List feedback that built a scorer version
    question: Which feedback items were used to create a specific scorer version?
  - id: get_feedback_counts_scorer_feedbacks_feedback_counts_post
    intent: Count feedback in scorer queues
    question: How many feedback items are in each scorer's active queue?
  - id: generate_prompt_feedback_queues_scorer__scorer_id__generate_prompt_post
    intent: Autotune a scorer's prompt from feedback
    question: How do I use the feedback in a scorer's queue to improve its prompt?
  - id: get_queue_status_feedback_queues_scorer__scorer_id__status_get
    intent: Poll a scorer's prompt generation status
    question: Is the prompt generation job for a scorer still running?
  phrasing_ops: 12
  slug: galileo-technologies-scorer-feedback-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The stage API from Galileo Technologies — 2 operation(s) for stage.
  name: Galileo Technologies Stage API
  phrasing_intents:
  - id: create_stage_projects__project_id__stages_post
    intent: Create a stage in a project
    question: How do I add a new stage to a project?
  - id: get_stage_projects__project_id__stages_get
    intent: Look up a project stage
    question: How do I look up a single stage by name within a project?
  - id: list_stages_paginated_projects__project_id__stages_paginated_get
    intent: List a project's stages
    question: Which stages exist in my project?
  - id: update_stage_projects__project_id__stages__stage_id__post
    intent: Update a central stage's rulesets
    question: How do I add a new version of rulesets to a central stage?
  - id: pause_stage_projects__project_id__stages__stage_id__put
    intent: Pause or unpause a stage
    question: How do I pause a stage so it stops applying?
  phrasing_ops: 5
  slug: galileo-technologies-stage-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The system_admin API from Galileo Technologies — 1 operation(s) for system_admin.
  name: Galileo Technologies System Admin API
  phrasing_intents:
  - id: join_organization_system_admin_organizations__organization_id__join_post
    intent: Join an organization as a system admin
    question: How does a system admin join an organization?
  - id: list_exhausted_organization_provisioning_components_system_admin_organization_provisioning_components_exhausted_get
    intent: List provisioning components needing retry
    question: Which organization provisioning components have run out of retries?
  - id: retry_exhausted_organization_provisioning_component_system_admin_organization_provisioning_components__component_id__retry_post
    intent: Retry an exhausted provisioning component
    question: How do I retry a provisioning component that exhausted its retries?
  phrasing_ops: 3
  slug: galileo-technologies-system-admin-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The system_users API from Galileo Technologies — 7 operation(s) for system_users.
  name: Galileo Technologies System Users API
  phrasing_intents:
  - id: current_system_user_current_system_user_get
    intent: Get the current system user
    question: Who am I logged in as as a system user?
  - id: current_system_user_organizations_current_system_user_organizations_get
    intent: List organizations I belong to
    question: Which organizations does my system user belong to?
  - id: delete_system_user_system_users__system_user_id__delete
    intent: Delete a system user
    question: How do I remove a system user?
  - id: create_or_verify_user_v2_system_users_post
    intent: Create or verify a system user (v2)
    question: How do I create a new system user with an email and password?
  - id: create_or_verify_user_social_v2_system_users_social_post
    intent: Create a system user from a social login (v2)
    question: Can I create a system user with a social login token?
  - id: create_or_verify_user_public_v2_system_users_post
    intent: Create or verify a public system user
    question: How do I create a system user through the public endpoint?
  - id: create_or_verify_user_social_public_v2_system_users_social_post
    intent: Create or verify a system user with a social login
    question: How do I create a system user from a social login token?
  phrasing_ops: 7
  slug: galileo-technologies-system-users-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The system_users_authentication API from Galileo Technologies — 3 operation(s) for system_users_authentication.
  name: Galileo Technologies System Users Authentication API
  phrasing_intents:
  - id: generate_password_reset_email_generate_password_reset_email_get
    intent: Send a password reset email
    question: How do I send a password reset link to a user who forgot their password?
  - id: password_reset_password_reset_post
    intent: Reset a system user's password with a token
    question: How do I reset a user's password once I have their reset token?
  - id: resend_verification_email_resend_verification_email_post
    intent: Resend a user's verification email
    question: How do I resend the email verification to a user who never got it?
  phrasing_ops: 3
  slug: galileo-technologies-system-users-authentication-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The tokenomics API from Galileo Technologies — 6 operation(s) for tokenomics.
  name: Galileo Technologies Tokenomics API
  phrasing_intents:
  - id: get_tokenomics_access_context_tokenomics_access_context_get
    intent: Get the tokenomics access context
    question: What does the tokenomics access context tell me about my data access?
  - id: get_tokenomics_metrics_tokenomics_usage_metrics_post
    intent: Get tokenomics usage metrics
    question: How much has each model been used across my organization?
  - id: get_tokenomics_trends_tokenomics_usage_trends_post
    intent: Get tokenomics usage trends
    question: How has token usage trended over time for my organization?
  - id: get_tokenomics_adoption_tokenomics_adoption_post
    intent: Get token adoption per provider
    question: Which models have been adopted by my organization each day?
  - id: get_tokenomics_adoption_trends_tokenomics_adoption_trends_post
    intent: Get token adoption trends
    question: How has token adoption changed over time for my organization?
  - id: get_tokenomics_users_tokenomics_users_post
    intent: Get tokenomics users
    question: Who are the users of my organization's tokens?
  - id: get_tokenomics_filter_options_tokenomics_filter_options_post
    intent: Get filter options for tokenomics
    question: What filter values can I use when reading tokenomics data?
  - id: get_tokenomics_v1_canonical_users_tokenomics_v1_canonical_users_post
    intent: Get canonical users (v1)
    question: How do I get the canonical user list for v1 tokenomics?
  phrasing_ops: 40
  slug: galileo-technologies-tokenomics-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The trace API from Galileo Technologies — 89 operation(s) for trace.
  name: Galileo Technologies Trace API
  phrasing_intents:
  - id: log_traces_projects__project_id__traces_post
    intent: Log a batch of traces
    question: How do I send a batch of traces to a project?
  - id: update_trace_projects__project_id__traces__trace_id__patch
    intent: Update a trace
    question: How do I update the status or output of a trace?
  - id: get_trace_projects__project_id__traces__trace_id__get
    intent: Get a trace
    question: How do I fetch one trace by its ID?
  - id: update_span_projects__project_id__spans__span_id__patch
    intent: Update a span
    question: How do I update the status or output of a span?
  - id: get_span_projects__project_id__spans__span_id__get
    intent: Get a span
    question: How do I fetch one span by its ID?
  - id: traces_available_columns_projects__project_id__traces_available_columns_post
    intent: List trace columns for a time range
    question: Which columns can I query on traces for a given time range?
  - id: metrics_testing_available_columns_projects__project_id__metrics_testing_available_columns_post
    intent: List metrics testing columns
    question: Which columns can I query on metrics testing for a metric name?
  - id: spans_available_columns_projects__project_id__spans_available_columns_post
    intent: List span columns for a time range
    question: Which columns can I query on spans for a given time range?
  phrasing_ops: 95
  slug: galileo-technologies-trace-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The trends_dashboard API from Galileo Technologies — 30 operation(s) for trends_dashboard.
  name: Galileo Technologies Trends Dashboard API
  phrasing_intents:
  - id: get_trends_projects__project_id__log_streams__log_stream_id__trends_get
    intent: Get the trends dashboard for a log stream
    question: What trends are showing up in a log stream's dashboard?
  - id: update_trends_projects__project_id__log_streams__log_stream_id__trends_put
    intent: Update the trends dashboard for a log stream
    question: How do I change the time interval or layout of a log stream's trends dashboard?
  - id: create_widget_projects__project_id__log_streams__log_stream_id__trends_widgets_post
    intent: Add a widget to a log stream's trends dashboard
    question: How do I add a metric chart to a log stream's dashboard?
  - id: update_widget_projects__project_id__log_streams__log_stream_id__trends_widgets__widget_id__put
    intent: Update a widget on a log stream's dashboard
    question: How do I rename or move an existing widget on a log stream's dashboard?
  - id: delete_widget_projects__project_id__log_streams__log_stream_id__trends_widgets__widget_id__delete
    intent: Delete a widget from a log stream's dashboard
    question: How do I remove a widget from a log stream's dashboard?
  - id: create_section_projects__project_id__log_streams__log_stream_id__trends_sections_post
    intent: Add a section to a log stream's dashboard
    question: How do I group dashboard widgets into a section?
  - id: update_section_projects__project_id__log_streams__log_stream_id__trends_sections__section_id__put
    intent: Update a section on a log stream's dashboard
    question: How do I rename or recolor an existing dashboard section?
  - id: delete_section_projects__project_id__log_streams__log_stream_id__trends_sections__section_id__delete
    intent: Delete a section from a log stream's dashboard
    question: How do I delete a dashboard section?
  phrasing_ops: 39
  slug: galileo-technologies-trends-dashboard-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The user API from Galileo Technologies — 1 operation(s) for user.
  name: Galileo Technologies User API
  phrasing_intents:
  - id: bookmark_project_projects__project_id__bookmark_put
    intent: Bookmark a project
    question: How do I save a project to my favorites?
  - id: unbookmark_project_projects__project_id__bookmark_delete
    intent: Remove a project bookmark
    question: How do I remove a project from my bookmarks?
  phrasing_ops: 2
  slug: galileo-technologies-user-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The users API from Galileo Technologies — 29 operation(s) for users.
  name: Galileo Technologies Users API
  phrasing_intents:
  - id: get_user_roles_user_roles_get
    intent: List user roles
    question: Which roles can users have in the system?
  - id: request_access_request_access_post
    intent: Request console access
    question: How does a new user request access to the console?
  - id: generate_signup_link_signup_link_post
    intent: Generate a signup link
    question: How do I send a new user a signup link?
  - id: invite_users_invite_users_post
    intent: Invite users to the console
    question: How do I invite several users to the console at once?
  - id: create_or_verify_user_users_post
    intent: Create or verify a user
    question: How do I create a new user with an email and password?
  - id: list_users_users_get
    intent: List users
    question: Who are the users in the system?
  - id: delete_user_self_users_delete
    intent: Delete my own user account
    question: How do I delete my own user account?
  - id: create_or_verify_user_system_users_post
    intent: Create a system user with email and password
    question: How do I create a system user from an admin panel with a password?
  phrasing_ops: 38
  slug: galileo-technologies-users-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The versions API from Galileo Technologies — 1 operation(s) for versions.
  name: Galileo Technologies Versions API
  phrasing_intents:
  - id: get_current_versions_versions_get
    intent: Get the current server versions
    question: Which versions of the Galileo API server are currently deployed?
  phrasing_ops: 1
  slug: galileo-technologies-versions-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The agent-observability API from Galileo Technologies — 6 operation(s) for agent-observability.
  name: Galileo Technologies Agent Observability API
  phrasing_intents:
  - id: get_agent_observability_overview_agent_observability_overview_post
    intent: Get the full observability overview
    question: How do I get every observability section in one overview?
  - id: get_agent_observability_summary_agent_observability_summary_post
    intent: Get an observability summary
    question: Can I get a concise observability summary for a time window?
  - id: get_agent_observability_usage_trends_agent_observability_trends_usage_post
    intent: Get observability usage trends
    question: How is agent usage trending over time?
  - id: get_agent_observability_performance_trends_agent_observability_trends_performance_post
    intent: Get observability performance trends
    question: How is agent performance trending over time?
  - id: get_agent_observability_evaluator_trends_agent_observability_trends_evaluators_post
    intent: Get evaluator metric trends
    question: How are evaluator metrics trending over time?
  - id: get_agent_observability_config_agent_observability_config_post
    intent: Get evaluator metric config for a window
    question: Which evaluator metrics are available in a time window?
  phrasing_ops: 6
  slug: galileo-technologies-agent-observability-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The codex-cost-per-credit API from Galileo Technologies — 2 operation(s) for codex-cost-per-credit.
  name: Galileo Technologies Codex Cost Per Credit API
  phrasing_intents:
  - id: list_codex_cost_per_credit_codex_cost_per_credit_get
    intent: List Codex cost per credit rates
    question: What did Codex cost per credit in a given month?
  - id: create_codex_cost_per_credit_codex_cost_per_credit_post
    intent: Set a Codex cost per credit rate
    question: How do I set the cost per Codex credit for a date range?
  - id: get_codex_cost_per_credit_codex_cost_per_credit__codex_cost_per_credit_id__get
    intent: Get a Codex cost per credit rate
    question: What was the Codex cost per credit for a specific rate?
  - id: update_codex_cost_per_credit_codex_cost_per_credit__codex_cost_per_credit_id__patch
    intent: Update a Codex cost per credit rate
    question: Can I change the cost per Codex credit for an existing rate?
  - id: delete_codex_cost_per_credit_codex_cost_per_credit__codex_cost_per_credit_id__delete
    intent: Delete a Codex cost per credit rate
    question: Can I remove a Codex cost per credit rate?
  phrasing_ops: 5
  slug: galileo-technologies-codex-cost-per-credit-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The decision_models API from Galileo Technologies — 2 operation(s) for decision_models.
  name: Galileo Technologies Decision Models API
  phrasing_intents:
  - id: list_decision_models_decision_models_get
    intent: List decision models I can call
    question: Which decision models can I call with my keys?
  - id: list_decision_models_for_run_decision_models_projects__project_id__runs__run_id__get
    intent: List decision models a run can call
    question: Which decision models can the run owner's keys call?
  phrasing_ops: 2
  slug: galileo-technologies-decision-models-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The fiscal-calendar API from Galileo Technologies — 5 operation(s) for fiscal-calendar.
  name: Galileo Technologies Fiscal Calendar API
  phrasing_intents:
  - id: get_fiscal_calendar_tokenomics_v1_fiscal_calendar_get
    intent: Get the current fiscal calendar
    question: What fiscal year is the current fiscal calendar on?
  - id: update_fiscal_calendar_tokenomics_v1_fiscal_calendar_put
    intent: Update the fiscal calendar
    question: How do I change the fiscal calendar settings?
  - id: preview_fiscal_calendar_tokenomics_v1_fiscal_calendar_preview_post
    intent: Preview the fiscal calendar
    question: Can I preview the fiscal calendar before saving it?
  - id: reset_fiscal_calendar_tokenomics_v1_fiscal_calendar_reset_post
    intent: Reset the fiscal calendar to a known version
    question: How do I roll back the fiscal calendar to a previous version?
  - id: list_fiscal_calendar_versions_tokenomics_v1_fiscal_calendar_versions_get
    intent: List fiscal calendar versions
    question: Which versions of the fiscal calendar exist?
  - id: get_fiscal_calendar_version_tokenomics_v1_fiscal_calendar_versions__version_id__get
    intent: Get one fiscal calendar version
    question: What does a particular fiscal calendar version contain?
  phrasing_ops: 6
  slug: galileo-technologies-fiscal-calendar-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The forecast_config API from Galileo Technologies — 4 operation(s) for forecast_config.
  name: Galileo Technologies Forecast Config API
  phrasing_intents:
  - id: create_forecast_config_v1_tokenomics_v1_forecast_configs_post
    intent: Create a v1 forecast config
    question: How do I create a v1 forecast configuration for my tokenomics model?
  - id: list_forecast_configs_v1_tokenomics_v1_forecast_configs_get
    intent: List v1 forecast configs
    question: Which v1 forecast configs exist for my tokenomics model?
  - id: create_forecast_config_tokenomics_forecast_configs_post
    intent: Create a tokenomics forecast config
    question: How do I set up a tokenomics forecast for a crypto token?
  - id: list_forecast_configs_tokenomics_forecast_configs_get
    intent: List forecast configs
    question: What forecast configs are set up for my tokenomics model?
  - id: get_forecast_config_v1_tokenomics_v1_forecast_configs__forecast_config_id__get
    intent: Get a v1 forecast config
    question: What provider and model does a v1 forecast config use?
  - id: update_forecast_config_v1_tokenomics_v1_forecast_configs__forecast_config_id__put
    intent: Update a v1 forecast config
    question: How do I change the budget on a v1 forecast config?
  - id: delete_forecast_config_v1_tokenomics_v1_forecast_configs__forecast_config_id__delete
    intent: Delete a v1 forecast config
    question: How do I delete a v1 forecast configuration?
  - id: get_forecast_config_tokenomics_forecast_configs__forecast_config_id__get
    intent: Get a forecast config
    question: What model and forecast metric does a forecast config use?
  phrasing_ops: 10
  slug: galileo-technologies-forecast-config-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The project_access_levels API from Galileo Technologies — 3 operation(s) for project_access_levels.
  name: Galileo Technologies Project Access Levels API
  phrasing_intents:
  - id: get_project_access_context_projects__project_id__access_context_get
    intent: Report my log grant for a project
    question: What access do I have to a project's logs?
  - id: list_custom_access_levels_projects__project_id__custom_access_levels_get
    intent: List a project's custom access levels
    question: Which custom access levels exist in my project?
  - id: create_custom_access_level_projects__project_id__custom_access_levels_post
    intent: Create a custom access level
    question: How do I create a custom role with specific feature grants?
  - id: get_custom_access_level_projects__project_id__custom_access_levels__level_id__get
    intent: Get a custom access level
    question: What features does one custom access level grant?
  - id: replace_custom_access_level_projects__project_id__custom_access_levels__level_id__put
    intent: Replace a custom access level
    question: How do I overwrite a custom access level's grants?
  - id: delete_custom_access_level_projects__project_id__custom_access_levels__level_id__delete
    intent: Delete an unassigned custom access level
    question: Can I delete a custom access level that no one uses?
  phrasing_ops: 6
  slug: galileo-technologies-project-access-levels-api
- baseURL: https://api.galileo.ai
  baseurl_source: declared
  description: The signals-v2 API from Galileo Technologies — 24 operation(s) for signals-v2.
  name: Galileo Technologies Signals V2 API
  phrasing_intents:
  - id: list_signals_v2_projects__project_id__runs__run_id__signals_get
    intent: List top-level signals in a run
    question: Which top-level signals are open in my experiment run?
  - id: archive_selected_signals_v2_projects__project_id__runs__run_id__signals_archive_patch
    intent: Archive or restore several signals
    question: How do I archive a batch of signals in a run?
  - id: archive_signal_v2_projects__project_id__runs__run_id__signals__signal_id__archive_patch
    intent: Archive or restore one signal
    question: How do I archive a single signal in a run?
  - id: merge_signals_v2_projects__project_id__runs__run_id__signals__signal_id__merge_post
    intent: Merge signals into a target
    question: How do I merge several signals into one target?
  - id: unmerge_signals_v2_projects__project_id__runs__run_id__signals__signal_id__unmerge_post
    intent: Unmerge signals from a target
    question: How do I remove signals from a target's presentation group?
  - id: list_signal_scans_v2_projects__project_id__runs__run_id__signals_scans_get
    intent: List signal scans for a run
    question: Which signal scans have run on my experiment run?
  - id: start_manual_signal_scan_v2_projects__project_id__runs__run_id__signals_scans_post
    intent: Start a manual signal scan
    question: How do I run a manual signal scan over a fixed telemetry window?
  - id: preview_manual_signal_scan_v2_projects__project_id__runs__run_id__signals_scans_preview_get
    intent: Preview a manual signal scan
    question: Can I check for completed sessions before submitting a manual scan?
  phrasing_ops: 32
  slug: galileo-technologies-signals-v2-api
artifact_total: 364
asyncapis:
- description: ''
  name: Galileo Technologies Webhooks
  slug: galileo-technologies-webhooks
collections:
- collection_type: open
  name: Galileo API Server annotation API
  slug: open-galileo-technologies-annotation-api
- collection_type: open
  name: Galileo API Server annotation annotation_queue API
  slug: open-galileo-technologies-annotation-queue-api
- collection_type: open
  name: Galileo API Server annotation annotation_queue_records API
  slug: open-galileo-technologies-annotation-queue-records-api
- collection_type: open
  name: Galileo API Server annotation api_keys API
  slug: open-galileo-technologies-api-keys-api
- collection_type: open
  name: Galileo API Server annotation assistant API
  slug: open-galileo-technologies-assistant-api
- collection_type: open
  name: Galileo API Server annotation Audit Logs API
  slug: open-galileo-technologies-audit-logs-api
- collection_type: open
  name: Galileo API Server annotation auth API
  slug: open-galileo-technologies-auth-api
- collection_type: open
  name: Galileo API Server annotation auto-metric-suggestions API
  slug: open-galileo-technologies-auto-metric-suggestions-api
- collection_type: open
  name: Galileo API Server annotation code-metric-generation API
  slug: open-galileo-technologies-code-metric-generation-api
- collection_type: open
  name: Galileo API Server annotation component_views API
  slug: open-galileo-technologies-component-views-api
- collection_type: open
  name: Galileo API Server annotation custom_dashboards API
  slug: open-galileo-technologies-custom-dashboards-api
- collection_type: open
  name: Galileo API Server annotation data API
  slug: open-galileo-technologies-data-api
- collection_type: open
  name: Galileo API Server annotation dataset API
  slug: open-galileo-technologies-dataset-api
- collection_type: open
  name: Galileo API Server annotation datasets API
  slug: open-galileo-technologies-datasets-api
- collection_type: open
  name: Galileo API Server annotation experiment API
  slug: open-galileo-technologies-experiment-api
- collection_type: open
  name: Galileo API Server annotation experiment_group API
  slug: open-galileo-technologies-experiment-group-api
- collection_type: open
  name: Galileo API Server annotation experiment_tags API
  slug: open-galileo-technologies-experiment-tags-api
- collection_type: open
  name: Galileo API Server annotation feedback API
  slug: open-galileo-technologies-feedback-api
- collection_type: open
  name: Galileo API Server annotation groups API
  slug: open-galileo-technologies-groups-api
- collection_type: open
  name: Galileo API Server annotation health API
  slug: open-galileo-technologies-health-api
- collection_type: open
  name: Galileo API Server annotation integrations API
  slug: open-galileo-technologies-integrations-api
- collection_type: open
  name: Galileo API Server annotation jobs API
  slug: open-galileo-technologies-jobs-api
- collection_type: open
  name: Galileo API Server annotation llm API
  slug: open-galileo-technologies-llm-api
- collection_type: open
  name: Galileo API Server annotation llm_integrations API
  slug: open-galileo-technologies-llm-integrations-api
- collection_type: open
  name: Galileo API Server annotation log_stream_alert_settings API
  slug: open-galileo-technologies-log-stream-alert-settings-api
- collection_type: open
  name: Galileo API Server annotation log_stream_alerts API
  slug: open-galileo-technologies-log-stream-alerts-api
- collection_type: open
  name: Galileo API Server annotation log_stream API
  slug: open-galileo-technologies-log-stream-api
- collection_type: open
  name: Galileo API Server annotation logstream-insights API
  slug: open-galileo-technologies-logstream-insights-api
- collection_type: open
  name: Galileo API Server annotation metric_roll_up API
  slug: open-galileo-technologies-metric-roll-up-api
- collection_type: open
  name: Galileo API Server annotation models API
  slug: open-galileo-technologies-models-api
- collection_type: open
  name: Galileo API Server annotation Organization Jobs API
  slug: open-galileo-technologies-organization-jobs-api
- collection_type: open
  name: Galileo API Server annotation organizations API
  slug: open-galileo-technologies-organizations-api
- collection_type: open
  name: Galileo API Server annotation playground_prompts API
  slug: open-galileo-technologies-playground-prompts-api
- collection_type: open
  name: Galileo API Server annotation playground_snapshots API
  slug: open-galileo-technologies-playground-snapshots-api
- collection_type: open
  name: Galileo API Server annotation playgrounds API
  slug: open-galileo-technologies-playgrounds-api
- collection_type: open
  name: Galileo API Server annotation pricing API
  slug: open-galileo-technologies-pricing-api
- collection_type: open
  name: Galileo API Server annotation project_settings API
  slug: open-galileo-technologies-project-settings-api
- collection_type: open
  name: Galileo API Server annotation projects API
  slug: open-galileo-technologies-projects-api
- collection_type: open
  name: Galileo API Server annotation prompts API
  slug: open-galileo-technologies-prompts-api
- collection_type: open
  name: Galileo API Server annotation protect API
  slug: open-galileo-technologies-protect-api
- collection_type: open
  name: Galileo API Server annotation provider-management-api-integrations API
  slug: open-galileo-technologies-provider-management-api-integrations-api
- collection_type: open
  name: Galileo API Server annotation rows API
  slug: open-galileo-technologies-rows-api
- collection_type: open
  name: Galileo API Server annotation run_insights_settings API
  slug: open-galileo-technologies-run-insights-settings-api
- collection_type: open
  name: Galileo API Server annotation run_scorer_settings API
  slug: open-galileo-technologies-run-scorer-settings-api
- collection_type: open
  name: Galileo API Server annotation run_tags API
  slug: open-galileo-technologies-run-tags-api
- collection_type: open
  name: Galileo API Server annotation runs API
  slug: open-galileo-technologies-runs-api
- collection_type: open
  name: Galileo API Server annotation scorer API
  slug: open-galileo-technologies-scorer-api
- collection_type: open
  name: Galileo API Server annotation scorer-feedback API
  slug: open-galileo-technologies-scorer-feedback-api
- collection_type: open
  name: Galileo API Server annotation stage API
  slug: open-galileo-technologies-stage-api
- collection_type: open
  name: Galileo API Server annotation system_admin API
  slug: open-galileo-technologies-system-admin-api
- collection_type: open
  name: Galileo API Server annotation system_users API
  slug: open-galileo-technologies-system-users-api
- collection_type: open
  name: Galileo API Server annotation system_users_authentication API
  slug: open-galileo-technologies-system-users-authentication-api
- collection_type: open
  name: Galileo API Server annotation tokenomics API
  slug: open-galileo-technologies-tokenomics-api
- collection_type: open
  name: Galileo API Server annotation trace API
  slug: open-galileo-technologies-trace-api
- collection_type: open
  name: Galileo API Server annotation trends_dashboard API
  slug: open-galileo-technologies-trends-dashboard-api
- collection_type: open
  name: Galileo API Server annotation usage_limits API
  slug: open-galileo-technologies-usage-limits-api
- collection_type: open
  name: Galileo API Server annotation user API
  slug: open-galileo-technologies-user-api
- collection_type: open
  name: Galileo API Server annotation users API
  slug: open-galileo-technologies-users-api
- collection_type: open
  name: Galileo API Server annotation v1 API
  slug: open-galileo-technologies-v1-api
- collection_type: open
  name: Galileo API Server annotation versions API
  slug: open-galileo-technologies-versions-api
common:
- group: commercial
  href: https://artifacts.apis.io/galileo-technologies/finops/galileo-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/galileo-technologies-finops.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/rules/galileo-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/galileo-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/rules/galileo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/galileo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/json-ld/galileo-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/galileo-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/galileo-technologies/json-ld/galileo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/galileo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/galileo-technologies/vocabulary/galileo-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/galileo-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/vocabulary/galileo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/galileo-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/galileo-technologies/security/galileo-technologies-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/galileo-technologies-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/galileo-technologies/lifecycle/galileo-technologies-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/galileo-technologies-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/galileo-technologies/a2a/galileo-technologies-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/galileo-technologies-a2a.yml
- group: other
  href: https://artifacts.apis.io/galileo-technologies/hosts/galileo-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galileo-technologies-hosts.yml
- group: build
  href: https://artifacts.apis.io/galileo-technologies/integrations/galileo-technologies-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/galileo-technologies-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/galileo-technologies/vendors/galileo-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galileo-technologies-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.splunk.com/en/splunk-observability-cloud/observability-for-ai/splunk-ai-infrastructure-monitoring/set-up-ai-infrastructure-monitoring/openai
- group: auth
  href: https://artifacts.apis.io/galileo-technologies/security/galileo-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/galileo-technologies-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/galileo-technologies/plans/galileo-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/galileo-technologies-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://galileo.ai/
- group: other
  href: https://artifacts.apis.io/galileo-technologies/capabilities/galileo-technologies-capability-edges.yml
  title: Galileo Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/galileo-technologies-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.galileo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.galileo.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.galileo.ai/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.galileo.ai/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://galileo.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rungalileo
- group: commercial
  title: ''
  type: Pricing
  url: https://galileo.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.galileo.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galileo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galileo.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/galileo-technologies/mcp/galileo-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/galileo-technologies-mcp.yml
- group: build
  href: https://artifacts.apis.io/galileo-technologies/packages/galileo-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/galileo-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/galileo-technologies/packages/galileo-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/galileo-technologies-packages.yml
- group: agent
  href: https://artifacts.apis.io/galileo-technologies/llms/galileo-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galileo-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/galileo-technologies/overlays/galileo-technologies-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/galileo-technologies-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/conformance/galileo-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/galileo-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/errors/galileo-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/galileo-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/lifecycle/galileo-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/galileo-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/conventions/galileo-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/galileo-technologies-conventions.yml
- group: operate
  href: https://artifacts.apis.io/galileo-technologies/changelog/galileo-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/galileo-technologies-changelog.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/data-model/galileo-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/galileo-technologies-data-model.yml
- group: design
  href: https://artifacts.apis.io/galileo-technologies/asyncapi/galileo-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/galileo-technologies-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/galileo-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/galileo-technologies/agentic-access/galileo-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/galileo-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/galileo-technologies/authentication/galileo-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/galileo-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/galileo-technologies/security/galileo-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galileo-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/galileo-technologies/terms/galileo-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/galileo-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/galileo-technologies/privacy/galileo-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/galileo-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/galileo-technologies/eligibility/galileo-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/galileo-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/galileo-technologies/ai-preferences/galileo-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/galileo-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/galileo-technologies/data-license/galileo-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/galileo-technologies-data-license.yml
created: '2026-07-17'
description: Galileo (Galileo Technologies Inc., formerly Rungalileo) is an AI observability and evaluation platform for teams building generative-AI applications and agents. Its REST API and Python/TypeScript SDKs let developers log traces and spans, run offline experiments and evaluations, create datasets and prompt templates, define LLM/code/preset scorers and metrics, monitor production log streams, configure alerts and generic webhooks, and apply runtime guardrails (Protect). The platform centralizes evaluation metrics, real-time observability, and runtime protection so offline evals can become production guardrails. Galileo Technologies is backed by Battery Ventures and Scale Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Galileo Technologies Finops
  primary_unit: subscription
  service_category: ''
  slug: galileo-technologies-finops
  template: false
image: https://framerusercontent.com/assets/DD0f1BMaBvpM34yUfFmGP5frAo.png
json_schemas:
- name: AlertConfigurationResponse
  property_count: 11
  slug: galileo-technologies-alert-configuration-response
- name: AnnotationQueueDetailsResponse
  property_count: 4
  slug: galileo-technologies-annotation-queue-details-response
- name: AnnotationQueueResponse
  property_count: 15
  slug: galileo-technologies-annotation-queue-response
- name: AnnotationRatingCreate
  property_count: 2
  slug: galileo-technologies-annotation-rating-create
- name: AnnotationRatingDB
  property_count: 4
  slug: galileo-technologies-annotation-rating-db
- name: AnnotationTemplateCreate
  property_count: 4
  slug: galileo-technologies-annotation-template-create
- name: AnnotationTemplateDB
  property_count: 9
  slug: galileo-technologies-annotation-template-db
- name: SignalDetailResponse
  property_count: 8
  slug: galileo-technologies-api-experimental-logstream-insights-schemas-signal-detail-response
- name: ApiKeyDeleteResponse
  property_count: 1
  slug: galileo-technologies-api-key-delete-response
- name: ProjectCollectionParams
  property_count: 2
  slug: galileo-technologies-api-schemas-project-project-collection-params
- name: ProjectCollectionParams
  property_count: 2
  slug: galileo-technologies-api-schemas-project-v2-project-collection-params
- name: AssistantBackgroundTaskResponse
  property_count: 10
  slug: galileo-technologies-assistant-background-task-response
- name: AuditLogListResponse
  property_count: 2
  slug: galileo-technologies-audit-log-list-response
- name: AutotuneValidationResultsResponse
  property_count: 6
  slug: galileo-technologies-autotune-validation-results-response
- name: AzureIntegrationCreate
  property_count: 13
  slug: galileo-technologies-azure-integration-create
- name: AzureIntegration
  property_count: 16
  slug: galileo-technologies-azure-integration
- name: BaseScorerVersionResponse
  property_count: 19
  slug: galileo-technologies-base-scorer-version-response
- name: Body_create_dataset_public_v2_datasets_post
  property_count: 9
  slug: galileo-technologies-body-create-dataset-public-v2-datasets-post
- name: Body_create_dataset_v2_datasets_post
  property_count: 9
  slug: galileo-technologies-body-create-dataset-v2-datasets-post
- name: Body_login_email_login_post
  property_count: 6
  slug: galileo-technologies-body-login-email-login-post
- name: Body_login_email_public_v1_login_post
  property_count: 6
  slug: galileo-technologies-body-login-email-public-v1-login-post
- name: Body_login_email_public_v2_login_post
  property_count: 6
  slug: galileo-technologies-body-login-email-public-v2-login-post
- name: Body_login_email_v1_login_post
  property_count: 6
  slug: galileo-technologies-body-login-email-v1-login-post
- name: Body_login_email_v2_login_post
  property_count: 6
  slug: galileo-technologies-body-login-email-v2-login-post
- name: BulkAnnotationRatingStatus
  property_count: 6
  slug: galileo-technologies-bulk-annotation-rating-status
- name: BulkAnnotationRequest
  property_count: 2
  slug: galileo-technologies-bulk-annotation-request
- name: BulkFeedbackRatingStatus
  property_count: 6
  slug: galileo-technologies-bulk-feedback-rating-status
- name: BulkFeedbackRequest
  property_count: 2
  slug: galileo-technologies-bulk-feedback-request
- name: BulkMoveExperimentsRequest
  property_count: 3
  slug: galileo-technologies-bulk-move-experiments-request
- name: ClaudeCodeProviderManagementAPIIntegrationCreate
  property_count: 4
  slug: galileo-technologies-claude-code-provider-management-apiintegration-create
- name: CodeMetricGenerationStatusResponse
  property_count: 4
  slug: galileo-technologies-code-metric-generation-status-response
- name: CodexProviderManagementAPIIntegrationCreate
  property_count: 4
  slug: galileo-technologies-codex-provider-management-apiintegration-create
- name: ComponentViewCreate
  property_count: 9
  slug: galileo-technologies-component-view-create
- name: ComponentViewDuplicate
  property_count: 3
  slug: galileo-technologies-component-view-duplicate
- name: ComponentViewResponse
  property_count: 17
  slug: galileo-technologies-component-view-response
- name: ComponentViewUpdate
  property_count: 6
  slug: galileo-technologies-component-view-update
- name: ConversationMessageResponse
  property_count: 14
  slug: galileo-technologies-conversation-message-response
- name: ConversationResponse
  property_count: 7
  slug: galileo-technologies-conversation-response
- name: CreateAlertConfigurationV1Request
  property_count: 8
  slug: galileo-technologies-create-alert-configuration-v1-request
- name: CreateAlertConfigurationV2Request
  property_count: 7
  slug: galileo-technologies-create-alert-configuration-v2-request
- name: CreateApiKeyRequest
  property_count: 5
  slug: galileo-technologies-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 11
  slug: galileo-technologies-create-api-key-response
- name: CreateCodeMetricGenerationRequest
  property_count: 4
  slug: galileo-technologies-create-code-metric-generation-request
- name: CreateCodeMetricGenerationResponse
  property_count: 2
  slug: galileo-technologies-create-code-metric-generation-response
- name: CreateJobRequest
  property_count: 35
  slug: galileo-technologies-create-job-request
- name: CreateJobResponse
  property_count: 37
  slug: galileo-technologies-create-job-response
- name: CreateMetricRollUpConfigRequest
  property_count: 2
  slug: galileo-technologies-create-metric-roll-up-config-request
- name: CreatePlaygroundPromptRequest
  property_count: 1
  slug: galileo-technologies-create-playground-prompt-request
- name: CreatePlaygroundRequest
  property_count: 2
  slug: galileo-technologies-create-playground-request
- name: CreateQueueTemplateRequest
  property_count: 2
  slug: galileo-technologies-create-queue-template-request
- name: CreateRunResponse
  property_count: 14
  slug: galileo-technologies-create-run-response
- name: CreateScorerFeedbackRequest
  property_count: 9
  slug: galileo-technologies-create-scorer-feedback-request
- name: CreateScorerRequest
  property_count: 23
  slug: galileo-technologies-create-scorer-request
- name: CurrentUserDB
  property_count: 15
  slug: galileo-technologies-current-user-db
- name: CursorProviderManagementAPIIntegrationCreate
  property_count: 4
  slug: galileo-technologies-cursor-provider-management-apiintegration-create
- name: CustomDashboardCreateRequest
  property_count: 9
  slug: galileo-technologies-custom-dashboard-create-request
- name: CustomDashboardResponse
  property_count: 17
  slug: galileo-technologies-custom-dashboard-response
- name: CustomDashboardUpdateRequest
  property_count: 9
  slug: galileo-technologies-custom-dashboard-update-request
- name: CustomDashboardWidgetCreateRequest
  property_count: 8
  slug: galileo-technologies-custom-dashboard-widget-create-request
- name: CustomDashboardWidgetUpdateRequest
  property_count: 8
  slug: galileo-technologies-custom-dashboard-widget-update-request
- name: CustomIntegrationCreate
  property_count: 15
  slug: galileo-technologies-custom-integration-create
- name: CustomIntegrationDefinition
  property_count: 13
  slug: galileo-technologies-custom-integration-definition
- name: CustomIntegration
  property_count: 18
  slug: galileo-technologies-custom-integration
- name: DashboardConfigResponse
  property_count: 7
  slug: galileo-technologies-dashboard-config-response
- name: DatasetDB
  property_count: 11
  slug: galileo-technologies-dataset-db
- name: DatasetVersionDB
  property_count: 12
  slug: galileo-technologies-dataset-version-db
- name: DeleteRunResponse
  property_count: 1
  slug: galileo-technologies-delete-run-response
- name: DeleteRunsRequest
  property_count: 1
  slug: galileo-technologies-delete-runs-request
- name: EmailVerificationRequest
  property_count: 1
  slug: galileo-technologies-email-verification-request
- name: ExperimentGroupListResponse
  property_count: 5
  slug: galileo-technologies-experiment-group-list-response
- name: ExperimentGroupMetricSettingsRequest
  property_count: 1
  slug: galileo-technologies-experiment-group-metric-settings-request
- name: ExperimentGroupMetricSettingsResponse
  property_count: 2
  slug: galileo-technologies-experiment-group-metric-settings-response
- name: ExperimentGroupResponse
  property_count: 12
  slug: galileo-technologies-experiment-group-response
- name: ExperimentGroupSearchRequest
  property_count: 4
  slug: galileo-technologies-experiment-group-search-request
- name: ExperimentResponse
  property_count: 29
  slug: galileo-technologies-experiment-response
- name: ExtendedAgentSpanRecordWithChildren
  property_count: 45
  slug: galileo-technologies-extended-agent-span-record-with-children
- name: ExtendedHttpSpanRecordWithChildren
  property_count: 43
  slug: galileo-technologies-extended-http-span-record-with-children
- name: ExtendedReadSessionRecordWithChildren
  property_count: 42
  slug: galileo-technologies-extended-read-session-record-with-children
- name: ExtendedTraceRecordWithChildren
  property_count: 43
  slug: galileo-technologies-extended-trace-record-with-children
- name: ExtendedWorkflowSpanRecordWithChildren
  property_count: 43
  slug: galileo-technologies-extended-workflow-span-record-with-children
- name: FeedbackRatingCreate
  property_count: 2
  slug: galileo-technologies-feedback-rating-create
- name: FeedbackRatingDB
  property_count: 4
  slug: galileo-technologies-feedback-rating-db
- name: FeedbackTemplateCreate
  property_count: 4
  slug: galileo-technologies-feedback-template-create
- name: FeedbackTemplateDB
  property_count: 9
  slug: galileo-technologies-feedback-template-db
- name: FinanceHierarchyGenerationResponse
  property_count: 8
  slug: galileo-technologies-finance-hierarchy-generation-response
- name: FineTunedScorerWeightsUploadRequest
  property_count: 1
  slug: galileo-technologies-fine-tuned-scorer-weights-upload-request
- name: FineTunedScorerWeightsUploadResponse
  property_count: 5
  slug: galileo-technologies-fine-tuned-scorer-weights-upload-response
- name: FiscalCalendarVersion
  property_count: 10
  slug: galileo-technologies-fiscal-calendar-version
- name: GenAIProjectSettings
  property_count: 3
  slug: galileo-technologies-gen-aiproject-settings
- name: GenAIProjectSettingsUpdate
  property_count: 3
  slug: galileo-technologies-gen-aiproject-settings-update
- name: GeneratedScorerTaskResultResponse
  property_count: 6
  slug: galileo-technologies-generated-scorer-task-result-response
- name: GetUserResponse
  property_count: 14
  slug: galileo-technologies-get-user-response
- name: GitHubCopilotProviderManagementAPIIntegrationCreate
  property_count: 5
  slug: galileo-technologies-git-hub-copilot-provider-management-apiintegration-create
- name: GroupCreate
  property_count: 4
  slug: galileo-technologies-group-create
- name: GroupDB
  property_count: 8
  slug: galileo-technologies-group-db
- name: GroupMemberDB
  property_count: 8
  slug: galileo-technologies-group-member-db
- name: GroupRoleInfo
  property_count: 3
  slug: galileo-technologies-group-role-info
- name: HealthcheckResponse
  property_count: 3
  slug: galileo-technologies-healthcheck-response
- name: InsightsJobStatusResponse
  property_count: 5
  slug: galileo-technologies-insights-job-status-response
- name: IntegrationModelsResponse
  property_count: 9
  slug: galileo-technologies-integration-models-response
- name: InvokeResponse
  property_count: 10
  slug: galileo-technologies-invoke-response
- name: JoinOrganizationRequest
  property_count: 1
  slug: galileo-technologies-join-organization-request
- name: ListAlertConfigurationsResponse
  property_count: 5
  slug: galileo-technologies-list-alert-configurations-response
- name: ListAlertFiringHistoryResponse
  property_count: 6
  slug: galileo-technologies-list-alert-firing-history-response
- name: ListAnnotationQueueParams
  property_count: 2
  slug: galileo-technologies-list-annotation-queue-params
- name: ListApiKeyResponse
  property_count: 5
  slug: galileo-technologies-list-api-key-response
- name: ListDatasetParams
  property_count: 2
  slug: galileo-technologies-list-dataset-params
- name: ListGroupMembersResponse
  property_count: 5
  slug: galileo-technologies-list-group-members-response
- name: ListGroupsResponse
  property_count: 5
  slug: galileo-technologies-list-groups-response
- name: ListLogStreamResponse
  property_count: 5
  slug: galileo-technologies-list-log-stream-response
- name: ListOrganizationsResponse
  property_count: 5
  slug: galileo-technologies-list-organizations-response
- name: ListOrganizationsWithPermissionsResponse
  property_count: 5
  slug: galileo-technologies-list-organizations-with-permissions-response
- name: ListPlaygroundParams
  property_count: 2
  slug: galileo-technologies-list-playground-params
- name: ListPlaygroundPromptsParams
  property_count: 1
  slug: galileo-technologies-list-playground-prompts-params
- name: ListPlaygroundPromptsResponse
  property_count: 5
  slug: galileo-technologies-list-playground-prompts-response
- name: ListPlaygroundResponse
  property_count: 5
  slug: galileo-technologies-list-playground-response
- name: ListPlaygroundSnapshotsParams
  property_count: 1
  slug: galileo-technologies-list-playground-snapshots-params
- name: ListPlaygroundSnapshotsResponse
  property_count: 5
  slug: galileo-technologies-list-playground-snapshots-response
- name: ListScorersRequest
  property_count: 2
  slug: galileo-technologies-list-scorers-request
- name: ListStageResponse
  property_count: 5
  slug: galileo-technologies-list-stage-response
- name: LogRecordsAvailableColumnsResponse
  property_count: 1
  slug: galileo-technologies-log-records-available-columns-response
- name: LogStreamCreateRequest
  property_count: 1
  slug: galileo-technologies-log-stream-create-request
- name: LogStreamResponse
  property_count: 10
  slug: galileo-technologies-log-stream-response
- name: LogStreamSearchRequest
  property_count: 5
  slug: galileo-technologies-log-stream-search-request
- name: LogstreamInsightTokenUsageRequest
  property_count: 4
  slug: galileo-technologies-logstream-insight-token-usage-request
- name: LogstreamInsightTokenUsageResponse
  property_count: 5
  slug: galileo-technologies-logstream-insight-token-usage-response
- name: LogstreamInsightsResponse
  property_count: 5
  slug: galileo-technologies-logstream-insights-response
- name: Luna3ScorerWeightsUploadResponse
  property_count: 6
  slug: galileo-technologies-luna3-scorer-weights-upload-response
- name: MetricRollUpConfigResponse
  property_count: 8
  slug: galileo-technologies-metric-roll-up-config-response
- name: MetricSettingsRequest
  property_count: 2
  slug: galileo-technologies-metric-settings-request
- name: MetricSettingsResponse
  property_count: 2
  slug: galileo-technologies-metric-settings-response
- name: ModelInfo
  property_count: 12
  slug: galileo-technologies-model-info
- name: ModelPriceEntry
  property_count: 2
  slug: galileo-technologies-model-price-entry
- name: ModelPricesResponse
  property_count: 2
  slug: galileo-technologies-model-prices-response
- name: ModelWithPriceOverrides
  property_count: 2
  slug: galileo-technologies-model-with-price-overrides
- name: ModelWithPrices
  property_count: 2
  slug: galileo-technologies-model-with-prices
- name: OrgJobDB
  property_count: 9
  slug: galileo-technologies-org-job-db
- name: OrgMetadataDeleteRequest
  property_count: 2
  slug: galileo-technologies-org-metadata-delete-request
- name: OrgMetadataDeleteResponse
  property_count: 2
  slug: galileo-technologies-org-metadata-delete-response
- name: OrganizationCreate
  property_count: 1
  slug: galileo-technologies-organization-create
- name: OrganizationMember
  property_count: 2
  slug: galileo-technologies-organization-member
- name: OrganizationProvisioningRetryResponse
  property_count: 1
  slug: galileo-technologies-organization-provisioning-retry-response
- name: OrganizationProvisioningSweepResponse
  property_count: 1
  slug: galileo-technologies-organization-provisioning-sweep-response
- name: OrganizationSettingsResponse
  property_count: 4
  slug: galileo-technologies-organization-settings-response
- name: OrganizationSettingsUpdateRequest
  property_count: 1
  slug: galileo-technologies-organization-settings-update-request
- name: OrganizationWithPermissionsResponse
  property_count: 6
  slug: galileo-technologies-organization-with-permissions-response
- name: PartialExtendedAgentSpanRecord
  property_count: 44
  slug: galileo-technologies-partial-extended-agent-span-record
- name: PartialExtendedControlSpanRecord
  property_count: 48
  slug: galileo-technologies-partial-extended-control-span-record
- name: PartialExtendedHttpSpanRecord
  property_count: 42
  slug: galileo-technologies-partial-extended-http-span-record
- name: PartialExtendedLlmSpanRecord
  property_count: 48
  slug: galileo-technologies-partial-extended-llm-span-record
- name: PartialExtendedWorkflowSpanRecord
  property_count: 42
  slug: galileo-technologies-partial-extended-workflow-span-record
- name: PasswordResetEmailResponse
  property_count: 0
  slug: galileo-technologies-password-reset-email-response
- name: PlaygroundPromptResponse
  property_count: 7
  slug: galileo-technologies-playground-prompt-response
- name: PlaygroundResponse
  property_count: 8
  slug: galileo-technologies-playground-response
- name: ProjectDB
  property_count: 12
  slug: galileo-technologies-project-db
- name: ProjectDBThin
  property_count: 9
  slug: galileo-technologies-project-dbthin
- name: ProjectGroupCollaborator
  property_count: 8
  slug: galileo-technologies-project-group-collaborator
- name: ProjectSettingsDB
  property_count: 7
  slug: galileo-technologies-project-settings-db
- name: ProjectUserCollaborator
  property_count: 10
  slug: galileo-technologies-project-user-collaborator
- name: ProtectRequest
  property_count: 10
  slug: galileo-technologies-protect-request
- name: ProtectResponse
  property_count: 3
  slug: galileo-technologies-protect-response
- name: ProviderManagementAPIIntegrationResponse
  property_count: 13
  slug: galileo-technologies-provider-management-apiintegration-response
- name: QueryOrganizationParams
  property_count: 2
  slug: galileo-technologies-query-organization-params
- name: QueryUserParams
  property_count: 2
  slug: galileo-technologies-query-user-params
- name: RecommendedModelsResponse
  property_count: 3
  slug: galileo-technologies-recommended-models-response
- name: ReorderRequest
  property_count: 1
  slug: galileo-technologies-reorder-request
- name: ResendVerificationEmailResponse
  property_count: 0
  slug: galileo-technologies-resend-verification-email-response
- name: RulesetsMixin
  property_count: 1
  slug: galileo-technologies-rulesets-mixin
- name: RunAlertSettingsBase
  property_count: 3
  slug: galileo-technologies-run-alert-settings-base
- name: RunAlertSettingsPatch
  property_count: 3
  slug: galileo-technologies-run-alert-settings-patch
- name: RunAlertSettingsResponse
  property_count: 7
  slug: galileo-technologies-run-alert-settings-response
- name: RunCreate
  property_count: 10
  slug: galileo-technologies-run-create
- name: RunDB
  property_count: 18
  slug: galileo-technologies-run-db
- name: RunInsightsRequest
  property_count: 1
  slug: galileo-technologies-run-insights-request
- name: RunInsightsResponse
  property_count: 2
  slug: galileo-technologies-run-insights-response
- name: RunScorerSettingsPatchRequest
  property_count: 3
  slug: galileo-technologies-run-scorer-settings-patch-request
- name: RunScorerSettingsResponse
  property_count: 3
  slug: galileo-technologies-run-scorer-settings-response
- name: RunTagCreateRequest
  property_count: 3
  slug: galileo-technologies-run-tag-create-request
- name: RunTagDB
  property_count: 9
  slug: galileo-technologies-run-tag-db
- name: RunUpdateRequest
  property_count: 1
  slug: galileo-technologies-run-update-request
- name: ScorerFeedbackListResponse
  property_count: 7
  slug: galileo-technologies-scorer-feedback-list-response
- name: ScorerFeedbackResponse
  property_count: 15
  slug: galileo-technologies-scorer-feedback-response
- name: ScorerResponse
  property_count: 34
  slug: galileo-technologies-scorer-response
- name: ScoringInvokeRequest
  property_count: 5
  slug: galileo-technologies-scoring-invoke-request
- name: ScoringInvokeResponse
  property_count: 5
  slug: galileo-technologies-scoring-invoke-response
- name: SectionEnvelope
  property_count: 5
  slug: galileo-technologies-section-envelope
- name: SendMessageRequest
  property_count: 7
  slug: galileo-technologies-send-message-request
- name: SignalsListResponse
  property_count: 4
  slug: galileo-technologies-signals-list-response
- name: SocialLoginRequest
  property_count: 3
  slug: galileo-technologies-social-login-request
- name: StageDB
  property_count: 8
  slug: galileo-technologies-stage-db
- name: StageWithRulesets
  property_count: 6
  slug: galileo-technologies-stage-with-rulesets
- name: SummaryRequest
  property_count: 5
  slug: galileo-technologies-summary-request
- name: SystemUserDB
  property_count: 11
  slug: galileo-technologies-system-user-db
- name: TokenomicsDirectoryImportResponse
  property_count: 11
  slug: galileo-technologies-tokenomics-directory-import-response
- name: TokenomicsFiscalUsageTrendsV1Response
  property_count: 8
  slug: galileo-technologies-tokenomics-fiscal-usage-trends-v1-response
- name: TokenomicsForecastResultsV1Request
  property_count: 6
  slug: galileo-technologies-tokenomics-forecast-results-v1-request
- name: TokenomicsForecastResultsV1Response
  property_count: 2
  slug: galileo-technologies-tokenomics-forecast-results-v1-response
- name: TrendsDashboardResponse
  property_count: 18
  slug: galileo-technologies-trends-dashboard-response
- name: TrendsDashboardSummary
  property_count: 9
  slug: galileo-technologies-trends-dashboard-summary
- name: TrendsDashboardUpdateRequest
  property_count: 9
  slug: galileo-technologies-trends-dashboard-update-request
- name: UpdateAlertConfigurationRequest
  property_count: 11
  slug: galileo-technologies-update-alert-configuration-request
- name: UpdateDatasetContentRequest
  property_count: 1
  slug: galileo-technologies-update-dataset-content-request
- name: UpdateMetricRollUpColorThresholdRequest
  property_count: 1
  slug: galileo-technologies-update-metric-roll-up-color-threshold-request
- name: UpdatePlaygroundPromptRequest
  property_count: 4
  slug: galileo-technologies-update-playground-prompt-request
- name: UpdatePlaygroundRequest
  property_count: 3
  slug: galileo-technologies-update-playground-request
- name: UpdateQueueRequest
  property_count: 4
  slug: galileo-technologies-update-queue-request
- name: UpdateQueueResponse
  property_count: 7
  slug: galileo-technologies-update-queue-response
- name: UpdateRunResponse
  property_count: 14
  slug: galileo-technologies-update-run-response
- name: UpdateUserResponse
  property_count: 12
  slug: galileo-technologies-update-user-response
- name: UpsertAssistantBackgroundTaskRequest
  property_count: 5
  slug: galileo-technologies-upsert-assistant-background-task-request
- name: UserAnnotationQueueCollaborator
  property_count: 11
  slug: galileo-technologies-user-annotation-queue-collaborator
- name: UserCreate
  property_count: 7
  slug: galileo-technologies-user-create
- name: UserPasswordResetRequest
  property_count: 3
  slug: galileo-technologies-user-password-reset-request
- name: V1ListDatasetsResponse
  property_count: 5
  slug: galileo-technologies-v1-list-datasets-response
- name: V1ListScorersResponse
  property_count: 5
  slug: galileo-technologies-v1-list-scorers-response
- name: ValidateDecisionScorerLogRecordRequest
  property_count: 16
  slug: galileo-technologies-validate-decision-scorer-log-record-request
- name: ValidateLLMScorerLogRecordRequest
  property_count: 18
  slug: galileo-technologies-validate-llmscorer-log-record-request
- name: WarmupRequest
  property_count: 1
  slug: galileo-technologies-warmup-request
- name: WidgetCreateRequest
  property_count: 7
  slug: galileo-technologies-widget-create-request
- name: WidgetResponse
  property_count: 8
  slug: galileo-technologies-widget-response
- name: WidgetUpdateRequest
  property_count: 7
  slug: galileo-technologies-widget-update-request
- name: WindsurfProviderManagementAPIIntegrationCreate
  property_count: 4
  slug: galileo-technologies-windsurf-provider-management-apiintegration-create
jsonld:
- class_count: 0
  name: Galileo Ai Context
  property_count: 14
  slug: galileo-ai-context
- class_count: 120
  name: Galileo Technologies Context
  property_count: 138
  slug: galileo-technologies-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.galileo.ai over HTTP; 9 tools listed.
  name: Galileo Technologies MCP Server
  slug: galileo-agent-evals
modified: '2026-07-19'
name: Galileo Technologies
nav: Providers
network: true
overview: 'Galileo Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Annotation API, Annotation Queue API, Annotation Queue Records API, and 61 more. Tagged areas include Company, AI Observability, LLM Evaluation, Generative AI, and Agents.


  The Galileo Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Galileo Technologies'' developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Galileo Technologies Plans Pricing
  plan_count: 3
  slug: galileo-technologies-plans-pricing
- name: Galileo Technologies Price Estimates
  plan_count: 0
  slug: galileo-technologies-price-estimates
random_paper: 22
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Galileo Technologies — galileo ai rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: galileo-ai-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Galileo Technologies API Rules
  rule_count: 56
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 19
  slug: galileo-technologies-rules
scopes:
- name: Galileo Technologies Scopes
  scope_count: 0
  slug: galileo-technologies-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.67
  coverage:
    artifact_dirs: 49
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 73.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/galileo-technologies/galileo-technologies-2026-08-17T123543.png
security:
- kind: authentication
  name: Galileo Technologies Authentication
  slug: galileo-technologies-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Galileo Technologies Domain Security
  slug: galileo-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Galileo Technologies Vulnerability Disclosure
  slug: galileo-technologies-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: configure-a-log-stream-alert-with-a-generic-webhook
  slug: galileo-technologies-alert-webhook
  url: https://artifacts.apis.io/galileo-technologies/skills/galileo-technologies-alert-webhook.md
- name: create-and-validate-a-custom-llm-scorer-metric
  slug: galileo-technologies-create-scorer
  url: https://artifacts.apis.io/galileo-technologies/skills/galileo-technologies-create-scorer.md
- name: log-llm-traces-to-a-galileo-log-stream
  slug: galileo-technologies-log-traces
  url: https://artifacts.apis.io/galileo-technologies/skills/galileo-technologies-log-traces.md
- name: run-an-offline-evaluation-experiment-on-a-dataset
  slug: galileo-technologies-run-experiment
  url: https://artifacts.apis.io/galileo-technologies/skills/galileo-technologies-run-experiment.md
slug: galileo-technologies
tags:
- Company
- AI Observability
- LLM Evaluation
- Generative AI
- Agents
- Monitoring
- Machine Learning
- Guardrails
- Developer Tools
website: https://galileo.ai/
---
