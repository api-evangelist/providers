---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 187
  human_in_the_loop: 3
  name: ADRO Agentic Access
  operation_count: 334
  slug: adro1b33-agentic-access
  summary_line: 334 operations · 187 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: ADRO's US direct-to-consumer aero-parts storefront at adro.com is a Shopify store that publishes an agent-facing surface on ADRO's own domain — an llms.txt of agent instructions, a UCP merchant profil
  name: ADRO US Store Agent Commerce (UCP / MCP)
  slug: adro-us-store-agent-commerce-ucp-mcp
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The accounts API from ADRO — 18 operation(s) for accounts.
  name: ADRO Accounts API
  phrasing_intents:
  - id: accounts_auth_config_retrieve
    intent: Get the site's public auth settings
    question: What public authentication features are enabled for my domain?
  - id: accounts_login_create
    intent: Log in with email and password
    question: How do I sign in to my account with email and password?
  - id: accounts_logout_create
    intent: Log out the current user
    question: How do I sign out of my account?
  - id: accounts_me_retrieve
    intent: Get the current user's profile
    question: What profile details are stored for my account?
  - id: accounts_me_partial_update
    intent: Update my own profile
    question: Can I change my own time zone?
  - id: accounts_me_destroy
    intent: Delete the current user's account
    question: How do I permanently delete my own account?
  - id: accounts_me_force_password_change_create
    intent: Change password for a must-change-password account
    question: How do I change the password on an account that must change its password?
  - id: accounts_me_password_change_update
    intent: Change password with a reset token
    question: How do I change my password using a reset token?
  phrasing_ops: 22
  slug: adro1b33-accounts-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The Ai API from ADRO — 4 operation(s) for ai.
  name: ADRO AI API
  phrasing_intents:
  - id: ai_projects_chat_create
    intent: Get AI help on a project
    question: How do I ask the AI assistant to explain a parameter path on my project?
  - id: ai_projects_diagnose_create
    intent: Diagnose a job on a project
    question: How do I get an AI diagnosis of a failed job on my project?
  - id: ai_projects_recommend_create
    intent: Get content recommendations for an AI project
    question: Can my AI project get a recommendation in a specific locale?
  - id: ai_usage_retrieve
    intent: Check current AI Assist usage
    question: How much AI Assist have I used so far?
  phrasing_ops: 4
  slug: adro1b33-ai-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The announcements API from ADRO — 1 operation(s) for announcements.
  name: ADRO Announcements API
  phrasing_intents:
  - id: announcements_retrieve
    intent: List announcements
    question: What announcements have been posted?
  phrasing_ops: 1
  slug: adro1b33-announcements-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The artifacts API from ADRO — 5 operation(s) for artifacts.
  name: ADRO Artifacts API
  phrasing_intents:
  - id: artifacts_list
    intent: List artifacts
    question: What artifacts have been uploaded to my project?
  - id: artifacts_download_retrieve
    intent: Download an artifact
    question: How do I download an artifact file?
  - id: artifacts_retrieve
    intent: Get an artifact
    question: What are the details of one artifact?
  - id: artifacts_copy_create
    intent: Copy an artifact to a project
    question: How do I copy an artifact into another project?
  - id: artifacts_download_url_retrieve
    intent: Get a download link for an artifact
    question: How do I get a download URL for an artifact?
  phrasing_ops: 5
  slug: adro1b33-artifacts-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The asset-notifications API from ADRO — 1 operation(s) for asset-notifications.
  name: ADRO Asset Notifications API
  phrasing_intents:
  - id: asset_notifications_read_create
    intent: Mark an asset notification as read
    question: How do I mark an asset notification as read?
  phrasing_ops: 1
  slug: adro1b33-asset-notifications-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The assets API from ADRO — 10 operation(s) for assets.
  name: ADRO Assets API
  phrasing_intents:
  - id: assets_retrieve
    intent: List all assets
    question: Which assets are available in my account?
  - id: assets_retrieve_2
    intent: Get an asset
    question: How do I fetch one asset by its UID?
  - id: assets_acquire_create
    intent: Acquire an asset
    question: How do I claim an asset I found?
  - id: assets_approval_create
    intent: Request approval for an asset
    question: How do I ask for approval on an asset?
  - id: assets_like_update
    intent: Like an asset
    question: How do I like an asset?
  - id: assets_like_destroy
    intent: Unlike an asset
    question: How do I remove my like on an asset?
  - id: assets_projects_create
    intent: Add an asset to a project
    question: How do I add an asset to a project?
  - id: assets_retry_copy_create
    intent: Retry copying an asset
    question: How do I retry copying an asset that failed?
  phrasing_ops: 14
  slug: adro1b33-assets-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The board API from ADRO — 2 operation(s) for board.
  name: ADRO Board API
  phrasing_intents:
  - id: board_retrieve
    intent: Get the board
    question: What does the board look like?
  - id: board_retrieve_2
    intent: Get a board by id
    question: How do I fetch a specific board by id?
  - id: board_attachments_download_retrieve
    intent: Download a board attachment
    question: How do I download a board attachment?
  phrasing_ops: 3
  slug: adro1b33-board-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The book_demo API from ADRO — 1 operation(s) for book_demo.
  name: ADRO Book Demo API
  phrasing_intents:
  - id: book_demo_create
    intent: Book a demo appointment
    question: How do I schedule a product demo?
  phrasing_ops: 1
  slug: adro1b33-book-demo-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The credits API from ADRO — 11 operation(s) for credits.
  name: ADRO Credits API
  phrasing_intents:
  - id: credits_buckets_list
    intent: List credit buckets
    question: Which credit buckets does my team have?
  - id: credits_bundles_list
    intent: List credit bundles
    question: What credit bundles are available to buy?
  - id: credits_bundles_retrieve
    intent: Get a credit bundle
    question: How many credits come in a particular bundle?
  - id: credits_bundles_purchase_create
    intent: Buy a credit bundle
    question: How do I buy a credit bundle for my team?
  - id: credits_estimate_retrieve
    intent: Estimate credit usage
    question: How many credits will a project use?
  - id: credits_operations_list
    intent: List credit operations
    question: What credit operations has my team run?
  - id: credits_purchases_list
    intent: List credit purchases
    question: Which credit bundles has my team bought?
  - id: credits_transactions_list
    intent: List credit transactions
    question: How have credits been spent across my team's buckets?
  phrasing_ops: 11
  slug: adro1b33-credits-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The deletion-executions API from ADRO — 1 operation(s) for deletion-executions.
  name: ADRO Deletion Executions API
  phrasing_intents:
  - id: deletion_executions_retrieve
    intent: Check a permanent deletion execution
    question: Has my permanent deletion execution finished?
  phrasing_ops: 1
  slug: adro1b33-deletion-executions-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The error-feedback API from ADRO — 1 operation(s) for error-feedback.
  name: ADRO Error Feedback API
  phrasing_intents:
  - id: error_feedback_create
    intent: Submit feedback about an error
    question: How do I report a bug or error I just hit?
  phrasing_ops: 1
  slug: adro1b33-error-feedback-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The feature-feedback API from ADRO — 2 operation(s) for feature-feedback.
  name: ADRO Feature Feedback API
  phrasing_intents:
  - id: feature_feedback_retrieve
    intent: List feature feedback
    question: What feedback have users given on each feature?
  - id: feature_feedback_update
    intent: Update feature feedback
    question: How do I change the feedback on a feature?
  phrasing_ops: 2
  slug: adro1b33-feature-feedback-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The health API from ADRO — 1 operation(s) for health.
  name: ADRO Health API
  phrasing_intents:
  - id: health_retrieve
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: adro1b33-health-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The improvement_requests API from ADRO — 1 operation(s) for improvement_requests.
  name: ADRO Improvement Requests API
  phrasing_intents:
  - id: improvement_requests_create
    intent: Submit an improvement request
    question: How do I suggest a new feature or improvement to the product?
  phrasing_ops: 1
  slug: adro1b33-improvement-requests-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The job API from ADRO — 4 operation(s) for job.
  name: ADRO Job API
  phrasing_intents:
  - id: job_export_step_retrieve
    intent: Get the STEP export of an optimization job
    question: How do I get the STEP files of an optimization job's result?
  - id: job_flowfield_retrieve
    intent: Get a presigned URL for a job's velocity field
    question: Can the viewer integrate streamlines from a job's velocity volume without round trips?
  - id: job_by_uid_retrieve
    intent: Get an optimization job by its UID
    question: How do I check the status of an optimization job using its UID?
  - id: job_unified_create
    intent: Submit an optimization job
    question: How do I submit an optimization job for a geometry version?
  phrasing_ops: 4
  slug: adro1b33-job-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The job-notifications API from ADRO — 3 operation(s) for job-notifications.
  name: ADRO Job Notifications API
  phrasing_intents:
  - id: job_notifications_retrieve
    intent: List job notifications
    question: Which job notifications have been sent?
  - id: job_notifications_read_create
    intent: Mark one job notification as read
    question: How do I mark a single job notification as read?
  - id: job_notifications_read_all_create
    intent: Mark all job notifications as read
    question: Can I mark every job notification as read at once?
  phrasing_ops: 3
  slug: adro1b33-job-notifications-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The jobs API from ADRO — 24 operation(s) for jobs.
  name: ADRO Jobs API
  phrasing_intents:
  - id: job_retrieve
    intent: Get a job's details
    question: How do I see the details of a completed or running optimization job?
  - id: job_cancel_create
    intent: Cancel a running job
    question: How do I stop a job that is still running?
  - id: job_delete_create
    intent: Soft-delete a job
    question: How do I remove a job from my list without deleting it permanently?
  - id: job_deletion_preview_retrieve
    intent: Preview when a job will be deleted
    question: When will a job I deleted be permanently removed?
  - id: job_execution_logs_retrieve
    intent: Get a job's execution console logs
    question: Where can I read the console output from a job's execution?
  - id: job_history_retrieve
    intent: Get a job's optimization history CSV
    question: Can I download the optimization history as a CSV file?
  - id: job_monitor_retrieve
    intent: Monitor a job's progress
    question: How do I see a job's progress and metrics in real time?
  - id: job_optimized_stl_retrieve
    intent: Get optimized STL download links
    question: Where can I download the optimized STL files from a job?
  phrasing_ops: 27
  slug: adro1b33-jobs-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The les API from ADRO — 21 operation(s) for les.
  name: ADRO Les API
  phrasing_intents:
  - id: les_autoconfig_create
    intent: Request autoconfiguration for an STL
    question: How do I get autoconfiguration suggestions for a 3D model?
  - id: les_autoconfig_retrieve
    intent: Get an autoconfig result
    question: What did the autoconfig analysis suggest for my model?
  - id: les_autoconfig_upload_abort_create
    intent: Abort a failed autoconfig upload
    question: How do I clean up parts from an autoconfig upload that failed?
  - id: les_autoconfig_upload_complete_create
    intent: Complete an autoconfig upload
    question: How do I finalize an autoconfig upload and start analysis?
  - id: les_autoconfig_upload_init_create
    intent: Start an autoconfig upload
    question: How do I start uploading an STL for autoconfiguration?
  - id: les_capabilities_retrieve
    intent: List LES capabilities
    question: What capabilities does LES support?
  - id: les_runs_retrieve
    intent: List LES runs
    question: What runs have I submitted to LES?
  - id: les_runs_create
    intent: Submit a LES run
    question: How do I submit a run with a specific grade and wheels?
  phrasing_ops: 24
  slug: adro1b33-les-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The patches API from ADRO — 11 operation(s) for patches.
  name: ADRO Patches API
  phrasing_intents:
  - id: patches_update
    intent: Update a patch
    question: How do I change the label or category of an existing patch?
  - id: patches_destroy
    intent: Delete a patch
    question: How do I delete a patch I no longer need?
  - id: patches_artifact_download_url_retrieve
    intent: Get a download URL for a patch artifact
    question: How do I download the source mesh of a patch?
  - id: patches_atlas_key_create
    intent: Save an atlas sidecar key for a patch
    question: How do I store an atlas sidecar key for a patch?
  - id: patches_proxy_artifacts_create
    intent: Record proxy worker output for a patch
    question: How do I save the proxy mesh and layout keys generated by a worker?
  - id: patches_proxy_artifacts_presign_create
    intent: Get a presigned upload URL for a proxy artifact
    question: How do I upload a proxy mesh or layout to a patch?
  - id: patches_proxy_layout_key_create
    intent: Save a proxy layout sidecar key
    question: How do I store the proxy layout key for a patch?
  - id: patches_proxy_mask_finalize_create
    intent: Finalize a proxy mask upload
    question: How do I confirm a proxy mask upload is complete?
  phrasing_ops: 12
  slug: adro1b33-patches-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The payments API from ADRO — 12 operation(s) for payments.
  name: ADRO Payments API
  phrasing_intents:
  - id: billing_keys_create
    intent: Register a billing key for a team
    question: How do I save a payment method a user just issued for my team?
  - id: billing_keys_bypass_hint_retrieve
    intent: Get the PG bypass payload for a billing key SDK call
    question: What bypass payload does the billing key SDK need for a given payment provider?
  - id: billing_keys_current_retrieve
    intent: Get the team's active billing key
    question: Which payment method is my team currently using for subscriptions?
  - id: billing_keys_payletter_register_and_charge_create
    intent: Register a PayLetter billing key and charge in one call
    question: Can I issue a PayLetter billing key and charge the user in a single callback?
  - id: billing_keys_swap_create
    intent: Register a new billing key after PG auth
    question: How do I swap a user's billing key after they pass PG authentication?
  - id: payments_retrieve
    intent: List payment records
    question: How do I see all the payments recorded in aox?
  - id: payments_retrieve_2
    intent: Get one payment
    question: How do I look up a single payment by its ID?
  - id: payments_checkout_cancel_create
    intent: Mark a payment checkout as cancelled
    question: What should I call when a user cancels the payment checkout?
  phrasing_ops: 13
  slug: adro1b33-payments-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The plans API from ADRO — 16 operation(s) for plans.
  name: ADRO Plans API
  phrasing_intents:
  - id: plans_list
    intent: List available plans
    question: Which plans are available to my team?
  - id: plans_retrieve
    intent: Get a plan by code
    question: What does a specific plan include?
  - id: plans_downgrade_create
    intent: Reserve a plan downgrade for next billing cycle
    question: How do I set a team's plan to downgrade at the end of the current billing cycle?
  - id: plans_subscribe_create
    intent: Start a subscription to a plan
    question: How do I start a subscription to a plan with a billing key?
  - id: plans_upgrade_create
    intent: Upgrade a plan immediately with a prorated charge
    question: Can I immediately upgrade a team's plan and see how much more they'll be charged?
  - id: plans_upgrade_quote_retrieve
    intent: Get an upgrade quote for a plan
    question: How much would it cost to upgrade a team's plan?
  - id: subscriptions_list
    intent: List a team's subscriptions
    question: What subscriptions does my team have?
  - id: subscriptions_cancel_create
    intent: Cancel a subscription
    question: Can I cancel a subscription so it expires at the end of the billing cycle?
  phrasing_ops: 16
  slug: adro1b33-plans-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The presigned_url API from ADRO — 2 operation(s) for presigned_url.
  name: ADRO Presigned URL API
  phrasing_intents:
  - id: presigned_url_create
    intent: Get a presigned URL for file upload
    question: How do I get a presigned URL to upload a project thumbnail?
  - id: presigned_url_download_retrieve
    intent: Get a presigned URL for downloading a file
    question: How do I get a presigned URL to download a file from S3?
  phrasing_ops: 2
  slug: adro1b33-presigned-url-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The projects API from ADRO — 21 operation(s) for projects.
  name: ADRO Projects API
  phrasing_intents:
  - id: projects_list
    intent: List projects
    question: Which projects are in my team?
  - id: projects_create
    intent: Create a project
    question: How do I create a new project with source files?
  - id: projects_retrieve
    intent: Get a project
    question: What are the details of one project?
  - id: projects_update
    intent: Update a project
    question: How do I rename a project or change its description?
  - id: projects_destroy
    intent: Delete a project
    question: How do I delete a project?
  - id: projects_activate_create
    intent: Activate a draft project
    question: How do I turn a draft project into an active one?
  - id: projects_artifacts_destroy
    intent: Delete a project artifact
    question: How do I remove one artifact from a project?
  - id: projects_close_create
    intent: Close a project
    question: How do I close a project?
  phrasing_ops: 31
  slug: adro1b33-projects-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The racing API from ADRO — 6 operation(s) for racing.
  name: ADRO Racing API
  phrasing_intents:
  - id: racing_drag_jobs_retrieve
    intent: List drag racing jobs
    question: What drag racing jobs are queued for processing?
  - id: racing_drag_prepare_create
    intent: Prepare a drag race session
    question: How do I prepare a new drag race session?
  - id: racing_executions_create
    intent: Record a drag race execution
    question: How do I record the outcome of a drag race?
  - id: racing_free_drive_profile_retrieve
    intent: Get the free drive profile
    question: What are my free drive settings?
  - id: racing_free_drive_profile_update
    intent: Update the free drive profile
    question: How do I change my free drive settings?
  - id: racing_free_drive_records_retrieve
    intent: List free drive records
    question: What free drive records do I have?
  - id: racing_free_drive_records_create
    intent: Submit a free drive lap time
    question: Can I post a lap time for my free-drive race?
  - id: racing_jobs_retrieve
    intent: List racing jobs
    question: What racing jobs are in progress?
  phrasing_ops: 19
  slug: adro1b33-racing-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The sample-stls API from ADRO — 2 operation(s) for sample-stls.
  name: ADRO Sample Stls API
  phrasing_intents:
  - id: sample_stls_list
    intent: List sample STL files
    question: Which sample STL files are available to me?
  - id: sample_stls_download_retrieve
    intent: Get a download URL for a sample STL
    question: How do I get a presigned URL to download a sample STL?
  phrasing_ops: 2
  slug: adro1b33-sample-stls-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The sketch API from ADRO — 13 operation(s) for sketch.
  name: ADRO Sketch API
  phrasing_intents:
  - id: sketch_generate_cancel_create
    intent: Cancel a Sketch generation
    question: How do I stop a Sketch generation that's still running?
  - id: sketch_generate_restore_create
    intent: Restore a Sketch generation
    question: Can I undo a Sketch generation and bring it back?
  - id: sketch_projects_create
    intent: Create a Sketch 2D project
    question: How do I start a new Sketch 2D project?
  - id: sketch_projects_sessions_retrieve
    intent: List Sketch 2D sessions for a project
    question: Which Sketch 2D sessions have run on a project?
  - id: sketch_projects_state_retrieve
    intent: Get a Sketch 2D project's state
    question: What is the current state of a Sketch 2D project?
  - id: sketch_projects_state_update
    intent: Update a Sketch 2D project's state
    question: How do I change the state of a Sketch 2D project?
  - id: sketch_sessions_create
    intent: Create a Sketch 2D session
    question: How do I start a Sketch 2D session on a project?
  - id: sketch_sessions_retrieve
    intent: Get a Sketch 2D session
    question: What are the details of a Sketch 2D session?
  phrasing_ops: 15
  slug: adro1b33-sketch-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The subscriptions API from ADRO — 2 operation(s) for subscriptions.
  name: ADRO Subscriptions API
  phrasing_intents:
  - id: teams_retained_results_retrieve
    intent: List a team's retained results
    question: Which results does a team keep after its subscription ends?
  - id: teams_retained_results_download_url_create
    intent: Get a download URL for a retained result
    question: How do I download a retained results artifact from a canceled team?
  phrasing_ops: 2
  slug: adro1b33-subscriptions-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The teams API from ADRO — 6 operation(s) for teams.
  name: ADRO Teams API
  phrasing_intents:
  - id: teams_retrieve
    intent: List my teams
    question: Which teams do I belong to?
  - id: teams_create
    intent: Create a team
    question: How do I create a new team?
  - id: teams_partial_update
    intent: Rename or update a team
    question: Can I rename a team?
  - id: teams_destroy
    intent: Delete a team
    question: How do I delete a team?
  - id: teams_invitations_retrieve
    intent: List pending team invitations
    question: Who has been invited to my team but hasn't joined yet?
  - id: teams_invitations_create
    intent: Invite an email to a team
    question: How do I invite someone to a team by email?
  - id: teams_invitations_destroy
    intent: Revoke a team invitation
    question: How do I withdraw an invitation sent to a team?
  - id: teams_members_retrieve
    intent: List a team's members
    question: Who are the members of a team?
  phrasing_ops: 11
  slug: adro1b33-teams-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The tenants API from ADRO — 1 operation(s) for tenants.
  name: ADRO Tenants API
  phrasing_intents:
  - id: tenants_exists_create
    intent: Check whether a tenant exists
    question: How do I check if a tenant already exists?
  phrasing_ops: 1
  slug: adro1b33-tenants-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The uploads API from ADRO — 2 operation(s) for uploads.
  name: ADRO Uploads API
  phrasing_intents:
  - id: uploads_list
    intent: List uploaded files
    question: Which files have I uploaded to the backend?
  - id: uploads_retrieve
    intent: Get an uploaded file
    question: How do I look up one uploaded file by id?
  phrasing_ops: 2
  slug: adro1b33-uploads-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The verifier API from ADRO — 2 operation(s) for verifier.
  name: ADRO Verifier API
  phrasing_intents:
  - id: verifier_email_verifier_create
    intent: Send an email verification code
    question: How do I send a verification code to a user's email?
  - id: verifier_email_verifier_confirm_create
    intent: Confirm an email verification code
    question: How do I confirm the code a user received for email verification?
  phrasing_ops: 2
  slug: adro1b33-verifier-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The Agent API from ADRO — 20 operation(s) for agent.
  name: ADRO Agent API
  phrasing_intents:
  - id: agentAttachmentCapabilities
    intent: List what attachments an agent can handle
    question: Which attachment types and sizes can an agent accept?
  - id: agentThreadNavigation
    intent: Navigate a project's agent threads
    question: How do I page through a project's agent threads?
  - id: agentThreadsList
    intent: List agent threads
    question: Which agent threads exist in my workspace?
  - id: agentThreadsCreate
    intent: Create an agent thread
    question: How do I start a new agent thread?
  - id: agentThreadsRetrieve
    intent: Get an agent thread
    question: What messages and status does one agent thread contain?
  - id: agentThreadsArchive
    intent: Archive an agent thread
    question: How do I archive an agent thread so it's no longer active?
  - id: agentAttachmentsRetrieve
    intent: Get an agent attachment
    question: How do I download an attachment from an agent thread?
  - id: agentAttachmentsDelete
    intent: Delete an agent attachment
    question: How do I remove an attachment from an agent thread?
  phrasing_ops: 22
  slug: adro1b33-agent-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The comment-notifications API from ADRO — 2 operation(s) for comment-notifications.
  name: ADRO Comment Notifications API
  phrasing_intents:
  - id: comment_notifications_retrieve
    intent: List comment notifications
    question: Which comments have been mentioned to me?
  - id: comment_notifications_read_create
    intent: Mark comment notifications as read
    question: How do I mark comment notifications as read?
  phrasing_ops: 2
  slug: adro1b33-comment-notifications-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The comment-threads API from ADRO — 2 operation(s) for comment-threads.
  name: ADRO Comment Threads API
  phrasing_intents:
  - id: comment_threads_retrieve
    intent: Get a comment thread
    question: How do I read the full comment thread on a document?
  - id: comment_threads_comments_retrieve
    intent: List comments in a thread
    question: What comments have been posted in a discussion thread?
  - id: comment_threads_comments_create
    intent: Post a comment to a thread
    question: How do I reply to a discussion thread?
  phrasing_ops: 3
  slug: adro1b33-comment-threads-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The comments API from ADRO — 1 operation(s) for comments.
  name: ADRO Comments API
  phrasing_intents:
  - id: comments_retrieve
    intent: Get a comment
    question: How do I read the text of one comment?
  - id: comments_partial_update
    intent: Edit a comment's content
    question: How do I edit the text of an existing comment?
  phrasing_ops: 2
  slug: adro1b33-comments-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The cwt API from ADRO — 16 operation(s) for cwt.
  name: ADRO Cwt API
  phrasing_intents:
  - id: cwt_capabilities_retrieve
    intent: Get the CWT capabilities
    question: What capabilities does the CWT service support?
  - id: cwt_input_sessions_create
    intent: Create a CWT input session
    question: How do I create an input session for a CWT run?
  - id: cwt_input_sessions_retrieve
    intent: Get a CWT input session
    question: How do I look up a CWT input session by its UID?
  - id: cwt_runs_list
    intent: List CWT runs
    question: Which CWT runs have I started?
  - id: cwt_runs_create
    intent: Start a CWT run
    question: How do I start a CWT run with an input session, vehicle and solver?
  - id: cwt_runs_retrieve
    intent: Get a CWT run
    question: How do I check the status of one CWT run?
  - id: cwt_runs_artifacts_retrieve
    intent: List artifacts of a CWT run
    question: What artifacts did a CWT run produce?
  - id: cwt_runs_artifact_download_retrieve
    intent: Download an artifact from a CWT run
    question: How do I download a specific output artifact from a CWT run?
  phrasing_ops: 17
  slug: adro1b33-cwt-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The geometry-cleaning API from ADRO — 20 operation(s) for geometry-cleaning.
  name: ADRO Geometry Cleaning API
  phrasing_intents:
  - id: geometry_cleaning_jobs_retrieve
    intent: Get a geometry cleaning job
    question: Is my geometry cleaning job done yet?
  - id: geometry_cleaning_jobs_partial_update
    intent: Rename or confirm a geometry cleaning job
    question: Can I rename a geometry cleaning job?
  - id: geometry_cleaning_jobs_ai_chat_create
    intent: Ask the AI assistant about a geometry cleaning job
    question: Can I ask the AI assistant to help fix geometry issues in a cleaning job?
  - id: geometry_cleaning_jobs_ai_proposals_validate_create
    intent: Validate AI proposals for a geometry cleaning job
    question: Can I validate the AI's proposed fixes for a geometry cleaning job without running them?
  - id: geometry_cleaning_jobs_answers_create
    intent: Submit answers to a geometry cleaning job
    question: How do I submit my answers to a geometry cleaning job?
  - id: geometry_cleaning_jobs_cancel_create
    intent: Cancel a geometry cleaning job
    question: Can I cancel a geometry cleaning job that's still running?
  - id: geometry_cleaning_jobs_progress_retrieve
    intent: Get live progress of a geometry cleaning job
    question: How far along is my geometry cleaning job?
  - id: geometry_cleaning_jobs_restart_create
    intent: Restart a geometry cleaning job with new answers
    question: Can I restart a geometry cleaning job using my answers?
  phrasing_ops: 22
  slug: adro1b33-geometry-cleaning-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The geometry-versions API from ADRO — 1 operation(s) for geometry-versions.
  name: ADRO Geometry Versions API
  phrasing_intents:
  - id: geometry_versions_retrieve
    intent: Get a geometry version
    question: How do I fetch the details of one geometry version?
  phrasing_ops: 1
  slug: adro1b33-geometry-versions-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The internal API from ADRO — 1 operation(s) for internal.
  name: ADRO Internal API
  phrasing_intents:
  - id: internal_racing_map_releases_create
    intent: Create a racing map release
    question: How do I create a racing map release for internal use?
  phrasing_ops: 1
  slug: adro1b33-internal-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The landing-announcements API from ADRO — 1 operation(s) for landing-announcements.
  name: ADRO Landing Announcements API
  phrasing_intents:
  - id: landing_announcements_retrieve
    intent: List landing announcements
    question: What announcements are shown on the landing page?
  phrasing_ops: 1
  slug: adro1b33-landing-announcements-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The marine API from ADRO — 3 operation(s) for marine.
  name: ADRO Marine API
  phrasing_intents:
  - id: marine_jobs_create
    intent: Create a marine job
    question: How do I create a new marine job?
  - id: marine_jobs_artifacts_create
    intent: Add an artifact to a marine job
    question: How do I attach a file artifact to a marine job?
  - id: marine_projects_jobs_create
    intent: Create a marine job in a project
    question: How do I create a marine job inside a project?
  phrasing_ops: 3
  slug: adro1b33-marine-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The Notifications API from ADRO — 4 operation(s) for notifications.
  name: ADRO Notifications API
  phrasing_intents:
  - id: notifications_retrieve
    intent: List my notifications
    question: What notifications have I received?
  - id: notifications_read_create
    intent: Mark notifications as read
    question: How do I mark specific notifications as read?
  - id: notifications_read_all_create
    intent: Mark all notifications read
    question: How do I mark every notification as read at once?
  - id: notifications_summary_retrieve
    intent: Get a notification summary
    question: How many unread notifications do I have?
  phrasing_ops: 4
  slug: adro1b33-notifications-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The special_offer API from ADRO — 1 operation(s) for special_offer.
  name: ADRO Special Offer API
  phrasing_intents:
  - id: special_offers_create
    intent: Apply for a special offer
    question: How do I apply for a special offer for my startup?
  phrasing_ops: 1
  slug: adro1b33-special-offer-api
- baseURL: https://api.aoxlabs.com
  baseurl_source: declared
  description: The student_team API from ADRO — 1 operation(s) for student_team.
  name: ADRO Student Team API
  phrasing_intents:
  - id: student_team_applications_create
    intent: Apply to join a student team
    question: How do I apply to join a student team?
  phrasing_ops: 1
  slug: adro1b33-student-team-api
artifact_total: 170
common:
- group: agent
  href: https://artifacts.apis.io/adro1b33/agentic-access/adro1b33-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adro1b33-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/rules/adro1b33-rules.yml
  title: ''
  type: Spectral
  url: rules/adro1b33-rules.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/json-ld/adro1b33-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adro1b33-context.jsonld
- group: design
  href: https://artifacts.apis.io/adro1b33/vocabulary/adro1b33-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adro1b33-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/conventions/adro1b33-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adro1b33-conventions.yml
- group: operate
  href: https://artifacts.apis.io/adro1b33/lifecycle/adro1b33-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adro1b33-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/hosts/adro1b33-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adro1b33-hosts.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/vendors/adro1b33-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adro1b33-vendors.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/capabilities/adro1b33-capability-edges.yml
  title: ADRO Business Capability Map
  type: CapabilityMap
  url: capabilities/adro1b33-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://adro.com/
- group: company
  title: ''
  type: Website
  url: https://aoxlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aoxlabs.com/product
- group: docs
  title: ''
  type: APIReference
  url: https://api.aoxlabs.com/swagger/
- group: commercial
  title: ''
  type: Pricing
  url: https://aoxlabs.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aoxlabs.com/login
- group: start
  title: ''
  type: Login
  url: https://aoxlabs.com/login
- group: operate
  title: ''
  type: Support
  url: https://aoxlabs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aoxlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aoxlabs.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://adro.com/blogs/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://aoxlabs.com/board
- group: agent
  href: https://artifacts.apis.io/adro1b33/mcp/adro1b33-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adro1b33-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adro1b33/llms/adro1b33-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adro1b33-llms.txt
- group: agent
  href: https://artifacts.apis.io/adro1b33/well-known/adro1b33-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adro1b33-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adro1b33/authentication/adro1b33-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adro1b33-authentication.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/conventions/adro1b33-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adro1b33-conventions.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/errors/adro1b33-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adro1b33-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/data-model/adro1b33-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adro1b33-data-model.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/conformance/adro1b33-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adro1b33-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adro1b33/conformance/adro1b33-conformance.yml
  title: ''
  type: Compliance
  url: conformance/adro1b33-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adro1b33/security/adro1b33-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adro1b33-trust-center.yml
- group: design
  href: https://artifacts.apis.io/adro1b33/lifecycle/adro1b33-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adro1b33-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adro1b33/changelog/adro1b33-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adro1b33-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/adro1b33/plans/adro1b33-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adro1b33-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adro1b33/rate-limits/adro1b33-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adro1b33-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/overlays/adro1b33-aox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adro1b33-aox-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/adro1b33/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/adro1b33/security/adro1b33-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adro1b33-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adro1b33/scopes/adro1b33-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adro1b33-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/adro1b33/terms/adro1b33-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adro1b33-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/privacy/adro1b33-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adro1b33-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adro1b33/eligibility/adro1b33-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adro1b33-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adro1b33/ai-preferences/adro1b33-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adro1b33-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adro1b33/data-license/adro1b33-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adro1b33-data-license.yml
created: '2026-09-07'
description: ADRO, Inc. (에이드로) is a South Korean mobility aerotech company in Yongin-si, Gyeonggi-do that designs and manufactures aerospace-grade carbon-fiber aerodynamic components for global automotive brands, and that has extended into software with AOX (Aerodynamic Optimization eXperience) — a web-based, GPU- and HPC-backed aerodynamic design and optimization platform operated at aoxlabs.com that takes a CAD or STL geometry through meshing, CFD simulation, shape optimization and post-processing without requiring CFD expertise. The AOX platform is backed by a public Django REST Framework contract at api.aoxlabs.com serving a 231-operation OpenAPI 3.0.3 document covering projects, jobs, LES runs, sketch sessions, patches, artifacts, assets, teams, credits, plans, subscriptions and payments. The company's US direct-to-consumer parts storefront at adro.com is a Shopify store that serves an agent-facing llms.txt and a live Universal Commerce Protocol (UCP) MCP endpoint.
finops:
- has_sources: true
  method: derived
  name: ADRO Finops
  primary_unit: ''
  service_category: ''
  slug: adro1b33-finops
  template: true
image: https://aoxlabs.com/logos/AOX_Main_dark.png
json_schemas:
- name: AgentAttachmentInitResponse
  property_count: 3
  slug: adro1b33-agent-attachment-init-response
- name: AgentAttachmentResponse
  property_count: 13
  slug: adro1b33-agent-attachment-response
- name: AgentClientClaimResponse
  property_count: 4
  slug: adro1b33-agent-client-claim-response
- name: AgentClientResultRequest
  property_count: 0
  slug: adro1b33-agent-client-result-request
- name: AgentConversationProjection
  property_count: 8
  slug: adro1b33-agent-conversation-projection
- name: AgentThreadNavigationResponse
  property_count: 4
  slug: adro1b33-agent-thread-navigation-response
- name: AiChatRequest
  property_count: 6
  slug: adro1b33-ai-chat-request
- name: AiChatResponse
  property_count: 12
  slug: adro1b33-ai-chat-response
- name: AiDiagnosisResponse
  property_count: 4
  slug: adro1b33-ai-diagnosis-response
- name: AiRecommendationResponse
  property_count: 7
  slug: adro1b33-ai-recommendation-response
- name: AiUsageResponse
  property_count: 3
  slug: adro1b33-ai-usage-response
- name: ArtifactCopyPendingResponse
  property_count: 3
  slug: adro1b33-artifact-copy-pending-response
- name: ArtifactCopyRequest
  property_count: 1
  slug: adro1b33-artifact-copy-request
- name: Artifact
  property_count: 12
  slug: adro1b33-artifact
- name: BillingKey
  property_count: 16
  slug: adro1b33-billing-key
- name: BillingKeySwapRequest
  property_count: 9
  slug: adro1b33-billing-key-swap-request
- name: BillingMethodSwap
  property_count: 13
  slug: adro1b33-billing-method-swap
- name: BookDemoCreate
  property_count: 11
  slug: adro1b33-book-demo-create
- name: BundlePurchase
  property_count: 9
  slug: adro1b33-bundle-purchase
- name: CanonicalJobSubmission
  property_count: 3
  slug: adro1b33-canonical-job-submission
- name: ChatRequest
  property_count: 4
  slug: adro1b33-chat-request
- name: CleaningProgress
  property_count: 15
  slug: adro1b33-cleaning-progress
- name: CleaningReview
  property_count: 2
  slug: adro1b33-cleaning-review
- name: CleaningRun
  property_count: 20
  slug: adro1b33-cleaning-run
- name: CommentContentRequestNode
  property_count: 0
  slug: adro1b33-comment-content-request-node
- name: CommentContentRequest
  property_count: 1
  slug: adro1b33-comment-content-request
- name: CommentNotificationPage
  property_count: 2
  slug: adro1b33-comment-notification-page
- name: CommentNotificationReadResponse
  property_count: 1
  slug: adro1b33-comment-notification-read-response
- name: CommentNotificationRead
  property_count: 1
  slug: adro1b33-comment-notification-read
- name: CreditBucket
  property_count: 11
  slug: adro1b33-credit-bucket
- name: CreditOperation
  property_count: 8
  slug: adro1b33-credit-operation
- name: CreditTransaction
  property_count: 10
  slug: adro1b33-credit-transaction
- name: CreditWallet
  property_count: 8
  slug: adro1b33-credit-wallet
- name: CurrentBillingMethod
  property_count: 5
  slug: adro1b33-current-billing-method
- name: CwtInputSession
  property_count: 6
  slug: adro1b33-cwt-input-session
- name: CwtRunCreateAccepted
  property_count: 11
  slug: adro1b33-cwt-run-create-accepted
- name: CwtRunCreate
  property_count: 8
  slug: adro1b33-cwt-run-create
- name: CwtRunDetail
  property_count: 19
  slug: adro1b33-cwt-run-detail
- name: CwtUploadInit
  property_count: 6
  slug: adro1b33-cwt-upload-init
- name: CwtUploadSummary
  property_count: 10
  slug: adro1b33-cwt-upload-summary
- name: DeletionExecutionStatus
  property_count: 13
  slug: adro1b33-deletion-execution-status
- name: DiagnoseRequest
  property_count: 2
  slug: adro1b33-diagnose-request
- name: EmailVerifierConfirm
  property_count: 3
  slug: adro1b33-email-verifier-confirm
- name: EmailVerifierCreate
  property_count: 2
  slug: adro1b33-email-verifier-create
- name: FileUploadTracker
  property_count: 16
  slug: adro1b33-file-upload-tracker
- name: G2JobRestart
  property_count: 2
  slug: adro1b33-g2-job-restart
- name: GeometryVersionDetail
  property_count: 10
  slug: adro1b33-geometry-version-detail
- name: ImprovementRequestCreate
  property_count: 4
  slug: adro1b33-improvement-request-create
- name: ImprovementRequest
  property_count: 18
  slug: adro1b33-improvement-request
- name: JobDownloadTicket
  property_count: 9
  slug: adro1b33-job-download-ticket
- name: JobMonitorResponse
  property_count: 8
  slug: adro1b33-job-monitor-response
- name: JobParametersResponse
  property_count: 6
  slug: adro1b33-job-parameters-response
- name: Job
  property_count: 41
  slug: adro1b33-job
- name: JobUsageSummary
  property_count: 1
  slug: adro1b33-job-usage-summary
- name: LandingSiteAnnouncementList
  property_count: 1
  slug: adro1b33-landing-site-announcement-list
- name: LesAutoconfig
  property_count: 9
  slug: adro1b33-les-autoconfig
- name: LesAutoconfigUploadComplete
  property_count: 3
  slug: adro1b33-les-autoconfig-upload-complete
- name: LesCapabilities
  property_count: 9
  slug: adro1b33-les-capabilities
- name: LesInputUpload
  property_count: 5
  slug: adro1b33-les-input-upload
- name: LesRun
  property_count: 30
  slug: adro1b33-les-run
- name: LesRunSubmission
  property_count: 14
  slug: adro1b33-les-run-submission
- name: MeResponse
  property_count: 18
  slug: adro1b33-me-response
- name: NotificationPage
  property_count: 3
  slug: adro1b33-notification-page
- name: NotificationReadAll
  property_count: 2
  slug: adro1b33-notification-read-all
- name: NotificationRead
  property_count: 1
  slug: adro1b33-notification-read
- name: NotificationSummary
  property_count: 3
  slug: adro1b33-notification-summary
- name: OneTimePrepareResponse
  property_count: 27
  slug: adro1b33-one-time-prepare-response
- name: PaginatedArtifactListList
  property_count: 4
  slug: adro1b33-paginated-artifact-list-list
- name: PaginatedFileUploadTrackerList
  property_count: 4
  slug: adro1b33-paginated-file-upload-tracker-list
- name: PatchMergeResponse
  property_count: 5
  slug: adro1b33-patch-merge-response
- name: PatchMerge
  property_count: 1
  slug: adro1b33-patch-merge
- name: PatchProxyArtifactPresign
  property_count: 6
  slug: adro1b33-patch-proxy-artifact-presign
- name: PatchProxyArtifact
  property_count: 19
  slug: adro1b33-patch-proxy-artifact
- name: Patch
  property_count: 43
  slug: adro1b33-patch
- name: PatchUnmergeResponse
  property_count: 4
  slug: adro1b33-patch-unmerge-response
- name: Payment
  property_count: 26
  slug: adro1b33-payment
- name: Plan
  property_count: 19
  slug: adro1b33-plan
- name: PreparationChatRequest
  property_count: 5
  slug: adro1b33-preparation-chat-request
- name: PreparationProposalRequest
  property_count: 2
  slug: adro1b33-preparation-proposal-request
- name: Presigned
  property_count: 9
  slug: adro1b33-presigned
- name: ProjectActivate
  property_count: 31
  slug: adro1b33-project-activate
- name: ProjectCommentPage
  property_count: 2
  slug: adro1b33-project-comment-page
- name: ProjectComment
  property_count: 9
  slug: adro1b33-project-comment
- name: ProjectCommentThread
  property_count: 7
  slug: adro1b33-project-comment-thread
- name: Project
  property_count: 30
  slug: adro1b33-project
- name: RaceFeedback
  property_count: 3
  slug: adro1b33-race-feedback
- name: RaceJobListResponse
  property_count: 2
  slug: adro1b33-race-job-list-response
- name: RaceLapCreate
  property_count: 9
  slug: adro1b33-race-lap-create
- name: RaceSessionCreate
  property_count: 4
  slug: adro1b33-race-session-create
- name: RaceSessionResponse
  property_count: 7
  slug: adro1b33-race-session-response
- name: SampleStlDownload
  property_count: 2
  slug: adro1b33-sample-stl-download
- name: SampleStl
  property_count: 4
  slug: adro1b33-sample-stl
- name: Signup
  property_count: 5
  slug: adro1b33-signup
- name: SketchConditions
  property_count: 1
  slug: adro1b33-sketch-conditions
- name: SketchGeometry
  property_count: 3
  slug: adro1b33-sketch-geometry
- name: SketchProjectCreate
  property_count: 2
  slug: adro1b33-sketch-project-create
- name: SketchProjectState
  property_count: 6
  slug: adro1b33-sketch-project-state
- name: SketchProjectStateUpdate
  property_count: 2
  slug: adro1b33-sketch-project-state-update
- name: SketchSession
  property_count: 18
  slug: adro1b33-sketch-session
- name: SocialRegister
  property_count: 2
  slug: adro1b33-social-register
- name: SpecialOfferRequestCreate
  property_count: 13
  slug: adro1b33-special-offer-request-create
- name: StorageAddonQuote
  property_count: 16
  slug: adro1b33-storage-addon-quote
- name: StudentTeamApplicationCreate
  property_count: 11
  slug: adro1b33-student-team-application-create
- name: SubscriptionCycle
  property_count: 11
  slug: adro1b33-subscription-cycle
- name: Subscription
  property_count: 21
  slug: adro1b33-subscription
- name: TeamStorageAddon
  property_count: 15
  slug: adro1b33-team-storage-addon
- name: UnifiedJobSubmissionResponse
  property_count: 8
  slug: adro1b33-unified-job-submission-response
- name: UpgradeResponse
  property_count: 22
  slug: adro1b33-upgrade-response
- name: UserForcePasswordChange
  property_count: 2
  slug: adro1b33-user-force-password-change
- name: UserMeUsage
  property_count: 3
  slug: adro1b33-user-me-usage
- name: UserSocialLogin
  property_count: 9
  slug: adro1b33-user-social-login
jsonld:
- class_count: 120
  name: Adro1B33 Context
  property_count: 352
  slug: adro1b33-context
layout: provider
mcp_servers:
- description: Remote MCP server at adro.com; 13 tools listed.
  name: ADRO US Store — UCP Commerce MCP
  slug: adro-us-store-ucp-commerce-mcp
modified: '2026-10-20'
name: ADRO
nav: Providers
network: true
overview: 'ADRO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Accounts API, AI API, Announcements API, and 42 more. Tagged areas include Aerodynamics, Computational Fluid Dynamics, Simulation, Automotive, and Engineering.


  The ADRO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ADRO''s developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, changelog, and 37 more developer resources.'
plans:
- name: ADRO Plans Pricing
  plan_count: 5
  slug: adro1b33-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: ADRO Rate Limits
  slug: adro1b33-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: ADRO API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: adro1b33-rules
scopes:
- name: ADRO Scopes
  scope_count: 4
  slug: adro1b33-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 15.7
    discoverability: 66.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 44
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adro1b33/adro1b33-2026-10-11T092845.png
security:
- kind: authentication
  name: ADRO Authentication
  slug: adro1b33-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ADRO Domain Security
  slug: adro1b33-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ADRO Trust Center
  slug: adro1b33-trust-center
  summary_line: ISO/IEC 27001:2022, TISAX
skill_count: 3
skills:
- name: manage-project-lifecycle
  slug: adro1b33-manage-project-lifecycle
  url: https://artifacts.apis.io/adro1b33/skills/adro1b33-manage-project-lifecycle.md
- name: run-aerodynamic-optimization
  slug: adro1b33-run-aerodynamic-optimization
  url: https://artifacts.apis.io/adro1b33/skills/adro1b33-run-aerodynamic-optimization.md
- name: shop-adro-parts
  slug: adro1b33-shop-adro-parts
  url: https://artifacts.apis.io/adro1b33/skills/adro1b33-shop-adro-parts.md
slug: adro1b33
tags:
- Aerodynamics
- Computational Fluid Dynamics
- Simulation
- Automotive
- Engineering
- Optimization
- Manufacturing
- Artificial Intelligence
- High Performance Computing
- E-Commerce
- MCP
- South Korea
website: https://adro.com/
---
