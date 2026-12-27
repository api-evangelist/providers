---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The activity API from Superb AI — 3 operation(s) for activity.
  name: Superb AI Activity API
  phrasing_intents:
  - id: activity-list_tenant_activity
    intent: List tenant-wide activity
    question: Who has been doing what across the whole workspace?
  - id: activity-list_project_activity
    intent: List project activity
    question: What has happened on a particular project?
  - id: activity-list_dataset_activity
    intent: List dataset activity
    question: Who has been touching a dataset?
  phrasing_ops: 3
  slug: superb-ai-activity-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The annotations API from Superb AI — 9 operation(s) for annotations.
  name: Superb AI Annotations API
  phrasing_intents:
  - id: annotations-list_annotations
    intent: List annotations in a project
    question: How do I pull every annotation a labeler made on a project?
  - id: annotations-batch_delete_annotations
    intent: Delete annotations by id
    question: How do I remove several annotations from a project at once?
  - id: annotations-project_batch_create_annotations
    intent: Create annotations in one sync call
    question: Can I import a batch of predictions into a project in a single synchronous call?
  - id: annotations-annotation_import_init
    intent: Start an NDJSON import of annotations
    question: How do I upload a large NDJSON file of annotations before creating them?
  - id: annotations-project_bulk_create_annotations
    intent: Import annotations asynchronously
    question: How do I import a huge batch of annotations into a project asynchronously?
  - id: annotations-batch_edit_annotations
    intent: Create, update and delete annotations in one transaction
    question: How do I save a batch of edits to annotations in one atomic transaction?
  - id: annotations-list_asset_revisions
    intent: List an asset's commits
    question: Which commits have been made on an asset in a project?
  - id: annotations-get_asset_revision
    intent: Get an asset's annotation snapshot at a commit
    question: What did an asset look like with its annotations at a specific commit?
  phrasing_ops: 9
  slug: superb-ai-annotations-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The api-keys API from Superb AI — 2 operation(s) for api-keys.
  name: Superb AI API Keys API
  phrasing_intents:
  - id: api-keys-create_api_key
    intent: Create an API key for the calling user
    question: How do I mint a long-lived credential for my own user?
  - id: api-keys-list_api_keys
    intent: List my active API keys
    question: Which API keys have I minted for this tenant?
  - id: api-keys-revoke_api_key
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: superb-ai-api-keys-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The auth API from Superb AI — 4 operation(s) for auth.
  name: Superb AI Auth API
  phrasing_intents:
  - id: auth-authorize
    intent: Get the login URL for the frontend
    question: Where does the frontend redirect the user to start logging in?
  - id: auth-callback
    intent: Exchange the auth code for tokens
    question: How does the frontend turn the AuthKit code into an access token?
  - id: auth-refresh
    intent: Refresh the access token
    question: How do I get a new access token when the old one expires?
  - id: auth-logout
    intent: Log out and revoke the session
    question: How do I log a user out of the labeling platform?
  phrasing_ops: 4
  slug: superb-ai-auth-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The auto-label API from Superb AI — 4 operation(s) for auto-label.
  name: Superb AI Auto Label API
  phrasing_intents:
  - id: auto-label-get_config
    intent: Get a project's auto-label config
    question: Which model and class map does my auto-labeling project use?
  - id: auto-label-put_config
    intent: Set a project's auto-label config
    question: How do I point auto-label at a trained SageMaker model?
  - id: auto-label-create_run
    intent: Start a batch auto-label run
    question: How do I pre-label every unannotated image in a project?
  - id: auto-label-list_runs
    intent: List auto-label runs
    question: What auto-label runs have been run on my project?
  - id: auto-label-cancel_run
    intent: Cancel an in-flight auto-label run
    question: Can I stop a batch auto-label run that's still running?
  - id: auto-label-suggest
    intent: Suggest auto-labels for one image
    question: Can I get auto-label suggestions for a single image without saving them?
  phrasing_ops: 6
  slug: superb-ai-auto-label-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The comments API from Superb AI — 5 operation(s) for comments.
  name: Superb AI Comments API
  phrasing_intents:
  - id: comments-create_comment
    intent: Comment on an asset or reply to a thread
    question: How do I annotate a specific pixel or frame on an image?
  - id: comments-list_asset_comments
    intent: List comments on an asset
    question: How do I see every comment on one image or video in a project?
  - id: comments-list_project_comments
    intent: List project-wide comments
    question: What issues are open across the whole project?
  - id: comments-update_comment
    intent: Edit a comment or move its anchor
    question: How do I change the text of a comment?
  - id: comments-delete_comment
    intent: Delete a comment
    question: How do I delete a comment I posted by mistake?
  - id: comments-resolve_comment
    intent: Mark a comment thread resolved
    question: How do I mark an issue as resolved?
  - id: comments-reopen_comment
    intent: Reopen a resolved comment
    question: How do I reopen an issue that was resolved?
  phrasing_ops: 7
  slug: superb-ai-comments-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The datasets API from Superb AI — 1 operation(s) for datasets.
  name: Superb AI Datasets API
  phrasing_intents:
  - id: datasets-list_all_datasets
    intent: List datasets in a tenant
    question: Which datasets exist in my labeling tenant?
  phrasing_ops: 1
  slug: superb-ai-datasets-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The deployments API from Superb AI — 4 operation(s) for deployments.
  name: Superb AI Deployments API
  phrasing_intents:
  - id: deployments-deploy_model
    intent: Deploy a model to the Multi-Model Endpoint
    question: How do I deploy a trained model to the shared Multi-Model Endpoint?
  - id: deployments-list_deployments
    intent: List a tenant's model deployments
    question: Which models are deployed in my tenant?
  - id: deployments-get_deployment
    intent: Get a model deployment
    question: What is the status of a specific deployment?
  - id: deployments-stop_deployment
    intent: Stop a model deployment
    question: How do I stop a model deployment I no longer need?
  - id: deployments-predict
    intent: Run inference on a deployed model
    question: How do I send an image to a deployed model for prediction?
  phrasing_ops: 5
  slug: superb-ai-deployments-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The exports API from Superb AI — 3 operation(s) for exports.
  name: Superb AI Exports API
  phrasing_intents:
  - id: exports-create_export
    intent: Export a frozen version
    question: How do I export a frozen version so I can train on it?
  - id: exports-list_exports
    intent: List exports of a frozen version
    question: Which export bundles have I requested for a frozen version?
  - id: exports-get_export_download
    intent: Get a download link for an export
    question: How do I download an export bundle I requested?
  - id: exports-delete_export
    intent: Delete an export row
    question: Can I delete an export row I no longer need?
  phrasing_ops: 4
  slug: superb-ai-exports-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The foundation-models API from Superb AI — 3 operation(s) for foundation-models.
  name: Superb AI Foundation Models API
  phrasing_intents:
  - id: foundation-models-list_foundation_models
    intent: List foundation models
    question: Which foundation models are available to my tenant?
  - id: foundation-models-get_foundation_model
    intent: Get a foundation model
    question: What does a specific foundation model return for a given prompt?
  - id: foundation-models-predict
    intent: Run inference on a foundation model
    question: How do I run a prompt against a foundation model?
  phrasing_ops: 3
  slug: superb-ai-foundation-models-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The Health API from Superb AI — 1 operation(s) for health.
  name: Superb AI Health API
  phrasing_intents:
  - id: default-health
    intent: Check the service health
    question: Is the labeling service up and responding?
  phrasing_ops: 1
  slug: superb-ai-health-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The image_assets API from Superb AI — 10 operation(s) for image_assets.
  name: Superb AI Image Assets API
  phrasing_intents:
  - id: image_assets-upload_init
    intent: Start an image asset upload
    question: How do I begin uploading an image file to a dataset?
  - id: image_assets-upload_init_batch
    intent: Start many image uploads at once
    question: Can I upload a whole folder of images in one request?
  - id: image_assets-upload_complete
    intent: Complete an image asset upload
    question: How do I finish an image upload once the file is uploaded to S3?
  - id: image_assets-list_assets
    intent: List image assets in a dataset
    question: Which images have been uploaded to my dataset?
  - id: image_assets-get_asset
    intent: Get an image asset
    question: How do I fetch one image asset by its ID?
  - id: image_assets-get_asset_download_url
    intent: Get a download link for an image asset
    question: How does the labeling app get the full-size image to draw on canvas?
  - id: image_assets-get_asset_thumbnail_url
    intent: Get a thumbnail link for an image asset
    question: Can I get a thumbnail URL for an image asset to preview it?
  - id: image_assets-search_assets
    intent: Search a dataset with multimodal queries
    question: Can I search images with text or another image as the query?
  phrasing_ops: 10
  slug: superb-ai-image-assets-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The image_datasets API from Superb AI — 4 operation(s) for image_datasets.
  name: Superb AI Image Datasets API
  phrasing_intents:
  - id: image_datasets-create_image_dataset
    intent: Create an image dataset
    question: How do I create a new image dataset for my tenant?
  - id: image_datasets-get_image_dataset
    intent: Get an image dataset
    question: What are the details of an image dataset?
  - id: image_datasets-update_image_dataset
    intent: Update an image dataset
    question: Can I rename an existing image dataset?
  - id: image_datasets-delete_image_dataset
    intent: Delete an image dataset
    question: How do I delete an image dataset?
  - id: image_datasets-get_image_dataset_stats
    intent: Get an image dataset's stats
    question: How many assets are in an image dataset, and how many are ready for search?
  - id: image_datasets-embed_image_dataset
    intent: Embed an image dataset
    question: How do I kick off a vector embedding pass over all images in a dataset?
  phrasing_ops: 6
  slug: superb-ai-image-datasets-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The invitations API from Superb AI — 2 operation(s) for invitations.
  name: Superb AI Invitations API
  phrasing_intents:
  - id: invitations-create_invitation
    intent: Invite someone to the workspace
    question: How do I invite a teammate to my workspace?
  - id: invitations-list_invitations
    intent: List pending invitations
    question: Who is still waiting to accept an invitation to my workspace?
  - id: invitations-revoke_invitation_route
    intent: Revoke a pending invitation
    question: Can I withdraw an invitation before the invitee accepts?
  phrasing_ops: 3
  slug: superb-ai-invitations-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The jobs API from Superb AI — 2 operation(s) for jobs.
  name: Superb AI Jobs API
  phrasing_intents:
  - id: jobs-get_job
    intent: Get a labeling job
    question: What is the status of one labeling job?
  - id: jobs-list_jobs
    intent: List labeling jobs
    question: Which labeling jobs are still in progress?
  phrasing_ops: 2
  slug: superb-ai-jobs-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The labeling-time API from Superb AI — 2 operation(s) for labeling-time.
  name: Superb AI Labeling Time API
  phrasing_intents:
  - id: labeling-time-post_heartbeat
    intent: Record labeling active seconds
    question: How do I send active seconds from the labeling UI so they count toward a labeler's time?
  - id: labeling-time-get_report
    intent: Get labeling active-seconds report
    question: How much time has each labeler spent labeling in a project?
  phrasing_ops: 2
  slug: superb-ai-labeling-time-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The me API from Superb AI — 4 operation(s) for me.
  name: Superb AI Me API
  phrasing_intents:
  - id: me-list_my_tenants
    intent: List workspaces I belong to
    question: Which workspaces does my account belong to?
  - id: me-create_my_tenant
    intent: Create a new workspace
    question: How do I create a new workspace as the admin?
  - id: me-list_my_invitations
    intent: List invitations sent to my email
    question: Which workspace invitations have I received?
  - id: me-accept_invitation
    intent: Join a workspace by accepting an invitation
    question: How do I accept a workspace invitation?
  - id: me-decline_invitation
    intent: Decline a workspace invitation
    question: Can I turn down a workspace invitation?
  phrasing_ops: 5
  slug: superb-ai-me-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The models API from Superb AI — 2 operation(s) for models.
  name: Superb AI Models API
  phrasing_intents:
  - id: models-list_models
    intent: List a tenant's trained models
    question: Which trained models exist across all projects in my tenant?
  - id: models-get_model
    intent: Get a trained model
    question: What are the details of one trained model?
  - id: models-update_model
    intent: Rename or redescribe a trained model
    question: Can I rename a trained model?
  - id: models-delete_model
    intent: Delete a trained model
    question: How do I delete a trained model I no longer need?
  phrasing_ops: 4
  slug: superb-ai-models-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The project-guidelines API from Superb AI — 2 operation(s) for project-guidelines.
  name: Superb AI Project Guidelines API
  phrasing_intents:
  - id: project-guidelines-get_guideline
    intent: Read a project's labeling guideline
    question: What does the labeling guideline say for this project?
  - id: project-guidelines-upsert_guideline
    intent: Set or update a project's guideline
    question: How do I change the labeling guideline for a project?
  - id: project-guidelines-init_guideline_image_upload
    intent: Upload an image for a project guideline
    question: How do I add an image to a labeling guideline?
  phrasing_ops: 3
  slug: superb-ai-project-guidelines-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The projects API from Superb AI — 34 operation(s) for projects.
  name: Superb AI Projects API
  phrasing_intents:
  - id: projects-create_project
    intent: Create a labeling project
    question: How do I start a new labeling project for a dataset?
  - id: projects-list_projects
    intent: List a tenant's labeling projects
    question: Which labeling projects exist in my tenant?
  - id: projects-get_project_endpoint
    intent: Get a labeling project
    question: What are the details of one labeling project?
  - id: projects-update_project
    intent: Update a labeling project
    question: Can I rename a labeling project or change its assignment mode?
  - id: projects-delete_project
    intent: Permanently delete a labeling project
    question: How do I permanently delete a labeling project and everything in it?
  - id: projects-get_project_progress
    intent: Get a labeling project's progress
    question: What percentage of labeling is done on a project?
  - id: projects-list_classes
    intent: List classes in a labeling project
    question: What classes are defined in a labeling project?
  - id: projects-create_class
    intent: Create a top-level class in a project
    question: How do I add a new top-level class to a labeling project?
  phrasing_ops: 48
  slug: superb-ai-projects-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The projects-visualization API from Superb AI — 1 operation(s) for projects-visualization.
  name: Superb AI Projects Visualization API
  phrasing_intents:
  - id: projects-visualization-annotations_multi_source
    intent: Get per-source annotations for an asset
    question: How do I render annotations on one image for visualization?
  phrasing_ops: 1
  slug: superb-ai-projects-visualization-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The projects-workflow API from Superb AI — 15 operation(s) for projects-workflow.
  name: Superb AI Projects Workflow API
  phrasing_intents:
  - id: projects-workflow-claim_asset
    intent: Claim a labeling task for myself
    question: How does a labeler pick up a task that is still unassigned?
  - id: projects-workflow-assign_asset
    intent: Assign a labeling task to a user
    question: How does a manager assign a labeling task to a specific labeler?
  - id: projects-workflow-unassign_asset
    intent: Clear the assignee from a labeling task
    question: How do I unassign a task so it can be reassigned?
  - id: projects-workflow-submit_asset
    intent: Submit my labeling work for review
    question: How do I hand in the labels I just drew on a task?
  - id: projects-workflow-approve_asset
    intent: Approve a labeling task
    question: How does a reviewer approve a labeler's work?
  - id: projects-workflow-reject_asset
    intent: Reject a labeling task
    question: How do I send a labeler's work back for changes?
  - id: projects-workflow-skip_asset
    intent: Skip a labeling task
    question: How do I skip a task I can't label?
  - id: projects-workflow-reopen_asset
    intent: Reopen a skipped labeling task
    question: How do I bring a skipped labeling task back into the queue?
  phrasing_ops: 16
  slug: superb-ai-projects-workflow-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The segment API from Superb AI — 1 operation(s) for segment.
  name: Superb AI Segment API
  phrasing_intents:
  - id: segment-segment
    intent: Segment an image with a prompt
    question: How do I get a segmentation mask for one image in my project?
  phrasing_ops: 1
  slug: superb-ai-segment-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The tenants API from Superb AI — 1 operation(s) for tenants.
  name: Superb AI Tenants API
  phrasing_intents:
  - id: tenants-create_tenant
    intent: Create a tenant
    question: How do I create a new tenant for my labeling platform?
  phrasing_ops: 1
  slug: superb-ai-tenants-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The training API from Superb AI — 6 operation(s) for training.
  name: Superb AI Training API
  phrasing_intents:
  - id: training-create_training_run
    intent: Start a training run
    question: How do I train a model on a model version?
  - id: training-list_training_runs
    intent: List training runs for a model version
    question: Which training runs have been run on a model version?
  - id: training-get_training_run
    intent: Get a training run
    question: What is the status of a training run?
  - id: training-get_training_metrics
    intent: Get per-epoch training metrics
    question: How do I chart train and validation loss over epochs?
  - id: training-cancel_training_run
    intent: Cancel a training run
    question: How do I stop a training run that is still running?
  - id: training-get_training_stats
    intent: Preview training readiness for a task
    question: How many images and instances does a task have before training?
  - id: training-get_training_catalog
    intent: List training models
    question: Which models can I train on?
  phrasing_ops: 7
  slug: superb-ai-training-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The users API from Superb AI — 4 operation(s) for users.
  name: Superb AI Users API
  phrasing_intents:
  - id: users-create_user_seeded
    intent: Seed a ready-to-login user
    question: How do I create a new workspace member with a password without sending an email?
  - id: users-list_users
    intent: List workspace users
    question: Who are the members of my workspace?
  - id: users-leave_workspace
    intent: Leave this workspace
    question: How do I leave a workspace without deleting my account?
  - id: users-get_me
    intent: Get my own user profile
    question: What are my own name and email in this workspace?
  - id: users-update_me
    intent: Update my own name
    question: How do I change my own first or last name?
  - id: users-change_my_password
    intent: Change my own password
    question: How do I change my password through the API?
  - id: users-update_user_role
    intent: Change a user's workspace role
    question: How do I make someone an admin?
  - id: users-remove_member
    intent: Remove a user from the workspace
    question: How do I remove someone from my workspace?
  phrasing_ops: 8
  slug: superb-ai-users-api
- baseURL: https://api.bdai.superb-ai.com
  baseurl_source: declared
  description: The versions API from Superb AI — 1 operation(s) for versions.
  name: Superb AI Versions API
  phrasing_intents:
  - id: versions-list_tenant_versions
    intent: List a tenant's model versions
    question: Which model versions exist in my workspace?
  phrasing_ops: 1
  slug: superb-ai-versions-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/superb-ai/capabilities/superb-ai-capability-edges.yml
  title: Superb AI Business Capability Map
  type: CapabilityMap
  url: capabilities/superb-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/superb-ai/overlays/superb-ai-mlops-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superb-ai-mlops-platform-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://superb-ai.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superb-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superb-ai.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bdai.superb-ai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superb-ai.com/docs/welcome
- group: operate
  title: ''
  type: Support
  url: https://superb-ai.com/en/company/contact
- group: company
  title: ''
  type: Blog
  url: https://superb-ai.com/en/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Superb-AI-Suite
- group: commercial
  title: ''
  type: Pricing
  url: https://superb-ai.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.superb-ai.com/auth/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superbai.notion.site/Terms-of-Use-a20d09ccfc28469987e61552eee3e3c4?pvs=4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superbai.notion.site/Privacy-Policy-880523efa01649708e64696332d1ca60
- group: auth
  href: https://artifacts.apis.io/superb-ai/security/superb-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superb-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/superb-ai/security/superb-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superb-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/superb-ai/authentication/superb-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superb-ai-authentication.yml
- group: build
  href: https://artifacts.apis.io/superb-ai/packages/superb-ai-packages.yml
  title: ''
  type: Packages
  url: packages/superb-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/superb-ai/packages/superb-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/superb-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/superb-ai/cli/superb-ai-cli.yml
  title: ''
  type: CLI
  url: cli/superb-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/superb-ai/mcp/superb-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superb-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/superb-ai/mcp/superb-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/superb-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/superb-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/superb-ai/llms/superb-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superb-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/superb-ai/conventions/superb-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superb-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superb-ai/conventions/superb-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/superb-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superb-ai/errors/superb-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superb-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superb-ai/data-model/superb-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superb-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/superb-ai/rate-limits/superb-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superb-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superb-ai/plans/superb-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superb-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superb-ai/lifecycle/superb-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superb-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/superb-ai/changelog/superb-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superb-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/superb-ai/conformance/superb-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superb-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/superb-ai/conformance/superb-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/superb-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/superb-ai/compliance/superb-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superb-ai-compliance.yml
created: '2026-08-29'
description: Superb AI (Superb AI Inc.) is a vision-intelligence company that turns industrial visual data into models enterprises can deploy. Its Superb Platform covers the data-centric computer-vision lifecycle end to end — dataset and image-asset management, human and automated annotation (Superb Label), dataset curation and embedding search (Superb Curate), model training, diagnosis and hosted inference endpoints (Superb Model), plus the ZERO vision foundation model for open-vocabulary detection. The platform is used by manufacturing, logistics, mobility and physical-security teams, and is delivered as cloud, private-cloud and air-gapped on-premise deployments. Developers reach it through a multi-tenant REST API, a first-party Python SDK family and the spb command-line interface.
finops:
- has_sources: true
  method: derived
  name: Superb AI Finops
  primary_unit: ''
  service_category: ''
  slug: superb-ai-finops
  template: true
image: https://superb-ai.com/logo/superb-logo-circle.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.superb-ai.com requiring OAuth.
  name: Superb AI Documentation MCP Server
  slug: superb-ai-documentation-mcp-server
modified: '2026-08-29'
name: Superb AI
nav: Providers
network: true
overview: 'Superb AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Activity API, Annotations API, API Keys API, and 24 more. Tagged areas include Artificial Intelligence, Machine Learning, Computer Vision, Data Labeling, and Annotation.


  The Superb AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Superb AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Superb AI Plans Pricing
  plan_count: 7
  slug: superb-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Superb AI Rate Limits
  slug: superb-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Superb AI API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 12
  slug: superb-ai-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 52.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/superb-ai/superb-ai-2026-09-02T161212.png
security:
- kind: authentication
  name: Superb AI Authentication
  slug: superb-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Superb AI Domain Security
  slug: superb-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Superb AI Trust Center
  slug: superb-ai-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 4
skills:
- name: superb-ai-export-training-data
  slug: superb-ai-export-training-data
  url: https://artifacts.apis.io/superb-ai/skills/superb-ai-export-training-data.md
- name: superb-ai-ingest-image-dataset
  slug: superb-ai-ingest-image-dataset
  url: https://artifacts.apis.io/superb-ai/skills/superb-ai-ingest-image-dataset.md
- name: superb-ai-label-and-version-project
  slug: superb-ai-label-and-version-project
  url: https://artifacts.apis.io/superb-ai/skills/superb-ai-label-and-version-project.md
- name: superb-ai-train-and-deploy-model
  slug: superb-ai-train-and-deploy-model
  url: https://artifacts.apis.io/superb-ai/skills/superb-ai-train-and-deploy-model.md
slug: superb-ai
tags:
- Artificial Intelligence
- Machine Learning
- Computer Vision
- Data Labeling
- Annotation
- MLOps
- Training Data
- Model Training
- Inference
- Datasets
website: https://superb-ai.com/en
---
