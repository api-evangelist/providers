---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 7
  name: Gencove Agentic Access
  operation_count: 151
  slug: gencove-agentic-access
  summary_line: 151 operations · 83 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The array API from Gencove — 1 operation(s) for array.
  name: Gencove Array API
  phrasing_intents:
  - id: array_data_upload_form_create
    intent: Create a temporary array data upload form
    question: How do I give a partner's end user a link to upload array data?
  phrasing_ops: 1
  slug: gencove-array-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The basespace API from Gencove — 6 operation(s) for basespace.
  name: Gencove Basespace API
  phrasing_intents:
  - id: basespace_biosamples_import_create
    intent: Add BaseSpace biosamples to a project
    question: How do I bring BaseSpace biosamples into a Gencove project?
  - id: basespace_project_biosamples_list
    intent: List biosamples in a BaseSpace project
    question: Which biosamples are in my BaseSpace project?
  - id: basespace_projects_list
    intent: List my BaseSpace projects
    question: What BaseSpace projects do I have access to?
  - id: basespace_projects_autoimport_list
    intent: List autoimport jobs for BaseSpace projects
    question: Which autoimport jobs are set up for my BaseSpace projects?
  - id: basespace_projects_autoimport_create
    intent: Create or update a BaseSpace autoimport job
    question: How do I autoimport all biosamples from a BaseSpace project into Gencove?
  - id: basespace_projects_autoimport_destroy
    intent: Remove a BaseSpace auto-import mapping
    question: Can I stop BaseSpace from auto-importing a project?
  - id: basespace_projects_import_create
    intent: Import all biosamples from BaseSpace projects
    question: How do I import every biosample from several BaseSpace projects into one Gencove project?
  phrasing_ops: 7
  slug: gencove-basespace-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The batch API from Gencove — 1 operation(s) for batch.
  name: Gencove Batch API
  phrasing_intents:
  - id: batches_retrieve
    intent: Get a batch of analysis jobs
    question: How do I check the status of a batch of analysis jobs?
  phrasing_ops: 1
  slug: gencove-batch-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The billing API from Gencove — 1 operation(s) for billing.
  name: Gencove Billing API
  phrasing_intents:
  - id: billing_portal_create
    intent: Get a customer portal link
    question: How does a customer open the billing portal to pay or change their plan?
  phrasing_ops: 1
  slug: gencove-billing-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The explorer API from Gencove — 10 operation(s) for explorer.
  name: Gencove Explorer API
  phrasing_intents:
  - id: explorer_access_url_create
    intent: Get an Explorer access URL for an instance
    question: How do I get a temporary link to open an Explorer instance?
  - id: explorer_cost_reporting_list
    intent: List Explorer cost reporting
    question: What are the Explorer compute costs for my projects?
  - id: explorer_data_credentials_create
    intent: Create Explorer data credentials
    question: How do I create credentials for an Explorer instance to access my data?
  - id: explorer_instances_list
    intent: List Explorer instances
    question: Which Explorer instances do I have running?
  - id: explorer_instances_inactivity_stop_create
    intent: Set inactivity stop on Explorer instances
    question: How do I stop Explorer instances automatically after a period of inactivity?
  - id: explorer_instances_inactivity_stop_organization_retrieve
    intent: Get the organization's Explorer inactivity stop setting
    question: What inactivity timeout does my organization use for Explorer instances?
  - id: explorer_instances_inactivity_stop_organization_create
    intent: Set the organization's Explorer inactivity stop
    question: How do I change the default inactivity timeout for all Explorer instances in my organization?
  - id: explorer_session_start_create
    intent: Start an Explorer session
    question: How do I open a fresh Explorer session?
  phrasing_ops: 11
  slug: gencove-explorer-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The file API from Gencove — 2 operation(s) for file.
  name: Gencove File API
  phrasing_intents:
  - id: file_types_list
    intent: List legal file types
    question: What file types can I upload for samples?
  - id: files_.sha256_retrieve
    intent: Get a file's SHA-256 hash
    question: How do I verify a file's hash before uploading it?
  phrasing_ops: 2
  slug: gencove-file-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The firstmile API from Gencove — 2 operation(s) for firstmile.
  name: Gencove Firstmile API
  phrasing_intents:
  - id: firstmile_s3_role_element_retrieve
    intent: Get the firstmile S3 role element
    question: What is the S3 role element used for Firstmile?
  - id: firstmile_s3_role_element_create
    intent: Create a FirstMile S3 role element
    question: How do I register an S3 role for a new sequencing run?
  - id: firstmile_validate_illumina_samplesheet_create
    intent: Validate an Illumina sample sheet
    question: How do I check that my Illumina SampleSheet.csv meets FirstMile requirements?
  phrasing_ops: 3
  slug: gencove-firstmile-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The invitation API from Gencove — 3 operation(s) for invitation.
  name: Gencove Invitation API
  phrasing_intents:
  - id: invitations_list
    intent: List organization invitations
    question: Who has been invited to my organization?
  - id: invitations_create
    intent: Invite a user to an organization
    question: How do I invite a colleague to my organization?
  - id: invitations_token_retrieve
    intent: Get an invitation by token
    question: What does a pending invitation contain?
  - id: invitations_token_partial_update
    intent: Accept or update an invitation
    question: How does a user accept an invitation?
  - id: invitations_destroy
    intent: Revoke an invitation
    question: How do I withdraw an invitation?
  phrasing_ops: 5
  slug: gencove-invitation-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The jwt API from Gencove — 4 operation(s) for jwt.
  name: Gencove JWT API
  phrasing_intents:
  - id: jwt_create_create
    intent: Log in and get an access and refresh token
    question: How do I log in to Gencove with my email and password and get a JWT pair?
  - id: jwt_logout_create
    intent: Log out and blacklist the refresh token
    question: How do I log out of my session so the refresh token stops working?
  - id: jwt_refresh_create
    intent: Exchange a refresh token for a new access token
    question: How do I get a fresh access token when the old one expired?
  - id: jwt_verify_create
    intent: Check whether a JWT is valid
    question: Is this JWT still valid, regardless of what it's used for?
  phrasing_ops: 4
  slug: gencove-jwt-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The mfa API from Gencove — 4 operation(s) for mfa.
  name: Gencove Mfa API
  phrasing_intents:
  - id: mfa_disable_destroy
    intent: Disable multi-factor authentication
    question: How do I turn off MFA on my account?
  - id: mfa_setup_create
    intent: Start setting up multi-factor authentication
    question: How do I begin adding two-factor authentication to my account?
  - id: mfa_status_retrieve
    intent: Check whether MFA is enabled
    question: Is multi-factor authentication turned on for my account?
  - id: mfa_validate_create
    intent: Complete setting up MFA
    question: How do I finish adding two-factor authentication after scanning the QR code?
  phrasing_ops: 4
  slug: gencove-mfa-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The notification API from Gencove — 1 operation(s) for notification.
  name: Gencove Notification API
  phrasing_intents:
  - id: notifications_retrieve
    intent: Get a notification
    question: How do I read a single notification by its ID?
  phrasing_ops: 1
  slug: gencove-notification-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The organization API from Gencove — 5 operation(s) for organization.
  name: Gencove Organization API
  phrasing_intents:
  - id: organization_retrieve
    intent: Get my organization's details
    question: What are the details of my organization?
  - id: organization_partial_update
    intent: Update organization settings
    question: How do I change how long samples are kept before they expire?
  - id: organization_monthly_usage_report_retrieve
    intent: Download the monthly usage report
    question: How much has my organization used each month?
  - id: organization_roles_retrieve
    intent: Get an organization role
    question: What permissions does a given organization role have?
  - id: organization_users_list
    intent: List users in my organization
    question: Who are the users in my organization?
  - id: organization_users_create
    intent: Add a user to my organization
    question: How do I invite a new user to my organization?
  - id: organization_users_partial_update
    intent: Update an organization user
    question: Can I deactivate a user without deleting them?
  phrasing_ops: 7
  slug: gencove-organization-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The pipeline API from Gencove — 5 operation(s) for pipeline.
  name: Gencove Pipeline API
  phrasing_intents:
  - id: pipeline_list
    intent: List my analysis pipelines
    question: Which analysis pipelines have I created?
  - id: pipeline_capabilities_list
    intent: List pipeline capabilities
    question: What pipeline capabilities are available for my pipelines?
  - id: pipeline_capabilities_retrieve
    intent: Get a pipeline capability
    question: What does a specific pipeline capability allow?
  - id: pipeline_latest_retrieve
    intent: Get my newest pipeline
    question: What is the newest pipeline instance I have?
  - id: pipeline_retrieve
    intent: Get a pipeline
    question: How do I see the details of one pipeline?
  phrasing_ops: 5
  slug: gencove-pipeline-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The project API from Gencove — 34 operation(s) for project.
  name: Gencove Project API
  phrasing_intents:
  - id: project_batch_types_list
    intent: List batch types available for a project
    question: Which batch types can I use for a sequencing project?
  - id: project_batches_list
    intent: List batches in a project
    question: Which analysis batches exist in my project?
  - id: project_batches_create
    intent: Create a batch in a project
    question: How do I create a new analysis batch in a project?
  - id: project_cancel_samples_create
    intent: Cancel sample submission to analysis
    question: Can I stop samples from being submitted to analysis?
  - id: project_delete_samples_destroy
    intent: Delete samples from a project
    question: Can I permanently delete samples from a project?
  - id: project_hide_samples_create
    intent: Hide samples in a project
    question: Can I hide samples so they don't show up in a project?
  - id: project_merge_vcfs_retrieve
    intent: Get the last VCF merge job for a project
    question: Has a VCF merge job run for my project?
  - id: project_merge_vcfs_create
    intent: Start a VCF merge job for a project
    question: How do I merge VCF files in a project?
  phrasing_ops: 45
  slug: gencove-project-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The role API from Gencove — 1 operation(s) for role.
  name: Gencove Role API
  phrasing_intents:
  - id: roles_list
    intent: List roles for a permission type
    question: Which roles grant a given permission type?
  phrasing_ops: 1
  slug: gencove-role-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The s3 API from Gencove — 5 operation(s) for s3.
  name: Gencove S3 API
  phrasing_intents:
  - id: s3_external_id_retrieve
    intent: Get my S3 external ID
    question: What S3 external ID has been stored for my user?
  - id: s3_external_id_create
    intent: Store an S3 external ID
    question: How do I store an external ID for S3 access?
  - id: s3_role_retrieve
    intent: Get my S3 role
    question: What S3 role has been stored for my user?
  - id: s3_role_create
    intent: Store an S3 role
    question: How do I store an S3 role for my user?
  - id: s3_role_destroy
    intent: Remove my S3 role
    question: How do I remove the S3 role stored for my user?
  - id: s3_uri_autoimport_list
    intent: List S3 autoimport jobs
    question: Which S3 autoimport jobs have been created?
  - id: s3_uri_autoimport_create
    intent: Create an S3 autoimport job
    question: How do I import samples from an S3 URI automatically?
  - id: s3_uri_autoimport_destroy
    intent: Delete an S3 autoimport job
    question: How do I stop and remove an S3 autoimport job?
  phrasing_ops: 9
  slug: gencove-s3-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The sample API from Gencove — 17 operation(s) for sample.
  name: Gencove Sample API
  phrasing_intents:
  - id: sample_ancestry_retrieve
    intent: Get a sample's ancestry results
    question: What ancestry results are available for a sample?
  - id: sample_consumer_report_create
    intent: Generate a presigned URL for a consumer report
    question: How do I get a link to download a consumer report for a sample?
  - id: sample_genomic_variants_list
    intent: List genomic variants for a sample
    question: Which genetic variants were found in a sample?
  - id: sample_kit_create
    intent: Order a new kit for a sample
    question: How do I order a new DNA kit for a sample?
  - id: sample_kit_form_create
    intent: Get a kit order link for a consumer
    question: How do I give a patient a link to order a sample kit before paying?
  - id: sample_manifests_csv_template_retrieve
    intent: Download a sample manifest CSV template
    question: Where do I get a CSV template for a sample manifest?
  - id: sample_manifests_xlsx_template_retrieve
    intent: Download a sample manifest XLSX template
    question: Where do I get an XLSX template for a sample manifest?
  - id: sample_manifests_retrieve
    intent: Get a sample manifest
    question: How do I download a sample manifest?
  phrasing_ops: 18
  slug: gencove-sample-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The social API from Gencove — 3 operation(s) for social.
  name: Gencove Social API
  phrasing_intents:
  - id: social_disconnect_create
    intent: Disconnect a social account
    question: How do I unlink a social account from my user?
  - id: social_providers_list
    intent: List social providers and connected accounts
    question: Which social providers can I link to my account?
  - id: social_signup_create
    intent: Link a social account to my user
    question: How do I connect my BaseSpace or other social account to my user?
  phrasing_ops: 3
  slug: gencove-social-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The upload API from Gencove — 7 operation(s) for upload.
  name: Gencove Upload API
  phrasing_intents:
  - id: upload_credentials_create
    intent: Create upload credentials
    question: How do I get credentials to upload files to Gencove?
  - id: uploads_list
    intent: List file uploads
    question: Which files have I uploaded to Gencove?
  - id: uploads_delete_unassigned_create
    intent: Delete unassigned uploads
    question: How do I remove uploads that were never assigned to a project?
  - id: uploads_post_data_create
    intent: Initialize a file upload by path
    question: How do I start uploading a file to a specific destination path?
  - id: uploads_presigned_post_data_create
    intent: Get S3 presigned parameters for a file
    question: How do I upload a file to S3 using a presigned URL?
  - id: uploads_url_create
    intent: Upload a file from a URL
    question: How do I upload a file that already lives at a URL?
  - id: uploads_retrieve
    intent: Get a file upload
    question: What are the details of one upload?
  phrasing_ops: 7
  slug: gencove-upload-api
- baseURL: https://api.gencove.com/api/v2/
  baseurl_source: declared
  description: The user API from Gencove — 12 operation(s) for user.
  name: Gencove User API
  phrasing_intents:
  - id: user_retrieve
    intent: Get my user profile
    question: What email and name are on my Gencove account?
  - id: user_update
    intent: Replace my user profile
    question: How do I fully replace my user record with a new email and support status?
  - id: user_partial_update
    intent: Update my user profile fields
    question: Can I change just my name or uploads setting without resending everything?
  - id: user_activate_create
    intent: Activate a user with a token
    question: How do I activate a new user account using the activation token?
  - id: user_activate_resend_create
    intent: Resend a user activation email
    question: Can I resend the activation email to a user who never got it?
  - id: user_api_keys_list
    intent: List my API keys
    question: Which API keys have I created and are still valid?
  - id: user_api_keys_create
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: user_api_keys_partial_update
    intent: Revoke or rename an API key
    question: How do I revoke an API key I no longer trust?
  phrasing_ops: 16
  slug: gencove-user-api
artifact_total: 47
asyncapis:
- description: ''
  name: Gencove Webhooks
  slug: gencove-webhooks
collections:
- collection_type: open
  name: Gencove Back array API
  slug: open-gencove-array-api
- collection_type: open
  name: Gencove Back array basespace API
  slug: open-gencove-basespace-api
- collection_type: open
  name: Gencove Back array batch API
  slug: open-gencove-batch-api
- collection_type: open
  name: Gencove Back array billing API
  slug: open-gencove-billing-api
- collection_type: open
  name: Gencove Back array explorer API
  slug: open-gencove-explorer-api
- collection_type: open
  name: Gencove Back array file API
  slug: open-gencove-file-api
- collection_type: open
  name: Gencove Back array firstmile API
  slug: open-gencove-firstmile-api
- collection_type: open
  name: Gencove Back array invitation API
  slug: open-gencove-invitation-api
- collection_type: open
  name: Gencove Back array jwt API
  slug: open-gencove-jwt-api
- collection_type: open
  name: Gencove Back array mfa API
  slug: open-gencove-mfa-api
- collection_type: open
  name: Gencove Back array notification API
  slug: open-gencove-notification-api
- collection_type: open
  name: Gencove Back array organization API
  slug: open-gencove-organization-api
- collection_type: open
  name: Gencove Back array pipeline API
  slug: open-gencove-pipeline-api
- collection_type: open
  name: Gencove Back array project API
  slug: open-gencove-project-api
- collection_type: open
  name: Gencove Back array role API
  slug: open-gencove-role-api
- collection_type: open
  name: Gencove Back array s3 API
  slug: open-gencove-s3-api
- collection_type: open
  name: Gencove Back array sample API
  slug: open-gencove-sample-api
- collection_type: open
  name: Gencove Back array social API
  slug: open-gencove-social-api
- collection_type: open
  name: Gencove Back array upload API
  slug: open-gencove-upload-api
- collection_type: open
  name: Gencove Back array user API
  slug: open-gencove-user-api
common:
- group: agent
  href: https://artifacts.apis.io/gencove/mcp/gencove-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/gencove-hosted-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://gencove.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gencove.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gencove.com/base/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gencove.com/base/getting-started/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gencove.com/base/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.gencove.com/general/support/
- group: company
  title: ''
  type: Blog
  url: https://gencove.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gncv
- group: operate
  title: ''
  type: StatusPage
  url: https://gencove.statuspage.io
- group: start
  title: ''
  type: SignUp
  url: https://consumer.gencove.com/user/register/
- group: start
  title: ''
  type: Login
  url: https://consumer.gencove.com/user/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://consumer.gencove.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://consumer.gencove.com/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/gencove/openapi/_original/gencove-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/gencove-openapi-original.json
- group: other
  href: https://artifacts.apis.io/gencove/overlays/gencove-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gencove-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gencove/authentication/gencove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gencove-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gencove/agentic-access/gencove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gencove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gencove/security/gencove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gencove-domain-security.yml
- group: build
  href: https://artifacts.apis.io/gencove/packages/gencove-packages.yml
  title: ''
  type: Packages
  url: packages/gencove-packages.yml
- group: build
  href: https://artifacts.apis.io/gencove/packages/gencove-packages.yml
  title: ''
  type: SDKs
  url: packages/gencove-packages.yml
- group: build
  href: https://artifacts.apis.io/gencove/cli/gencove-cli.yml
  title: ''
  type: CLI
  url: cli/gencove-cli.yml
- group: design
  href: https://artifacts.apis.io/gencove/conventions/gencove-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gencove-conventions.yml
- group: design
  href: https://artifacts.apis.io/gencove/errors/gencove-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gencove-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gencove/data-model/gencove-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gencove-data-model.yml
- group: design
  href: https://artifacts.apis.io/gencove/lifecycle/gencove-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gencove-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gencove/lifecycle/gencove-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gencove-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gencove/conformance/gencove-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gencove-conformance.yml
- group: operate
  href: https://artifacts.apis.io/gencove/changelog/gencove-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gencove-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gencove/mcp/gencove-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gencove-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gencove/llms/gencove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gencove-llms.txt
- group: agent
  href: https://artifacts.apis.io/gencove/well-known/gencove-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gencove-well-known.yml
- group: design
  href: https://artifacts.apis.io/gencove/asyncapi/gencove-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gencove-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gencove/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/gencove/terms/gencove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gencove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gencove/privacy/gencove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gencove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gencove/eligibility/gencove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gencove-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gencove/data-license/gencove-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gencove-data-license.yml
created: '2026-07-17'
description: Gencove is an enterprise analytics platform for low-pass whole genome sequencing (lpWGS). Its REST API lets customers upload FASTQ and array data, run samples through configurable analysis pipelines, track sample status, download deliverables (including merged VCFs, imputation and ancestry outputs), manage projects, batches, BaseSpace and S3 imports, and operate the Gencove Explorer compute environment. The platform is used across human health, agriculture and research to turn raw sequencing reads into genotypes, polygenic scores and ancestry at industrial scale. Access is via a web dashboard, the official `gencove` Python CLI/SDK, and a versioned HTTP API authenticated with an API key or JWT, with signed webhooks for analysis-completion events.
image: https://www.google.com/s2/favicons?domain=gencove.com&sz=128
layout: provider
modified: '2026-07-19'
name: Gencove
nav: Providers
network: true
overview: 'Gencove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Array API, Basespace API, Batch API, and 17 more. Tagged areas include Company, Health, Genomics, Sequencing, and Bioinformatics.


  The Gencove catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gencove''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 31 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Gencove API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: gencove-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 54.4
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gencove/gencove-2026-07-25T215527.png
security:
- kind: authentication
  name: Gencove Authentication
  slug: gencove-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Gencove Domain Security
  slug: gencove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Analyze samples through a Gencove project
  slug: gencove-analyze-samples
  url: https://artifacts.apis.io/gencove/skills/gencove-analyze-samples.md
- name: Download Gencove analysis deliverables
  slug: gencove-download-deliverables
  url: https://artifacts.apis.io/gencove/skills/gencove-download-deliverables.md
slug: gencove
tags:
- Company
- Health
- Genomics
- Sequencing
- Bioinformatics
- DNA
- Life Sciences
- Analytics
website: https://gencove.com
---
