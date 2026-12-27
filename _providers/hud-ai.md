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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 3
  name: HUD Agentic Access
  operation_count: 154
  slug: hud-ai-agentic-access
  summary_line: 154 operations · 71 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The builds API from HUD — 16 operation(s) for builds.
  name: HUD Builds API
  phrasing_intents:
  - id: upload_url_v2_builds_upload_url_post
    intent: Get a presigned URL for a build context
    question: How do I upload a build context before triggering a build?
  - id: list_builds_v2_builds_get
    intent: List builds for an environment registry
    question: Which builds exist for my environment registry?
  - id: trigger_build_v2_builds_trigger_post
    intent: Trigger a build from an uploaded context
    question: How do I kick off an environment build from a context I already uploaded?
  - id: trigger_build_v2_builds_trigger_direct_post
    intent: Trigger a build from an uploaded context (direct)
    question: Is there a direct way to trigger a build from an uploaded context without a build id?
  - id: register_build_source_v2_builds_register_post
    intent: Register an unbuilt build for an environment
    question: How do I register an uploaded build so it can be built on the platform?
  - id: lookup_builds_v2_builds_lookup_post
    intent: Find builds by content digest
    question: Which builds have a source with one of these content digests?
  - id: build_status_v2_builds__build_id__status_get
    intent: Get a build's status and details
    question: Is my build finished yet, and what does its status say?
  - id: list_build_source_v2_builds__build_id__source_get
    intent: List files in a build's source tree
    question: What files and directories are in a build's source tree?
  phrasing_ops: 16
  slug: hud-ai-builds-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The byok-credentials API from HUD — 2 operation(s) for byok-credentials.
  name: HUD Byok Credentials API
  phrasing_intents:
  - id: list_byok_credentials_v2_byok_credentials_get
    intent: List BYOK credentials
    question: Which BYOK credentials do I have stored?
  - id: create_byok_credential_v2_byok_credentials_post
    intent: Create or replace a BYOK credential
    question: How do I store a new provider credential for an ownership scope?
  - id: update_byok_credential_v2_byok_credentials__credential_id__patch
    intent: Rotate a BYOK credential
    question: How do I rotate a BYOK credential without exposing its plaintext value?
  - id: delete_byok_credential_v2_byok_credentials__credential_id__delete
    intent: Disable and erase a BYOK credential
    question: How do I disable a BYOK credential and wipe its encrypted value?
  phrasing_ops: 4
  slug: hud-ai-byok-credentials-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The checks API from HUD — 4 operation(s) for checks.
  name: HUD Checks API
  phrasing_intents:
  - id: list_team_qc_pipelines_v2_checks_pipelines_get
    intent: List my team's QC pipelines
    question: Which DataVendor QC pipelines has my team registered?
  - id: create_team_qc_pipeline_v2_checks_pipelines_post
    intent: Register a team QC pipeline
    question: How do I register a private DataVendor QC pipeline for my team?
  - id: list_platform_checks_v2_checks_get
    intent: List available platform checks
    question: What checks are available to run against my resources?
  - id: list_platform_check_runs_v2_checks_runs_get
    intent: List recent check attempts
    question: What were the results of my recent check attempts?
  - id: run_platform_check_v2_checks__check_key__runs_post
    intent: Run a platform check against a resource
    question: How do I run a platform check against a snapshot of my resource?
  phrasing_ops: 5
  slug: hud-ai-checks-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The completions API from HUD — 1 operation(s) for completions.
  name: HUD Completions API
  phrasing_intents:
  - id: post_completion_v2_completions_post
    intent: Get a chat completion through the inference gateway
    question: How do I send a chat prompt to the inference gateway and get a completion back?
  phrasing_ops: 1
  slug: hud-ai-completions-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The data API from HUD — 7 operation(s) for data.
  name: HUD Data API
  phrasing_intents:
  - id: create_data_file_v2_data_post
    intent: Reserve a data file for upload
    question: How do I upload a large data file that a pipeline needs?
  - id: list_data_files_v2_data_get
    intent: List my data files
    question: Which data files do I have access to?
  - id: complete_data_file_v2_data__file_id__complete_post
    intent: Publish an uploaded data file
    question: How do I publish a file after uploading its bytes?
  - id: list_data_file_groups_v2_data_groups_get
    intent: List data file folders
    question: What folders contain my data files?
  - id: get_data_file_storage_usage_v2_data_usage_get
    intent: Check data file storage usage
    question: How much data file storage is my team using?
  - id: delete_data_files_v2_data_delete_post
    intent: Delete data files
    question: How do I delete several data files at once?
  - id: get_data_file_v2_data__file_id__get
    intent: Get a data file's metadata
    question: What metadata is stored for a data file?
  - id: update_data_file_v2_data__file_id__patch
    intent: Rename a data file
    question: Can I rename a data file?
  phrasing_ops: 10
  slug: hud-ai-data-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The env-vars API from HUD — 4 operation(s) for env-vars.
  name: HUD Env Vars API
  phrasing_intents:
  - id: list_env_vars_v2_env_vars_get
    intent: List a registry's masked env vars
    question: Which environment variables are set on a registry?
  - id: create_env_var_v2_env_vars_post
    intent: Set an environment variable
    question: How do I add a new environment variable to a registry?
  - id: update_env_var_v2_env_vars__var_id__patch
    intent: Update an environment variable's value
    question: Can I change the value of an existing registry env var?
  - id: delete_env_var_v2_env_vars__var_id__delete
    intent: Delete an environment variable
    question: How do I remove an environment variable from a registry?
  - id: batch_replace_env_vars_v2_env_vars_batch_put
    intent: Replace a registry's env vars
    question: How do I overwrite a registry's full env var set?
  - id: check_env_var_completeness_v2_env_vars_check_post
    intent: Check env var completeness per registry
    question: Which registries are missing env vars their manifest requires?
  phrasing_ops: 6
  slug: hud-ai-env-vars-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The imports API from HUD — 7 operation(s) for imports.
  name: HUD Imports API
  phrasing_intents:
  - id: list_import_formats_v2_imports_formats_get
    intent: List bundle import formats
    question: Which bundle formats can I import into HUD?
  - id: create_import_upload_v2_imports_uploads_post
    intent: Reserve a file for importing
    question: How do I upload a bundle file before importing it?
  - id: estimate_import_v2_imports_estimate_get
    intent: Estimate an import before uploading
    question: Can I check whether a bundle can be imported before uploading it?
  - id: start_import_v2_imports_post
    intent: Import an uploaded bundle
    question: How do I import a bundle I've already uploaded?
  - id: list_imports_v2_imports_get
    intent: List my imports
    question: Which imports have I run recently?
  - id: get_import_v2_imports__import_id__get
    intent: Get an import
    question: What is the status of a specific import?
  - id: get_import_report_v2_imports__import_id__report_get
    intent: Get an import's report
    question: What did an import report about the data it processed?
  - id: cancel_import_v2_imports__import_id__cancel_post
    intent: Cancel a running import
    question: How do I stop an import that's still running?
  phrasing_ops: 8
  slug: hud-ai-imports-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The inference API from HUD — 1 operation(s) for inference.
  name: HUD Inference API
  phrasing_intents:
  - id: get_inference_usage_v2_inference_usage_get
    intent: Get team inference usage
    question: How much inference has my team used over the last 30 days?
  phrasing_ops: 1
  slug: hud-ai-inference-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The instances API from HUD — 2 operation(s) for instances.
  name: HUD Instances API
  phrasing_intents:
  - id: list_instances_v2_instance_get
    intent: List instances in a registry
    question: Which instances exist in a registry?
  - id: stop_instances_v2_instance_stop_post
    intent: Stop instances in a registry
    question: How do I stop instances in a registry?
  phrasing_ops: 2
  slug: hud-ai-instances-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The jobs API from HUD — 19 operation(s) for jobs.
  name: HUD Jobs API
  phrasing_intents:
  - id: list_jobs_v2_jobs_get
    intent: List jobs on the team
    question: Which jobs has my team run?
  - id: list_active_jobs_v2_jobs_active_get
    intent: List currently running jobs
    question: What jobs are still running right now?
  - id: list_enriched_jobs_v2_jobs_enriched_get
    intent: List enriched taskset jobs
    question: Which taskset jobs have been enriched with chart points and task coverage?
  - id: enrich_jobs_v2_jobs_enrich_post
    intent: Fetch enrichment data for a batch of jobs
    question: How do I get chart points and task coverage for a batch of jobs at once?
  - id: import_job_v2_jobs_import_post
    intent: Import a job from outside HUD
    question: How do I bring runs done outside HUD into a job?
  - id: upload_imported_trajectory_v2_jobs_import__job_id__traces__trace_id__trajectory_post
    intent: Upload an imported trace's trajectory
    question: How do I store an agent's trajectory for a trace I imported?
  - id: finish_imported_trace_v2_jobs_import__job_id__traces__trace_id__finish_post
    intent: Record the outcome of an imported trace
    question: How do I mark an imported trace as finished and report its reward?
  - id: finish_imported_job_v2_jobs_import__job_id__finish_post
    intent: Finish an imported job
    question: How do I mark an imported job as finished once all its traces are done?
  phrasing_ops: 21
  slug: hud-ai-jobs-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The limits API from HUD — 3 operation(s) for limits.
  name: HUD Limits API
  phrasing_intents:
  - id: list_spend_limits_v2_limits_get
    intent: List spend limits with current spend
    question: What is my team's current spend against each spend limit?
  - id: create_spend_limit_v2_limits_post
    intent: Create a spend limit
    question: How do I cap how much my team spends on HUD?
  - id: update_spend_limit_v2_limits__limit_id__patch
    intent: Update a spend limit
    question: How do I raise the absolute dollar limit on a spend limit?
  - id: delete_spend_limit_v2_limits__limit_id__delete
    intent: Delete a spend limit
    question: How do I remove a spend limit I no longer need?
  - id: reset_spend_limit_v2_limits__limit_id__reset_post
    intent: Start a new spend window on a limit
    question: How do I start a fresh spend window on a blocking limit?
  phrasing_ops: 5
  slug: hud-ai-limits-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The member-secrets API from HUD — 2 operation(s) for member-secrets.
  name: HUD Member Secrets API
  phrasing_intents:
  - id: list_member_secrets_v2_member_secrets_get
    intent: List my personal secrets
    question: Which personal secrets have I stored?
  - id: create_member_secret_v2_member_secrets_post
    intent: Set a personal secret
    question: How do I store a personal secret?
  - id: update_member_secret_v2_member_secrets__secret_id__patch
    intent: Change a personal secret's value
    question: Can I rotate the value of an existing personal secret?
  - id: delete_member_secret_v2_member_secrets__secret_id__delete
    intent: Delete a personal secret
    question: How do I delete one of my personal secrets?
  phrasing_ops: 4
  slug: hud-ai-member-secrets-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The models API from HUD — 10 operation(s) for models.
  name: HUD Models API
  phrasing_intents:
  - id: list_models_v2_models_get
    intent: List models available to me
    question: Which base models and my team's trainable forks can I see?
  - id: resolve_model_v2_models_resolve_get
    intent: Look up a model slug to its id
    question: How do I turn a model slug into its catalog id?
  - id: get_model_v2_models__model_id__get
    intent: Get a model's catalog record
    question: What are the details of a specific model?
  - id: update_model_v2_models__model_id__patch
    intent: Rename or hide a model
    question: Can I rename a model or hide it from the catalog?
  - id: fork_model_v2_models_fork_post
    intent: Create a trainable fork of a model
    question: How do I create my own trainable copy of a base model?
  - id: set_model_head_v2_models__model_id__head_put
    intent: Point a model at a checkpoint
    question: How do I make a model use a specific checkpoint?
  - id: list_model_checkpoints_v2_models__model_id__checkpoints_get
    intent: List a model's checkpoints
    question: What checkpoints exist for my trainable model?
  - id: list_checkpoint_traces_v2_models__model_id__checkpoints__checkpoint_id__traces_get
    intent: List traces from a model checkpoint
    question: What recent traces did a specific model checkpoint produce?
  phrasing_ops: 11
  slug: hud-ai-models-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The oauth API from HUD — 1 operation(s) for oauth.
  name: HUD OAuth API
  phrasing_intents:
  - id: join_oauth_app_team_v2_oauth_join_post
    intent: Join the app's team after OAuth
    question: How do I get a user's OAuth token to join the app's team?
  phrasing_ops: 1
  slug: hud-ai-oauth-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The qa-agents API from HUD — 5 operation(s) for qa-agents.
  name: HUD Qa Agents API
  phrasing_intents:
  - id: list_qa_agents_v2_qa_agents_get
    intent: List QA agents
    question: Which QA agents does my team have?
  - id: list_resource_qa_agent_results_v2_qa_agents_results_resources_get
    intent: List QA results for resources
    question: What QA results exist for a set of resources?
  - id: get_qa_agent_sanitized_rollout_v2_qa_agents_results__result_id__rollout_get
    intent: Get a QA rollout without private inputs
    question: Can I see the QA agent's rollout without evaluator prompts?
  - id: run_resource_qa_agent_v2_qa_agents__agent_id__run_resources_post
    intent: Run a QA agent on resources
    question: How do I run a QA agent on a set of resources?
  - id: get_qa_agent_v2_qa_agents__agent_id__get
    intent: Get a QA agent
    question: What are the settings of a QA agent?
  phrasing_ops: 5
  slug: hud-ai-qa-agents-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The qa API from HUD — 3 operation(s) for qa.
  name: HUD Qa API
  phrasing_intents:
  - id: list_qa_checks_v2_qa_checks_get
    intent: List QA checks available
    question: Which QA checks can I run on my evaluation traces?
  - id: run_qa_checks_v2_qa_runs_post
    intent: Run QA checks on traces or tasks
    question: How do I run QA checks on completed evaluation traces?
  - id: list_qa_results_v2_qa_results_get
    intent: List QA results for traces or tasks
    question: What QA results are in effect for my evaluation traces?
  phrasing_ops: 3
  slug: hud-ai-qa-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The registry API from HUD — 4 operation(s) for registry.
  name: HUD Registry API
  phrasing_intents:
  - id: list_registries_v2_registry_get
    intent: List registry templates
    question: Which registry templates are available to me?
  - id: get_registry_v2_registry__registry_id__get
    intent: Get a registry template
    question: What are the latest build details of a registry template?
  - id: get_registry_source_url_v2_registry__registry_id__source_url_get
    intent: Get a registry source download URL
    question: How do I download the source archive of a registry template?
  - id: list_registry_scenarios_v2_registry__registry_id__scenarios_get
    intent: List scenarios in a registry build
    question: What scenarios are in a registry's latest build?
  phrasing_ops: 4
  slug: hud-ai-registry-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The rollouts API from HUD — 6 operation(s) for rollouts.
  name: HUD Rollouts API
  phrasing_intents:
  - id: run_v2_rollouts_run_post
    intent: Run a hosted rollout
    question: How do I launch a single hosted rollout for a task version and model?
  - id: submit_v2_rollouts_submit_post
    intent: Submit an agent rollout
    question: How does an agent rollout submit work for hosted trace execution?
  - id: run_list_v2_rollouts_run_list_post
    intent: Run a batch of hosted rollouts
    question: Can I launch several hosted rollouts at once under one job?
  - id: cancel_v2_rollouts_cancel_post
    intent: Cancel a hosted rollout
    question: How do I cancel a single hosted rollout trace?
  - id: cancel_job_v2_rollouts_cancel_job_post
    intent: Cancel all hosted rollouts in a job
    question: Can I cancel every hosted rollout in a job at once?
  - id: cancel_user_jobs_v2_rollouts_cancel_user_jobs_post
    intent: Cancel all my hosted rollouts
    question: How do I cancel every hosted rollout I've started?
  phrasing_ops: 6
  slug: hud-ai-rollouts-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The storage API from HUD — 3 operation(s) for storage.
  name: HUD Storage API
  phrasing_intents:
  - id: list_trace_artifacts_v2_storage_traces__trace_id__artifacts_get
    intent: List a trace's screenshots and recordings
    question: Which screenshots and recordings were captured during a trace?
  - id: trace_workspace_changes_v2_storage_traces__trace_id__workspace_changes_get
    intent: List a trace's workspace file changes
    question: What filetracking snapshots and patches were captured for a trace?
  - id: trace_workspace_files_v2_storage_traces__trace_id__workspace_files_get
    intent: Download a trace's final workspace files
    question: What files did the trace capture at the end?
  phrasing_ops: 3
  slug: hud-ai-storage-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The tasks API from HUD — 9 operation(s) for tasks.
  name: HUD Tasks API
  phrasing_intents:
  - id: upload_tasks_v2_tasks_upload_post
    intent: Upload tasks into a taskset
    question: How do I bulk-upload tasks into a taskset?
  - id: bulk_update_task_status_v2_tasks_status_patch
    intent: Bulk change task status
    question: How do I move many tasks to a new status at once?
  - id: bulk_update_task_stage_v2_tasks_stage_patch
    intent: Advance or send back tasks in stage
    question: How do I move several tasks to the next stage?
  - id: get_task_traces_v2_tasks__task_id__traces_get
    intent: List a task's traces
    question: What traces exist for a task?
  - id: get_task_version_v2_tasks__task_id__versions__version_id__get
    intent: Get one version of a task
    question: What does a specific version of a task contain?
  - id: get_task_ready_check_v2_tasks__task_id__ready_check_get
    intent: Check if a task is ready
    question: Are all the ready requirements met for a task?
  - id: get_task_comments_v2_tasks__task_id__comments_get
    intent: List comments on a task
    question: What comments have been left on a task?
  - id: create_task_comment_v2_tasks__task_id__comments_post
    intent: Comment on a task
    question: How do I comment on a task?
  phrasing_ops: 11
  slug: hud-ai-tasks-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The tasksets API from HUD — 5 operation(s) for tasksets.
  name: HUD Tasksets API
  phrasing_intents:
  - id: create_taskset_v2_tasksets_post
    intent: Create a taskset
    question: How do I create a new taskset for my team?
  - id: list_tasksets_v2_tasksets_get
    intent: List tasksets
    question: Which tasksets are available to my team?
  - id: get_taskset_by_name_v2_tasksets_by_name__name__get
    intent: Open a taskset by name
    question: How do I open a taskset by its name?
  - id: export_taskset_v2_tasksets__taskset_id__export_get
    intent: Export a taskset by UUID
    question: How do I export a taskset by its UUID?
  - id: get_taskset_v2_tasksets__taskset_id__get
    intent: Get a taskset by ID
    question: How do I fetch one taskset by its ID?
  - id: list_taskset_tasks_v2_tasksets__taskset_id__tasks_get
    intent: List the tasks in a taskset
    question: What live tasks are in a taskset?
  phrasing_ops: 6
  slug: hud-ai-tasksets-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The teams API from HUD — 5 operation(s) for teams.
  name: HUD Teams API
  phrasing_intents:
  - id: list_team_invitations_v2_team_invitations_get
    intent: List pending team invitations
    question: Who has been invited to my team and hasn't accepted yet?
  - id: invite_team_members_v2_team_invitations_post
    intent: Invite people to the team
    question: How do I invite new members to my team by email?
  - id: revoke_team_invitations_v2_team_invitations_batch_revoke_post
    intent: Revoke pending team invitations
    question: How do I cancel invitations that haven't been accepted yet?
  - id: update_team_member_roles_v2_team_members_batch_role_post
    intent: Change team member roles
    question: How do I promote or demote existing team members?
  - id: remove_team_members_v2_team_members_batch_remove_post
    intent: Remove team members and revoke keys
    question: How do I remove someone from my team and revoke their API keys?
  - id: list_team_members_v2_team_members_get
    intent: List team members
    question: Who is on my team right now?
  phrasing_ops: 6
  slug: hud-ai-teams-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The traces API from HUD — 11 operation(s) for traces.
  name: HUD Traces API
  phrasing_intents:
  - id: batch_validate_traces_v2_trace_batch_validate_post
    intent: Mark a batch of traces as valid or invalid
    question: How do I mark several traces as valid or invalid for the leaderboard?
  - id: get_trace_v2_trace__trace_id__get
    intent: Get a trace by id
    question: How do I fetch a single trace by its id?
  - id: update_trace_v2_trace__trace_id__patch
    intent: Update a trace's metadata
    question: How do I rename or redescribe a trace?
  - id: get_trace_info_v2_trace__trace_id__info_get
    intent: Get a trace with its task, job and model context
    question: How do I see the task, job and model context behind a trace?
  - id: publish_trace_v2_trace__trace_id__publish_post
    intent: Make a trace public
    question: How do I share a trace with anyone who has the link?
  - id: unpublish_trace_v2_trace__trace_id__publish_delete
    intent: Make a trace private again
    question: How do I stop sharing a trace and hide it from public view?
  - id: get_trace_logs_v2_trace__trace_id__logs_get
    intent: Get a trace's captured worker logs
    question: Where can I read the worker logs captured for a trace?
  - id: get_trace_env_logs_v2_trace__trace_id__env_logs_get
    intent: Get a trace's container stdout/stderr
    question: How do I see the customer container's stdout and stderr for a trace?
  phrasing_ops: 13
  slug: hud-ai-traces-api
- baseURL: https://api.beta.hud.ai
  baseurl_source: declared
  description: The usage API from HUD — 2 operation(s) for usage.
  name: HUD Usage API
  phrasing_intents:
  - id: get_environment_usage_v2_environments_usage_get
    intent: Get team session usage per environment
    question: How many sessions did each environment run this week?
  - id: get_inference_usage_aggregate_v2_usage_inference_get
    intent: Aggregate team inference usage over time
    question: How much inference did my team use each day?
  phrasing_ops: 2
  slug: hud-ai-usage-api
artifact_total: 104
common:
- group: other
  href: https://artifacts.apis.io/hud-ai/capabilities/hud-ai-capability-edges.yml
  title: HUD Business Capability Map
  type: CapabilityMap
  url: capabilities/hud-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hud-ai/agentic-access/hud-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hud-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hud-ai/rate-limits/hud-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hud-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hud-ai/plans/hud-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hud-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/rules/hud-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hud-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/json-ld/hud-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hud-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hud-ai/vocabulary/hud-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hud-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hud-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/data-model/hud-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hud-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/hud-ai/cli/hud-ai-cli.yml
  title: ''
  type: CLI
  url: cli/hud-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/hud-ai/changelog/hud-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hud-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/conventions/hud-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hud-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/conventions/hud-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hud-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hud-ai/authentication/hud-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hud-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hud-ai/scopes/hud-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hud-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hud-ai/lifecycle/hud-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hud-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/lifecycle/hud-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hud-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/errors/hud-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hud-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/errors/hud-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hud-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hud-ai/conformance/hud-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hud-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/overlays/hud-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hud-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hud-ai/llms/hud-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hud-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hud-ai/a2a/hud-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hud-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/hud-ai/mcp/hud-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hud-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hud-ai/mcp/hud-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hud-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hud-ai/well-known/hud-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hud-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/hosts/hud-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hud-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/vendors/hud-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hud-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hud-ai/packages/hud-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/hud-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/hud-ai/packages/hud-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hud-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.beta.hud.ai`
- group: auth
  href: https://artifacts.apis.io/hud-ai/security/hud-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hud-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hud.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hud.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hud.ai/platform/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hud.ai/platform/quickstart
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.hud.ai/llms.txt
- group: build
  title: ''
  type: CLI
  url: https://docs.hud.ai/v6/reference/cli
- group: company
  title: ''
  type: Blog
  url: https://www.hud.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hud-evals
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/wkjtmHYYjm
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hud.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hud.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hud.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hud-evals/
- group: other
  title: ''
  type: X
  url: https://x.com/hud_evals
- group: commercial
  href: https://artifacts.apis.io/hud-ai/terms/hud-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hud-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/privacy/hud-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hud-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/compliance/hud-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hud-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/hud-ai/eligibility/hud-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hud-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hud-ai/ai-preferences/hud-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hud-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hud-ai/data-license/hud-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hud-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hud.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hud.ai/.well-known/skills/index.json
created: '2026-10-27'
description: HUD (Human Union Data, Inc.) is a platform for building reinforcement-learning environments, tasks and benchmarks used to train and evaluate AI agents and models. Teams create environments with the open-source hud Python SDK and CLI or import Harbor tasks, run evaluations across frontier models, inspect traces, run automated QA agents that detect grader mistakes and reward hacking, train models on their own environments, and can list task data on DataVendor. The platform is exposed through a REST API at api.beta.hud.ai (routes under /v2, team API-key authentication).
finops:
- has_sources: true
  method: derived
  name: HUD Finops
  primary_unit: ''
  service_category: ''
  slug: hud-ai-finops
  template: true
image: https://github.com/hud-evals.png
json_schemas:
- name: ActiveInstancesResponse
  property_count: 5
  slug: hud-ai-active-instances-response
- name: AtifTrajectory
  property_count: 10
  slug: hud-ai-atif-trajectory
- name: BuildRegisterResponse
  property_count: 25
  slug: hud-ai-build-register-response
- name: BuildResponse
  property_count: 24
  slug: hud-ai-build-response
- name: ByokCredentialCreateRequest
  property_count: 3
  slug: hud-ai-byok-credential-create-request
- name: ByokCredentialItem
  property_count: 8
  slug: hud-ai-byok-credential-item
- name: ByokCredentialUpdateRequest
  property_count: 1
  slug: hud-ai-byok-credential-update-request
- name: ByokCredentialsListResponse
  property_count: 2
  slug: hud-ai-byok-credentials-list-response
- name: CancelUserJobsResponse
  property_count: 4
  slug: hud-ai-cancel-user-jobs-response
- name: CheckDefinitionResponse
  property_count: 6
  slug: hud-ai-check-definition-response
- name: CheckRunRequest
  property_count: 3
  slug: hud-ai-check-run-request
- name: CheckRunResponse
  property_count: 18
  slug: hud-ai-check-run-response
- name: CompletionRequest
  property_count: 3
  slug: hud-ai-completion-request
- name: CompletionResponse
  property_count: 2
  slug: hud-ai-completion-response
- name: DataFileCreateRequest
  property_count: 5
  slug: hud-ai-data-file-create-request
- name: DataFileDownloadResponse
  property_count: 2
  slug: hud-ai-data-file-download-response
- name: DataFileListResponse
  property_count: 2
  slug: hud-ai-data-file-list-response
- name: DataFileResponse
  property_count: 10
  slug: hud-ai-data-file-response
- name: DataFileStorageUsageResponse
  property_count: 2
  slug: hud-ai-data-file-storage-usage-response
- name: DataFileUploadResponse
  property_count: 2
  slug: hud-ai-data-file-upload-response
- name: ImportCreateRequest
  property_count: 3
  slug: hud-ai-import-create-request
- name: ImportEstimateResponse
  property_count: 2
  slug: hud-ai-import-estimate-response
- name: ImportListResponse
  property_count: 2
  slug: hud-ai-import-list-response
- name: ImportResponse
  property_count: 10
  slug: hud-ai-import-response
- name: ImportUploadRequest
  property_count: 4
  slug: hud-ai-import-upload-request
- name: InferenceUsageResponse
  property_count: 3
  slug: hud-ai-inference-usage-response
- name: JobImportRequest
  property_count: 6
  slug: hud-ai-job-import-request
- name: JobImportTraceResult
  property_count: 6
  slug: hud-ai-job-import-trace-result
- name: JobResponse
  property_count: 19
  slug: hud-ai-job-response
- name: JobSummary
  property_count: 11
  slug: hud-ai-job-summary
- name: JobUsageResponse
  property_count: 12
  slug: hud-ai-job-usage-response
- name: MemberSecretCreateRequest
  property_count: 2
  slug: hud-ai-member-secret-create-request
- name: MemberSecretItem
  property_count: 4
  slug: hud-ai-member-secret-item
- name: MemberSecretUpdateRequest
  property_count: 1
  slug: hud-ai-member-secret-update-request
- name: MemberSecretsListResponse
  property_count: 1
  slug: hud-ai-member-secrets-list-response
- name: ModelResponse
  property_count: 26
  slug: hud-ai-model-response
- name: OAuthJoinResponse
  property_count: 3
  slug: hud-ai-oauth-join-response
- name: PaginatedResponse[QaAgentResponse]
  property_count: 4
  slug: hud-ai-paginated-response-qa-agent-response
- name: QaAgentResourceResultDetail
  property_count: 18
  slug: hud-ai-qa-agent-resource-result-detail
- name: QaAgentResourceRunRequest
  property_count: 2
  slug: hud-ai-qa-agent-resource-run-request
- name: QaAgentResponse
  property_count: 21
  slug: hud-ai-qa-agent-response
- name: QaAgentResultResponse
  property_count: 17
  slug: hud-ai-qa-agent-result-response
- name: QaCheckListResponse
  property_count: 1
  slug: hud-ai-qa-check-list-response
- name: QaResultListResponse
  property_count: 1
  slug: hud-ai-qa-result-list-response
- name: QaRunCreateRequest
  property_count: 4
  slug: hud-ai-qa-run-create-request
- name: QcPipelineCreateRequest
  property_count: 10
  slug: hud-ai-qc-pipeline-create-request
- name: QcPipelineRegistrationResponse
  property_count: 16
  slug: hud-ai-qc-pipeline-registration-response
- name: RegistryDetailResponse
  property_count: 31
  slug: hud-ai-registry-detail-response
- name: RegistryEnvVarBatchRequest
  property_count: 2
  slug: hud-ai-registry-env-var-batch-request
- name: RegistryEnvVarBatchResponse
  property_count: 3
  slug: hud-ai-registry-env-var-batch-response
- name: RegistryEnvVarCheckResponse
  property_count: 1
  slug: hud-ai-registry-env-var-check-response
- name: RegistryEnvVarCreateRequest
  property_count: 3
  slug: hud-ai-registry-env-var-create-request
- name: RegistryEnvVarItem
  property_count: 5
  slug: hud-ai-registry-env-var-item
- name: RegistryEnvVarsListResponse
  property_count: 1
  slug: hud-ai-registry-env-vars-list-response
- name: RolloutRunListRequest
  property_count: 9
  slug: hud-ai-rollout-run-list-request
- name: RolloutRunRequest
  property_count: 6
  slug: hud-ai-rollout-run-request
- name: RolloutSubmitRequest
  property_count: 10
  slug: hud-ai-rollout-submit-request
- name: SpendLimitCreateRequest
  property_count: 8
  slug: hud-ai-spend-limit-create-request
- name: SpendLimitItem
  property_count: 16
  slug: hud-ai-spend-limit-item
- name: SpendLimitListResponse
  property_count: 1
  slug: hud-ai-spend-limit-list-response
- name: SpendLimitUpdateRequest
  property_count: 3
  slug: hud-ai-spend-limit-update-request
- name: StopInstancesRequest
  property_count: 2
  slug: hud-ai-stop-instances-request
- name: StopInstancesResponse
  property_count: 2
  slug: hud-ai-stop-instances-response
- name: TraceAnalysisContextResponse
  property_count: 23
  slug: hud-ai-trace-analysis-context-response
- name: TraceEventsResponse
  property_count: 6
  slug: hud-ai-trace-events-response
- name: TraceInfoResponse
  property_count: 37
  slug: hud-ai-trace-info-response
jsonld:
- class_count: 120
  name: Hud Ai Context
  property_count: 315
  slug: hud-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.beta.hud.ai over streamable HTTP requiring an API key; 8 tools listed.
  name: HUD Platform MCP
  slug: hud-platform
modified: '2026-10-27'
name: HUD
nav: Providers
network: true
overview: 'HUD publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Builds API, Byok Credentials API, Checks API, and 21 more. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, AI Evaluation, and AI Agents.


  The HUD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HUD''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 47 more developer resources.'
plans:
- name: HUD Plans Pricing
  plan_count: 3
  slug: hud-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: HUD Rate Limits
  slug: hud-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: HUD API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 12
  slug: hud-ai-rules
scopes:
- name: HUD Scopes
  scope_count: 5
  slug: hud-ai-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.58
  coverage:
    artifact_dirs: 48
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 64.9
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/hud-ai/hud-ai-2026-11-03T133528.png
security:
- kind: authentication
  name: HUD Authentication
  slug: hud-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: HUD Domain Security
  slug: hud-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hud-ai-diagnose-eval-run
  slug: hud-ai-diagnose-eval-run
  url: https://artifacts.apis.io/hud-ai/skills/hud-ai-diagnose-eval-run.md
- name: hud-ai-explore-catalog
  slug: hud-ai-explore-catalog
  url: https://artifacts.apis.io/hud-ai/skills/hud-ai-explore-catalog.md
- name: hud-environment-builder
  slug: hud-ai-hud-environment-builder
  url: https://artifacts.apis.io/hud-ai/skills/hud-ai-hud-environment-builder.md
- name: hud-ai-run-qa-checks
  slug: hud-ai-run-qa-checks
  url: https://artifacts.apis.io/hud-ai/skills/hud-ai-run-qa-checks.md
slug: hud-ai
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- AI Evaluation
- AI Agents
- Benchmarks
- Machine Learning
- Training Data
website: https://www.hud.ai/
---
