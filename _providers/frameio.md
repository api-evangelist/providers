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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Frame.io Agentic Access
  operation_count: 90
  slug: frameio-agentic-access
  summary_line: 90 operations · 52 acting
api_count: 1
apis:
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Accounts and related operations.
  name: Frame.io Accounts API
  phrasing_intents:
  - id: accounts.index
    intent: List accounts I can access
    question: Which Frame.io accounts does my user have access to?
  - id: auditlog.index
    intent: List audit logs for an account
    question: Who changed settings in my account recently?
  phrasing_ops: 2
  slug: frameio-accounts-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Collections and related operations.
  name: Frame.io Collections API
  phrasing_intents:
  - id: collections.index
    intent: List collections in a project
    question: What collections are in a project?
  - id: collections.show
    intent: Show a collection
    question: What are the details of one collection?
  phrasing_ops: 2
  slug: frameio-collections-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Comments and related operations.
  name: Frame.io Comments API
  phrasing_intents:
  - id: comments.delete_attachment
    intent: Delete an attachment from a comment
    question: How do I remove an attachment from a comment?
  - id: comments.create_attachment
    intent: Attach a file to a comment
    question: How do I attach a file to a comment?
  - id: comments.delete
    intent: Delete a comment from a file
    question: How do I delete a comment from a file?
  - id: comments.show
    intent: Get a comment on a file
    question: What does a specific comment on a file say?
  - id: comments.update
    intent: Edit a comment on a file
    question: How do I edit a comment I already posted?
  - id: comments.index
    intent: List comments on a file
    question: What comments have been left on a file?
  - id: comments.create
    intent: Comment on a file
    question: How do I leave a comment on a video or image?
  phrasing_ops: 7
  slug: frameio-comments-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Custom Actions and related operations.
  name: Frame.io Custom Actions API
  phrasing_intents:
  - id: actions.delete
    intent: Delete a custom action
    question: Can I remove a custom action I set up for my account?
  - id: actions.show
    intent: Get a custom action
    question: What do I need to implement a custom action for my Frame.io account?
  - id: actions.update
    intent: Update a custom action
    question: Can I change the name or label of a custom action?
  - id: actions.index
    intent: List custom actions in a workspace
    question: Which custom actions are set up in my workspace?
  - id: actions.create
    intent: Create a custom action in a workspace
    question: How do I add a new custom action to a workspace?
  phrasing_ops: 5
  slug: frameio-custom-actions-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Files and related operations.
  name: Frame.io Files API
  phrasing_intents:
  - id: files.create_remote_upload
    intent: Create a file with a remote upload
    question: How do I upload a file to a folder by pointing to a URL?
  - id: files.create_local_upload
    intent: Create a file with a local upload
    question: How do I upload a file from my computer to a folder?
  - id: files.show_file_upload_status
    intent: Check a file's upload status
    question: Has my uploaded file finished processing yet?
  - id: files.move
    intent: Move a file to another folder
    question: How do I move a file into a different folder?
  - id: files.import_file
    intent: Import a file from a storage location
    question: How do I bring a file into a folder from a storage location configured on my account?
  - id: files.delete
    intent: Delete a file
    question: How do I delete a file from my account?
  - id: files.show
    intent: Show a file's details
    question: What are the details of a file in my account?
  - id: files.update
    intent: Update a file's details
    question: How do I rename a file or change its details?
  phrasing_ops: 11
  slug: frameio-files-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Folder Permissions and related operations.
  name: Frame.io Folder Permissions API
  phrasing_intents:
  - id: folder_user_roles.index
    intent: List users with roles on a folder
    question: Who has access to a particular folder and with what role?
  - id: folder_permissions.delete
    intent: Remove a user from a folder
    question: How do I revoke someone's access to a folder?
  - id: folder_user_roles.update
    intent: Change a user's role on a folder
    question: How do I change someone's role on a folder?
  phrasing_ops: 3
  slug: frameio-folder-permissions-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Folders and related operations.
  name: Frame.io Folders API
  phrasing_intents:
  - id: folders.delete
    intent: Delete a folder
    question: How do I delete a folder from my account?
  - id: folders.show
    intent: Get a folder's details
    question: What are the details of a folder in my account?
  - id: folders.update
    intent: Update a folder's details
    question: Can I rename a folder or change its details?
  - id: folders.index
    intent: List the children of a folder
    question: What files and folders are inside a given folder?
  - id: folders.move
    intent: Move a folder to another folder
    question: How do I move a folder into a different parent folder?
  - id: folders.list
    intent: List folders inside a folder
    question: Which folders sit inside a given folder?
  - id: folders.create
    intent: Create a folder inside a folder
    question: How do I create a new folder inside an existing folder?
  - id: folders.copy
    intent: Copy a folder
    question: Can I copy a folder into another folder?
  phrasing_ops: 8
  slug: frameio-folders-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Groups and related operations.
  name: Frame.io Groups API
  phrasing_intents:
  - id: groups.index
    intent: List groups in an account
    question: Which user groups exist in my account?
  - id: groups.create
    intent: Create a user group
    question: How do I create a new group for my account?
  - id: groups.show
    intent: Get a group's details
    question: What are the details of a specific group?
  - id: groups.update
    intent: Update a group's details
    question: How do I rename or change a group's settings?
  phrasing_ops: 4
  slug: frameio-groups-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Metadata and related operations.
  name: Frame.io Metadata API
  phrasing_intents:
  - id: metadata.show
    intent: Get a file's metadata
    question: What metadata is attached to a file in a project?
  - id: metadata.bulk_update
    intent: Update metadata on several files
    question: How do I change a metadata field across many files in a project?
  phrasing_ops: 2
  slug: frameio-metadata-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Metadata Fields and related operations.
  name: Frame.io Metadata Fields API
  phrasing_intents:
  - id: metadata.field_definitions.delete
    intent: Delete an account-level custom field
    question: How do I remove a custom metadata field definition from my account?
  - id: metadata.field_definitions.update
    intent: Update an account-level custom field
    question: How do I rename or change an existing account-level custom field?
  - id: metadata.field_definitions.index
    intent: List account-level custom fields
    question: What custom metadata fields are defined at the account level?
  - id: metadata.field_definitions.create
    intent: Create an account-level custom field
    question: How do I add a new custom metadata field to my account?
  phrasing_ops: 4
  slug: frameio-metadata-fields-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Project Permissions and related operations.
  name: Frame.io Project Permissions API
  phrasing_intents:
  - id: project_permissions.delete
    intent: Remove a user from a project
    question: How do I take a collaborator off a project?
  - id: project_user_roles.update
    intent: Change a user's role on a project
    question: How do I change a collaborator's role on a project?
  - id: project_user_roles.index
    intent: List users and roles on a project
    question: Who has access to a project and with what role?
  phrasing_ops: 3
  slug: frameio-project-permissions-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Projects and related operations.
  name: Frame.io Projects API
  phrasing_intents:
  - id: projects.delete
    intent: Delete a project
    question: How do I delete a project?
  - id: projects.show
    intent: Get a project's details
    question: What are the details of a project in my account?
  - id: projects.update
    intent: Update a project's details
    question: Can I rename a project or change its details?
  - id: account_projects.index
    intent: List all projects in an account
    question: Which projects does the current user have access to across the whole account?
  - id: projects.index
    intent: List projects in a workspace
    question: What projects live in a particular workspace?
  - id: projects.create
    intent: Create a project in a workspace
    question: How do I create a new project inside a workspace?
  - id: invited_projects.index
    intent: List projects I'm invited to
    question: Which projects have I been invited to but don't have workspace access to?
  phrasing_ops: 7
  slug: frameio-projects-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Search and related operations.
  name: Frame.io Search API
  phrasing_intents:
  - id: search.search
    intent: Search assets, folders and projects
    question: How do I find a video asset by name across my account?
  phrasing_ops: 1
  slug: frameio-search-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Shares and related operations.
  name: Frame.io Shares API
  phrasing_intents:
  - id: shares.add_asset
    intent: Add an asset to a share
    question: How do I add a new asset to an existing share?
  - id: shares.remove_asset
    intent: Remove an asset from a share
    question: How do I take a file out of a share?
  - id: shares.delete
    intent: Delete a share
    question: How do I delete a share?
  - id: shares.show
    intent: Get a share
    question: What are the details of a share?
  - id: shares.update
    intent: Update a share
    question: How do I rename a share or change its settings?
  - id: shares.remove_reviewers
    intent: Remove reviewers from a secure share
    question: How do I take reviewers off a share?
  - id: shares.list_reviewers
    intent: List reviewers on a share
    question: Who are the reviewers on a share?
  - id: shares.add_reviewers
    intent: Add reviewers to a secure share
    question: How do I invite people to review a secure share?
  phrasing_ops: 10
  slug: frameio-shares-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Users and related operations.
  name: Frame.io Users API
  phrasing_intents:
  - id: users.show
    intent: Get my own user details
    question: Which user is the bearer token authenticated as?
  phrasing_ops: 1
  slug: frameio-users-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Version Stacks and related operations.
  name: Frame.io Version Stacks API
  phrasing_intents:
  - id: version_stacks.move
    intent: Move a version stack to a folder
    question: How do I move a version stack into a folder?
  - id: version_stacks.list
    intent: List version stacks in a folder
    question: Which version stacks live in a folder?
  - id: version_stacks.create
    intent: Create a version stack in a folder
    question: How do I create a new version stack inside a folder?
  - id: version_stacks.show
    intent: Get a version stack's details
    question: What are the details of a version stack?
  - id: version_stacks.index
    intent: List the files in a version stack
    question: Which files are in a version stack?
  - id: version_stacks.copy
    intent: Copy a version stack
    question: How do I copy a version stack?
  phrasing_ops: 6
  slug: frameio-version-stacks-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Webhooks and related operations.
  name: Frame.io Webhooks API
  phrasing_intents:
  - id: webhooks.index
    intent: List webhooks on a workspace
    question: Which webhooks are set up on a workspace?
  - id: webhooks.create
    intent: Create a webhook on a workspace
    question: How do I get notified when a file is uploaded to a workspace?
  - id: webhooks.delete
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: webhooks.show
    intent: Get a webhook's details
    question: What URL and events does a specific webhook use?
  - id: webhooks.update
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 5
  slug: frameio-webhooks-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Workspace Permissions and related operations.
  name: Frame.io Workspace Permissions API
  phrasing_intents:
  - id: workspace_user_roles.delete
    intent: Remove a user from a workspace
    question: How do I take a user off a workspace?
  - id: workspace_user_roles.update
    intent: Change a user's role in a workspace
    question: How do I change a user's role in a workspace?
  - id: workspace_user_roles.index
    intent: List users and roles in a workspace
    question: Who has access to a workspace and what roles do they hold?
  phrasing_ops: 3
  slug: frameio-workspace-permissions-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Workspaces and related operations.
  name: Frame.io Workspaces API
  phrasing_intents:
  - id: workspaces.index
    intent: List workspaces in an account
    question: Which workspaces exist in my account?
  - id: workspaces.create
    intent: Create a workspace
    question: How do I create a new workspace under an account?
  - id: workspaces.delete
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: workspaces.show
    intent: Get a workspace's details
    question: What are the details of one workspace?
  - id: workspaces.update
    intent: Update a workspace
    question: Can I rename or change a workspace's settings?
  phrasing_ops: 5
  slug: frameio-workspaces-api
- baseURL: https://api.frame.io
  baseurl_source: declared
  description: Manage Account Permissions and related operations.
  name: Frame.io Accountpermissions API
  phrasing_intents:
  - id: account_user_roles.index
    intent: List user roles on an account
    question: Who has access to a Frame.io account and with what role?
  phrasing_ops: 1
  slug: frameio-accountpermissions-api
artifact_total: 55
asyncapis:
- description: ''
  name: Frameio Webhooks
  slug: frameio-webhooks
collections:
- collection_type: open
  name: Frame.io Account Permissions API
  slug: open-frameio-account-permissions-api
- collection_type: open
  name: Frame.io Account Permissions Accounts API
  slug: open-frameio-accounts-api
- collection_type: open
  name: Frame.io Account Permissions Collections API
  slug: open-frameio-collections-api
- collection_type: open
  name: Frame.io Account Permissions Comments API
  slug: open-frameio-comments-api
- collection_type: open
  name: Frame.io Account Permissions Custom Actions API
  slug: open-frameio-custom-actions-api
- collection_type: open
  name: Frame.io Account Permissions Files API
  slug: open-frameio-files-api
- collection_type: open
  name: Frame.io Account Permissions Folder Permissions API
  slug: open-frameio-folder-permissions-api
- collection_type: open
  name: Frame.io Account Permissions Folders API
  slug: open-frameio-folders-api
- collection_type: open
  name: Frame.io Account Permissions Groups API
  slug: open-frameio-groups-api
- collection_type: open
  name: Frame.io Account Permissions Metadata API
  slug: open-frameio-metadata-api
- collection_type: open
  name: Frame.io Account Permissions Metadata Fields API
  slug: open-frameio-metadata-fields-api
- collection_type: open
  name: Frame.io Account Permissions Project Permissions API
  slug: open-frameio-project-permissions-api
- collection_type: open
  name: Frame.io Account Permissions Projects API
  slug: open-frameio-projects-api
- collection_type: open
  name: Frame.io Account Permissions Search API
  slug: open-frameio-search-api
- collection_type: open
  name: Frame.io Account Permissions Shares API
  slug: open-frameio-shares-api
- collection_type: open
  name: Frame.io Account Permissions Users API
  slug: open-frameio-users-api
- collection_type: open
  name: Frame.io Account Permissions Version Stacks API
  slug: open-frameio-version-stacks-api
- collection_type: open
  name: Frame.io Account Permissions Webhooks API
  slug: open-frameio-webhooks-api
- collection_type: open
  name: Frame.io Account Permissions Workspace Permissions API
  slug: open-frameio-workspace-permissions-api
- collection_type: open
  name: Frame.io Account Permissions Workspaces API
  slug: open-frameio-workspaces-api
common:
- group: operate
  href: https://artifacts.apis.io/frameio/rate-limits/frameio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frameio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frameio/plans/frameio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frameio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/frameio/capabilities/frameio-capability-edges.yml
  title: Frame.io Business Capability Map
  type: CapabilityMap
  url: capabilities/frameio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/frameio/overlays/frameio-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/frameio-v4-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.frame.io
- group: docs
  title: ''
  type: Documentation
  url: https://next.developer.frame.io/platform/v4/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://next.developer.frame.io/platform/v4/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://next.developer.frame.io/platform/v4/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.frame.io
- group: company
  title: ''
  type: Blog
  url: https://blog.frame.io
- group: commercial
  title: ''
  type: Pricing
  url: https://frame.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.frame.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Frameio
- group: operate
  title: ''
  type: StatusPage
  url: https://status.frame.io
- group: operate
  href: https://artifacts.apis.io/frameio/lifecycle/frameio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/frameio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/frameio/lifecycle/frameio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/frameio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/frameio/changelog/frameio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frameio-changelog.yml
- group: auth
  href: https://artifacts.apis.io/frameio/authentication/frameio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frameio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/frameio/scopes/frameio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/frameio-scopes.yml
- group: design
  href: https://artifacts.apis.io/frameio/conventions/frameio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frameio-conventions.yml
- group: design
  href: https://artifacts.apis.io/frameio/conformance/frameio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frameio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://frame.io/security
- group: auth
  href: https://artifacts.apis.io/frameio/security/frameio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frameio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frameio/security/frameio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frameio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/frameio/agentic-access/frameio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frameio-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/frameio/packages/frameio-packages.yml
  title: ''
  type: Packages
  url: packages/frameio-packages.yml
- group: build
  href: https://artifacts.apis.io/frameio/packages/frameio-packages.yml
  title: ''
  type: SDKs
  url: packages/frameio-packages.yml
- group: build
  href: https://artifacts.apis.io/frameio/cli/frameio-cli.yml
  title: ''
  type: CLI
  url: cli/frameio-cli.yml
- group: agent
  href: https://artifacts.apis.io/frameio/mcp/frameio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frameio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frameio/llms/frameio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frameio-llms.txt
- group: agent
  href: https://artifacts.apis.io/frameio/well-known/frameio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frameio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/frameio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: http://www.frame.io
- group: other
  href: https://artifacts.apis.io/frameio/compliance/frameio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/frameio-compliance.yml
created: '2026-07-17'
description: Frame.io is a cloud-based video review and collaboration platform, now part of Adobe, used by video and media production teams to upload media, leave frame-accurate comments, manage versions, and route work through review and approval. Its V4 developer platform exposes a REST API (base https://api.frame.io/v4) covering accounts, workspaces, projects, folders, files and uploads, comments, version stacks, shares and reviewers, collections, groups, custom actions, metadata fields, and webhooks. Authentication is OAuth2 via Adobe IMS (authorization-code for user apps and client-credentials for server-to-server), plus a Camera to Cloud (C2C) device-integration surface, an official Python SDK, the fioctl CLI, and a hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: Frame.io Finops
  primary_unit: member + tax
  service_category: ''
  slug: frameio-finops
  template: false
image: https://github.com/Frameio.png
layout: provider
mcp_servers:
- description: Official Frame.io documentation/platform MCP server, advertised in the provider's llms.txt for AI client integration (Claude Code, Cursor, etc.). Responds 200 to GET at the endpoint above.
  name: Frame.io MCP Server
  slug: frameio
modified: '2026-07-19'
name: Frame.io
nav: Providers
network: true
overview: 'Frame.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Collections API, Comments API, and 17 more. Tagged areas include Company, Media, Video, Collaboration, and Review And Approval.


  The Frame.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Frame.io''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Frame.io Plans Pricing
  plan_count: 4
  slug: frameio-plans-pricing
- name: Frame.io Price Estimates
  plan_count: 0
  slug: frameio-price-estimates
random_paper: 19
rate_limits:
- limit_count: 5
  name: Frame.io Rate Limits
  slug: frameio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: Frame.io API Rules
  rule_count: 80
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 9
  slug: frameio-rules
scopes:
- name: Frame.io Scopes
  scope_count: 6
  slug: frameio-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 65.4
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frameio/frameio-2026-07-25T215109.png
security:
- kind: authentication
  name: Frame.io Authentication
  slug: frameio-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Frame.io Domain Security
  slug: frameio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Frame.io Trust Center
  slug: frameio-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Share assets with external reviewers
  slug: frameio-share-for-review
  url: https://artifacts.apis.io/frameio/skills/frameio-share-for-review.md
- name: Upload media and collect review comments
  slug: frameio-upload-and-review
  url: https://artifacts.apis.io/frameio/skills/frameio-upload-and-review.md
- name: Automate workflows with webhooks
  slug: frameio-webhook-automation
  url: https://artifacts.apis.io/frameio/skills/frameio-webhook-automation.md
slug: frameio
tags:
- Company
- Media
- Video
- Collaboration
- Review And Approval
- Media Production
- Adobe
- Content
website: http://www.frame.io
---
