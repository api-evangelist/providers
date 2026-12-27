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
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 129
  human_in_the_loop: 4
  name: Revyl Agentic Access
  operation_count: 218
  slug: revyl-agentic-access
  summary_line: 218 operations · 129 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The App Atlas API from Revyl — 22 operation(s) for app atlas.
  name: Revyl App Atlas API
  phrasing_intents:
  - id: list_atlas_annotation_feedback
    intent: List annotation feedback
    question: Which annotations have feedback on them?
  - id: declare_atlas_annotation_attachment_upload
    intent: Start an annotation attachment upload
    question: How do I upload an attachment to an annotation?
  - id: complete_atlas_annotation_attachment_upload
    intent: Complete an annotation attachment upload
    question: How do I finish an annotation attachment upload after sending the bytes?
  - id: delete_atlas_annotation_comment
    intent: Delete an annotation comment
    question: How do I delete a comment on an annotation?
  - id: get_atlas_annotation_comment
    intent: Get an annotation comment
    question: What does a specific annotation comment say?
  - id: edit_atlas_annotation_comment
    intent: Edit an annotation comment
    question: How do I edit the text of an annotation comment?
  - id: get_atlas_annotation_thread
    intent: Get an annotation thread
    question: What is in a specific annotation thread?
  - id: move_atlas_annotation_thread_anchor
    intent: Move an annotation thread's anchor
    question: How do I move where an annotation thread sits on the screen?
  phrasing_ops: 24
  slug: revyl-app-atlas-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The App branches API from Revyl — 2 operation(s) for app branches.
  name: Revyl App branches API
  phrasing_intents:
  - id: list_branches_api_v1_apps__app_id__branches_get
    intent: List an app's branches
    question: Which branches exist for my app?
  - id: create_branch_api_v1_apps__app_id__branches_post
    intent: Create a branch
    question: How do I create a new branch in my app?
  - id: get_branch_api_v1_apps__app_id__branches__branch_id__get
    intent: Get a branch
    question: What is the name and pinned build of a branch?
  - id: update_branch_api_v1_apps__app_id__branches__branch_id__patch
    intent: Rename or pin a branch
    question: How do I rename an existing branch?
  phrasing_ops: 4
  slug: revyl-app-branches-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Apps API from Revyl — 14 operation(s) for apps.
  name: Revyl Apps API
  phrasing_intents:
  - id: list_apps_api_v1_apps__get
    intent: List apps in the organization
    question: Which apps exist in my organization?
  - id: create_app_api_v1_apps__post
    intent: Create an app
    question: How do I create a new app for my organization?
  - id: delete_build_api_v1_apps_builds__version_id__delete
    intent: Delete a build (soft-delete)
    question: How do I remove a build without deleting its app?
  - id: get_build_api_v1_apps_builds__version_id__get
    intent: Get a build
    question: What are the details of a specific build?
  - id: complete_build_upload_api_v1_apps_builds__version_id__complete_upload_post
    intent: Finalize an uploaded build artifact
    question: What happens after I upload a build artifact?
  - id: extract_build_package_id_api_v1_apps_builds__version_id__extract_package_id_post
    intent: Extract a build's package identifier
    question: How do I find the package name of an uploaded build?
  - id: get_build_runs_api_v1_apps_builds__version_id__runs_get
    intent: Get a build's run history
    question: Which builds ran for a given version?
  - id: resolve_build_api_v1_apps_resolve_post
    intent: Resolve a build selector
    question: How do I find the latest build for a branch?
  phrasing_ops: 18
  slug: revyl-apps-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Async Test Report API from Revyl — 2 operation(s) for async test report.
  name: Revyl Async Test Report API
  phrasing_intents:
  - id: generate_shareable_report_link_by_session_api_v1_report_async_run_generate_shareable_report_link_by_session_post
    intent: Generate a shareable link for a device session
    question: How do I share a test report from a device session?
  - id: generate_shareable_report_link_by_task_api_v1_report_async_run_generate_shareable_report_link_by_task_post
    intent: Generate a shareable link for a test task
    question: Can I get a shareable report link from a test task ID?
  phrasing_ops: 2
  slug: revyl-async-test-report-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Build Caches API from Revyl — 2 operation(s) for build caches.
  name: Revyl Build Caches API
  phrasing_intents:
  - id: list_build_caches_api_v1_apps_build_caches_get
    intent: List build caches
    question: Which build caches are stored for my organization?
  - id: delete_build_cache_api_v1_apps_build_caches__key__delete
    intent: Evict a build cache
    question: How do I force a rebuild by removing a stored build cache?
  phrasing_ops: 2
  slug: revyl-build-caches-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Code Execution Scripts API from Revyl — 3 operation(s) for code execution scripts.
  name: Revyl Code Execution Scripts API
  phrasing_intents:
  - id: list_scripts_api_v1_tests_scripts_get
    intent: List test scripts
    question: Which test scripts do I have access to?
  - id: create_script_api_v1_tests_scripts_post
    intent: Create a test script
    question: How do I add a new test script?
  - id: delete_script_api_v1_tests_scripts__script_id__delete
    intent: Delete a test script
    question: How do I delete a test script I own?
  - id: get_script_api_v1_tests_scripts__script_id__get
    intent: Get a test script
    question: What code does a particular test script contain?
  - id: update_script_api_v1_tests_scripts__script_id__put
    intent: Update a test script
    question: How do I change the code of an existing test script?
  - id: get_script_usage_api_v1_tests_scripts__script_id__tests_get
    intent: Find tests that use a script
    question: Which tests use a given script as a step?
  phrasing_ops: 6
  slug: revyl-code-execution-scripts-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Custom Variables API from Revyl — 7 operation(s) for custom variables.
  name: Revyl Custom Variables API
  phrasing_intents:
  - id: add_variable_endpoint_api_v1_variables_custom_add_post
    intent: Add a custom variable to a test
    question: How do I add a custom variable to a test with a secret flag?
  - id: check_variable_exists_endpoint_api_v1_variables_custom_check_exists_get
    intent: Check if a custom variable exists
    question: Does a custom variable with a given name exist for my test?
  - id: delete_variable_endpoint_api_v1_variables_custom_delete_delete
    intent: Delete a custom variable
    question: How do I remove one custom variable from a test?
  - id: delete_all_variables_endpoint_api_v1_variables_custom_delete_all_delete
    intent: Delete all custom variables for a test
    question: How do I wipe every custom variable from a test?
  - id: read_variables_endpoint_api_v1_variables_custom_read_variables_get
    intent: List custom variables for a test
    question: What custom variables are set on a test?
  - id: update_variable_endpoint_api_v1_variables_custom_update__variable_id__put
    intent: Update a custom variable by ID
    question: How do I rename or change the value of a custom variable by its ID?
  - id: update_variable_value_endpoint_api_v1_variables_custom_update_value_put
    intent: Update a custom variable's value by stable ID
    question: How do I change the value of a custom variable using its stable ID?
  phrasing_ops: 7
  slug: revyl-custom-variables-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Execution API from Revyl — 16 operation(s) for execution.
  name: Revyl Execution API
  phrasing_intents:
  - id: billing_plan_api_v1_execution_billing_plan_get
    intent: Read the organization's billing plan
    question: What billing plan is my organization on?
  - id: list_computers_api_v1_execution_computers_get
    intent: List assigned computers
    question: Which computers are assigned to my organization?
  - id: open_computer_shell_session_api_v1_execution_computers__instance_id__shell_sessions_post
    intent: Open a shell on an assigned computer
    question: How do I open a shell on a computer assigned to my organization?
  - id: proxy_worker_request_get_api_v1_execution_device_proxy__workflow_run_id___action__get
    intent: Proxy a GET device action to the worker
    question: Can I fetch a device screenshot through the worker?
  - id: proxy_worker_request_post_api_v1_execution_device_proxy__workflow_run_id___action__post
    intent: Proxy a POST device action to the worker
    question: Can I tap or swipe on a device through the worker?
  - id: get_active_device_sessions_api_v1_execution_device_sessions_active_get
    intent: List active device sessions
    question: Which device sessions are live or queued right now?
  - id: get_session_history_api_v1_execution_device_sessions_history_get
    intent: Search device session history
    question: What device sessions ran against a particular app?
  - id: get_device_session_by_id_api_v1_execution_device_sessions__session_id__get
    intent: Get a device session
    question: What happened in a specific device session?
  phrasing_ops: 17
  slug: revyl-execution-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Explorations API from Revyl — 4 operation(s) for explorations.
  name: Revyl Explorations API
  phrasing_intents:
  - id: launch_exploration_api_v1_explorations_apps__app_id__post
    intent: Launch an exploration run for an app
    question: How do I start a new exploration run for one of my apps?
  - id: get_exploration_api_v1_explorations__run_id__get
    intent: Get an exploration run
    question: What is the status of an exploration run?
  - id: cancel_exploration_api_v1_explorations__run_id__cancel_post
    intent: Cancel an exploration run
    question: How do I stop an exploration that is still running?
  - id: get_exploration_report_api_v1_explorations__run_id__report_get
    intent: Get an exploration run report
    question: Can I see a per-lane report for an exploration?
  phrasing_ops: 4
  slug: revyl-explorations-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Global Variables API from Revyl — 2 operation(s) for global variables.
  name: Revyl Global Variables API
  phrasing_intents:
  - id: list_global_variables_api_v1_variables_global_get
    intent: List global variables
    question: What global variables are set for my organization?
  - id: add_global_variable_api_v1_variables_global_post
    intent: Create a global variable
    question: How do I add a new global variable?
  - id: delete_global_variable_api_v1_variables_global__variable_id__delete
    intent: Delete a global variable
    question: How do I remove a global variable?
  - id: update_global_variable_api_v1_variables_global__variable_id__put
    intent: Update a global variable
    question: How do I change the value of an existing global variable?
  phrasing_ops: 4
  slug: revyl-global-variables-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The hotreload API from Revyl — 3 operation(s) for hotreload.
  name: Revyl Hotreload API
  phrasing_intents:
  - id: create_hotreload_relay_api_v1_hotreload_relays_post
    intent: Create a hotreload relay
    question: How do I set up a new hotreload relay?
  - id: revoke_hotreload_relay_api_v1_hotreload_relays__relay_id__delete
    intent: Revoke a hotreload relay
    question: How do I stop a hotreload relay?
  - id: heartbeat_hotreload_relay_api_v1_hotreload_relays__relay_id__heartbeat_post
    intent: Send a heartbeat to a hotreload relay
    question: How do I keep a hotreload relay alive?
  phrasing_ops: 3
  slug: revyl-hotreload-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Integrations - GitHub App API from Revyl — 2 operation(s) for integrations - github app.
  name: Revyl Integrations - GitHub App API
  phrasing_intents:
  - id: get_github_install_url_api_v1_integrations_github_install_url_get
    intent: Get the GitHub App install URL
    question: How do I install the GitHub App for my organization?
  - id: get_organization_repositories_api_v1_integrations_github_repositories_get
    intent: List GitHub repositories the app can see
    question: Which GitHub repositories can my organization's GitHub App access?
  phrasing_ops: 2
  slug: revyl-integrations-github-app-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Integrations - GitLab API from Revyl — 3 operation(s) for integrations - gitlab.
  name: Revyl Integrations - GitLab API
  phrasing_intents:
  - id: get_gitlab_connection_api_v1_integrations_gitlab_connection_get
    intent: Get the GitLab connection
    question: Is my GitLab account connected to Revyl?
  - id: connect_gitlab_api_v1_integrations_gitlab_connection_put
    intent: Connect a GitLab account
    question: How do I connect my GitLab account?
  - id: list_gitlab_repositories_api_v1_integrations_gitlab_repositories_get
    intent: List connected GitLab repositories
    question: Which GitLab repositories are connected?
  - id: get_gitlab_webhook_status_api_v1_integrations_gitlab_webhook_get
    intent: Check a GitLab webhook
    question: Is the GitLab webhook enabled for a repo?
  phrasing_ops: 4
  slug: revyl-integrations-gitlab-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The iOS StoreKit Config API from Revyl — 1 operation(s) for ios storekit config.
  name: Revyl iOS StoreKit Config API
  phrasing_intents:
  - id: delete_ios_storekit_config_ref_api_v1_variables_ios_storekit_refs_delete
    intent: Remove the StoreKit config reference
    question: How do I unlink the StoreKit config from a scope?
  - id: get_ios_storekit_config_ref_api_v1_variables_ios_storekit_refs_get
    intent: Get the StoreKit config reference
    question: What file ID is my app's StoreKit configuration linked to?
  - id: upsert_ios_storekit_config_ref_api_v1_variables_ios_storekit_refs_put
    intent: Set the StoreKit config reference
    question: How do I point my app at a StoreKit configuration file?
  phrasing_ops: 3
  slug: revyl-ios-storekit-config-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Modules API from Revyl — 8 operation(s) for modules.
  name: Revyl Modules API
  phrasing_intents:
  - id: create_module_api_v1_modules_create_post
    intent: Create a module from blocks
    question: How do I build a new module from a set of blocks?
  - id: delete_module_api_v1_modules_delete__module_id__delete
    intent: Delete a module
    question: How do I delete a module I no longer use?
  - id: list_modules_api_v1_modules_list_get
    intent: List my organization's modules
    question: Which modules does my organization have?
  - id: update_module_api_v1_modules_update__module_id__put
    intent: Update an existing module
    question: How do I rename an existing module?
  - id: get_module_api_v1_modules__module_id__get
    intent: Get a module by ID
    question: What blocks and name does a specific module have?
  - id: restore_module_version_api_v1_modules__module_id__restore_post
    intent: Restore a module to a previous version
    question: How do I roll back a module to an earlier version?
  - id: get_module_usage_api_v1_modules__module_id__tests_get
    intent: Find tests that use a module
    question: Which tests depend on a particular module?
  - id: get_module_versions_api_v1_modules__module_id__versions_get
    intent: List a module's version history
    question: What versions has a module had?
  phrasing_ops: 8
  slug: revyl-modules-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Org Files API from Revyl — 6 operation(s) for org files.
  name: Revyl Org Files API
  phrasing_intents:
  - id: list_org_files_api_v1_files__get
    intent: List my organization's files
    question: Which files are in my organization's file storage?
  - id: get_upload_url_api_v1_files_upload_url_post
    intent: Upload a new file to my organization
    question: How do I upload a new file to my organization's storage?
  - id: delete_org_file_api_v1_files__file_id__delete
    intent: Delete an organization file
    question: How do I delete a file from my organization's storage?
  - id: update_org_file_api_v1_files__file_id__put
    intent: Rename or redescribe an organization file
    question: Can I change the name or description of a file in my organization?
  - id: complete_upload_api_v1_files__file_id__complete_upload_post
    intent: Confirm an uploaded file is ready
    question: How do I mark an uploaded file as ready?
  - id: get_file_download_url_api_v1_files__file_id__download_url_get
    intent: Get a download link for an organization file
    question: Can I download a file from my organization's storage?
  - id: get_replace_url_api_v1_files__file_id__replace_url_put
    intent: Replace an existing organization file
    question: How do I replace the content of an existing file in my organization?
  phrasing_ops: 7
  slug: revyl-org-files-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Org Launch Environment Variables API from Revyl — 3 operation(s) for org launch environment variables.
  name: Revyl Org Launch Environment Variables API
  phrasing_intents:
  - id: list_org_launch_env_vars_api_v1_variables_org_launch_env_get
    intent: List app launch environment variables
    question: Which launch-time environment variables are set for my app?
  - id: add_org_launch_env_var_api_v1_variables_org_launch_env_post
    intent: Add an app launch environment variable
    question: How do I add a new variable that runs when my app launches?
  - id: list_test_launch_env_var_attachments_api_v1_variables_org_launch_env_test_attachments_get
    intent: List launch variables attached to a test
    question: Which launch environment variables are attached to a given test?
  - id: replace_test_launch_env_var_attachments_api_v1_variables_org_launch_env_test_attachments_put
    intent: Attach launch variables to a test
    question: How do I attach specific launch variables to a test?
  - id: delete_org_launch_env_var_api_v1_variables_org_launch_env__env_var_id__delete
    intent: Delete an app launch environment variable
    question: How do I remove a launch variable from my app?
  - id: update_org_launch_env_var_api_v1_variables_org_launch_env__env_var_id__put
    intent: Update an app launch environment variable
    question: Can I change the value of an existing launch variable?
  phrasing_ops: 6
  slug: revyl-org-launch-environment-variables-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Organization API from Revyl — 1 operation(s) for organization.
  name: Revyl Organization API
  phrasing_intents:
  - id: list_organization_members_api_v1_entity_orgs_members_get
    intent: List members of an organization
    question: Who are the members of my organization?
  phrasing_ops: 1
  slug: revyl-organization-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The project-configuration API from Revyl — 5 operation(s) for project-configuration.
  name: Revyl Project Configuration API
  phrasing_intents:
  - id: list_repository_projects_api_v1_projects_catalog_post
    intent: List canonical projects in a repository
    question: Which canonical projects exist in a repository after access is verified?
  - id: replace_project_configuration_api_v1_projects__project_id__configuration_put
    intent: Replace a project's canonical configuration
    question: How do I atomically replace a project's full Revyl configuration?
  - id: read_project_configuration_api_v1_projects__project_id__configuration_read_post
    intent: Read a project's canonical configuration
    question: What does the canonical configuration of a project look like?
  - id: validate_project_configuration_api_v1_projects__project_id__configuration_validate_post
    intent: Validate a project configuration candidate
    question: Can I check a candidate configuration for meaning and references without saving it?
  - id: get_project_cursor_proof_authorization_api_v1_projects__project_id__cursor_proof_authorization_get
    intent: Check Cursor proof authority on a project
    question: Does this project currently require Cursor proof authority?
  - id: put_project_cursor_proof_authorization_api_v1_projects__project_id__cursor_proof_authorization_put
    intent: Authorize Cursor proof on a project
    question: How do I authorize Cursor to prove changes on a project without changing its config?
  phrasing_ops: 6
  slug: revyl-project-configuration-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The public API from Revyl — 28 operation(s) for public.
  name: Revyl Public API
  phrasing_intents:
  - id: list_apps_api_v1_apps__get
    intent: List apps in the organization
    question: Which apps exist in my organization?
  - id: create_app_api_v1_apps__post
    intent: Create an app
    question: How do I create a new app for a platform?
  - id: list_build_caches_api_v1_apps_build_caches_get
    intent: List stored build caches
    question: What build caches are stored for my apps?
  - id: delete_build_cache_api_v1_apps_build_caches__key__delete
    intent: Evict a build cache
    question: How do I force the next build to run cold by evicting a build cache?
  - id: delete_build_api_v1_apps_builds__version_id__delete
    intent: Delete a build
    question: How do I delete a build I no longer need?
  - id: get_build_api_v1_apps_builds__version_id__get
    intent: Get a build
    question: What metadata is stored for a specific build?
  - id: complete_build_upload_api_v1_apps_builds__version_id__complete_upload_post
    intent: Finalize an uploaded build
    question: How do I validate an uploaded build artifact and finalize its metadata?
  - id: extract_build_package_id_api_v1_apps_builds__version_id__extract_package_id_post
    intent: Extract a build's package identifier
    question: How do I find the package identifier inside an uploaded build artifact?
  phrasing_ops: 34
  slug: revyl-public-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Recording Compilation API from Revyl — 2 operation(s) for recording compilation.
  name: Revyl Recording Compilation API
  phrasing_intents:
  - id: start_compile_api_v1_recordings_compile_post
    intent: Compile a recording session
    question: How do I compile a recording session into a report?
  - id: get_compile_status_api_v1_recordings_compile__job_id__get
    intent: Check a recording compilation job
    question: Has my recording compilation finished?
  phrasing_ops: 2
  slug: revyl-recording-compilation-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Remote Builds API from Revyl — 6 operation(s) for remote builds.
  name: Revyl Remote Builds API
  phrasing_intents:
  - id: trigger_remote_build_api_v1_apps_remote_post
    intent: Trigger a sandbox-backed remote build
    question: How do I trigger a sandbox build for a branch through the remote API?
  - id: check_build_runners_available_api_v1_apps_remote_runners_available_get
    intent: Check sandbox build capacity
    question: Is there sandbox build capacity for my organization right now?
  - id: get_source_upload_url_api_v1_apps_remote_upload_url_post
    intent: Get a presigned URL for a source archive
    question: How do I upload the source archive for a remote build?
  - id: cancel_remote_build_api_v1_apps_remote__build_job_id__delete
    intent: Cancel a remote build
    question: How do I cancel a queued or running remote build?
  - id: get_remote_build_logs_api_v1_apps_remote__build_job_id__logs_get
    intent: Get structured logs for a remote build
    question: Where do I read the structured logs of a sandbox-backed remote build?
  - id: get_remote_build_status_api_v1_apps_remote__build_job_id__status_get
    intent: Poll the status of a remote build
    question: Has my sandbox-backed remote build finished yet?
  phrasing_ops: 6
  slug: revyl-remote-builds-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Reports V3 API from Revyl — 3 operation(s) for reports v3.
  name: Revyl Reports V3 API
  phrasing_intents:
  - id: get_report_context_by_execution_api_v1_reports_v3_reports_by_execution__execution_id__context_get
    intent: Get a high-context report for an execution
    question: Can I get a full report context for a test execution, including steps and LLM calls?
  - id: get_report_context_by_session_api_v1_reports_v3_reports_by_session__session_id__context_get
    intent: Get a high-context report for a device session
    question: How do I get a report context for a device session instead of an execution?
  - id: get_device_logs_download_url_api_v1_reports_v3_reports__report_id__device_logs_get
    intent: Get a download URL for device logs
    question: Where do I get a presigned link to download a report's device logs?
  phrasing_ops: 3
  slug: revyl-reports-v3-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Support API from Revyl — 1 operation(s) for support.
  name: Revyl Support API
  phrasing_intents:
  - id: create_support_request
    intent: Open a support request
    question: How do I file a support request from my app?
  phrasing_ops: 1
  slug: revyl-support-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Tags API from Revyl — 5 operation(s) for tags.
  name: Revyl Tags API
  phrasing_intents:
  - id: list_tags_api_v1_tests_tags_get
    intent: List test tags with usage counts
    question: Which tags are used most across my tests?
  - id: create_tag_api_v1_tests_tags_post
    intent: Create a test tag
    question: How do I create a new tag for my tests?
  - id: bulk_sync_test_tags_api_v1_tests_tags_tests_bulk_sync_post
    intent: Bulk add and remove tags on tests
    question: How do I add several tags to many tests at once?
  - id: get_test_tags_api_v1_tests_tags_tests__test_id__get
    intent: Get tags on a test
    question: What tags are on a specific test?
  - id: sync_test_tags_api_v1_tests_tags_tests__test_id__sync_post
    intent: Replace a test's tags
    question: How do I set exactly which tags a test has?
  - id: delete_tag_api_v1_tests_tags__tag_id__delete
    intent: Delete a test tag
    question: How do I delete a tag I no longer use?
  - id: update_tag_api_v1_tests_tags__tag_id__patch
    intent: Rename or recolor a test tag
    question: Can I rename a tag that's used on many tests?
  phrasing_ops: 7
  slug: revyl-tags-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Tests API from Revyl — 14 operation(s) for tests.
  name: Revyl Tests API
  phrasing_intents:
  - id: execute_test_id_async_api_v1_execution_api_execute_test_id_async_post
    intent: Run a test asynchronously
    question: How do I trigger a test run on a specific device model and OS version?
  - id: cancel_test_api_v1_execution_tests_status_cancel__task_id__post
    intent: Cancel a running test execution
    question: How do I stop a test that is still running?
  - id: create_test_endpoint_api_v1_tests_create_post
    intent: Create a test
    question: How do I create a new test with a specific name and app?
  - id: delete_test_endpoint_api_v1_tests_delete__test_id__delete
    intent: Delete a test
    question: How do I delete a test and its associated data?
  - id: duplicate_test_endpoint_api_v1_tests_duplicate_post
    intent: Duplicate a test
    question: How do I make a copy of an existing test?
  - id: get_simple_tests_endpoint_api_v1_tests_get_simple_tests_get
    intent: List test cases with metadata
    question: Which test cases are available for a platform?
  - id: get_test_by_id_endpoint_api_v1_tests_get_test_by_id__test_id__get
    intent: Get a test by ID
    question: What are the details of one test?
  - id: get_test_enhanced_history_api_v1_tests_get_test_enhanced_history_get
    intent: Get enhanced execution history for a test
    question: How has a test performed over time with full tracking?
  phrasing_ops: 14
  slug: revyl-tests-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The User API from Revyl — 5 operation(s) for user.
  name: Revyl User API
  phrasing_intents:
  - id: create_cli_device_authorization_endpoint_api_v1_entity_users_cli_device_authorizations_post
    intent: Start a browser approval for a CLI login
    question: How does a CLI that can't open a browser get a credential?
  - id: redeem_cli_device_credential_endpoint_api_v1_entity_users_cli_device_authorizations_credentials_post
    intent: Redeem a CLI device code for a credential
    question: How does the CLI get the credential after the user approves?
  - id: get_dashboard_metrics_endpoint_api_v1_entity_users_get_dashboard_metrics_get
    intent: Get test and workflow metrics
    question: How many tests and workflows does my account have, and how are they trending?
  - id: get_user_uuid_endpoint_api_v1_entity_users_get_user_uuid_get
    intent: Get my user ID
    question: What is my user ID when using a service key?
  - id: revoke_cli_api_key_endpoint_api_v1_entity_users_revoke_cli_api_key_post
    intent: Revoke my machine's CLI API key
    question: How do I revoke the CLI API key my machine was issued?
  phrasing_ops: 5
  slug: revyl-user-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Workflow Share API from Revyl — 2 operation(s) for workflow share.
  name: Revyl Workflow Share API
  phrasing_intents:
  - id: generate_workflow_shareable_link_api_v1_workflows_share_generate_shareable_link_post
    intent: Generate a shareable link for a workflow
    question: How do I share a workflow report with someone who isn't signed in?
  - id: get_unified_workflow_report_api_v1_workflows_share_unified_report_post
    intent: Get a workflow report by share token
    question: Can I fetch a workflow report using a share token?
  phrasing_ops: 2
  slug: revyl-workflow-share-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Workflow Status API from Revyl — 2 operation(s) for workflow status.
  name: Revyl Workflow Status API
  phrasing_intents:
  - id: get_workflow_execution_history_api_v1_workflows_status_history__workflow_id__get
    intent: Get a workflow's execution history
    question: What steps has a workflow run through over time?
  - id: get_workflow_status_api_v1_workflows_status__task_id__get
    intent: Get a workflow execution's real-time status
    question: Is a specific workflow execution still running?
  phrasing_ops: 2
  slug: revyl-workflow-status-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The Workflows API from Revyl — 13 operation(s) for workflows.
  name: Revyl Workflows API
  phrasing_intents:
  - id: queue_workflow_execution_api_v1_workflow_executions_post
    intent: Queue a workflow run
    question: How do I kick off a workflow run for a branch?
  - id: create_workflow_api_v1_workflows_create_post
    intent: Create a workflow
    question: How do I create a new workflow from a list of tests?
  - id: delete_workflow_endpoint_api_v1_workflows_delete__workflow_id__delete
    intent: Delete a workflow
    question: How do I soft delete a workflow?
  - id: get_workflow_info_lightweight_api_v1_workflows_get_info__workflow_id__get
    intent: Get lightweight workflow info
    question: What tests and platforms does a workflow run on, without the metrics?
  - id: get_workflows_with_last_status_api_v1_workflows_get_with_last_status_get
    intent: List workflows with last status
    question: Which workflows last ran green or red?
  - id: get_workflow_info_endpoint_api_v1_workflows_get_workflow_info_get
    intent: Get full workflow info
    question: What are the full details of a workflow, including quarantined tests?
  - id: update_workflow_build_config_api_v1_workflows_update_build_config__workflow_id__put
    intent: Update a workflow's build config
    question: How do I change the build config a workflow uses?
  - id: update_workflow_location_config_api_v1_workflows_update_location_config__workflow_id__put
    intent: Update a workflow's location config
    question: How do I change where a workflow runs?
  phrasing_ops: 13
  slug: revyl-workflows-api
- baseURL: https://api.revyl.com
  baseurl_source: declared
  description: The YAML Operations API from Revyl — 1 operation(s) for yaml operations.
  name: Revyl YAML Operations API
  phrasing_intents:
  - id: create_test_from_blocks_api_v1_tests_yaml_from_blocks_post
    intent: Create a test from blocks
    question: How do I build a test from a list of blocks and metadata?
  phrasing_ops: 1
  slug: revyl-yaml-operations-api
artifact_total: 109
common:
- group: other
  href: https://artifacts.apis.io/revyl/capabilities/revyl-capability-edges.yml
  title: Revyl Business Capability Map
  type: CapabilityMap
  url: capabilities/revyl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revyl/agentic-access/revyl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revyl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/revyl/plans/revyl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revyl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/revyl/rules/revyl-rules.yml
  title: ''
  type: Spectral
  url: rules/revyl-rules.yml
- group: design
  href: https://artifacts.apis.io/revyl/json-ld/revyl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revyl-context.jsonld
- group: design
  href: https://artifacts.apis.io/revyl/vocabulary/revyl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revyl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/revyl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/revyl/data-model/revyl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revyl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/revyl/changelog/revyl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revyl-changelog.yml
- group: design
  href: https://artifacts.apis.io/revyl/errors/revyl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revyl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revyl/conformance/revyl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revyl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revyl/llms/revyl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revyl-llms.txt
- group: other
  href: https://artifacts.apis.io/revyl/a2a/revyl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/revyl-a2a.yml
- group: build
  href: https://artifacts.apis.io/revyl/mcp/revyl-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/revyl-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/revyl/mcp/revyl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revyl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/revyl/well-known/revyl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revyl-well-known.yml
- group: other
  href: https://artifacts.apis.io/revyl/hosts/revyl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revyl-hosts.yml
- group: other
  href: https://artifacts.apis.io/revyl/vendors/revyl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revyl-vendors.yml
- group: build
  href: https://artifacts.apis.io/revyl/packages/revyl-packages.yml
  title: ''
  type: SDKs
  url: packages/revyl-packages.yml
- group: build
  href: https://artifacts.apis.io/revyl/packages/revyl-packages.yml
  title: ''
  type: Packages
  url: packages/revyl-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RevylAI
- group: operate
  title: ''
  type: ChangeLog
  url: https://revyl.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.revyl.ai/integrations/github
- group: auth
  href: https://artifacts.apis.io/revyl/authentication/revyl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revyl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/revyl/security/revyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revyl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revyl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.revyl.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.revyl.com/get-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://revyl.com/company/about
- group: company
  title: ''
  type: Blog
  url: https://revyl.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://revyl.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.revyl.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revyl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revyl.com/privacy
- group: commercial
  href: https://artifacts.apis.io/revyl/terms/revyl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revyl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revyl/privacy/revyl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revyl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revyl/eligibility/revyl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revyl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revyl/ai-preferences/revyl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revyl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revyl/data-license/revyl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revyl-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revylai/revyl-swift-cloud-agent-starter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revylai/atlas-review-lenses
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revylai/revstack
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.revyl.com/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.revyl.com/mcp
  - status: 200
    url: https://revyl.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Revyl provides a mobile development platform that enables developers to build, test, and deploy mobile applications entirely in the cloud. The platform offers cloud‑based iOS and Android devices, AI‑driven agents for code validation, and a visual Atlas that captures runtime evidence as living product context. Revyl’s solutions cover the full software lifecycle—from build and integration to testing, release readiness, and cross‑platform exploration—catering to developers, product designers, QA teams, and enterprises seeking scalable, automated mobile testing and CI coverage.
finops:
- has_sources: true
  method: derived
  name: Revyl Finops
  primary_unit: subscription
  service_category: ''
  slug: revyl-finops
  template: false
image: https://revyl.com/og-image.png
json_schemas:
- name: AppResponse
  property_count: 26
  slug: revyl-app-response
- name: AtlasAnnotationAnchorPreviewResponse
  property_count: 8
  slug: revyl-atlas-annotation-anchor-preview-response
- name: AtlasAnnotationComment
  property_count: 11
  slug: revyl-atlas-annotation-comment
- name: AtlasAnnotationReplyRequest
  property_count: 5
  slug: revyl-atlas-annotation-reply-request
- name: AtlasSessionAnnotationAnchorPreviewResponse
  property_count: 11
  slug: revyl-atlas-session-annotation-anchor-preview-response
- name: AtlasSessionGroundedAnnotationThreadCreateRequest
  property_count: 8
  slug: revyl-atlas-session-grounded-annotation-thread-create-request
- name: AtlasV2GraphResponse
  property_count: 12
  slug: revyl-atlas-v2-graph-response
- name: BuildBranchCreateRequest
  property_count: 1
  slug: revyl-build-branch-create-request
- name: BuildBranchListResponse
  property_count: 7
  slug: revyl-build-branch-list-response
- name: BuildBranchResponse
  property_count: 7
  slug: revyl-build-branch-response
- name: BuildBranchUpdateRequest
  property_count: 2
  slug: revyl-build-branch-update-request
- name: BuildCacheDeleteResponse
  property_count: 2
  slug: revyl-build-cache-delete-response
- name: BuildCacheListResponse
  property_count: 1
  slug: revyl-build-cache-list-response
- name: BuildFromUrlRequest
  property_count: 9
  slug: revyl-build-from-url-request
- name: BuildMultipartUploadResumeResponse
  property_count: 8
  slug: revyl-build-multipart-upload-resume-response
- name: BuildMultipartUploadStartResponse
  property_count: 8
  slug: revyl-build-multipart-upload-start-response
- name: BuildResolutionResponse
  property_count: 13
  slug: revyl-build-resolution-response
- name: BuildResponse
  property_count: 16
  slug: revyl-build-response
- name: CheckVariableExistsResponse
  property_count: 3
  slug: revyl-check-variable-exists-response
- name: CodeExecutionScriptCreate
  property_count: 4
  slug: revyl-code-execution-script-create
- name: CodeExecutionScriptListResponse
  property_count: 2
  slug: revyl-code-execution-script-list-response
- name: CodeExecutionScript
  property_count: 9
  slug: revyl-code-execution-script
- name: CodeExecutionScriptUpdate
  property_count: 4
  slug: revyl-code-execution-script-update
- name: CreateModuleRequest
  property_count: 3
  slug: revyl-create-module-request
- name: DashboardMetrics
  property_count: 25
  slug: revyl-dashboard-metrics
- name: DeviceSessionDetailResponse
  property_count: 42
  slug: revyl-device-session-detail-response
- name: ExplorationCancelResponse
  property_count: 3
  slug: revyl-exploration-cancel-response
- name: ExplorationLaunchRequest
  property_count: 20
  slug: revyl-exploration-launch-request
- name: ExplorationLaunchResponse
  property_count: 2
  slug: revyl-exploration-launch-response
- name: ExplorationRunReportResponse
  property_count: 7
  slug: revyl-exploration-run-report-response
- name: ExplorationRunResponse
  property_count: 18
  slug: revyl-exploration-run-response
- name: GitHubInstallUrlResponse
  property_count: 2
  slug: revyl-git-hub-install-url-response
- name: GitlabConnectRequest
  property_count: 2
  slug: revyl-gitlab-connect-request
- name: GitlabConnectionSummary
  property_count: 9
  slug: revyl-gitlab-connection-summary
- name: GitlabRepositoryCatalog
  property_count: 3
  slug: revyl-gitlab-repository-catalog
- name: GitlabWebhookStatus
  property_count: 3
  slug: revyl-gitlab-webhook-status
- name: GlobalVariableCreate
  property_count: 4
  slug: revyl-global-variable-create
- name: GlobalVariableResponse
  property_count: 2
  slug: revyl-global-variable-response
- name: GlobalVariableUpdate
  property_count: 4
  slug: revyl-global-variable-update
- name: GlobalVariablesResponse
  property_count: 2
  slug: revyl-global-variables-response
- name: HotReloadRelayCreateRequest
  property_count: 2
  slug: revyl-hot-reload-relay-create-request
- name: HotReloadRelayHeartbeatResponse
  property_count: 3
  slug: revyl-hot-reload-relay-heartbeat-response
- name: HotReloadRelayResponse
  property_count: 6
  slug: revyl-hot-reload-relay-response
- name: HotReloadRelayRevokeResponse
  property_count: 2
  slug: revyl-hot-reload-relay-revoke-response
- name: IosStoreKitConfigRefResponse
  property_count: 2
  slug: revyl-ios-store-kit-config-ref-response
- name: IosStoreKitConfigRefUpsertRequest
  property_count: 4
  slug: revyl-ios-store-kit-config-ref-upsert-request
- name: ModuleRestoreVersionResponse
  property_count: 4
  slug: revyl-module-restore-version-response
- name: ModuleUsageResponse
  property_count: 2
  slug: revyl-module-usage-response
- name: ModuleVersionListResponse
  property_count: 2
  slug: revyl-module-version-list-response
- name: ModulesListResponse
  property_count: 2
  slug: revyl-modules-list-response
- name: OrgFile
  property_count: 10
  slug: revyl-org-file
- name: OrganizationRepositoriesResponse
  property_count: 4
  slug: revyl-organization-repositories-response
- name: ReportContextResponse
  property_count: 61
  slug: revyl-report-context-response
- name: ScriptUsageResponse
  property_count: 3
  slug: revyl-script-usage-response
- name: ShareableReportBySessionModel
  property_count: 3
  slug: revyl-shareable-report-by-session-model
- name: ShareableReportByTaskModel
  property_count: 3
  slug: revyl-shareable-report-by-task-model
- name: ShareableReportResponse
  property_count: 1
  slug: revyl-shareable-report-response
- name: StartDeviceInfo
  property_count: 35
  slug: revyl-start-device-info
- name: TestResourceResponse
  property_count: 39
  slug: revyl-test-resource-response
- name: Test
  property_count: 37
  slug: revyl-test
- name: UpdateModuleRequest
  property_count: 4
  slug: revyl-update-module-request
- name: UpdateVariableModel
  property_count: 4
  slug: revyl-update-variable-model
- name: UpdateVariableValueModel
  property_count: 2
  slug: revyl-update-variable-value-model
- name: VariableModel
  property_count: 4
  slug: revyl-variable-model
- name: VariableResponse
  property_count: 2
  slug: revyl-variable-response
- name: VariablesResponse
  property_count: 2
  slug: revyl-variables-response
jsonld:
- class_count: 120
  name: Revyl Context
  property_count: 357
  slug: revyl-context
layout: provider
mcp_servers:
- description: Remote MCP server at cognisim.main-kill-isr.mintlify.me.
  name: Revyl MCP Server
  slug: revyl-mcp-yml
modified: '2026-10-18'
name: Revyl
nav: Providers
network: true
overview: 'Revyl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including App Atlas API, App branches API, Apps API, and 28 more. Tagged areas include Company, Mobile, Development, Platform, and Cloud.


  The Revyl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Revyl''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Revyl Plans Pricing
  plan_count: 4
  slug: revyl-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Revyl API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 4
  slug: revyl-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.26
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/revyl/revyl-2026-11-03T142246.png
security:
- kind: authentication
  name: Revyl Authentication
  slug: revyl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Revyl Domain Security
  slug: revyl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: revyl-create-and-queue-workflow
  slug: revyl-create-and-queue-workflow
  url: https://artifacts.apis.io/revyl/skills/revyl-create-and-queue-workflow.md
- name: revyl-create-grounded-annotation-thread
  slug: revyl-create-grounded-annotation-thread
  url: https://artifacts.apis.io/revyl/skills/revyl-create-grounded-annotation-thread.md
- name: revyl-create-list-get-module
  slug: revyl-create-list-get-module
  url: https://artifacts.apis.io/revyl/skills/revyl-create-list-get-module.md
- name: revyl-upload-org-file
  slug: revyl-upload-org-file
  url: https://artifacts.apis.io/revyl/skills/revyl-upload-org-file.md
slug: revyl
tags:
- Company
- Mobile
- Development
- Platform
- Cloud
website: https://revyl.com/
---
