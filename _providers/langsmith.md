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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 331
  human_in_the_loop: 11
  name: LangSmith Agentic Access
  operation_count: 556
  slug: langsmith-agentic-access
  summary_line: 556 operations · 331 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The access_policies API from LangSmith — 3 operation(s) for access_policies.
  name: LangSmith Access Policies API
  phrasing_intents:
  - id: getV1PlatformOrgsCurrentAccessPolicies
    intent: List access policies
    question: Which access policies apply to my organization?
  - id: postV1PlatformOrgsCurrentAccessPolicies
    intent: Create an access policy
    question: How do I create a new access policy?
  - id: postV1PlatformOrgsCurrentAccessPoliciesRolesByRoleIdAccessPolicies
    intent: Attach access policies to a role
    question: How do I give a role access to certain resources?
  - id: getV1PlatformOrgsCurrentAccessPoliciesByAccessPolicyId
    intent: Get an access policy
    question: What does a particular access policy allow?
  - id: deleteV1PlatformOrgsCurrentAccessPoliciesByAccessPolicyId
    intent: Delete an access policy
    question: How do I remove an access policy?
  phrasing_ops: 5
  slug: langsmith-access-policies-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The ace API from LangSmith — 1 operation(s) for ace.
  name: LangSmith Ace API
  phrasing_intents:
  - id: execute_api_v1_ace_execute_post
    intent: Run custom code for testing
    question: Can I run Python code in LangSmith to test a function?
  phrasing_ops: 1
  slug: langsmith-ace-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The agents API from LangSmith — 2 operation(s) for agents.
  name: LangSmith Agents API
  phrasing_intents:
  - id: getV1FleetAgents
    intent: List fleet agents
    question: Which agents are available to my user?
  - id: postV1FleetAgents
    intent: Create a fleet agent
    question: How do I create a new agent with an initial file tree?
  - id: getV1FleetAgentsByAgentID
    intent: Get a fleet agent
    question: What config and files does a specific agent have?
  - id: patchV1FleetAgentsByAgentID
    intent: Update a fleet agent
    question: How do I rename an existing agent or change its description?
  phrasing_ops: 4
  slug: langsmith-agents-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The alert_rules API from LangSmith — 3 operation(s) for alert_rules.
  name: LangSmith Alert Rules API
  phrasing_intents:
  - id: postV1PlatformAlertsBySessionId
    intent: Create an alert rule
    question: How do I create a new alert rule for a session?
  - id: postV1PlatformAlertsBySessionIdTest
    intent: Test an alert rule's actions
    question: How do I check that my alert rule's notification actions are configured correctly?
  - id: getV1PlatformAlertsBySessionIdByAlertRuleId
    intent: Get an alert rule
    question: What conditions and actions does a particular alert rule have?
  - id: deleteV1PlatformAlertsBySessionIdByAlertRuleId
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: patchV1PlatformAlertsBySessionIdByAlertRuleId
    intent: Update an alert rule
    question: How do I change the conditions or actions of an existing alert rule?
  phrasing_ops: 5
  slug: langsmith-alert-rules-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The annotation-queues API from LangSmith — 17 operation(s) for annotation-queues.
  name: LangSmith Annotation Queues API
  phrasing_intents:
  - id: get_annotation_queues_api_v1_annotation_queues_get
    intent: List annotation queues
    question: Which annotation queues exist for labeling runs?
  - id: create_annotation_queue_api_v1_annotation_queues_post
    intent: Create an annotation queue
    question: How do I create a queue for annotators to review runs?
  - id: delete_annotation_queues_api_v1_annotation_queues_delete
    intent: Delete several annotation queues
    question: Can I delete multiple annotation queues at once?
  - id: populate_annotation_queue_api_v1_annotation_queues_populate_post
    intent: Populate an annotation queue from an experiment
    question: How do I fill an annotation queue with runs from an experiment?
  - id: delete_annotation_queue_api_v1_annotation_queues__queue_id__delete
    intent: Delete one annotation queue
    question: How do I delete a single annotation queue?
  - id: update_annotation_queue_api_v1_annotation_queues__queue_id__patch
    intent: Update an annotation queue
    question: Can I change the default dataset of an existing annotation queue?
  - id: get_annotation_queue_api_v1_annotation_queues__queue_id__get
    intent: Get one annotation queue
    question: What are the settings of a specific annotation queue?
  - id: add_runs_to_annotation_queue_api_v1_annotation_queues__queue_id__runs_post
    intent: Add runs to an annotation queue
    question: How do I add runs to an annotation queue by their IDs?
  phrasing_ops: 23
  slug: langsmith-annotation-queues-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The api-key API from LangSmith — 4 operation(s) for api-key.
  name: LangSmith API Key API
  phrasing_intents:
  - id: get_api_keys_api_v1_api_key_get
    intent: List my API keys
    question: Which API keys have I generated for my account?
  - id: generate_api_key_api_v1_api_key_post
    intent: Generate an API key
    question: How do I create a new API key for my account?
  - id: delete_api_key_api_v1_api_key__api_key_id__delete
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: get_personal_access_tokens_api_v1_api_key_current_get
    intent: List personal access tokens (deprecated)
    question: Is there still a deprecated way to list my personal access tokens?
  - id: generate_personal_access_token_api_v1_api_key_current_post
    intent: Generate a personal access token (deprecated)
    question: Can I still generate a personal access token through the deprecated endpoint?
  - id: delete_personal_access_token_api_v1_api_key_current__pat_id__delete
    intent: Delete a personal access token (deprecated)
    question: Is the deprecated endpoint still able to delete a personal access token?
  phrasing_ops: 6
  slug: langsmith-api-key-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The audit-logs API from LangSmith — 1 operation(s) for audit-logs.
  name: LangSmith Audit Logs API
  phrasing_intents:
  - id: get_audit_logs_api_v1_audit_logs_get
    intent: Get audit log records for my organization
    question: Who changed my LangSmith resources and when?
  phrasing_ops: 1
  slug: langsmith-audit-logs-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The auth API from LangSmith — 7 operation(s) for auth.
  name: LangSmith Auth API
  phrasing_intents:
  - id: login_api_v1_login_post
    intent: Log in to LangSmith
    question: How do I sign in to LangSmith with an API key?
  - id: send_sso_email_confirmation_api_v1_sso_email_verification_send_post
    intent: Send an SSO email confirmation
    question: How do I send a confirmation email for a single sign-on user?
  - id: check_sso_email_verification_status_api_v1_sso_email_verification_status_post
    intent: Check an SSO user's email verification status
    question: Has a single sign-on user verified their email yet?
  - id: confirm_sso_user_email_api_v1_sso_email_verification_confirm_post
    intent: Confirm an SSO user's email
    question: How do I confirm a single sign-on user's email address?
  - id: get_sso_settings_api_v1_sso_settings__sso_login_slug__get
    intent: Get SSO settings for a login slug
    question: What SSO settings are configured for a given login slug?
  - id: lookup_sso_by_email_api_v1_sso_email_lookup_post
    intent: Look up SSO providers for an email
    question: Which single sign-on providers can a given email address use?
  - id: getAuthPublic
    intent: Get public authentication info
    question: What public authentication information is available for my workspace session?
  phrasing_ops: 7
  slug: langsmith-auth-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The aws_marketplace API from LangSmith — 1 operation(s) for aws_marketplace.
  name: LangSmith Aws Marketplace API
  phrasing_intents:
  - id: postAwsMarketplaceRegister
    intent: Register an AWS Marketplace customer
    question: How does a customer who bought my app on AWS Marketplace finish setting up their account?
  phrasing_ops: 1
  slug: langsmith-aws-marketplace-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The backfills API from LangSmith — 1 operation(s) for backfills.
  name: LangSmith Backfills API
  phrasing_intents:
  - id: postV1PlatformOpsBackfillsRestart
    intent: Restart a backfill job
    question: How do I restart a backfill that failed?
  phrasing_ops: 1
  slug: langsmith-backfills-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The beacon API from LangSmith — 1 operation(s) for beacon.
  name: LangSmith Beacon API
  phrasing_intents:
  - id: postV1BeaconUsageSnapshot
    intent: Report self-hosted usage counts
    question: How do I send daily usage counts from a self-hosted LangSmith install?
  phrasing_ops: 1
  slug: langsmith-beacon-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The bulk-exports API from LangSmith — 7 operation(s) for bulk-exports.
  name: LangSmith Bulk Exports API
  phrasing_intents:
  - id: get_bulk_exports_api_v1_bulk_exports_get
    intent: List bulk exports
    question: Which bulk exports have I scheduled?
  - id: create_bulk_export_api_v1_bulk_exports_post
    intent: Export a session to a destination
    question: How do I export a session to a storage destination?
  - id: get_bulk_export_destinations_api_v1_bulk_exports_destinations_get
    intent: List bulk export destinations
    question: Where are my bulk exports going?
  - id: create_bulk_export_destination_api_v1_bulk_exports_destinations_post
    intent: Create a bulk export destination
    question: How do I set up a new destination for bulk exports?
  - id: get_bulk_export_runs_filtered_api_v1_bulk_exports_runs_get
    intent: List runs of a scheduled export
    question: Which runs came out of a scheduled bulk export?
  - id: get_bulk_export_api_v1_bulk_exports__bulk_export_id__get
    intent: Get a bulk export
    question: How do I check the status of one bulk export?
  - id: cancel_bulk_export_api_v1_bulk_exports__bulk_export_id__patch
    intent: Cancel a bulk export
    question: How do I stop a bulk export that's still running?
  - id: get_bulk_export_destination_api_v1_bulk_exports_destinations__destination_id__get
    intent: Get a bulk export destination
    question: How do I view one bulk export destination?
  phrasing_ops: 11
  slug: langsmith-bulk-exports-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The charts API from LangSmith — 13 operation(s) for charts.
  name: LangSmith Charts API
  phrasing_intents:
  - id: clone_section_api_v1_charts_section_clone_post
    intent: Clone a dashboard section
    question: How do I duplicate a dashboard section?
  - id: read_sections_api_v1_charts_section_get
    intent: List dashboard sections
    question: Which sections are in my dashboard?
  - id: create_section_api_v1_charts_section_post
    intent: Create a dashboard section
    question: How do I add a new section to my dashboard?
  - id: read_charts_api_v1_charts_post
    intent: List charts in the tenant dashboard
    question: What charts exist in my tenant's dashboard?
  - id: read_chart_preview_api_v1_charts_preview_post
    intent: Preview a chart without saving it
    question: Can I see how a chart would look before creating it?
  - id: create_chart_api_v1_charts_create_post
    intent: Create a chart
    question: How do I create a new chart in the tenant dashboard?
  - id: read_single_chart_api_v1_charts__chart_id__post
    intent: Get a chart by ID
    question: How do I fetch one chart by its ID?
  - id: update_chart_api_v1_charts__chart_id__patch
    intent: Update a chart
    question: How do I rename or move an existing chart?
  phrasing_ops: 23
  slug: langsmith-charts-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The comments API from LangSmith — 3 operation(s) for comments.
  name: LangSmith Comments API
  phrasing_intents:
  - id: create_comment_api_v1_comments__owner___repo__post
    intent: Post a comment on a repo
    question: How do I comment on a repo?
  - id: get_comments_api_v1_comments__owner___repo__get
    intent: List comments on a repo
    question: What comments have been posted on a repo?
  - id: get_sub_comments_api_v1_comments__owner___repo___parent_comment_id__get
    intent: List replies to a comment
    question: What replies exist under a comment?
  - id: create_sub_comment_api_v1_comments__owner___repo___parent_comment_id__post
    intent: Reply to a comment
    question: How do I reply to a comment on a repo?
  - id: like_comment_api_v1_comments__owner___repo___parent_comment_id__like_post
    intent: Like a comment
    question: How do I like a comment?
  - id: unlike_comment_api_v1_comments__owner___repo___parent_comment_id__like_delete
    intent: Unlike a comment
    question: How do I remove my like from a comment?
  phrasing_ops: 6
  slug: langsmith-comments-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The commits API from LangSmith — 2 operation(s) for commits.
  name: LangSmith Commits API
  phrasing_intents:
  - id: getCommitsByOwnerByRepo
    intent: List commits in a repository
    question: How do I list every commit in a LangSmith repository?
  - id: postCommitsByOwnerByRepo
    intent: Create a commit in a repository
    question: How do I create a new commit in a LangSmith repository?
  - id: getCommitsByOwnerByRepoByCommit
    intent: Get a commit by hash, tag or latest
    question: How do I fetch the latest commit in a repository?
  phrasing_ops: 3
  slug: langsmith-commits-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The data_planes API from LangSmith — 1 operation(s) for data_planes.
  name: LangSmith Data Planes API
  phrasing_intents:
  - id: getOrgsCurrentDataPlanes
    intent: List data planes in my organization
    question: Which data planes does my organization own?
  - id: postOrgsCurrentDataPlanes
    intent: Provision a new data plane
    question: How do I provision a new data plane for my organization?
  phrasing_ops: 2
  slug: langsmith-data-planes-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The datasets API from LangSmith — 28 operation(s) for datasets.
  name: LangSmith Datasets API
  phrasing_intents:
  - id: read_datasets_api_v1_datasets_get
    intent: List datasets
    question: Which datasets do I have in LangSmith?
  - id: create_dataset_api_v1_datasets_post
    intent: Create a dataset
    question: How do I create a new dataset to store my evaluation examples?
  - id: delete_datasets_api_v1_datasets_delete
    intent: Delete multiple datasets
    question: How do I delete several datasets at once?
  - id: read_datasets_stream_api_v1_datasets_stream_get
    intent: Stream datasets as JSON patches
    question: Can I get a live stream of dataset changes as JSON patches?
  - id: read_dataset_api_v1_datasets__dataset_id__get
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: delete_dataset_api_v1_datasets__dataset_id__delete
    intent: Delete a dataset
    question: How do I delete one dataset?
  - id: update_dataset_api_v1_datasets__dataset_id__patch
    intent: Update a dataset
    question: Can I rename an existing dataset or change its description?
  - id: upload_csv_dataset_api_v1_datasets_upload_post
    intent: Create a dataset from a CSV or JSONL file
    question: How do I import a CSV file as a new dataset?
  phrasing_ops: 35
  slug: langsmith-datasets-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The directories API from LangSmith — 2 operation(s) for directories.
  name: LangSmith Directories API
  phrasing_intents:
  - id: getV1PlatformHubReposByOwnerByRepoDirectories
    intent: List the files in an agent or skill repo
    question: What files are in an agent or skill repository at a specific commit?
  - id: deleteV1PlatformHubReposByOwnerByRepoDirectories
    intent: Delete an agent or skill repository
    question: How do I delete an agent or skill repository?
  - id: postV1PlatformHubReposByOwnerByRepoDirectoriesCommits
    intent: Commit changes to an agent or skill repo
    question: How do I commit file changes to an agent or skill repository?
  phrasing_ops: 3
  slug: langsmith-directories-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The evaluators API from LangSmith — 2 operation(s) for evaluators.
  name: LangSmith Evaluators API
  phrasing_intents:
  - id: getV1PlatformEvaluators
    intent: List evaluators
    question: Which LLM and code evaluators exist in my workspace?
  - id: postV1PlatformEvaluators
    intent: Create an LLM or code evaluator
    question: How do I create a new LLM evaluator for my workspace?
  - id: deleteV1PlatformEvaluators
    intent: Delete several evaluators at once
    question: Can I delete multiple evaluators by ID in one call?
  - id: getV1PlatformEvaluatorsByEvaluatorId
    intent: Get one evaluator
    question: How do I look up a single evaluator's details by ID?
  - id: deleteV1PlatformEvaluatorsByEvaluatorId
    intent: Delete one evaluator
    question: How do I delete a single evaluator?
  - id: patchV1PlatformEvaluatorsByEvaluatorId
    intent: Update an evaluator
    question: How do I rename an existing evaluator?
  phrasing_ops: 6
  slug: langsmith-evaluators-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The examples API from LangSmith — 9 operation(s) for examples.
  name: LangSmith Examples API
  phrasing_intents:
  - id: count_examples_api_v1_examples_count_get
    intent: Count examples in a dataset
    question: How many examples are in a dataset matching a filter?
  - id: read_example_api_v1_examples__example_id__get
    intent: Get one example
    question: How do I fetch a single labeled example by its ID?
  - id: update_example_api_v1_examples__example_id__patch
    intent: Update one example
    question: How do I change the inputs or outputs of a single example?
  - id: delete_example_api_v1_examples__example_id__delete
    intent: Soft delete one example
    question: How do I remove a single example from the latest version of a dataset?
  - id: read_examples_api_v1_examples_get
    intent: List examples in a dataset
    question: Which examples are in a dataset?
  - id: create_example_api_v1_examples_post
    intent: Create an example
    question: How do I add a labeled example to a dataset?
  - id: delete_examples_api_v1_examples_delete
    intent: Soft delete several examples
    question: How do I remove multiple examples from the latest version of a dataset?
  - id: create_examples_api_v1_examples_bulk_post
    intent: Create many examples in one request
    question: Can I add a batch of labeled examples to a dataset in a single call?
  phrasing_ops: 15
  slug: langsmith-examples-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The experiment-view-overrides API from LangSmith — 2 operation(s) for experiment-view-overrides.
  name: LangSmith Experiment View Overrides API
  phrasing_intents:
  - id: getDatasetsByDatasetIdExperimentViewOverrides
    intent: List a dataset's column display overrides
    question: Which columns are hidden or colored in a dataset's experiment view?
  - id: postDatasetsByDatasetIdExperimentViewOverrides
    intent: Create a column display override for a dataset
    question: How do I make a dataset's experiment view show a column in red?
  - id: getDatasetsByDatasetIdExperimentViewOverridesById
    intent: Get one experiment view override
    question: What column settings does a specific experiment view override use?
  - id: deleteDatasetsByDatasetIdExperimentViewOverridesById
    intent: Delete an experiment view override
    question: How do I remove a column override so the view goes back to defaults?
  - id: patchDatasetsByDatasetIdExperimentViewOverridesById
    intent: Replace an experiment view override
    question: Can I replace all column settings in an experiment view override at once?
  phrasing_ops: 5
  slug: langsmith-experiment-view-overrides-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The experiments API from LangSmith — 1 operation(s) for experiments.
  name: LangSmith Experiments API
  phrasing_intents:
  - id: evaluate_experiment_adhoc_api_v1_runs_experiments__experiment_id__evaluate_post
    intent: Evaluate an experiment with a rule
    question: How do I score an existing experiment against a specific evaluator rule?
  phrasing_ops: 1
  slug: langsmith-experiments-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The features API from LangSmith — 4 operation(s) for features.
  name: LangSmith Features API
  phrasing_intents:
  - id: getV1PlatformFeatures
    intent: List feature default and disabled models
    question: Which models are disabled for each feature in my workspace?
  - id: putV1PlatformFeaturesByFeatureDefaultModel
    intent: Set a feature's default model
    question: How do I make a model the default for a feature?
  - id: deleteV1PlatformFeaturesByFeatureDefaultModel
    intent: Remove a feature's default model
    question: How do I clear the default model for a feature?
  - id: putV1PlatformFeaturesByFeatureDisabledModels
    intent: Disable a model for a feature
    question: How do I stop a feature from using a particular model?
  - id: deleteV1PlatformFeaturesByFeatureDisabledModelsByModel
    intent: Re-enable a disabled model for a feature
    question: How do I let a feature use a model again after disabling it?
  phrasing_ops: 5
  slug: langsmith-features-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The feedback API from LangSmith — 7 operation(s) for feedback.
  name: LangSmith Feedback API
  phrasing_intents:
  - id: create_feedback_formula_ep_api_v1_feedback_formulas_post
    intent: Create a feedback formula
    question: How do I define a new scoring formula for feedback?
  - id: list_feedback_formula_ep_api_v1_feedback_formulas_get
    intent: List feedback formulas
    question: Which feedback formulas are defined for a dataset?
  - id: get_feedback_formula_ep_api_v1_feedback_formulas__feedback_formula_id__get
    intent: Get a feedback formula
    question: What formula parts and aggregation does a given feedback formula use?
  - id: update_feedback_formula_ep_api_v1_feedback_formulas__feedback_formula_id__put
    intent: Update a feedback formula
    question: How do I change the formula parts of an existing feedback formula?
  - id: delete_feedback_formula_endpoint_api_v1_feedback_formulas__feedback_formula_id__delete
    intent: Delete a feedback formula
    question: How do I remove a scoring formula I no longer use?
  - id: read_feedback_api_v1_feedback__feedback_id__get
    intent: Get a feedback entry
    question: What score and comment were given in a specific feedback entry?
  - id: update_feedback_api_v1_feedback__feedback_id__patch
    intent: Update a feedback entry
    question: How do I correct a score or comment in an existing feedback entry?
  - id: delete_feedback_api_v1_feedback__feedback_id__delete
    intent: Delete a feedback entry
    question: How do I remove a single feedback entry?
  phrasing_ops: 15
  slug: langsmith-feedback-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The feedback-configs API from LangSmith — 1 operation(s) for feedback-configs.
  name: LangSmith Feedback Configs API
  phrasing_intents:
  - id: list_feedback_configs_endpoint_api_v1_feedback_configs_get
    intent: List feedback scoring configs
    question: What feedback scoring configs are set up for my projects?
  - id: create_feedback_config_endpoint_api_v1_feedback_configs_post
    intent: Create a feedback scoring config
    question: How do I add a new feedback scoring config?
  - id: update_feedback_config_endpoint_api_v1_feedback_configs_patch
    intent: Update a feedback scoring config
    question: Can I change the scoring config for an existing feedback key?
  - id: delete_feedback_config_endpoint_api_v1_feedback_configs_delete
    intent: Delete a feedback scoring config
    question: How do I remove a feedback scoring config?
  phrasing_ops: 4
  slug: langsmith-feedback-configs-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet auth API from LangSmith — 10 operation(s) for fleet auth.
  name: LangSmith fleet auth API
  phrasing_intents:
  - id: getV1FleetAuthAgentsByAgentIdConnections
    intent: List an agent's granted connection tokens
    question: Which connection tokens have been granted to a specific agent?
  - id: postV1FleetAuthAgentsByAgentIdConnections
    intent: Grant a connection token to an agent
    question: How do I let an agent use a connection token?
  - id: deleteV1FleetAuthAgentsByAgentIdConnectionsByConnectionId
    intent: Revoke one connection from an agent
    question: Can I remove a single connection from an agent without revoking the token?
  - id: getV1FleetAuthProviders
    intent: List OAuth providers in the fleet
    question: Which OAuth providers are configured for my fleet?
  - id: postV1FleetAuthProviders
    intent: Register an OAuth provider
    question: How do I add a new OAuth provider for fleet users?
  - id: postV1FleetAuthProvidersDiscover
    intent: Discover and register an OAuth provider
    question: Can I auto-discover an OAuth provider's metadata from an MCP server URL?
  - id: getV1FleetAuthProvidersByProviderId
    intent: Get one OAuth provider
    question: What configuration does a specific fleet OAuth provider have?
  - id: deleteV1FleetAuthProvidersByProviderId
    intent: Delete an OAuth provider
    question: How do I remove an OAuth provider from the fleet?
  phrasing_ops: 15
  slug: langsmith-fleet-auth-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet github-app API from LangSmith — 9 operation(s) for fleet github-app.
  name: LangSmith fleet github-app API
  phrasing_intents:
  - id: postV1PlatformFleetProvidersGithubAppAuth
    intent: Connect a GitHub account for fleet access
    question: How do I connect my GitHub account so my fleet can use it?
  - id: getV1PlatformFleetProvidersGithubAppConnection
    intent: Check my GitHub connection status
    question: Is my GitHub account connected to LangSmith?
  - id: deleteV1PlatformFleetProvidersGithubAppConnection
    intent: Disconnect my GitHub account
    question: How do I disconnect my GitHub account from LangSmith?
  - id: patchV1PlatformFleetProvidersGithubAppConnection
    intent: Change my GitHub connection actor
    question: Can I switch which GitHub actor my fleet connection uses?
  - id: postV1PlatformFleetProvidersGithubAppInstall
    intent: Get a link to install the fleet GitHub App
    question: How do I install the GitHub App for my organization?
  - id: getV1PlatformFleetProvidersGithubAppInstallations
    intent: List my fleet GitHub App installations
    question: Which GitHub App installations are linked to my fleet?
  - id: postV1PlatformFleetProvidersGithubAppInstallationsRefresh
    intent: Refresh my fleet GitHub App installations
    question: How do I sync my fleet installations with GitHub?
  - id: deleteV1PlatformFleetProvidersGithubAppInstallationsById
    intent: Uninstall a fleet GitHub App installation
    question: How do I remove a fleet GitHub App installation?
  phrasing_ops: 11
  slug: langsmith-fleet-github-app-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet integrations API from LangSmith — 3 operation(s) for fleet integrations.
  name: LangSmith fleet integrations API
  phrasing_intents:
  - id: getV1FleetIntegrations
    intent: List fleet integrations
    question: Which integrations are available to my workspace?
  - id: postV1FleetIntegrations
    intent: Register a custom fleet integration
    question: How do I register a custom integration for my fleet?
  - id: getV1FleetIntegrationsById
    intent: Get a fleet integration
    question: What are the details of one fleet integration?
  - id: deleteV1FleetIntegrationsById
    intent: Delete a custom fleet integration
    question: How do I remove a custom integration from my fleet?
  - id: patchV1FleetIntegrationsById
    intent: Update a custom fleet integration
    question: Can I rename or disable a custom fleet integration?
  - id: putV1FleetIntegrationsByIdAuthMethods
    intent: Replace a fleet integration's auth methods
    question: How do I change which authentication methods a fleet integration supports?
  phrasing_ops: 6
  slug: langsmith-fleet-integrations-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet mcp API from LangSmith — 7 operation(s) for fleet mcp.
  name: LangSmith fleet mcp API
  phrasing_intents:
  - id: getV1FleetMcpServers
    intent: List MCP servers in the fleet workspace
    question: Which MCP servers are registered in my fleet workspace?
  - id: postV1FleetMcpServers
    intent: Register an MCP server in the fleet workspace
    question: How do I register a new MCP server for my fleet workspace?
  - id: getV1FleetMcpServersByMcpServerId
    intent: Get an MCP server in the fleet workspace
    question: What URL and auth type does a fleet MCP server use?
  - id: deleteV1FleetMcpServersByMcpServerId
    intent: Delete an MCP server from the fleet workspace
    question: How do I remove an MCP server from my fleet workspace?
  - id: patchV1FleetMcpServersByMcpServerId
    intent: Update an MCP server in the fleet workspace
    question: Can I change the URL of an existing fleet MCP server?
  - id: postV1FleetMcpServersByMcpServerIdOauthProvider
    intent: Register a per-user OAuth provider for a fleet MCP server
    question: How do I register a per-user OAuth provider against a fleet MCP server?
  - id: getV1FleetMcpTools
    intent: List tools from a fleet MCP server
    question: What tools does a fleet MCP server expose?
  - id: getV1PlatformFleetMcpServers
    intent: List MCP servers in the platform fleet
    question: Which MCP servers are visible in the platform fleet?
  phrasing_ops: 13
  slug: langsmith-fleet-mcp-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet threads API from LangSmith — 5 operation(s) for fleet threads.
  name: LangSmith fleet threads API
  phrasing_intents:
  - id: postV1FleetThreads
    intent: Create a fleet thread
    question: How do I create a thread for fleet runs?
  - id: postV1FleetThreadsSearch
    intent: Search fleet threads
    question: Can I search fleet threads by name?
  - id: getV1FleetThreadsByThreadID
    intent: Get a fleet thread
    question: What is the status of a fleet thread?
  - id: postV1FleetThreadsByThreadIDResolveInterrupt
    intent: Resume an interrupted fleet thread
    question: How do I continue a fleet thread that paused for human input?
  - id: postV1FleetThreadsByThreadIDRuns
    intent: Start a run on a fleet thread
    question: How do I start a run on a fleet thread?
  phrasing_ops: 5
  slug: langsmith-fleet-threads-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet usage API from LangSmith — 4 operation(s) for fleet usage.
  name: LangSmith fleet usage API
  phrasing_intents:
  - id: getV1PlatformFleetUsageAgents
    intent: List fleet agents by cost
    question: Which agents in my fleet cost the most over a time window?
  - id: getV1PlatformFleetUsageModels
    intent: List fleet models by cost and runs
    question: Which models in my fleet had the most runs and cost over a period?
  - id: getV1PlatformFleetUsageTools
    intent: List fleet tools by runs and latency
    question: Which tools in my fleet had the most runs and highest latency?
  - id: getV1PlatformFleetUsageUsers
    intent: List fleet users by cost
    question: Which users in my fleet cost the most over a time window?
  phrasing_ops: 4
  slug: langsmith-fleet-usage-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The fleet_webhooks API from LangSmith — 1 operation(s) for fleet_webhooks.
  name: LangSmith Fleet Webhooks API
  phrasing_intents:
  - id: postV1PlatformFleetWebhooksByWebhookIdRun
    intent: Send a payload to a fleet webhook
    question: How do I trigger a fleet webhook and capture its upstream response?
  phrasing_ops: 1
  slug: langsmith-fleet-webhooks-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The gateway API from LangSmith — 4 operation(s) for gateway.
  name: LangSmith Gateway API
  phrasing_intents:
  - id: postAnthropicV1Messages
    intent: Send a message to Anthropic through the gateway
    question: How do I send a prompt to Claude through the LLM gateway?
  - id: postGeminiV1betaModelsByModel
    intent: Call Google Gemini through the gateway
    question: How do I call Gemini through the LLM gateway?
  - id: postOpenaiV1ChatCompletions
    intent: Send chat completions to OpenAI through the gateway
    question: How do I send chat messages to OpenAI through the gateway?
  - id: postOpenaiV1Responses
    intent: Send OpenAI Responses requests through the gateway
    question: How do I send an OpenAI Responses API request through the gateway?
  phrasing_ops: 4
  slug: langsmith-gateway-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The gateway-policies API from LangSmith — 2 operation(s) for gateway-policies.
  name: LangSmith Gateway Policies API
  phrasing_intents:
  - id: getV1PlatformGatewayPolicies
    intent: List gateway spend policies
    question: Which spend-cap policies are in my organization?
  - id: postV1PlatformGatewayPolicies
    intent: Create a gateway policy
    question: How do I cap spend for certain users through the LLM Gateway?
  - id: getV1PlatformGatewayPoliciesById
    intent: Get a gateway policy
    question: What are the settings of one gateway policy?
  - id: deleteV1PlatformGatewayPoliciesById
    intent: Delete a gateway policy
    question: How do I remove a spend-cap policy?
  - id: patchV1PlatformGatewayPoliciesById
    intent: Update a gateway policy
    question: Can I change the priority of an existing gateway policy?
  phrasing_ops: 5
  slug: langsmith-gateway-policies-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The hub_environments API from LangSmith — 2 operation(s) for hub_environments.
  name: LangSmith Hub Environments API
  phrasing_intents:
  - id: getApiV1HubEnvironments
    intent: Get the hub environments model
    question: What environments are configured for my tenant's hub?
  - id: postApiV1HubEnvironments
    intent: Create the hub environments model
    question: How do I set up the hub environments model for my tenant?
  - id: deleteApiV1HubEnvironmentsById
    intent: Delete the hub environments model
    question: How do I remove my tenant's hub environments model?
  - id: patchApiV1HubEnvironmentsById
    intent: Replace the hub environments array
    question: How do I update the environments list on an existing hub model?
  phrasing_ops: 4
  slug: langsmith-hub-environments-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The info API from LangSmith — 2 operation(s) for info.
  name: LangSmith Info API
  phrasing_intents:
  - id: get_server_info_api_v1_info_get
    intent: Get information about the LangSmith deployment
    question: Which version and build is my LangSmith deployment on?
  - id: get_health_info_api_v1_info_health_get
    intent: Check the health of the LangSmith deployment
    question: Is the LangSmith deployment healthy right now?
  phrasing_ops: 2
  slug: langsmith-info-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The integrations API from LangSmith — 1 operation(s) for integrations.
  name: LangSmith Integrations API
  phrasing_intents:
  - id: getV1AgentBuilderIntegrations
    intent: Get Agent Builder integration settings
    question: Which integrations are enabled by default for Agent Builder?
  - id: putV1AgentBuilderIntegrations
    intent: Update Agent Builder integration settings
    question: How do I change which integrations Agent Builder uses by default?
  phrasing_ops: 2
  slug: langsmith-integrations-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The likes API from LangSmith — 1 operation(s) for likes.
  name: LangSmith Likes API
  phrasing_intents:
  - id: like_repo_api_v1_likes__owner___repo__post
    intent: Like a repository
    question: How do I like a repo on LangSmith?
  phrasing_ops: 1
  slug: langsmith-likes-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The mcp API from LangSmith — 2 operation(s) for mcp.
  name: LangSmith MCP API
  phrasing_intents:
  - id: get_tools_api_v1_mcp_tools_get
    intent: Get MCP tools for a server
    question: How do I fetch the MCP tools for a remote server URL?
  - id: invalidate_tools_cache_api_v1_mcp_tools_delete
    intent: Invalidate MCP tools cache
    question: What should I call when a tool call fails with a stale-tools error?
  - id: proxy_get_api_v1_mcp_proxy_get
    intent: Proxy a GET request to an MCP server
    question: How do I fetch an MCP resource through the proxy?
  - id: proxy_api_v1_mcp_proxy_post
    intent: Proxy a request to an MCP server
    question: How do I send a POST body to an MCP server through the proxy?
  phrasing_ops: 4
  slug: langsmith-mcp-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The mcp_vendors API from LangSmith — 6 operation(s) for mcp_vendors.
  name: LangSmith MCP Vendors API
  phrasing_intents:
  - id: getV1PlatformMcpVendors
    intent: List MCP vendors
    question: Which MCP vendors are available to connect to?
  - id: getV1PlatformMcpVendorsByVendorSlug
    intent: Get an MCP vendor's metadata
    question: What is the current configuration of an MCP vendor?
  - id: getV1PlatformMcpVendorsByVendorSlugAccount
    intent: Resolve an MCP vendor's OAuth account
    question: How do I get the account info for an MCP vendor I connected?
  - id: getV1PlatformMcpVendorsByVendorSlugMcpServers
    intent: List an MCP vendor's gateways
    question: Which MCP gateways does a vendor provide for my project?
  - id: getV1PlatformMcpVendorsByVendorSlugSettings
    intent: Get an MCP vendor's settings
    question: What settings are configured for an MCP vendor?
  - id: putV1PlatformMcpVendorsByVendorSlugSettings
    intent: Replace an MCP vendor's settings
    question: How do I overwrite all settings for an MCP vendor?
  - id: postV1PlatformMcpVendorsByVendorSlugSettings
    intent: Create an MCP vendor's settings
    question: How do I initialize settings for an MCP vendor for the first time?
  - id: deleteV1PlatformMcpVendorsByVendorSlugSettings
    intent: Delete an MCP vendor's settings
    question: How do I remove the settings from an MCP vendor?
  phrasing_ops: 9
  slug: langsmith-mcp-vendors-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The me API from LangSmith — 4 operation(s) for me.
  name: LangSmith Me API
  phrasing_intents:
  - id: get_onboarding_state_api_v1_me_onboarding_state_get
    intent: Get my onboarding state
    question: Which onboarding steps have I completed?
  - id: create_onboarding_state_api_v1_me_onboarding_state_post
    intent: Initialize my onboarding state
    question: How do I start the onboarding process?
  - id: update_onboarding_state_field_api_v1_me_onboarding_state__field__put
    intent: Mark an onboarding step as done
    question: How do I mark the tracing tutorial as completed?
  - id: get_ls_user_id_api_v1_me_ls_user_id_get
    intent: Get my LangSmith user ID
    question: What is my LangSmith user ID?
  - id: getMeProvidersByProviderType
    intent: Get my connected account ID for a provider
    question: What GitHub user ID is connected to my account?
  phrasing_ops: 5
  slug: langsmith-me-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The metrics API from LangSmith — 1 operation(s) for metrics.
  name: LangSmith Metrics API
  phrasing_intents:
  - id: get_queue_metrics_api_v1_metrics_queue__queue_name__get
    intent: Get cached queue counts for a queue
    question: How many items are in a queue right now?
  phrasing_ops: 1
  slug: langsmith-metrics-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The model-price-map API from LangSmith — 2 operation(s) for model-price-map.
  name: LangSmith Model Price Map API
  phrasing_intents:
  - id: read_model_price_map_api_v1_model_price_map_get
    intent: List model price mappings
    question: Which models have custom prompt and completion prices set?
  - id: create_new_model_price_api_v1_model_price_map_post
    intent: Add a model price mapping
    question: How do I set a custom price for a model path like gpt-4?
  - id: update_model_price_api_v1_model_price_map__id__put
    intent: Update a model price mapping
    question: Can I change the prompt cost of an existing model price mapping?
  - id: delete_model_price_api_v1_model_price_map__id__delete
    intent: Delete a model price mapping
    question: How do I remove a model price mapping?
  phrasing_ops: 4
  slug: langsmith-model-price-map-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The nps API from LangSmith — 1 operation(s) for nps.
  name: LangSmith Nps API
  phrasing_intents:
  - id: postV1PlatformNpsResponse
    intent: Submit a product satisfaction score
    question: How do I send a Net Promoter Score as a user?
  phrasing_ops: 1
  slug: langsmith-nps-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The Ok API from LangSmith — 1 operation(s) for ok.
  name: LangSmith Ok API
  phrasing_intents:
  - id: ok_api_v1_ok_get
    intent: Check that the API is reachable
    question: Is the LangSmith API up and responding?
  phrasing_ops: 1
  slug: langsmith-ok-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The optimization-jobs API from LangSmith — 4 operation(s) for optimization-jobs.
  name: LangSmith Optimization Jobs API
  phrasing_intents:
  - id: list_jobs_api_v1_repos__owner___repo__optimization_jobs_get
    intent: List prompt optimization jobs
    question: Which prompt optimization jobs have run in my repo?
  - id: create_job_api_v1_repos__owner___repo__optimization_jobs_post
    intent: Create a prompt optimization job
    question: How do I start a prompt optimization job in a repo?
  - id: get_job_api_v1_repos__owner___repo__optimization_jobs__job_id__get
    intent: Get a prompt optimization job
    question: What is the status of one optimization job?
  - id: update_job_api_v1_repos__owner___repo__optimization_jobs__job_id__patch
    intent: Update a prompt optimization job
    question: Can I change the status of an optimization job?
  - id: delete_job_api_v1_repos__owner___repo__optimization_jobs__job_id__delete
    intent: Delete a prompt optimization job
    question: How do I cancel and delete an optimization job?
  - id: list_job_logs_api_v1_repos__owner___repo__optimization_jobs__job_id__logs_get
    intent: List logs for an optimization job
    question: What logs were generated by an optimization job?
  - id: create_log_api_v1_repos__owner___repo__optimization_jobs__job_id__logs_post
    intent: Add a log to an optimization job
    question: How do I record a log entry on an optimization job?
  - id: get_log_api_v1_repos__owner___repo__optimization_jobs__job_id__logs__log_id__get
    intent: Get one optimization job log
    question: What does a single log entry on an optimization job say?
  phrasing_ops: 9
  slug: langsmith-optimization-jobs-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The Organizations API from LangSmith — 1 operation(s) for organizations.
  name: LangSmith Organizations API
  phrasing_intents:
  - id: getV1PlatformOrgsCurrentInfo
    intent: Get the current organization's info
    question: Which organization is my API key currently scoped to?
  phrasing_ops: 1
  slug: langsmith-organizations-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The orgs API from LangSmith — 39 operation(s) for orgs.
  name: LangSmith Orgs API
  phrasing_intents:
  - id: list_ttl_settings_api_v1_orgs_ttl_settings_get
    intent: List trace retention settings
    question: What trace retention settings are configured for my organization?
  - id: upsert_ttl_settings_api_v1_orgs_ttl_settings_put
    intent: Set trace retention settings
    question: How do I change how long traces are kept in my organization?
  - id: list_organizations_api_v1_orgs_get
    intent: List organizations I can see
    question: Which organizations can I access with my API key?
  - id: create_organization_api_v1_orgs_post
    intent: Create an organization
    question: How do I create a new organization for my team?
  - id: create_customers_and_get_stripe_setup_intent_api_v1_orgs_current_setup_post
    intent: Create billing customers and get a Stripe setup intent
    question: How do I set up billing for my organization with Stripe?
  - id: get_organization_info_api_v1_orgs_current_get
    intent: Get my organization's details
    question: What are the details of the organization I'm signed in to?
  - id: get_current_organization_info_api_v1_orgs_current_info_get
    intent: Get my organization's info
    question: What is the display name and security contact of my organization?
  - id: update_current_organization_info_api_v1_orgs_current_info_patch
    intent: Update my organization's info
    question: How do I change my organization's display name or security contact?
  phrasing_ops: 51
  slug: langsmith-orgs-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The ownerships API from LangSmith — 1 operation(s) for ownerships.
  name: LangSmith Ownerships API
  phrasing_intents:
  - id: list_repo_owners_api_v1_repos__owner___repo__owners_get
    intent: List owners of a repo
    question: Who owns a given repo?
  - id: add_repo_owner_api_v1_repos__owner___repo__owners_post
    intent: Add an owner to a repo
    question: How do I add someone as an owner of a repo?
  - id: remove_repo_owner_api_v1_repos__owner___repo__owners_delete
    intent: Remove an owner from a repo
    question: How do I take away someone's ownership of a repo?
  phrasing_ops: 3
  slug: langsmith-ownerships-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The playground-settings API from LangSmith — 2 operation(s) for playground-settings.
  name: LangSmith Playground Settings API
  phrasing_intents:
  - id: list_playground_settings_api_v1_playground_settings_get
    intent: List playground settings
    question: What playground settings are configured for my tenant?
  - id: create_playground_settings_api_v1_playground_settings_post
    intent: Create a playground settings record
    question: How do I create a new playground settings record?
  - id: get_playground_settings_api_v1_playground_settings__playground_settings_id__get
    intent: Get a playground settings record
    question: How do I fetch one playground settings record by ID?
  - id: update_playground_settings_api_v1_playground_settings__playground_settings_id__patch
    intent: Update a playground settings record
    question: How do I change the settings of an existing playground settings record?
  - id: delete_playground_settings_api_v1_playground_settings__playground_settings_id__delete
    intent: Delete a playground settings record
    question: How do I delete a playground settings record?
  phrasing_ops: 5
  slug: langsmith-playground-settings-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The prompt-webhooks API from LangSmith — 3 operation(s) for prompt-webhooks.
  name: LangSmith Prompt Webhooks API
  phrasing_intents:
  - id: list_prompt_webhooks_api_v1_prompt_webhooks_get
    intent: List prompt webhooks
    question: Which webhooks are set up to receive prompt events?
  - id: create_prompt_webhook_api_v1_prompt_webhooks_post
    intent: Create a prompt webhook
    question: How do I send prompt events to my own endpoint?
  - id: get_prompt_webhook_api_v1_prompt_webhooks__webhook_id__get
    intent: Get a prompt webhook
    question: What URL and triggers does a specific prompt webhook use?
  - id: update_prompt_webhook_api_v1_prompt_webhooks__webhook_id__patch
    intent: Update a prompt webhook
    question: Can I change the URL a prompt webhook sends to?
  - id: delete_prompt_webhook_api_v1_prompt_webhooks__webhook_id__delete
    intent: Delete a prompt webhook
    question: How do I stop a prompt webhook from firing?
  - id: test_prompt_webhook_api_v1_prompt_webhooks_test_post
    intent: Test a prompt webhook
    question: Can I send a test payload to a prompt webhook before saving it?
  phrasing_ops: 6
  slug: langsmith-prompt-webhooks-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The prompts API from LangSmith — 2 operation(s) for prompts.
  name: LangSmith Prompts API
  phrasing_intents:
  - id: invoke_prompt_api_v1_prompts_invoke_prompt_post
    intent: Invoke a prompt template
    question: How do I send a message to a prompt template and get the rendered output?
  - id: prompt_canvas_api_v1_prompts_canvas_post
    intent: Create a prompt canvas
    question: Can I generate a prompt canvas with a highlighted section and a reading level?
  phrasing_ops: 2
  slug: langsmith-prompts-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The public API from LangSmith — 20 operation(s) for public.
  name: LangSmith Public API
  phrasing_intents:
  - id: get_shared_run_api_v1_public__share_token__run_get
    intent: Get a shared run by its share token
    question: How do I fetch the run behind a share link?
  - id: get_shared_run_by_id_api_v1_public__share_token__run__id__get
    intent: Get one run from a shared run list
    question: Can I fetch a single run inside a shared run list by its ID?
  - id: query_shared_runs_api_v1_public__share_token__runs_query_post
    intent: Query runs in a shared run list
    question: How do I find runs in a shared run list by ID?
  - id: read_shared_feedbacks_api_v1_public__share_token__feedbacks_get
    intent: List feedback on a shared run list
    question: How do I see the feedback left on a shared run list?
  - id: read_shared_dataset_api_v1_public__share_token__datasets_get
    intent: List a shared dataset
    question: How do I list the examples in a shared dataset?
  - id: count_shared_examples_api_v1_public__share_token__examples_count_get
    intent: Count examples in a shared dataset
    question: How many examples are in a shared dataset?
  - id: read_shared_examples_api_v1_public__share_token__examples_get
    intent: Read samples from a shared examples link
    question: Can I pull specific examples out of a shared examples link?
  - id: read_shared_dataset_tracer_sessions_api_v1_public__share_token__datasets_sessions_get
    intent: List projects run on a shared dataset
    question: Which projects ran on a shared dataset?
  phrasing_ops: 20
  slug: langsmith-public-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The repos API from LangSmith — 5 operation(s) for repos.
  name: LangSmith Repos API
  phrasing_intents:
  - id: list_repos_api_v1_repos_get
    intent: List repositories
    question: Which repositories exist in my LangSmith tenant?
  - id: create_repo_api_v1_repos_post
    intent: Create a repository
    question: How do I create a new repository?
  - id: delete_repos_api_v1_repos_delete
    intent: Delete several repositories
    question: How do I delete multiple repositories at once?
  - id: get_repo_api_v1_repos__owner___repo__get
    intent: Get a repository
    question: How do I view one repository's details?
  - id: update_repo_api_v1_repos__owner___repo__patch
    intent: Update a repository
    question: How do I change a repository's description or tags?
  - id: delete_repo_api_v1_repos__owner___repo__delete
    intent: Delete a repository
    question: How do I delete one repository?
  - id: fork_repo_api_v1_repos__owner___repo__fork_post
    intent: Fork a repository
    question: How do I fork an existing repository?
  - id: list_repo_tags_api_v1_repos_tags_get
    intent: List repository tags
    question: What tags are used across my repositories?
  phrasing_ops: 9
  slug: langsmith-repos-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The run API from LangSmith — 19 operation(s) for run.
  name: LangSmith Run API
  phrasing_intents:
  - id: list_rules_api_v1_runs_rules_get
    intent: List run rules
    question: Which rules are set up to score my model runs?
  - id: create_rule_api_v1_runs_rules_post
    intent: Create a run rule
    question: How do I create a rule that scores every run in a dataset?
  - id: validate_rule_api_v1_runs_rules_validate_post
    intent: Test a run rule on sample data
    question: Can I test a rule on sample inputs before saving it?
  - id: update_rule_api_v1_runs_rules__rule_id__patch
    intent: Update a run rule
    question: How do I change the sampling rate of an existing run rule?
  - id: delete_rule_api_v1_runs_rules__rule_id__delete
    intent: Delete a run rule
    question: How do I delete a run rule?
  - id: thread_preview_api_v1_runs_threads__thread_id__get
    intent: Preview a thread
    question: Can I see a preview of a thread's runs before loading them?
  - id: list_rule_logs_api_v1_runs_rules__rule_id__logs_get
    intent: List run rule logs (v1)
    question: Where can I see the v1 logs for a run rule?
  - id: list_rule_logs_v2_api_v1_runs_rules__rule_id__logs_v2_get
    intent: List run rule logs (v2)
    question: Which v2 endpoint returns run rule logs with cursor pagination?
  phrasing_ops: 24
  slug: langsmith-run-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The runs API from LangSmith — 7 operation(s) for runs.
  name: LangSmith Runs API
  phrasing_intents:
  - id: postRuns
    intent: Queue a single run for ingestion
    question: How do I queue one trace run for ingestion?
  - id: postRunsBatch
    intent: Ingest runs in a JSON batch
    question: Can I send many runs as one JSON payload?
  - id: postRunsMultipart
    intent: Ingest runs, feedback and attachments in one upload
    question: How do I send runs, feedback and files to LangSmith in a single multipart request?
  - id: patchRunsByRunId
    intent: Update a run
    question: Can I update a run's status or error after it finishes?
  - id: postV2RunsQuery
    intent: Query runs with a natural-language filter
    question: Can I find runs using plain English instead of a filter expression?
  - id: getV2RunsByRunId
    intent: Get a single run by ID
    question: How do I fetch one run by its ID?
  - id: getV2TracesByTraceIdRuns
    intent: List runs in a trace
    question: What runs happened in a trace between two times?
  phrasing_ops: 7
  slug: langsmith-runs-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The sandboxes API from LangSmith — 12 operation(s) for sandboxes.
  name: LangSmith Sandboxes API
  slug: langsmith-sandboxes-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The sandboxes-internal API from LangSmith — 1 operation(s) for sandboxes-internal.
  name: LangSmith Sandboxes Internal API
  slug: langsmith-sandboxes-internal-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The SCIM Tokens API from LangSmith — 2 operation(s) for scim tokens.
  name: LangSmith SCIM Tokens API
  phrasing_intents:
  - id: getV1PlatformOrgsCurrentScimTokens
    intent: List SCIM bearer tokens
    question: Which SCIM bearer tokens exist for my organization?
  - id: postV1PlatformOrgsCurrentScimTokens
    intent: Create a SCIM bearer token
    question: How do I generate a new SCIM bearer token for provisioning?
  - id: getV1PlatformOrgsCurrentScimTokensByScimTokenId
    intent: Get a SCIM bearer token
    question: Can I look up one SCIM bearer token by ID?
  - id: deleteV1PlatformOrgsCurrentScimTokensByScimTokenId
    intent: Delete a SCIM bearer token
    question: How do I revoke a SCIM bearer token?
  - id: patchV1PlatformOrgsCurrentScimTokensByScimTokenId
    intent: Update a SCIM bearer token's description
    question: Can I rename a SCIM bearer token?
  phrasing_ops: 5
  slug: langsmith-scim-tokens-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The service-accounts API from LangSmith — 2 operation(s) for service-accounts.
  name: LangSmith Service Accounts API
  phrasing_intents:
  - id: get_service_accounts_api_v1_service_accounts_get
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: create_service_account_api_v1_service_accounts_post
    intent: Create a service account
    question: How do I create a service account for a bot or CI pipeline?
  - id: delete_service_account_api_v1_service_accounts__service_account_id__delete
    intent: Delete a service account
    question: How do I revoke a service account's access?
  phrasing_ops: 3
  slug: langsmith-service-accounts-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The sessions API from LangSmith — 1 operation(s) for sessions.
  name: LangSmith Sessions API
  phrasing_intents:
  - id: getV1PlatformSessionsBySessionIDAgentVersions
    intent: List agent versions seen in a project
    question: Which agent versions have been seen in a tracing project?
  phrasing_ops: 1
  slug: langsmith-sessions-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The settings API from LangSmith — 2 operation(s) for settings.
  name: LangSmith Settings API
  phrasing_intents:
  - id: get_settings_api_v1_settings_get
    intent: Get my tenant settings
    question: What settings are configured for my LangSmith tenant?
  - id: set_tenant_handle_api_v1_settings_handle_post
    intent: Set my tenant handle
    question: How do I change my tenant handle?
  phrasing_ops: 2
  slug: langsmith-settings-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The skills API from LangSmith — 2 operation(s) for skills.
  name: LangSmith Skills API
  phrasing_intents:
  - id: getV1FleetSkills
    intent: List fleet skills
    question: Which skills are available in my workspace?
  - id: postV1FleetSkills
    intent: Create a fleet skill
    question: How do I create a new skill from a file tree?
  - id: getV1FleetSkillsBySkillID
    intent: Get a fleet skill
    question: What files does a particular skill contain?
  - id: putV1FleetSkillsBySkillID
    intent: Replace a fleet skill's files
    question: How do I overwrite all files in an existing skill?
  - id: deleteV1FleetSkillsBySkillID
    intent: Delete a fleet skill
    question: How do I delete a skill and all its files?
  phrasing_ops: 5
  slug: langsmith-skills-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The tag-transitions API from LangSmith — 1 operation(s) for tag-transitions.
  name: LangSmith Tag Transitions API
  phrasing_intents:
  - id: getReposByOwnerByRepoTagsByTagNameHistory
    intent: Get a tag's transition history
    question: Who changed a tag and when in my repository?
  phrasing_ops: 1
  slug: langsmith-tag-transitions-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The tags API from LangSmith — 2 operation(s) for tags.
  name: LangSmith Tags API
  phrasing_intents:
  - id: get_tags_api_v1_repos__owner___repo__tags_get
    intent: List tags on a repo
    question: Which tags exist on a repository?
  - id: create_tag_api_v1_repos__owner___repo__tags_post
    intent: Create a tag on a repo
    question: How do I create a new tag on a repository?
  - id: get_tag_api_v1_repos__owner___repo__tags__tag_name__get
    intent: Get a tag on a repo
    question: What commit does a particular tag point at?
  - id: update_tag_api_v1_repos__owner___repo__tags__tag_name__patch
    intent: Move a tag to another commit
    question: How do I move an existing tag to a different commit?
  - id: delete_tag_api_v1_repos__owner___repo__tags__tag_name__delete
    intent: Delete a tag from a repo
    question: How do I delete a tag from a repository?
  phrasing_ops: 5
  slug: langsmith-tags-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The tenant API from LangSmith — 1 operation(s) for tenant.
  name: LangSmith Tenant API
  phrasing_intents:
  - id: list_tenants_api_v1_tenants_get
    intent: List organizations and workspaces
    question: Which organizations and workspaces can I see?
  - id: create_tenant_api_v1_tenants_post
    intent: Create an organization and workspace
    question: How do I create a new organization and workspace?
  phrasing_ops: 2
  slug: langsmith-tenant-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The threads API from LangSmith — 2 operation(s) for threads.
  name: LangSmith Threads API
  phrasing_intents:
  - id: postV2ThreadsQuery
    intent: Query tracing threads in a project
    question: How do I find the tracing threads in a project that started within a time range?
  - id: getV2ThreadsByThreadIdTraces
    intent: List the traces in a thread
    question: What traces make up a specific tracing thread?
  phrasing_ops: 2
  slug: langsmith-threads-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The tools API from LangSmith — 3 operation(s) for tools.
  name: LangSmith Tools API
  phrasing_intents:
  - id: getV1PlatformTools
    intent: List tools in the workspace
    question: Which tools are available in my LangSmith workspace?
  - id: postV1PlatformTools
    intent: Create a tool
    question: How do I add a new tool to my workspace?
  - id: getV1PlatformToolsIdById
    intent: Get a tool by UUID
    question: How do I look up a tool when I only have its UUID?
  - id: deleteV1PlatformToolsIdById
    intent: Delete a tool by UUID
    question: How do I delete a tool when I only have its UUID?
  - id: patchV1PlatformToolsIdById
    intent: Update a tool by UUID
    question: How do I rename or change a tool's parameters using its UUID?
  - id: getV1PlatformToolsByHandle
    intent: Get a tool by handle
    question: What does a tool registered under a particular handle return?
  - id: deleteV1PlatformToolsByHandle
    intent: Delete a tool by handle
    question: How do I delete a tool when I only know its handle?
  - id: patchV1PlatformToolsByHandle
    intent: Update a tool's handle
    question: Can I rename an existing tool by its handle?
  phrasing_ops: 8
  slug: langsmith-tools-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The tracer-sessions API from LangSmith — 14 operation(s) for tracer-sessions.
  name: LangSmith Tracer Sessions API
  phrasing_intents:
  - id: get_tracing_project_prebuilt_dashboard_api_v1_sessions__session_id__dashboard_post
    intent: Get a session's prebuilt dashboard
    question: Can I see a prebuilt dashboard for a tracing session?
  - id: read_tracer_session_api_v1_sessions__session_id__get
    intent: Get a tracing session
    question: How do I look up one tracing session by ID?
  - id: update_tracer_session_api_v1_sessions__session_id__patch
    intent: Update a tracing session
    question: Can I rename a tracing session or change its description?
  - id: delete_tracer_session_api_v1_sessions__session_id__delete
    intent: Delete a tracing session
    question: How do I delete one tracing session?
  - id: read_tracer_sessions_api_v1_sessions_get
    intent: List tracing sessions
    question: Which tracing sessions exist in my project?
  - id: create_tracer_session_api_v1_sessions_post
    intent: Create a tracing session
    question: How do I create a new tracing session?
  - id: delete_tracer_sessions_api_v1_sessions_delete
    intent: Delete several tracing sessions
    question: Can I delete multiple tracing sessions at once?
  - id: read_tracer_sessions_runs_metadata_api_v1_sessions__session_id__metadata_get
    intent: Get top metadata values for a session
    question: What are the most common values for metadata keys in a session?
  phrasing_ops: 26
  slug: langsmith-tracer-sessions-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The TTL Settings API from LangSmith — 2 operation(s) for ttl settings.
  name: LangSmith TTL Settings API
  phrasing_intents:
  - id: getWorkspacesCurrentTtlSettings
    intent: Get the workspace's long-lived trace TTL
    question: How long do long-lived traces stay in my workspace?
  - id: putWorkspacesCurrentTtlSettings
    intent: Update the workspace's long-lived trace TTL
    question: How do I change how long long-lived traces are kept in my workspace?
  - id: list_ttl_settings_api_v1_ttl_settings_get
    intent: List TTL settings for a tenant
    question: Which TTL settings are configured for a given tenant?
  - id: upsert_ttl_settings_api_v1_ttl_settings_put
    intent: Set a tenant's default trace tier
    question: How do I set the default trace tier for a tenant?
  phrasing_ops: 4
  slug: langsmith-ttl-settings-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The usage-limits API from LangSmith — 3 operation(s) for usage-limits.
  name: LangSmith Usage Limits API
  phrasing_intents:
  - id: list_usage_limits_api_v1_usage_limits_get
    intent: List a tenant's usage limits
    question: What usage limits are configured for my tenant?
  - id: upsert_usage_limit_api_v1_usage_limits_put
    intent: Set a tenant usage limit
    question: How do I cap how much my tenant can spend on LangSmith?
  - id: list_org_usage_limits_api_v1_usage_limits_org_get
    intent: List an organization's usage limits
    question: What usage limits apply to my organization?
  - id: delete_usage_limit_api_v1_usage_limits__usage_limit_id__delete
    intent: Delete a usage limit
    question: How do I remove a usage limit I no longer need?
  phrasing_ops: 4
  slug: langsmith-usage-limits-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The workspaces API from LangSmith — 25 operation(s) for workspaces.
  name: LangSmith Workspaces API
  phrasing_intents:
  - id: create_workspace_api_v1_workspaces_post
    intent: Create a new workspace
    question: How do I create a new workspace?
  - id: list_workspaces_api_v1_workspaces_get
    intent: List workspaces in the current organization
    question: Which workspaces can I see in my current organization?
  - id: patch_workspace_api_v1_workspaces__workspace_id__patch
    intent: Rename a workspace
    question: How do I rename an existing workspace?
  - id: delete_workspace_api_v1_workspaces__workspace_id__delete
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: get_current_workspace_stats_api_v1_workspaces_current_stats_get
    intent: Get usage stats for my workspace
    question: What are my workspace's usage stats?
  - id: get_current_workspace_usage_limits_info_api_v1_workspaces_current_usage_limits_get
    intent: Get my workspace's usage limits
    question: What are my workspace's usage limits?
  - id: get_shared_tokens_api_v1_workspaces_current_shared_get
    intent: List shared entities and tokens
    question: Which entities have I shared and what tokens do they carry?
  - id: bulk_unshare_entities_api_v1_workspaces_current_shared_delete
    intent: Unshare entities by token
    question: How do I stop sharing several entities at once?
  phrasing_ops: 38
  slug: langsmith-workspaces-api
- baseURL: https://api.smith.langchain.com
  baseurl_source: declared
  description: The oauth API from LangSmith — 8 operation(s) for oauth.
  name: LangSmith OAUTH API
  phrasing_intents:
  - id: getWellKnownOauthAuthorizationServer
    intent: Get OAuth server metadata
    question: Where are the OAuth2 authorization endpoints for LangSmith?
  - id: getOauthAuthorize
    intent: Start OAuth2 authorization for the LangSmith API
    question: How do I start the OAuth2 consent flow for my LangSmith API client?
  - id: postOauthAuthorizeApprove
    intent: Approve an OAuth authorization request
    question: How does the consent page issue an authorization code?
  - id: postOauthDeviceAuthorize
    intent: Authorize a device code
    question: How do I mark a device code as authorized?
  - id: postOauthDeviceCode
    intent: Request a device code
    question: How do I get a user code and device code for device authorization?
  - id: postOauthRegister
    intent: Register an OAuth client dynamically
    question: Can I register a new OAuth client through the API?
  - id: postOauthRevoke
    intent: Revoke an OAuth token
    question: How do I invalidate an access or refresh token?
  - id: postOauthToken
    intent: Exchange a grant for tokens
    question: How do I exchange an authorization code for tokens?
  phrasing_ops: 8
  slug: langsmith-oauth-api
artifact_total: 155
collections:
- collection_type: open
  name: LangSmith access_policies API
  slug: open-langsmith-access-policies-api
- collection_type: open
  name: LangSmith access_policies ace API
  slug: open-langsmith-ace-api
- collection_type: open
  name: LangSmith access_policies agents API
  slug: open-langsmith-agents-api
- collection_type: open
  name: LangSmith access_policies alert_rules API
  slug: open-langsmith-alert-rules-api
- collection_type: open
  name: LangSmith access_policies annotation-queues API
  slug: open-langsmith-annotation-queues-api
- collection_type: open
  name: LangSmith access_policies api-key API
  slug: open-langsmith-api-key-api
- collection_type: open
  name: LangSmith access_policies audit-logs API
  slug: open-langsmith-audit-logs-api
- collection_type: open
  name: LangSmith access_policies auth API
  slug: open-langsmith-auth-api
- collection_type: open
  name: LangSmith access_policies aws_marketplace API
  slug: open-langsmith-aws-marketplace-api
- collection_type: open
  name: LangSmith access_policies backfills API
  slug: open-langsmith-backfills-api
- collection_type: open
  name: LangSmith access_policies beacon API
  slug: open-langsmith-beacon-api
- collection_type: open
  name: LangSmith access_policies bulk-exports API
  slug: open-langsmith-bulk-exports-api
- collection_type: open
  name: LangSmith access_policies charts API
  slug: open-langsmith-charts-api
- collection_type: open
  name: LangSmith access_policies comments API
  slug: open-langsmith-comments-api
- collection_type: open
  name: LangSmith access_policies commits API
  slug: open-langsmith-commits-api
- collection_type: open
  name: LangSmith access_policies data_planes API
  slug: open-langsmith-data-planes-api
- collection_type: open
  name: LangSmith access_policies datasets API
  slug: open-langsmith-datasets-api
- collection_type: open
  name: LangSmith access_policies directories API
  slug: open-langsmith-directories-api
- collection_type: open
  name: LangSmith access_policies evaluators API
  slug: open-langsmith-evaluators-api
- collection_type: open
  name: LangSmith access_policies examples API
  slug: open-langsmith-examples-api
- collection_type: open
  name: LangSmith access_policies experiment-view-overrides API
  slug: open-langsmith-experiment-view-overrides-api
- collection_type: open
  name: LangSmith access_policies experiments API
  slug: open-langsmith-experiments-api
- collection_type: open
  name: LangSmith access_policies features API
  slug: open-langsmith-features-api
- collection_type: open
  name: LangSmith access_policies feedback API
  slug: open-langsmith-feedback-api
- collection_type: open
  name: LangSmith access_policies feedback-configs API
  slug: open-langsmith-feedback-configs-api
- collection_type: open
  name: LangSmith access_policies fleet auth API
  slug: open-langsmith-fleet-auth-api
- collection_type: open
  name: LangSmith access_policies fleet github-app API
  slug: open-langsmith-fleet-github-app-api
- collection_type: open
  name: LangSmith access_policies fleet integrations API
  slug: open-langsmith-fleet-integrations-api
- collection_type: open
  name: LangSmith access_policies fleet mcp API
  slug: open-langsmith-fleet-mcp-api
- collection_type: open
  name: LangSmith access_policies fleet threads API
  slug: open-langsmith-fleet-threads-api
- collection_type: open
  name: LangSmith access_policies fleet usage API
  slug: open-langsmith-fleet-usage-api
- collection_type: open
  name: LangSmith access_policies fleet_webhooks API
  slug: open-langsmith-fleet-webhooks-api
- collection_type: open
  name: LangSmith access_policies gateway API
  slug: open-langsmith-gateway-api
- collection_type: open
  name: LangSmith access_policies gateway-policies API
  slug: open-langsmith-gateway-policies-api
- collection_type: open
  name: LangSmith access_policies hub_environments API
  slug: open-langsmith-hub-environments-api
- collection_type: open
  name: LangSmith access_policies info API
  slug: open-langsmith-info-api
- collection_type: open
  name: LangSmith access_policies integrations API
  slug: open-langsmith-integrations-api
- collection_type: open
  name: LangSmith access_policies likes API
  slug: open-langsmith-likes-api
- collection_type: open
  name: LangSmith access_policies mcp API
  slug: open-langsmith-mcp-api
- collection_type: open
  name: LangSmith access_policies mcp_vendors API
  slug: open-langsmith-mcp-vendors-api
- collection_type: open
  name: LangSmith access_policies me API
  slug: open-langsmith-me-api
- collection_type: open
  name: LangSmith access_policies metrics API
  slug: open-langsmith-metrics-api
- collection_type: open
  name: LangSmith access_policies model-price-map API
  slug: open-langsmith-model-price-map-api
- collection_type: open
  name: LangSmith access_policies nps API
  slug: open-langsmith-nps-api
- collection_type: open
  name: LangSmith access_policies oauth API
  slug: open-langsmith-oauth-api
- collection_type: open
  name: LangSmith access_policies Ok API
  slug: open-langsmith-ok-api
- collection_type: open
  name: LangSmith access_policies optimization-jobs API
  slug: open-langsmith-optimization-jobs-api
- collection_type: open
  name: LangSmith access_policies Organizations API
  slug: open-langsmith-organizations-api
- collection_type: open
  name: LangSmith access_policies orgs API
  slug: open-langsmith-orgs-api
- collection_type: open
  name: LangSmith access_policies ownerships API
  slug: open-langsmith-ownerships-api
- collection_type: open
  name: LangSmith access_policies playground-settings API
  slug: open-langsmith-playground-settings-api
- collection_type: open
  name: LangSmith access_policies prompt-webhooks API
  slug: open-langsmith-prompt-webhooks-api
- collection_type: open
  name: LangSmith access_policies prompts API
  slug: open-langsmith-prompts-api
- collection_type: open
  name: LangSmith access_policies public API
  slug: open-langsmith-public-api
- collection_type: open
  name: LangSmith access_policies repos API
  slug: open-langsmith-repos-api
- collection_type: open
  name: LangSmith access_policies run API
  slug: open-langsmith-run-api
- collection_type: open
  name: LangSmith access_policies runs API
  slug: open-langsmith-runs-api
- collection_type: open
  name: LangSmith access_policies sandboxes API
  slug: open-langsmith-sandboxes-api
- collection_type: open
  name: LangSmith access_policies sandboxes-internal API
  slug: open-langsmith-sandboxes-internal-api
- collection_type: open
  name: LangSmith access_policies SCIM Tokens API
  slug: open-langsmith-scim-tokens-api
- collection_type: open
  name: LangSmith access_policies service-accounts API
  slug: open-langsmith-service-accounts-api
- collection_type: open
  name: LangSmith access_policies sessions API
  slug: open-langsmith-sessions-api
- collection_type: open
  name: LangSmith access_policies settings API
  slug: open-langsmith-settings-api
- collection_type: open
  name: LangSmith access_policies skills API
  slug: open-langsmith-skills-api
- collection_type: open
  name: LangSmith access_policies tag-transitions API
  slug: open-langsmith-tag-transitions-api
- collection_type: open
  name: LangSmith access_policies tags API
  slug: open-langsmith-tags-api
- collection_type: open
  name: LangSmith access_policies tenant API
  slug: open-langsmith-tenant-api
- collection_type: open
  name: LangSmith access_policies threads API
  slug: open-langsmith-threads-api
- collection_type: open
  name: LangSmith access_policies tools API
  slug: open-langsmith-tools-api
- collection_type: open
  name: LangSmith access_policies tracer-sessions API
  slug: open-langsmith-tracer-sessions-api
- collection_type: open
  name: LangSmith access_policies TTL Settings API
  slug: open-langsmith-ttl-settings-api
- collection_type: open
  name: LangSmith access_policies usage-limits API
  slug: open-langsmith-usage-limits-api
- collection_type: open
  name: LangSmith access_policies workspaces API
  slug: open-langsmith-workspaces-api
- collection_type: open
  name: LangSmith
  slug: open-langsmith
common:
- group: other
  href: https://artifacts.apis.io/langsmith/capabilities/langsmith-capability-edges.yml
  title: LangSmith Business Capability Map
  type: CapabilityMap
  url: capabilities/langsmith-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/langsmith/agentic-access/langsmith-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langsmith-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langsmith/security/langsmith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langsmith-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langsmith/authentication/langsmith-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langsmith-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://smith.langchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.langchain.com/langsmith
- group: commercial
  title: ''
  type: Pricing
  url: https://www.langchain.com/pricing
- group: commercial
  href: https://artifacts.apis.io/langsmith/plans/langsmith-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langsmith-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langsmith/rate-limits/langsmith-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langsmith-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langsmith/finops/langsmith-finops.yml
  title: ''
  type: FinOps
  url: finops/langsmith-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.langchain.com/blog/rss.xml
created: '2026-05-08'
description: LangSmith is the observability, debugging, and evaluation platform for LLM applications, built by LangChain. The LangSmith API exposes tracing, dataset management, evaluation, prompt-hub, and Fleet agent functionality for AI engineering teams.
finops:
- has_sources: true
  method: generated
  name: LangSmith Finops
  primary_unit: ''
  service_category: AI
  slug: langsmith-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langsmith.png
layout: provider
modified: '2026-05-19'
name: LangSmith
nav: Providers
network: true
overview: 'LangSmith publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including Access Policies API, Ace API, Agents API, and 70 more. Tagged areas include Artificial Intelligence, LLM, Observability, Evaluation, and LangChain.


  The LangSmith catalog on APIs.io includes 1 Spectral governance ruleset.


  LangSmith''s developer surface includes authentication, documentation, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: LangSmith Plans Pricing
  plan_count: 5
  slug: langsmith-plans-pricing
- name: LangSmith Price Estimates
  plan_count: 0
  slug: langsmith-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: LangSmith Rate Limits
  slug: langsmith-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LangSmith API Rules
  rule_count: 54
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 15
  slug: langsmith-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 73
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/langsmith/langsmith-2026-06-20T184315.png
security:
- kind: authentication
  name: LangSmith Authentication
  slug: langsmith-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: LangSmith Domain Security
  slug: langsmith-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: langsmith
tags:
- Artificial Intelligence
- LLM
- Observability
- Evaluation
- LangChain
- A2A
website: https://smith.langchain.com/
---
