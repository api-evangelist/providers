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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Google Drive Agentic Access
  operation_count: 64
  slug: google-drive-agentic-access
  summary_line: 64 operations · 36 acting · 1 human-in-the-loop
api_count: 18
apis:
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The About API from Google Drive — 1 operation(s) for about.
  name: Google Drive About API
  phrasing_intents:
  - id: drive.about.get
    intent: Get user and Drive info
    question: What does the signed-in user's Drive account look like?
  phrasing_ops: 1
  slug: google-drive-about-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Accessproposals API from Google Drive — 3 operation(s) for accessproposals.
  name: Google Drive Accessproposals API
  phrasing_intents:
  - id: drive.accessproposals.list
    intent: List pending access proposals on a file
    question: Who has asked to access a file and is waiting for approval?
  - id: drive.accessproposals.get
    intent: Get one pending access proposal
    question: What are the details of a specific access proposal?
  - id: drive.accessproposals.resolve
    intent: Approve or deny a pending access proposal
    question: How do I approve a pending request to access a file?
  phrasing_ops: 3
  slug: google-drive-accessproposals-api
- baseURL: https://driveactivity.googleapis.com
  baseurl_source: declared
  description: The Activity API from Google Drive — 1 operation(s) for activity.
  name: Google Drive Activity API
  phrasing_intents:
  - id: driveactivity.activity.query
    intent: Query Drive activity
    question: Who edited a file in Drive recently?
  phrasing_ops: 1
  slug: google-drive-activity-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Approvals API from Google Drive — 8 operation(s) for approvals.
  name: Google Drive Approvals API
  phrasing_intents:
  - id: drive.approvals.reassign
    intent: Reassign reviewers on an approval
    question: How do I add new reviewers to an approval that's still in progress?
  - id: drive.approvals.decline
    intent: Decline an approval
    question: How do I decline an approval I was asked to review?
  - id: drive.approvals.approve
    intent: Approve an approval
    question: How do I approve an approval I was asked to review?
  - id: drive.approvals.start
    intent: Start an approval on a file
    question: How do I start an approval on a file so reviewers can sign off?
  - id: drive.approvals.get
    intent: Get an approval
    question: What are the current responses on a specific approval?
  - id: drive.approvals.comment
    intent: Comment on an approval
    question: How do I leave a comment on an approval for reviewers to see?
  - id: drive.approvals.list
    intent: List approvals on a file
    question: Which approvals are open on a file?
  - id: drive.approvals.cancel
    intent: Cancel an approval
    question: How do I cancel an approval that's still in progress?
  phrasing_ops: 8
  slug: google-drive-approvals-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Apps API from Google Drive — 2 operation(s) for apps.
  name: Google Drive Apps API
  phrasing_intents:
  - id: drive.apps.get
    intent: Get an installed app
    question: How do I look up one installed app by its ID?
  - id: drive.apps.list
    intent: List installed apps
    question: Which third-party apps are installed on my Drive account?
  phrasing_ops: 2
  slug: google-drive-apps-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Changes API from Google Drive — 3 operation(s) for changes.
  name: Google Drive Changes API
  phrasing_intents:
  - id: drive.changes.list
    intent: List changes to my Drive
    question: How do I see what files changed in my Drive recently?
  - id: drive.changes.watch
    intent: Watch changes to my Drive
    question: How do I get notified when files in my Drive change?
  - id: drive.changes.getStartPageToken
    intent: Get a page token for future changes
    question: What page token do I need to start listing changes from?
  phrasing_ops: 3
  slug: google-drive-changes-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Channels API from Google Drive — 1 operation(s) for channels.
  name: Google Drive Channels API
  phrasing_intents:
  - id: drive.channels.stop
    intent: Stop a notification channel
    question: How do I stop a channel that is no longer watching my Drive files?
  phrasing_ops: 1
  slug: google-drive-channels-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Comments API from Google Drive — 2 operation(s) for comments.
  name: Google Drive Comments API
  phrasing_intents:
  - id: drive.comments.get
    intent: Get a comment on a file
    question: Can I read a single comment on a file by its ID?
  - id: drive.comments.delete
    intent: Delete a comment on a file
    question: How do I remove a comment from a file?
  - id: drive.comments.update
    intent: Edit a comment on a file
    question: Can I change the text of an existing comment?
  - id: drive.comments.list
    intent: List comments on a file
    question: What comments have been posted on a file?
  - id: drive.comments.create
    intent: Comment on a file
    question: How do I leave a comment on a file?
  phrasing_ops: 5
  slug: google-drive-comments-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Drives API from Google Drive — 4 operation(s) for drives.
  name: Google Drive Drives API
  phrasing_intents:
  - id: drive.drives.hide
    intent: Hide a shared drive from view
    question: How do I hide a shared drive so it no longer shows up in my default view?
  - id: drive.drives.update
    intent: Rename or recolor a shared drive
    question: Can I rename a shared drive or change its color?
  - id: drive.drives.get
    intent: Get a shared drive's metadata
    question: What are the name and color of a shared drive?
  - id: drive.drives.delete
    intent: Permanently delete a shared drive
    question: How do I permanently delete a shared drive I own?
  - id: drive.drives.create
    intent: Create a shared drive
    question: How do I create a new shared drive for my team?
  - id: drive.drives.list
    intent: List shared drives
    question: Which shared drives do I have access to?
  - id: drive.drives.unhide
    intent: Show a hidden shared drive again
    question: How do I bring a hidden shared drive back into view?
  phrasing_ops: 7
  slug: google-drive-drives-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Files API from Google Drive — 11 operation(s) for files.
  name: Google Drive Files API
  phrasing_intents:
  - id: drive.files.export
    intent: Export a Google Workspace document
    question: How do I export a Google Docs, Sheets or Slides file to PDF or another format?
  - id: drive.files.create
    intent: Create a file
    question: How do I upload a new file to Drive?
  - id: drive.files.list
    intent: List files
    question: How do I find files by name or type in Drive?
  - id: drive.files.generateCseToken
    intent: Generate a CSE token for a file
    question: How do I generate a token to create a CSE file?
  - id: drive.files.watch
    intent: Watch a file for changes
    question: How do I get notified when a file changes?
  - id: drive.files.modifyLabels
    intent: Set or clear labels on a file
    question: How do I set a custom label on a file?
  - id: drive.files.update
    intent: Update a file's metadata or content
    question: How do I rename a file or change its description?
  - id: drive.files.delete
    intent: Permanently delete a file
    question: How do I permanently delete a file instead of trashing it?
  phrasing_ops: 14
  slug: google-drive-files-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: The Labels API from Google Drive — 18 operation(s) for labels.
  name: Google Drive Labels API
  phrasing_intents:
  - id: drivelabels.labels.get
    intent: Get a label
    question: How do I look up a label by its ID?
  - id: drivelabels.labels.delete
    intent: Delete a label
    question: How do I permanently delete a label and its metadata from Drive items?
  - id: drivelabels.labels.updateLabelEnabledAppSettings
    intent: Enable a label in apps
    question: How do I make a label usable in Google Docs or Gmail?
  - id: drivelabels.labels.updateLabelCopyMode
    intent: Set how a label copies
    question: How do I control whether a label's values are copied when a Drive item is copied?
  - id: drivelabels.labels.list
    intent: List labels
    question: Which labels exist in my organization?
  - id: drivelabels.labels.create
    intent: Create a label
    question: How do I create a new label with fields?
  - id: drivelabels.labels.enable
    intent: Enable a disabled label
    question: How do I turn a disabled label back on?
  - id: drivelabels.labels.disable
    intent: Disable a published label
    question: How do I temporarily turn off a label?
  phrasing_ops: 24
  slug: google-drive-labels-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: The Limits API from Google Drive — 1 operation(s) for limits.
  name: Google Drive Limits API
  phrasing_intents:
  - id: drivelabels.limits.getLabel
    intent: Get Drive Labels limits
    question: What is the maximum number of fields a Drive Label can have?
  phrasing_ops: 1
  slug: google-drive-limits-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Drive — 1 operation(s) for operations.
  name: Google Drive Operations API
  phrasing_intents:
  - id: drive.operations.get
    intent: Check a long-running operation
    question: Has my long-running Drive operation finished?
  phrasing_ops: 1
  slug: google-drive-operations-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Permissions API from Google Drive — 2 operation(s) for permissions.
  name: Google Drive Permissions API
  phrasing_intents:
  - id: drive.permissions.get
    intent: Get a file permission
    question: How do I look up one share permission on a file?
  - id: drive.permissions.delete
    intent: Revoke a file permission
    question: How do I stop someone from accessing a file by removing their permission?
  - id: drive.permissions.update
    intent: Change a file permission
    question: How do I change the role of an existing share on a file?
  - id: drive.permissions.list
    intent: List a file's permissions
    question: Who has access to a particular file and what roles do they hold?
  - id: drive.permissions.create
    intent: Share a file with someone
    question: How do I share a file with a colleague by email?
  phrasing_ops: 5
  slug: google-drive-permissions-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Replies API from Google Drive — 2 operation(s) for replies.
  name: Google Drive Replies API
  phrasing_intents:
  - id: drive.replies.delete
    intent: Delete a comment reply
    question: How do I delete a reply to a comment?
  - id: drive.replies.get
    intent: Get a comment reply
    question: How do I read one reply to a comment on a file?
  - id: drive.replies.update
    intent: Edit a comment reply
    question: How do I edit the text of a reply to a comment?
  - id: drive.replies.create
    intent: Reply to a comment
    question: How do I reply to a comment on a file?
  - id: drive.replies.list
    intent: List replies to a comment
    question: What replies have been posted to a comment on a file?
  phrasing_ops: 5
  slug: google-drive-replies-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Revisions API from Google Drive — 2 operation(s) for revisions.
  name: Google Drive Revisions API
  phrasing_intents:
  - id: drive.revisions.delete
    intent: Delete a file revision
    question: Can I permanently remove an old version of a file?
  - id: drive.revisions.get
    intent: Get a file revision
    question: How do I fetch the content of one specific revision of a file?
  - id: drive.revisions.update
    intent: Update a file revision
    question: How do I change the keep-forever setting on a revision?
  - id: drive.revisions.list
    intent: List a file's revisions
    question: What revisions exist for a file?
  phrasing_ops: 4
  slug: google-drive-revisions-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Teamdrives API from Google Drive — 2 operation(s) for teamdrives.
  name: Google Drive Teamdrives API
  phrasing_intents:
  - id: drive.teamdrives.list
    intent: List team drives
    question: Which team drives exist in my domain?
  - id: drive.teamdrives.create
    intent: Create a team drive
    question: How do I create a shared team drive for my department?
  - id: drive.teamdrives.delete
    intent: Delete a team drive
    question: How do I delete a team drive?
  - id: drive.teamdrives.update
    intent: Update a team drive
    question: How do I change the name of an existing team drive?
  - id: drive.teamdrives.get
    intent: Get a team drive
    question: What are the settings of a specific team drive?
  phrasing_ops: 5
  slug: google-drive-teamdrives-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Drive — 1 operation(s) for users.
  name: Google Drive Users API
  phrasing_intents:
  - id: drivelabels.users.getCapabilities
    intent: Get a user's Drive Labels capabilities
    question: What can a user do with Drive Labels in my organization?
  phrasing_ops: 1
  slug: google-drive-users-api
arazzos:
- description: Resolve a file, copy it into an archive folder, verify the backup exists, and only then permanently delete the original.
  name: Google Drive Back Up a File Before Permanently Deleting It
  slug: google-drive-backup-and-delete-workflow
- description: Resolve a template file, copy it into a destination folder under a new name, and read the copy back.
  name: Google Drive Copy a Template File into a Folder
  slug: google-drive-copy-template-workflow
- description: Create a folder, create a file inside it, and read the file back to confirm placement.
  name: Google Drive Provision a Folder and Seed a File
  slug: google-drive-provision-folder-workflow
- description: Verify a file, audit who already has access, grant a new permission, and confirm the resulting access list.
  name: Google Drive Share a File and Audit Its Access
  slug: google-drive-share-file-workflow
- description: Find a file by name within a folder and update it if it exists, otherwise create it.
  name: Google Drive Upsert a File by Name
  slug: google-drive-upsert-file-by-name-workflow
artifact_total: 93
collections:
- collection_type: open
  name: Google Drive Files API
  slug: open-google-drive-files-api
- collection_type: open
  name: Google Drive API
  slug: open-google-drive
common:
- group: agent
  href: https://artifacts.apis.io/google-drive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/google-drive/rate-limits/google-drive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-drive-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/google-drive/rules/google-drive-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-drive-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-drive/rules/google-drive-rules.yml
  title: ''
  type: Spectral
  url: rules/google-drive-rules.yml
- group: design
  href: https://artifacts.apis.io/google-drive/rules/google-drive-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-drive-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-drive/vocabulary/google-drive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-drive-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/security/compliance/offerings
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/workspace/drive/api/v3/reference
- group: build
  href: https://artifacts.apis.io/google-drive/mcp/google-drive-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-drive-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/google-drive/hosts/google-drive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-drive-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-drive/integrations/google-drive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-drive-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-drive/packages/google-drive-packages.yml
  title: ''
  type: SDKs
  url: packages/google-drive-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1322403262:1793808245464019
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-drive/overview
- group: commercial
  href: https://artifacts.apis.io/google-drive/plans/google-drive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-drive-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-drive/finops/google-drive-finops.yml
  title: ''
  type: FinOps
  url: finops/google-drive-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-drive/overlays/google-drive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-drive-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-drive/agentic-access/google-drive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-drive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-drive/security/google-drive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-drive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-drive/security/google-drive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-drive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-drive/security/google-drive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-drive-trust-center.yml
- group: build
  href: https://artifacts.apis.io/google-drive/packages/google-drive-packages.yml
  title: ''
  type: Packages
  url: packages/google-drive-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-drive/well-known/google-drive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-drive-well-known.yml
- group: agent
  href: https://artifacts.apis.io/google-drive/mcp/google-drive-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-drive-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-drive/llms/google-drive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-drive-llms.txt
- group: design
  href: https://artifacts.apis.io/google-drive/conformance/google-drive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-drive-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-drive/errors/google-drive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-drive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-drive/lifecycle/google-drive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-drive-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/google-drive/scopes/google-drive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-drive-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-drive/authentication/google-drive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-drive-authentication.yml
- group: design
  href: https://artifacts.apis.io/google-drive/conventions/google-drive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-drive-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-drive/changelog/google-drive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-drive-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-drive/components/google-drive-components.yml
  title: ''
  type: Components
  url: components/google-drive-components.yml
- group: design
  href: https://artifacts.apis.io/google-drive/data-model/google-drive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-drive-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-drive/arazzo/google-drive-upsert-file-by-name-workflow.yml
  title: Google Drive Upsert a File by Name
  type: Arazzo
  url: arazzo/google-drive-upsert-file-by-name-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-drive/arazzo/google-drive-provision-folder-workflow.yml
  title: Google Drive Provision a Folder and Seed a File
  type: Arazzo
  url: arazzo/google-drive-provision-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-drive/arazzo/google-drive-share-file-workflow.yml
  title: Google Drive Share a File and Audit Its Access
  type: Arazzo
  url: arazzo/google-drive-share-file-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-drive/arazzo/google-drive-copy-template-workflow.yml
  title: Google Drive Copy a Template File into a Folder
  type: Arazzo
  url: arazzo/google-drive-copy-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-drive/arazzo/google-drive-backup-and-delete-workflow.yml
  title: Google Drive Back Up a File Before Permanently Deleting It
  type: Arazzo
  url: arazzo/google-drive-backup-and-delete-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://console.cloud.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/drive/api/v3/enable-drive-api
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.google.com/drive/api/v3/handle-errors#rate-limit-exceeded
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus
- group: design
  href: https://artifacts.apis.io/google-drive/json-ld/google-drive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-drive-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-drive/terms/google-drive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-drive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-drive/privacy/google-drive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-drive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-drive/eligibility/google-drive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-drive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-drive/ai-preferences/google-drive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-drive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-drive/data-license/google-drive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-drive-data-license.yml
created: '2024-01-15'
description: The Google Drive API allows developers to integrate with Google Drive to create, read, update, and delete files and folders stored in Google Drive. The v3 REST API supports file metadata operations, content upload and download, folder hierarchies, sharing and permissions, and search across a user's Drive.
features:
- 'Google Drive (and Workspace): hundreds of services across File Storage and Productivity'
- 'Detailed pricing: see https://workspace.google.com/pricing.html'
- 'Service: Drive API v3'
- 'Service: Drive Activity API'
- 'Service: Docs API'
- 'Service: Sheets API'
- 'Service: Slides API'
- 'Service: Forms API'
- 'Service: Apps Script'
- 'Service: Workspace Marketplace API'
- 'Service: Drive Labels API'
finops:
- has_sources: true
  method: derived
  name: Google Drive Finops
  primary_unit: user
  service_category: ''
  slug: google-drive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-drive.png
json_schemas:
- name: About
  property_count: 13
  slug: google-drive-about
- name: AccessProposal
  property_count: 7
  slug: google-drive-access-proposal
- name: AppList
  property_count: 4
  slug: google-drive-app-list
- name: App
  property_count: 24
  slug: google-drive-app
- name: ApprovalList
  property_count: 3
  slug: google-drive-approval-list
- name: Approval
  property_count: 11
  slug: google-drive-approval
- name: ApproveApprovalRequest
  property_count: 1
  slug: google-drive-approve-approval-request
- name: ChangeList
  property_count: 4
  slug: google-drive-change-list
- name: Channel
  property_count: 10
  slug: google-drive-channel
- name: CommentList
  property_count: 3
  slug: google-drive-comment-list
- name: Comment
  property_count: 14
  slug: google-drive-comment
- name: DeclineApprovalRequest
  property_count: 1
  slug: google-drive-decline-approval-request
- name: DriveList
  property_count: 3
  slug: google-drive-drive-list
- name: Drive
  property_count: 12
  slug: google-drive-drive
- name: Google Drive File
  property_count: 14
  slug: google-drive-file
- name: FileList
  property_count: 2
  slug: google-drive-filelist
- name: GoogleAppsDriveLabelsV2DeltaUpdateLabelRequest
  property_count: 5
  slug: google-drive-google-apps-drive-labels-v2-delta-update-label-request
- name: GoogleAppsDriveLabelsV2DisableLabelRequest
  property_count: 5
  slug: google-drive-google-apps-drive-labels-v2-disable-label-request
- name: GoogleAppsDriveLabelsV2LabelLimits
  property_count: 7
  slug: google-drive-google-apps-drive-labels-v2-label-limits
- name: GoogleAppsDriveLabelsV2LabelPermission
  property_count: 6
  slug: google-drive-google-apps-drive-labels-v2-label-permission
- name: GoogleAppsDriveLabelsV2Label
  property_count: 23
  slug: google-drive-google-apps-drive-labels-v2-label
- name: GoogleAppsDriveLabelsV2UpdateLabelCopyModeRequest
  property_count: 4
  slug: google-drive-google-apps-drive-labels-v2-update-label-copy-mode-request
- name: GoogleAppsDriveLabelsV2UpdateLabelEnabledAppSettingsRequest
  property_count: 4
  slug: google-drive-google-apps-drive-labels-v2-update-label-enabled-app-settings-request
- name: GoogleAppsDriveLabelsV2UserCapabilities
  property_count: 5
  slug: google-drive-google-apps-drive-labels-v2-user-capabilities
- name: ListAccessProposalsResponse
  property_count: 2
  slug: google-drive-list-access-proposals-response
- name: Operation
  property_count: 5
  slug: google-drive-operation
- name: Permission
  property_count: 5
  slug: google-drive-permission
- name: PermissionList
  property_count: 2
  slug: google-drive-permissionlist
- name: ReassignApprovalRequest
  property_count: 3
  slug: google-drive-reassign-approval-request
- name: ReplyList
  property_count: 3
  slug: google-drive-reply-list
- name: Reply
  property_count: 11
  slug: google-drive-reply
- name: ResolveAccessProposalRequest
  property_count: 4
  slug: google-drive-resolve-access-proposal-request
- name: RevisionList
  property_count: 3
  slug: google-drive-revision-list
- name: Revision
  property_count: 14
  slug: google-drive-revision
- name: StartApprovalRequest
  property_count: 5
  slug: google-drive-start-approval-request
- name: StartPageToken
  property_count: 2
  slug: google-drive-start-page-token
- name: TeamDriveList
  property_count: 3
  slug: google-drive-team-drive-list
- name: TeamDrive
  property_count: 11
  slug: google-drive-team-drive
json_structures:
- name: Google Drive Structure
  property_count: 0
  slug: google-drive-structure
jsonld:
- class_count: 18
  name: Google Drive Context
  property_count: 0
  slug: google-drive-context
layout: provider
mcp_servers:
- description: Google operates an official remote Model Context Protocol server for Google Drive (Developer Preview). It acts as a proxy that lets AI applications (e.g. Google Antigravity, Claude) read and act on Dr
  name: Google Drive MCP Server
  slug: google-drive
modified: '2026-11-04'
name: Google Drive
nav: Providers
network: true
overview: 'Google Drive publishes 18 API contracts indexed on the [APIs.io](https://apis.io/) network, including About API, Accessproposals API, Activity API, and 15 more. Tagged areas include Cloud Storage, Collaboration, Document Management, Drives, and File.


  The Google Drive catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Drive''s developer surface includes support, sandbox, documentation, authentication, changelog, developer portal, getting-started guide, and 51 more developer resources.'
plans:
- name: Google Drive Plans Pricing
  plan_count: 4
  slug: google-drive-plans-pricing
- name: Google Drive Price Estimates
  plan_count: 0
  slug: google-drive-price-estimates
random_paper: 20
rate_limits:
- limit_count: 4
  name: Google Drive Rate Limits
  slug: google-drive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Drive — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-drive-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Drive API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 10
  slug: google-drive-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Drive API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: google-drive-spectral-rules
scopes:
- name: Google Drive Scopes
  scope_count: 13
  slug: google-drive-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.97
  coverage:
    artifact_dirs: 49
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 58.7
    discoverability: 73.3
    operational_transparency: 78.6
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-drive/google-drive-2026-08-17T083537.png
security:
- kind: authentication
  name: Google Drive Authentication
  slug: google-drive-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Google Drive Domain Security
  slug: google-drive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Drive Vulnerability Disclosure
  slug: google-drive-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Drive Trust Center
  slug: google-drive-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, PCI DSS, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: google-drive-search-and-read-files
  slug: google-drive-search-and-read-files
  url: https://artifacts.apis.io/google-drive/skills/google-drive-search-and-read-files.md
- name: google-drive-share-file-and-audit-access
  slug: google-drive-share-file-and-audit-access
  url: https://artifacts.apis.io/google-drive/skills/google-drive-share-file-and-audit-access.md
- name: google-drive-track-drive-changes
  slug: google-drive-track-drive-changes
  url: https://artifacts.apis.io/google-drive/skills/google-drive-track-drive-changes.md
slug: google-drive
tags:
- Cloud Storage
- Collaboration
- Document Management
- Drives
- File
- Google
- Storage
website: https://www.google.com/
---
