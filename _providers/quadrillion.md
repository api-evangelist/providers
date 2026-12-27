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
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 262
  human_in_the_loop: 9
  name: Quadrillion Agentic Access
  operation_count: 454
  slug: quadrillion-agentic-access
  summary_line: 454 operations · 262 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The account API from Quadrillion — 3 operation(s) for account.
  name: Quadrillion Account API
  phrasing_intents:
  - id: get_account_features_api_account_features_get
    intent: Check which features my account is entitled to
    question: Which features is my account entitled to?
  - id: get_model_catalog_api_account_models_get
    intent: Get the model catalog
    question: Which models are available to my account?
  - id: get_subscription_api_account_subscription_get
    intent: Get my subscription and usage
    question: What is my subscription plan and usage?
  phrasing_ops: 3
  slug: quadrillion-account-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The admin API from Quadrillion — 13 operation(s) for admin.
  name: Quadrillion Admin API
  phrasing_intents:
  - id: list_users_api_admin_users_get
    intent: List admin users
    question: Which users are registered in Quadrillion?
  - id: get_user_stats_api_admin_users_stats_get
    intent: Get user engagement stats
    question: What are my users' WAU, MAU and stickiness?
  - id: get_user_stats_timeseries_api_admin_users_stats_timeseries_get
    intent: Get per-day user stats over time
    question: How has daily active user count trended over the last 90 days?
  - id: get_active_users_api_admin_users_active_get
    intent: List users with recent model usage
    question: Which users made at least one model request in the last 30 days?
  - id: update_user_subscription_api_admin_users__user_id__subscription_put
    intent: Change a user's subscription plan
    question: How do I bump a user's usage limit or switch their plan?
  - id: revoke_user_sessions_api_admin_users__user_id__revoke_sessions_post
    intent: Invalidate a user's active sessions
    question: How do I force a user to re-authenticate right away?
  - id: create_org_api_admin_organizations_post
    intent: Create an enterprise organization
    question: How do I create a new enterprise organization?
  - id: list_orgs_api_admin_organizations_get
    intent: List enterprise organizations
    question: Which enterprise organizations exist in Quadrillion?
  phrasing_ops: 16
  slug: quadrillion-admin-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The api-keys API from Quadrillion — 3 operation(s) for api-keys.
  name: Quadrillion API Keys API
  phrasing_intents:
  - id: list_api_keys_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: create_api_key_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: validate_api_key_api_keys_validate_post
    intent: Validate an API key
    question: Is this API key valid and not revoked?
  - id: delete_api_key_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I revoke an API key?
  phrasing_ops: 4
  slug: quadrillion-api-keys-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The auth API from Quadrillion — 8 operation(s) for auth.
  name: Quadrillion Auth API
  phrasing_intents:
  - id: get_current_user_api_auth_me_get
    intent: Get my own user profile
    question: Who am I logged in as?
  - id: logout_api_auth_logout_post
    intent: Log myself out
    question: How do I log out of the dashboard?
  - id: preview_invitation_api_auth_orgs_invitations__token__get
    intent: Preview an organization invitation
    question: Can I see which role and org an invitation offers before accepting?
  - id: accept_invitation_api_auth_orgs_invitations__token__accept_post
    intent: Accept an organization invitation
    question: How do I accept an organization invitation?
  - id: start_api_auth_workos_start_get
    intent: Start WorkOS login for an organization
    question: How do I log in to a company's WorkOS tenant?
  - id: callback_api_auth_workos_callback_get
    intent: Complete the WorkOS login callback
    question: What happens after WorkOS sends me the code?
  - id: discover_api_auth_workos_discover_get
    intent: Route an email to its organization's SSO
    question: Does this email belong to a company with SSO?
  - id: webhook_api_auth_workos_webhook_post
    intent: Receive WorkOS SSO events
    question: How does the system provision users from an IdP push?
  phrasing_ops: 8
  slug: quadrillion-auth-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The autocomplete API from Quadrillion — 2 operation(s) for autocomplete.
  name: Quadrillion Autocomplete API
  phrasing_intents:
  - id: get_autocomplete_models_endpoint_autocomplete_models_get
    intent: List autocomplete models
    question: Which language models can I autocomplete against?
  - id: autocomplete_api_autocomplete_post
    intent: Autocomplete a notebook cell
    question: How do I get code suggestions for a cell in a notebook?
  phrasing_ops: 2
  slug: quadrillion-autocomplete-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The blobs API from Quadrillion — 4 operation(s) for blobs.
  name: Quadrillion Blobs API
  phrasing_intents:
  - id: upload_blob_blobs_upload_post
    intent: Upload a file as a blob
    question: How do I upload a file so I can serve it later?
  - id: serve_blob_blobs__uuid_str__get
    intent: Serve a stored blob
    question: How do I display an image stored as a blob?
  - id: download_blob_blobs__uuid_str__download_get
    intent: Download a stored blob
    question: How do I download a blob with the right filename?
  - id: save_blob_as_file_blobs__uuid_str__save_as_file_post
    intent: Save a stored blob as a file
    question: How do I save a stored blob as a file in my workspace?
  phrasing_ops: 4
  slug: quadrillion-blobs-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Cerebras API from Quadrillion — 1 operation(s) for cerebras.
  name: Quadrillion Cerebras API
  phrasing_intents:
  - id: proxy_response_cerebras_cerebras_chat_completions_post
    intent: Proxy requests to Cerebras chat completions
    question: How do I send a request to Cerebras chat completions through Quadrillion?
  phrasing_ops: 1
  slug: quadrillion-cerebras-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The ckg API from Quadrillion — 12 operation(s) for ckg.
  name: Quadrillion Ckg API
  phrasing_intents:
  - id: get_project_knowledge_summary_api_projects__project_id__knowledge_summary_get
    intent: Summarize a project's knowledge
    question: Can I get a summary of everything a project knows?
  - id: add_evidence_endpoint_api_evidence_post
    intent: Record a notebook evidence claim
    question: How do I record a variable's value as evidence from a notebook?
  - id: list_project_claims_api_projects__project_id__claims_get
    intent: List a project's claims
    question: What claims exist in a project?
  - id: get_claim_endpoint_api_claims__claim_id__get
    intent: Get a single claim
    question: What sources back a specific claim?
  - id: delete_claim_endpoint_api_claims__claim_id__delete
    intent: Soft delete a claim
    question: How do I delete a finding from a project?
  - id: get_claim_dag_endpoint_api_claims__claim_id__dag_get
    intent: Get a claim's DAG neighborhood
    question: Which claims support or contradict a given claim?
  - id: update_tabular_sort_endpoint_api_projects__project_id__claims__claim_id__tabular_sort_patch
    intent: Change the row sort of a tabular claim
    question: How do I reorder the rows of a table claim?
  - id: review_claim_endpoint_api_claims__claim_id__review_post
    intent: Accept or reject a single claim
    question: How do I accept or reject one finding from the knowledge panel?
  phrasing_ops: 13
  slug: quadrillion-ckg-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The compute API from Quadrillion — 2 operation(s) for compute.
  name: Quadrillion Compute API
  phrasing_intents:
  - id: list_compute_capabilities_api_compute_capabilities_get
    intent: List compute partition capabilities
    question: Which compute partitions are available in my runtime?
  - id: resolve_compute_resources_api_compute_resolve_post
    intent: Resolve compute traits to a partition
    question: How do I find the best-fit compute partition for a set of traits?
  phrasing_ops: 2
  slug: quadrillion-compute-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The credentials API from Quadrillion — 2 operation(s) for credentials.
  name: Quadrillion Credentials API
  phrasing_intents:
  - id: get_credentials_status_api_credentials_status_get
    intent: Check the status of my stored credentials
    question: Which of my stored credentials are currently set?
  - id: store_credential_handler_api_credentials__key__put
    intent: Store a credential
    question: How do I save a new credential?
  - id: delete_credential_handler_api_credentials__key__delete
    intent: Delete a credential
    question: How do I remove a stored credential?
  phrasing_ops: 3
  slug: quadrillion-credentials-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The execution API from Quadrillion — 2 operation(s) for execution.
  name: Quadrillion Execution API
  phrasing_intents:
  - id: replay_execution_output_execute__execution_id__replay_get
    intent: Replay a cell's execution output
    question: How do I recover output chunks a notebook client missed while disconnected?
  - id: execute_execute_post
    intent: Execute a notebook cell
    question: How do I run a single cell in a notebook?
  phrasing_ops: 2
  slug: quadrillion-execution-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The files API from Quadrillion — 10 operation(s) for files.
  name: Quadrillion Files API
  phrasing_intents:
  - id: list_files_v1_kernel_files_list_post
    intent: List files in the NFS filesystem
    question: What files are in my NFS filesystem?
  - id: read_file_v1_kernel_files_read_post
    intent: Read a file from the NFS filesystem
    question: How do I read a file stored on the kernel NFS filesystem?
  - id: write_file_v1_kernel_files_write_post
    intent: Write a file to the NFS filesystem
    question: How do I save a file to the kernel NFS filesystem?
  - id: create_folder_v1_kernel_files_mkdir_post
    intent: Create a folder on the NFS filesystem
    question: How do I create a folder on the kernel NFS filesystem?
  - id: delete_path_v1_kernel_files_delete_post
    intent: Delete a file or folder from the NFS filesystem
    question: How do I delete a file or folder from the kernel NFS filesystem?
  - id: rename_path_v1_kernel_files_rename_post
    intent: Rename or move a file or folder
    question: How do I rename a file on the kernel NFS filesystem?
  - id: duplicate_path_v1_kernel_files_duplicate_post
    intent: Duplicate a file or folder
    question: How do I make a copy of a file or folder on the kernel NFS filesystem?
  - id: check_path_v1_kernel_files_check_post
    intent: Check if a path exists on the NFS filesystem
    question: Is a given path on my NFS filesystem?
  phrasing_ops: 10
  slug: quadrillion-files-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The filesystems API from Quadrillion — 3 operation(s) for filesystems.
  name: Quadrillion Filesystems API
  phrasing_intents:
  - id: list_filesystems_api_filesystems_get
    intent: List my filesystems
    question: Which filesystems do I have in Quadrillion?
  - id: create_filesystem_api_filesystems_post
    intent: Create my default filesystem
    question: How do I get a default filesystem if I don't have one?
  - id: get_default_api_filesystems_default_get
    intent: Get my default filesystem
    question: What is my default filesystem, and can it be created automatically?
  - id: delete_filesystem_api_filesystems__fs_id__delete
    intent: Delete a filesystem
    question: How do I delete a filesystem I no longer need?
  phrasing_ops: 4
  slug: quadrillion-filesystems-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Fireworks API from Quadrillion — 1 operation(s) for fireworks.
  name: Quadrillion Fireworks API
  phrasing_intents:
  - id: proxy_response_fireworks_fireworks_chat_completions_post
    intent: Send a chat completion request to Fireworks
    question: How do I send a chat completion request to a Fireworks model through the proxy?
  phrasing_ops: 1
  slug: quadrillion-fireworks-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Health API from Quadrillion — 3 operation(s) for health.
  name: Quadrillion Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check liveness of the service
    question: Is the service up and running right now?
  - id: readiness_check_health_ready_get
    intent: Check readiness of critical dependencies
    question: Is the service ready to accept traffic, given its critical dependencies?
  - id: backend_health_alias_api_health_get
    intent: Check backend health via the legacy alias
    question: Is there an older /api/health alias for backend health?
  phrasing_ops: 3
  slug: quadrillion-health-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The integration-relay API from Quadrillion — 4 operation(s) for integration-relay.
  name: Quadrillion Integration Relay API
  phrasing_intents:
  - id: relay_bootstrap_api_integrations_relay_bootstrap_get
    intent: Check whether the desktop should relay
    question: Should my desktop relay events to the cloud?
  - id: relay_poll_api_integrations_relay_poll_get
    intent: Poll for the next relayed event
    question: What is the next event the desktop relayed to me?
  - id: relay_route_api_integrations_relay_route_post
    intent: Record a desktop thread→owner route
    question: How does the cloud learn which project owns a desktop-mentioned thread?
  - id: relay_ack_api_integrations_relay_ack_post
    intent: Acknowledge a relayed event
    question: How do I confirm the cloud received a relayed event?
  phrasing_ops: 4
  slug: quadrillion-integration-relay-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The kernel API from Quadrillion — 18 operation(s) for kernel.
  name: Quadrillion Kernel API
  phrasing_intents:
  - id: start_kernel_v1_kernel_kernels_start_post
    intent: Start a notebook kernel
    question: How do I start a kernel for a notebook?
  - id: poll_operation_v1_kernel_operations__operation_id__get
    intent: Poll a kernel operation
    question: Has my kernel start finished?
  - id: stop_kernel_v1_kernel_kernels__notebook_id__stop_post
    intent: Stop a notebook kernel
    question: How do I stop a kernel running in a notebook?
  - id: interrupt_kernel_v1_kernel_kernels__notebook_id__interrupt_post
    intent: Interrupt a notebook kernel
    question: How do I interrupt a kernel that is stuck running code?
  - id: restart_kernel_v1_kernel_kernels__notebook_id__restart_post
    intent: Restart a notebook kernel
    question: How do I restart a kernel in a notebook?
  - id: kernel_status_v1_kernel_kernels__notebook_id__status_get
    intent: Check a notebook kernel's status
    question: Is my notebook kernel running?
  - id: list_kernels_v1_kernel_kernels_get
    intent: List notebook kernels
    question: Which kernels are running on my account?
  - id: gpu_availability_v1_kernel_compute_gpu_availability_get
    intent: Check GPU availability
    question: Are GPUs available for my kernels?
  phrasing_ops: 19
  slug: quadrillion-kernel-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Latency Distribution API from Quadrillion — 1 operation(s) for latency distribution.
  name: Quadrillion Latency Distribution API
  phrasing_intents:
  - id: get_latency_distribution_api_latency_distribution_get
    intent: Get latency percentiles by day and model
    question: How fast are my models responding, by day?
  phrasing_ops: 1
  slug: quadrillion-latency-distribution-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The linear API from Quadrillion — 1 operation(s) for linear.
  name: Quadrillion Linear API
  phrasing_intents:
  - id: linear_webhook_api_linear_webhook_post
    intent: Receive and triage a Linear webhook
    question: How does Linear send a webhook to my triage path?
  phrasing_ops: 1
  slug: quadrillion-linear-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Messages API from Quadrillion — 1 operation(s) for messages.
  name: Quadrillion Messages API
  phrasing_intents:
  - id: proxy_response_anthropic_v1_messages_post
    intent: Proxy messages to Anthropic
    question: How do I send a request to Anthropic through Quadrillion?
  phrasing_ops: 1
  slug: quadrillion-messages-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The modal-files API from Quadrillion — 8 operation(s) for modal-files.
  name: Quadrillion Modal Files API
  phrasing_intents:
  - id: list_files_v1_modal_files_list_post
    intent: List files in the workspace sandbox
    question: What files are in my workspace sandbox?
  - id: read_file_v1_modal_files_read_post
    intent: Read a file from the workspace sandbox
    question: How do I read the contents of a file in the sandbox?
  - id: write_file_v1_modal_files_write_post
    intent: Write a file to the workspace sandbox
    question: How do I save a file in the workspace sandbox?
  - id: create_folder_v1_modal_files_mkdir_post
    intent: Create a folder in the workspace sandbox
    question: How do I create a folder in the sandbox?
  - id: delete_path_v1_modal_files_delete_post
    intent: Delete a file or folder from the sandbox
    question: How do I delete a file or folder from the sandbox?
  - id: rename_path_v1_modal_files_rename_post
    intent: Rename or move a file or folder in the sandbox
    question: How do I rename a file in the sandbox?
  - id: duplicate_path_v1_modal_files_duplicate_post
    intent: Duplicate a file or folder in the sandbox
    question: How do I copy a file or folder in the sandbox?
  - id: check_path_v1_modal_files_check_post
    intent: Check if a path exists in the sandbox
    question: Does a given path exist in the workspace sandbox?
  phrasing_ops: 8
  slug: quadrillion-modal-files-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The modal-filewatcher API from Quadrillion — 2 operation(s) for modal-filewatcher.
  name: Quadrillion Modal Filewatcher API
  phrasing_intents:
  - id: ingest_fs_events_internal_fs_events_post
    intent: Ingest filesystem events for a workspace
    question: How do I send filesystem events from my proxy to a workspace?
  - id: emit_fs_stale_internal_fs_stale_post
    intent: Emit a filesystem stale event
    question: How do I tell the workspace filesystem is stale after a proxy reconnect?
  phrasing_ops: 2
  slug: quadrillion-modal-filewatcher-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The modal-terminal API from Quadrillion — 4 operation(s) for modal-terminal.
  name: Quadrillion Modal Terminal API
  phrasing_intents:
  - id: record_terminal_activity_internal_terminal_activity_post
    intent: Record terminal session activity
    question: How do I send terminal I/O frames from a sandbox to the workspace?
  - id: create_terminal_session_api_terminal_session_post
    intent: Create a terminal session
    question: How do I open a terminal session in my workspace sandbox?
  - id: reconnect_terminal_session_api_terminal_session__session_id__reconnect_post
    intent: Reconnect to a terminal session
    question: How do I reconnect to a terminal session I already opened?
  - id: disconnect_terminal_session_api_terminal_session__session_id__disconnect_post
    intent: Disconnect a terminal session
    question: How do I disconnect and remove a terminal session?
  phrasing_ops: 4
  slug: quadrillion-modal-terminal-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The notebook API from Quadrillion — 29 operation(s) for notebook.
  name: Quadrillion Notebook API
  phrasing_intents:
  - id: read_notebook_notebook_post
    intent: Load a notebook file with draft fallback
    question: If I load a notebook, will my session draft be returned instead of the saved file?
  - id: read_notebook_get_notebook_get
    intent: Read a notebook file by path
    question: How do I fetch a notebook's markdown content by its path?
  - id: get_draft_manifest_notebook_beta_draft_manifest_post
    intent: Get the beta draft manifest
    question: How do I get the draft manifest for a notebook in the beta draft endpoint?
  - id: get_draft_manifest_notebook_draft_manifest_post
    intent: Get a notebook's standard draft manifest
    question: What does the standard draft manifest of a notebook contain, not the beta one?
  - id: get_draft_cells_notebook_beta_draft_cells_post
    intent: Get beta draft cells
    question: How do I fetch specific cells from a notebook's beta draft?
  - id: get_draft_cells_notebook_draft_cells_post
    intent: Get cells of a notebook draft
    question: Which cells are included in a notebook draft?
  - id: submit_draft_operations_notebook_beta_draft_operations_post
    intent: Submit beta draft operations
    question: How do I submit a batch of operations to a notebook's beta draft?
  - id: submit_draft_operations_notebook_draft_operations_post
    intent: Submit operations to a notebook draft
    question: How do I apply edit operations to a notebook draft?
  phrasing_ops: 31
  slug: quadrillion-notebook-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The onboarding API from Quadrillion — 2 operation(s) for onboarding.
  name: Quadrillion Onboarding API
  phrasing_intents:
  - id: get_onboarding_status_api_onboarding_status_get
    intent: Check my onboarding status
    question: Have I finished onboarding yet?
  - id: complete_onboarding_api_onboarding_complete_post
    intent: Finish onboarding
    question: How do I complete onboarding with my name, job type and company?
  phrasing_ops: 2
  slug: quadrillion-onboarding-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The org API from Quadrillion — 8 operation(s) for org.
  name: Quadrillion Org API
  phrasing_intents:
  - id: get_my_org_api_org_me_get
    intent: Get my own organization
    question: Which organization is the current user an admin of?
  - id: get_org_api_org__org_id__get
    intent: Get an organization's details
    question: Who are the members of a given organization?
  - id: add_member_api_org__org_id__members_post
    intent: Invite a member to an organization
    question: How do I invite a new person to my organization?
  - id: update_member_api_org__org_id__members__user_id__put
    intent: Change a member's role or limits
    question: Can I raise a member's usage limit?
  - id: remove_member_api_org__org_id__members__user_id__delete
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: revoke_invitation_api_org__org_id__invitations__invitation_id__delete
    intent: Revoke a pending organization invitation
    question: Can I cancel an invitation I sent to someone?
  - id: resend_invitation_api_org__org_id__invitations__invitation_id__resend_post
    intent: Resend an organization invitation email
    question: How do I send a pending org invitation email again?
  - id: regenerate_setup_link_api_org__org_id__setup_link_post
    intent: Regenerate an organization's payment setup link
    question: How do I get a fresh Stripe payment link for my organization?
  phrasing_ops: 9
  slug: quadrillion-org-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The project API from Quadrillion — 2 operation(s) for project.
  name: Quadrillion Project API
  phrasing_intents:
  - id: export_project_endpoint_api_projects__project_id__export_get
    intent: Export a project as a ZIP archive
    question: How do I download a project as a .qualia archive?
  - id: import_project_endpoint_api_projects_import_post
    intent: Import a project from a .qualia archive
    question: How do I import a .qualia archive as a new project?
  phrasing_ops: 2
  slug: quadrillion-project-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Quadrillion Cloud API API from Quadrillion — 1 operation(s) for quadrillion cloud api.
  name: Quadrillion Cloud API
  phrasing_intents:
  - id: root__get
    intent: Get cloud API service metadata
    question: What does the cloud API service metadata tell me about the API?
  phrasing_ops: 1
  slug: quadrillion-quadrillion-cloud-api-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The releases API from Quadrillion — 2 operation(s) for releases.
  name: Quadrillion Releases API
  phrasing_intents:
  - id: get_supported_platforms_v1_releases_supported_platforms_get
    intent: List platforms with releases
    question: Which operating systems have releases available to download?
  - id: download_release_v1_releases__filename__get
    intent: Download a release file
    question: How do I download a specific release file?
  phrasing_ops: 2
  slug: quadrillion-releases-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Responses API from Quadrillion — 1 operation(s) for responses.
  name: Quadrillion Responses API
  phrasing_intents:
  - id: proxy_response_openai_responses_post
    intent: Proxy OpenAI responses through Quadrillion
    question: How do I send an OpenAI-style prompt through Quadrillion and get the response back?
  phrasing_ops: 1
  slug: quadrillion-responses-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The rules API from Quadrillion — 8 operation(s) for rules.
  name: Quadrillion Rules API
  phrasing_intents:
  - id: get_rules_handler_api_rules_get
    intent: List the project's rules
    question: What rules are defined in my project?
  - id: create_rule_handler_api_rules_post
    intent: Create a rule
    question: How do I add a new rule to my project?
  - id: update_rule_handler_api_rules__rule_id__put
    intent: Update a rule
    question: How do I change an existing rule?
  - id: delete_rule_handler_api_rules__rule_id__delete
    intent: Delete a rule
    question: How do I remove a rule?
  - id: reveal_rules_folder_handler_api_rules_reveal_folder_post
    intent: Reveal the rules folder
    question: Where are the rules files stored?
  - id: import_cursor_rules_handler_api_rules_import_cursor_post
    intent: Import rules from a cursor
    question: How do I import rules from a cursor?
  - id: import_claude_code_rules_handler_api_rules_import_claude_code_post
    intent: Import rules from Claude code
    question: Can I import rules written in Claude code?
  - id: import_rules_from_file_handler_api_rules_import_file_post
    intent: Import a rule from a file
    question: How do I import a rule from a file on the backend host?
  phrasing_ops: 10
  slug: quadrillion-rules-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The runtime_mutations API from Quadrillion — 131 operation(s) for runtime_mutations.
  name: Quadrillion Runtime Mutations API
  slug: quadrillion-runtime-mutations-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The runtime-session API from Quadrillion — 2 operation(s) for runtime-session.
  name: Quadrillion Runtime Session API
  phrasing_intents:
  - id: bootstrap_runtime_session_api_session_get
    intent: Start a runtime session
    question: How do I start a session for a cloud-safe runtime?
  - id: refresh_runtime_csrf_api_session_csrf_get
    intent: Refresh the runtime session CSRF token
    question: How do I get a new CSRF token for my runtime session?
  phrasing_ops: 2
  slug: quadrillion-runtime-session-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The settings API from Quadrillion — 41 operation(s) for settings.
  name: Quadrillion Settings API
  phrasing_intents:
  - id: update_single_setting_handler_api_settings_update_post
    intent: Update a single workspace setting
    question: How do I change one workspace setting value?
  - id: apply_model_family_handler_api_settings_apply_model_family_post
    intent: Apply a model family to per-role settings
    question: How do I fan out a model family into the agent and knowledge roles?
  - id: get_all_settings_handler_api_settings_values_get
    intent: Get all workspace settings
    question: What are all the current workspace settings?
  - id: get_base_path_handler_api_settings_base_path_get
    intent: Get the notebook base path
    question: Where are notebooks currently stored?
  - id: switch_workspace_handler_api_workspace_switch_post
    intent: Switch the active workspace
    question: How do I switch to a different workspace?
  - id: get_environment_status_handler_api_settings_environment_status_get
    intent: Get the current environment profile
    question: Which environment profile is the workspace on?
  - id: get_environment_preparation_status_handler_api_settings_environment_preparation_status_get
    intent: Check an environment preparation status
    question: Is an environment preparation in progress for a profile and language?
  - id: prepare_environment_handler_api_settings_environment_prepare_post
    intent: Prepare an environment for a profile
    question: How do I prepare an environment for a specific profile?
  phrasing_ops: 47
  slug: quadrillion-settings-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The slack API from Quadrillion — 5 operation(s) for slack.
  name: Quadrillion Slack API
  phrasing_intents:
  - id: start_slack_install_api_slack_install_post
    intent: Start the Slack install flow
    question: How do I connect my Slack workspace to Quadrillion?
  - id: slack_oauth_callback_api_slack_oauth_callback_post
    intent: Complete the Slack install
    question: How do I finish installing Slack after the user grants access?
  - id: get_slack_status_api_slack_status_get
    intent: Check my Slack installation status
    question: Is my Slack workspace still connected?
  - id: set_slack_execution_mode_api_slack_execution_mode_post
    intent: Choose where inbound Slack runs
    question: Can I run inbound Slack events on my own machine instead of the cloud?
  - id: disconnect_slack_api_slack_installation_delete
    intent: Disconnect all my Slack workspaces
    question: How do I disconnect every workspace I installed Slack on?
  phrasing_ops: 5
  slug: quadrillion-slack-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The slack-webhooks API from Quadrillion — 2 operation(s) for slack-webhooks.
  name: Quadrillion Slack Webhooks API
  phrasing_intents:
  - id: slack_events_api_slack_events_post
    intent: Send a Slack Events API request
    question: How do I verify my Slack Events API URL?
  - id: slack_interactivity_api_slack_interactivity_post
    intent: Send a Slack Interactivity request
    question: How do I handle a Slack interactivity payload?
  phrasing_ops: 2
  slug: quadrillion-slack-webhooks-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The store API from Quadrillion — 30 operation(s) for store.
  name: Quadrillion Store API
  phrasing_intents:
  - id: list_chat_sessions_v1_store_chat_sessions_get
    intent: List chat sessions
    question: Which chat sessions have I started?
  - id: create_chat_session_v1_store_chat_sessions_post
    intent: Create a chat session
    question: How do I start a new chat session?
  - id: get_execution_status_v1_store_execution_statuses__execution_id__get
    intent: Get an execution status
    question: What is the status of a particular execution?
  - id: upsert_execution_status_v1_store_execution_statuses_post
    intent: Record or update an execution status
    question: How do I report the status of an execution?
  - id: get_chat_session_v1_store_chat_sessions__chat_session_id__get
    intent: Get a chat session
    question: What title and status does a chat session have?
  - id: update_chat_session_v1_store_chat_sessions__chat_session_id__patch
    intent: Update a chat session
    question: How do I rename a chat session?
  - id: get_notebook_kernel_config_v1_store_notebooks__notebook_id__kernel_config_get
    intent: Get a notebook's kernel config
    question: What kernel configuration does a notebook use?
  - id: attach_notebook_to_session_v1_store_chat_sessions__chat_session_id__attach_notebook_post
    intent: Attach a notebook to a chat session
    question: How do I attach an existing notebook to a chat session?
  phrasing_ops: 33
  slug: quadrillion-store-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The stripe API from Quadrillion — 5 operation(s) for stripe.
  name: Quadrillion Stripe API
  phrasing_intents:
  - id: create_checkout_api_stripe_checkout_session_post
    intent: Create a Stripe Checkout session
    question: How do I send a user to Stripe Checkout to buy a plan?
  - id: create_portal_api_stripe_portal_session_post
    intent: Open the Stripe Billing Portal
    question: How does a user manage their subscription billing?
  - id: toggle_overage_api_stripe_overage_post
    intent: Turn overage billing on or off
    question: How do I turn on overage billing for the Max plan?
  - id: update_ceiling_api_stripe_overage_ceiling_put
    intent: Change the overage spending ceiling
    question: How do I raise the overage spending limit?
  - id: stripe_webhook_api_stripe_webhook_post
    intent: Handle Stripe billing webhook events
    question: How does the billing webhook verify the Stripe signature?
  phrasing_ops: 5
  slug: quadrillion-stripe-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The tags API from Quadrillion — 4 operation(s) for tags.
  name: Quadrillion Tags API
  phrasing_intents:
  - id: get_available_tags_handler_tags_get
    intent: List cell tags
    question: Which cell tags are available to tag cells with?
  - id: create_tag_handler_tags_create_post
    intent: Create a cell tag
    question: How do I create a new cell tag?
  - id: update_tag_handler_tags_update_post
    intent: Update a cell tag
    question: How do I rename an existing cell tag?
  - id: delete_tag_handler_tags_delete_post
    intent: Delete a cell tag
    question: How do I delete a cell tag?
  phrasing_ops: 4
  slug: quadrillion-tags-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The task_dag_mutations API from Quadrillion — 6 operation(s) for task_dag_mutations.
  name: Quadrillion Task Dag Mutations API
  phrasing_intents:
  - id: create_project_endpoint_api_projects_post
    intent: Create a project
    question: How do I create a new project?
  - id: delete_project_endpoint_api_projects__project_id__delete
    intent: Delete a project and its agents
    question: How do I delete a project and all its chat sessions?
  - id: update_project_title_endpoint_api_projects__project_id__patch
    intent: Rename a project
    question: How do I rename an existing project?
  - id: reassign_task_endpoint_api_projects__project_id__tasks__task_id__reassign_post
    intent: Reassign a task to an agent
    question: How do I reassign a task to a different agent?
  - id: update_task_endpoint_api_projects__project_id__tasks__task_id__patch
    intent: Update a task's status, title or dependencies
    question: How do I set a planned task's status to completed?
  - id: delete_task_endpoint_api_projects__project_id__tasks__task_id__delete
    intent: Delete a task
    question: How do I delete a single task?
  - id: serialize_and_submit_task_variables_endpoint_api_task_variables_serialize_and_submit_post
    intent: Persist captured task variable values
    question: How do I save variable values captured after a cell runs?
  - id: kernel_post_run_endpoint_api_kernel_post_run_post
    intent: Send a kernel post-run snapshot
    question: How do I send a full post-run snapshot of evidence and namespace?
  phrasing_ops: 8
  slug: quadrillion-task-dag-mutations-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The task_dag_reads API from Quadrillion — 9 operation(s) for task_dag_reads.
  name: Quadrillion Task Dag Reads API
  phrasing_intents:
  - id: list_projects_endpoint_api_projects_get
    intent: List my projects
    question: Which projects do I have in Quadrillion?
  - id: get_project_endpoint_api_projects__project_id__get
    intent: Get a project
    question: What are the details of one project?
  - id: get_project_tasks_api_projects__project_id__tasks_get
    intent: List tasks in a project
    question: What tasks are in a given project?
  - id: get_project_sessions_api_projects__project_id__sessions_get
    intent: List sessions of a project
    question: Which sessions belong to a project?
  - id: get_session_project_api_sessions__session_id__project_get
    intent: Get the project a session belongs to
    question: Which project does a session belong to?
  - id: get_session_tasks_api_sessions__session_id__tasks_get
    intent: List tasks in a session
    question: What tasks were run in a session?
  - id: get_task_endpoint_api_tasks__task_id__get
    intent: Get a task
    question: What are the details of a specific task?
  - id: get_task_variables_normalized_api_task_variables_normalized_get
    intent: Get normalized task variables
    question: What normalized variables are tracked across my notebooks?
  phrasing_ops: 9
  slug: quadrillion-task-dag-reads-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The terminal API from Quadrillion — 7 operation(s) for terminal.
  name: Quadrillion Terminal API
  phrasing_intents:
  - id: create_terminal_api_terminal_create_post
    intent: Create a terminal
    question: How do I open a new terminal session?
  - id: write_terminal_api_terminal__terminal_id__write_post
    intent: Send input to a terminal
    question: How do I type into a terminal I opened?
  - id: read_terminal_api_terminal__terminal_id__read_get
    intent: Read a terminal's output
    question: How do I read what a terminal printed?
  - id: resize_terminal_api_terminal__terminal_id__resize_post
    intent: Resize a terminal
    question: How do I change a terminal's window size?
  - id: delete_terminal_api_terminal__terminal_id__delete
    intent: Kill a terminal
    question: How do I close and kill a terminal process?
  - id: get_python_env_api_terminal_python_env_get
    intent: Get the terminal's Python environment
    question: Which Python version and interpreter does the terminal use?
  - id: qualia_command_api_terminal__terminal_id__qualia_post
    intent: Open a file in Qualia
    question: How do I open a file in Qualia from a terminal?
  phrasing_ops: 7
  slug: quadrillion-terminal-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Token Usage API from Quadrillion — 1 operation(s) for token usage.
  name: Quadrillion Token Usage API
  phrasing_intents:
  - id: get_token_usage_api_token_usage_get
    intent: Get token usage per model
    question: How many input and output tokens has each model used this week?
  phrasing_ops: 1
  slug: quadrillion-token-usage-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The tool_results API from Quadrillion — 2 operation(s) for tool_results.
  name: Quadrillion Tool Results API
  phrasing_intents:
  - id: list_tool_results_api_tool_results_get
    intent: List tool results
    question: Which tool results were returned for a chat session?
  - id: get_tool_result_payload_api_tool_results__call_id__payload_get
    intent: Get a tool result's payload
    question: How do I fetch the output of a single tool call?
  phrasing_ops: 2
  slug: quadrillion-tool-results-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The user API from Quadrillion — 1 operation(s) for user.
  name: Quadrillion User API
  phrasing_intents:
  - id: get_user_profile_api_user_profile_get
    intent: Get my user profile
    question: What name and email are on my user account?
  phrasing_ops: 1
  slug: quadrillion-user-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The V1beta API from Quadrillion — 1 operation(s) for v1beta.
  name: Quadrillion V1beta API
  phrasing_intents:
  - id: proxy_response_gemini_v1beta_models__model__streamGenerateContent_post
    intent: Stream a Gemini model response
    question: Can I stream a Gemini model's response instead of waiting for the full answer?
  phrasing_ops: 1
  slug: quadrillion-v1beta-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The workos API from Quadrillion — 4 operation(s) for workos.
  name: Quadrillion Workos API
  phrasing_intents:
  - id: start_api_auth_workos_start_get
    intent: Start a WorkOS login and get the redirect
    question: How do I begin a WorkOS sign-in for a tenant's SSO organization?
  - id: callback_api_auth_workos_callback_get
    intent: Complete the WorkOS SSO callback
    question: How does the browser finish WorkOS SSO after the user logs in?
  - id: discover_api_auth_workos_discover_get
    intent: Route an email to its SSO organization
    question: Does this user's email domain have an organization SSO set up?
  - id: webhook_api_auth_workos_webhook_post
    intent: Receive WorkOS SSO events
    question: How does WorkOS notify me when a user is provisioned or deactivated?
  phrasing_ops: 4
  slug: quadrillion-workos-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The workspace-credentials API from Quadrillion — 1 operation(s) for workspace-credentials.
  name: Quadrillion Workspace Credentials API
  phrasing_intents:
  - id: vend_credentials_api_workspace_credentials_post
    intent: Vend scoped credentials for my workspace
    question: How do I get scoped credentials for the workspace I am signed in to?
  phrasing_ops: 1
  slug: quadrillion-workspace-credentials-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The writeup API from Quadrillion — 3 operation(s) for writeup.
  name: Quadrillion Writeup API
  phrasing_intents:
  - id: load_writeup_writeup_load_get
    intent: Load a .qua writeup file
    question: How do I load a .qua writeup file from Quadrillion?
  - id: save_writeup_writeup_save_post
    intent: Save a .qua writeup file
    question: How do I save a new .qua writeup file?
  - id: export_writeup_writeup_export_get
    intent: Export a writeup to Markdown, PDF or LaTeX
    question: How do I export a writeup as Markdown or PDF?
  phrasing_ops: 3
  slug: quadrillion-writeup-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The You API from Quadrillion — 1 operation(s) for you.
  name: Quadrillion You API
  phrasing_intents:
  - id: proxy_response_you_search_you_v1_search_post
    intent: Search the web through you.com
    question: Can I send a you.com search query through Quadrillion?
  phrasing_ops: 1
  slug: quadrillion-you-api
- baseURL: https://api.quadrillion.io
  baseurl_source: declared
  description: The Open Router API from Quadrillion — 1 operation(s) for open router.
  name: Quadrillion Open Router API
  phrasing_intents:
  - id: proxy_response_openrouter_openrouter_chat_completions_post
    intent: Proxy OpenRouter chat completions
    question: How do I send a chat completion request through OpenRouter?
  phrasing_ops: 1
  slug: quadrillion-open-router-api
artifact_total: 112
collections:
- collection_type: open
  name: Quadrillion Cloud account API
  slug: open-quadrillion-account-api
- collection_type: open
  name: Quadrillion Cloud account admin API
  slug: open-quadrillion-admin-api
- collection_type: open
  name: Quadrillion Cloud account api-keys API
  slug: open-quadrillion-api-keys-api
- collection_type: open
  name: Quadrillion Cloud account auth API
  slug: open-quadrillion-auth-api
- collection_type: open
  name: Quadrillion Cloud account autocomplete API
  slug: open-quadrillion-autocomplete-api
- collection_type: open
  name: Quadrillion Cloud account blobs API
  slug: open-quadrillion-blobs-api
- collection_type: open
  name: Quadrillion Cloud account Cerebras API
  slug: open-quadrillion-cerebras-api
- collection_type: open
  name: Quadrillion Cloud account ckg API
  slug: open-quadrillion-ckg-api
- collection_type: open
  name: Quadrillion Cloud account compute API
  slug: open-quadrillion-compute-api
- collection_type: open
  name: Quadrillion Cloud account credentials API
  slug: open-quadrillion-credentials-api
- collection_type: open
  name: Quadrillion Cloud account execution API
  slug: open-quadrillion-execution-api
- collection_type: open
  name: Quadrillion Cloud account files API
  slug: open-quadrillion-files-api
- collection_type: open
  name: Quadrillion Cloud account filesystems API
  slug: open-quadrillion-filesystems-api
- collection_type: open
  name: Quadrillion Cloud account Fireworks API
  slug: open-quadrillion-fireworks-api
- collection_type: open
  name: Quadrillion Cloud account Health API
  slug: open-quadrillion-health-api
- collection_type: open
  name: Quadrillion Cloud account integration-relay API
  slug: open-quadrillion-integration-relay-api
- collection_type: open
  name: Quadrillion Cloud account kernel API
  slug: open-quadrillion-kernel-api
- collection_type: open
  name: Quadrillion Cloud account Latency Distribution API
  slug: open-quadrillion-latency-distribution-api
- collection_type: open
  name: Quadrillion Cloud account linear API
  slug: open-quadrillion-linear-api
- collection_type: open
  name: Quadrillion Cloud account Messages API
  slug: open-quadrillion-messages-api
- collection_type: open
  name: Quadrillion Cloud account modal-files API
  slug: open-quadrillion-modal-files-api
- collection_type: open
  name: Quadrillion Cloud account modal-filewatcher API
  slug: open-quadrillion-modal-filewatcher-api
- collection_type: open
  name: Quadrillion Cloud account modal-terminal API
  slug: open-quadrillion-modal-terminal-api
- collection_type: open
  name: Quadrillion Cloud account notebook API
  slug: open-quadrillion-notebook-api
- collection_type: open
  name: Quadrillion Cloud account onboarding API
  slug: open-quadrillion-onboarding-api
- collection_type: open
  name: Quadrillion Cloud account Openrouter API
  slug: open-quadrillion-openrouter-api
- collection_type: open
  name: Quadrillion Cloud account org API
  slug: open-quadrillion-org-api
- collection_type: open
  name: Quadrillion Cloud account project API
  slug: open-quadrillion-project-api
- collection_type: open
  name: Quadrillion Cloud account Quadrillion Cloud API API
  slug: open-quadrillion-quadrillion-cloud-api-api
- collection_type: open
  name: Quadrillion Cloud account releases API
  slug: open-quadrillion-releases-api
- collection_type: open
  name: Quadrillion Cloud account Responses API
  slug: open-quadrillion-responses-api
- collection_type: open
  name: Quadrillion Cloud account rules API
  slug: open-quadrillion-rules-api
- collection_type: open
  name: Quadrillion Cloud account runtime_mutations API
  slug: open-quadrillion-runtime-mutations-api
- collection_type: open
  name: Quadrillion Cloud account runtime-session API
  slug: open-quadrillion-runtime-session-api
- collection_type: open
  name: Quadrillion Cloud account settings API
  slug: open-quadrillion-settings-api
- collection_type: open
  name: Quadrillion Cloud account slack API
  slug: open-quadrillion-slack-api
- collection_type: open
  name: Quadrillion Cloud account slack-webhooks API
  slug: open-quadrillion-slack-webhooks-api
- collection_type: open
  name: Quadrillion Cloud account store API
  slug: open-quadrillion-store-api
- collection_type: open
  name: Quadrillion Cloud account stripe API
  slug: open-quadrillion-stripe-api
- collection_type: open
  name: Quadrillion Cloud account tags API
  slug: open-quadrillion-tags-api
- collection_type: open
  name: Quadrillion Cloud account task_dag_mutations API
  slug: open-quadrillion-task-dag-mutations-api
- collection_type: open
  name: Quadrillion Cloud account task_dag_reads API
  slug: open-quadrillion-task-dag-reads-api
- collection_type: open
  name: Quadrillion Cloud account terminal API
  slug: open-quadrillion-terminal-api
- collection_type: open
  name: Quadrillion Cloud account Token Usage API
  slug: open-quadrillion-token-usage-api
- collection_type: open
  name: Quadrillion Cloud account tool_results API
  slug: open-quadrillion-tool-results-api
- collection_type: open
  name: Quadrillion Cloud account user API
  slug: open-quadrillion-user-api
- collection_type: open
  name: Quadrillion Cloud account V1beta API
  slug: open-quadrillion-v1beta-api
- collection_type: open
  name: Quadrillion Cloud account workos API
  slug: open-quadrillion-workos-api
- collection_type: open
  name: Quadrillion Cloud account workspace-credentials API
  slug: open-quadrillion-workspace-credentials-api
- collection_type: open
  name: Quadrillion Cloud account writeup API
  slug: open-quadrillion-writeup-api
- collection_type: open
  name: Quadrillion Cloud account You API
  slug: open-quadrillion-you-api
common:
- group: commercial
  href: https://artifacts.apis.io/quadrillion/plans/quadrillion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quadrillion-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/quadrillion/capabilities/quadrillion-capability-edges.yml
  title: Quadrillion Business Capability Map
  type: CapabilityMap
  url: capabilities/quadrillion-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/quadrillion/security/quadrillion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadrillion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quadrillion/agentic-access/quadrillion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quadrillion-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://quadrillion.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quadrillion.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quadrillion.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quadrillion.io/getting-started.md
- group: commercial
  title: ''
  type: Pricing
  url: https://quadrillion.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://quadrillion.io/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quadrillion.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quadrillion.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://quadrillion.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://quadrillion.io/changelog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.quadrillion.io/
- group: operate
  title: ''
  type: Support
  url: https://cal.com/team/quadrillion/quadrillion-demo
- group: auth
  href: https://artifacts.apis.io/quadrillion/authentication/quadrillion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quadrillion-authentication.yml
- group: design
  href: https://artifacts.apis.io/quadrillion/conventions/quadrillion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quadrillion-conventions.yml
- group: design
  href: https://artifacts.apis.io/quadrillion/errors/quadrillion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quadrillion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quadrillion/data-model/quadrillion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quadrillion-data-model.yml
- group: design
  href: https://artifacts.apis.io/quadrillion/conformance/quadrillion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quadrillion-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.quadrillion.io/
- group: design
  href: https://artifacts.apis.io/quadrillion/lifecycle/quadrillion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quadrillion-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/quadrillion/changelog/quadrillion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quadrillion-changelog.yml
- group: other
  href: https://artifacts.apis.io/quadrillion/overlays/quadrillion-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quadrillion-cloud-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/quadrillion/mcp/quadrillion-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quadrillion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quadrillion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/quadrillion/llms/quadrillion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quadrillion-llms.txt
- group: commercial
  href: https://artifacts.apis.io/quadrillion/terms/quadrillion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quadrillion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quadrillion/privacy/quadrillion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quadrillion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quadrillion/compliance/quadrillion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quadrillion-compliance.yml
- group: other
  href: https://artifacts.apis.io/quadrillion/eligibility/quadrillion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quadrillion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quadrillion/ai-preferences/quadrillion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quadrillion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quadrillion/data-license/quadrillion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quadrillion-data-license.yml
created: '2026-07-17'
description: Quadrillion Labs builds Qualia, an AI coding agent for researchers that runs hundreds of agents in parallel to compress weeks of research into hours. Qualia is a Jupyter-compatible notebook IDE with autonomous mode, a central knowledge graph, reusable skills, and MCP integrations to tools like Snowflake, arXiv, Google Drive, Slack, and Atlassian. The Quadrillion Cloud API is the public cloud backend behind the desktop app, exposing cloud-safe endpoints for LLM provider proxying (OpenAI, Anthropic, Gemini, Cerebras, OpenRouter, Fireworks), API-key and session management, org/WorkOS SSO administration, compute and kernel orchestration, notebooks, projects/tasks, the knowledge graph, and Stripe billing.
finops:
- has_sources: true
  method: derived
  name: Quadrillion Finops
  primary_unit: person
  service_category: ''
  slug: quadrillion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quadrillion.png
layout: provider
modified: '2026-09-16'
name: Quadrillion
nav: Providers
network: true
overview: 'Quadrillion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Account API, Admin API, API Keys API, and 48 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Research, and Data Science.


  The Quadrillion catalog on APIs.io includes 1 Spectral governance ruleset.


  Quadrillion''s developer surface includes documentation, getting-started guide, pricing, signup flow, changelog, support, authentication, and 27 more developer resources.'
plans:
- name: Quadrillion Plans Pricing
  plan_count: 4
  slug: quadrillion-plans-pricing
- name: Quadrillion Price Estimates
  plan_count: 0
  slug: quadrillion-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Quadrillion API Rules
  rule_count: 42
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 15
  slug: quadrillion-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 41.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/quadrillion/quadrillion-2026-08-17T081425.png
security:
- kind: authentication
  name: Quadrillion Authentication
  slug: quadrillion-authentication
  summary_line: apiKey/session · 2 schemes
- kind: domain-security
  name: Quadrillion Domain Security
  slug: quadrillion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Quadrillion Trust Center
  slug: quadrillion-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
skill_count: 2
skills:
- name: Provision and validate a Quadrillion API key
  slug: quadrillion-provision-api-key
  url: https://artifacts.apis.io/quadrillion/skills/quadrillion-provision-api-key.md
- name: Run a research project with notebook execution
  slug: quadrillion-run-research-project
  url: https://artifacts.apis.io/quadrillion/skills/quadrillion-run-research-project.md
slug: quadrillion
tags:
- Company
- Artificial Intelligence
- AI Agents
- Research
- Data Science
- Notebooks
- LLM
- Developer Tools
- Machine Learning
website: https://quadrillion.io/
---
