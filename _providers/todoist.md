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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Todoist Agentic Access
  operation_count: 41
  slug: todoist-agentic-access
  summary_line: 41 operations · 23 acting
api_count: 3
apis:
- description: The Todoist REST API v2 is the legacy recommended API for external integrations, providing access to tasks, projects, sections, labels, comments, and filters. Uses Bearer token authentication with OAu
  name: Todoist REST API v2
  slug: todoist-rest-api
- description: The Todoist Sync API is designed for clients maintaining a local representation of user data, allowing incremental synchronization of projects, tasks, labels, filters, and reminders. Supports batch co
  name: Todoist Sync API v9
  slug: todoist-sync-api-v9
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Comment and note operations
  name: Todoist Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on a task or project
    question: What comments have been left on a task?
  - id: createComment
    intent: Comment on a task or project
    question: How do I leave a comment on a task?
  - id: getComment
    intent: Get a comment
    question: What does a specific comment say?
  - id: updateComment
    intent: Edit a comment's content
    question: Can I edit a comment I already posted?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment permanently?
  phrasing_ops: 5
  slug: todoist-comments-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Label management operations
  name: Todoist Labels API
  phrasing_intents:
  - id: listLabels
    intent: List my personal labels
    question: What personal labels have I created?
  - id: createLabel
    intent: Create a personal label
    question: How do I create a new label for organizing tasks?
  - id: getLabel
    intent: Get a label
    question: What color and order is a particular label?
  - id: updateLabel
    intent: Update a label
    question: How do I change a label's color or order?
  - id: deleteLabel
    intent: Delete a label
    question: How do I permanently delete a label?
  phrasing_ops: 5
  slug: todoist-labels-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Project management operations
  name: Todoist Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my projects
    question: Which projects do I have in Todoist?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename a project?
  - id: deleteProject
    intent: Delete a project and its tasks
    question: How do I permanently delete a project?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project?
  - id: listProjectCollaborators
    intent: List collaborators on a project
    question: Who is collaborating on this project?
  phrasing_ops: 7
  slug: todoist-projects-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Reminder management operations
  name: Todoist Reminders API
  phrasing_intents:
  - id: listReminders
    intent: List reminders
    question: Which reminders have I set up?
  - id: createReminder
    intent: Set a reminder on a task
    question: How do I get a notification before a task is due?
  - id: getReminder
    intent: Get a reminder
    question: What time is a specific reminder set for?
  - id: deleteReminder
    intent: Delete a reminder
    question: How do I remove a reminder I no longer need?
  phrasing_ops: 4
  slug: todoist-reminders-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Section management operations
  name: Todoist Sections API
  phrasing_intents:
  - id: listSections
    intent: List project sections
    question: What sections exist in a project?
  - id: createSection
    intent: Create a section in a project
    question: How do I add a new section to a project?
  - id: getSection
    intent: Get a section
    question: What are the details of one section?
  - id: updateSection
    intent: Rename a section
    question: How do I rename an existing section?
  - id: deleteSection
    intent: Delete a section
    question: What happens to tasks when I delete a section?
  phrasing_ops: 5
  slug: todoist-sections-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Incremental sync operations
  name: Todoist Sync API
  phrasing_intents:
  - id: sync
    intent: Sync tasks and projects
    question: How do I get my tasks, projects and labels in one sync?
  phrasing_ops: 1
  slug: todoist-sync-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Task (item) management operations
  name: Todoist Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks in a project or section
    question: How do I list all the tasks in one project?
  - id: createTask
    intent: Create a new task
    question: How do I add a new to-do item to Todoist?
  - id: getTask
    intent: Get a single task
    question: What are the details of one specific task?
  - id: updateTask
    intent: Update a task
    question: How do I change the due date of an existing task?
  - id: deleteTask
    intent: Delete a task permanently
    question: How do I delete a task for good?
  - id: closeTask
    intent: Mark a task as completed
    question: How do I mark a task as done?
  - id: reopenTask
    intent: Reopen a completed task
    question: How do I undo marking a task as done?
  - id: moveTask
    intent: Move a task to another project or section
    question: How do I move a task to a different project?
  phrasing_ops: 9
  slug: todoist-tasks-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: User account and settings operations
  name: Todoist User API
  phrasing_intents:
  - id: getUser
    intent: Get my Todoist user profile
    question: Which user is my API token authenticated as?
  - id: getUserStats
    intent: Get my productivity stats
    question: How productive am I across my projects?
  phrasing_ops: 2
  slug: todoist-user-api
- baseURL: https://api.todoist.com/api/v1
  baseurl_source: declared
  description: Workspace management operations
  name: Todoist Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List my workspaces
    question: Which workspaces do I belong to?
  - id: getWorkspace
    intent: Get a workspace
    question: How do I see the details of one workspace?
  - id: listWorkspaceUsers
    intent: List the users in a workspace
    question: Who are the members of a workspace?
  phrasing_ops: 3
  slug: todoist-workspaces-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: '_Availability of the activity log and the duration of event storage are dependent on the current user plan. These values are indicated by the `activity_log` and `activity_log_limit` properties of the '
  name: Todoist Activity API
  slug: todoist-activity-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: '<blockquote class="lang-specific shell"> <p>An authenticated request with authorization header:</p> </blockquote> ```shell $ curl https://api.todoist.com/api/v1/sync \ -H "Authorization: Bearer 012345'
  name: Todoist Authorization API
  slug: todoist-authorization-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: _Availability of backups functionality is dependent on the current user plan. This value is indicated by the automatic_backups property of the user plan limits object._
  name: Todoist Backups API
  slug: todoist-backups-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: The Billing API from Todoist, for billing.
  name: Todoist Billing API
  slug: todoist-billing-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: The Emails API from Todoist, for emails.
  name: Todoist Emails API
  slug: todoist-emails-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: Filters are created and updated via the `/sync` endpoint. They can also be deleted with the endpoint below.
  name: Todoist Filters API
  slug: todoist-filters-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: The Folders API from Todoist, for folders.
  name: Todoist Folders API
  slug: todoist-folders-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: Endpoints related to ID mappings between v1 and v2
  name: Todoist IDs API
  slug: todoist-ids-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: _Availability of location reminders is dependent on the current user plan._
  name: Todoist Location reminders API
  slug: todoist-location-reminders-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: Templates allow exporting of a project's tasks to a file or URL, and then importing of the task list to a new or existing project. Availability of project templates functionality is dependent on the c
  name: Todoist Templates API
  slug: todoist-templates-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: Availability of uploads functionality and the maximum size for a file attachment are dependent on the current user plan. These values are indicated by the `uploads` and `upload_limit_mb` properties of
  name: Todoist Uploads API
  slug: todoist-uploads-api
- baseURL: https://api.todoist.com/
  baseurl_source: declared
  description: The Workspace API from Todoist, for workspace.
  name: Todoist Workspace API
  slug: todoist-workspace-api
artifact_total: 105
asyncapis:
- description: ''
  name: Todoist Webhooks
  slug: todoist-webhooks
collections:
- collection_type: postman
  name: Todoist Comments API
  slug: postman-todoist-comments-api
- collection_type: postman
  name: Todoist Comments Labels API
  slug: postman-todoist-labels-api
- collection_type: postman
  name: Todoist Comments Projects API
  slug: postman-todoist-projects-api
- collection_type: postman
  name: Todoist Comments Reminders API
  slug: postman-todoist-reminders-api
- collection_type: postman
  name: Todoist Comments Sections API
  slug: postman-todoist-sections-api
- collection_type: postman
  name: Todoist Comments Sync API
  slug: postman-todoist-sync-api
- collection_type: postman
  name: Todoist Comments Tasks API
  slug: postman-todoist-tasks-api
- collection_type: postman
  name: Todoist Comments User API
  slug: postman-todoist-user-api
- collection_type: postman
  name: Todoist Comments Workspaces API
  slug: postman-todoist-workspaces-api
- collection_type: open
  name: Todoist Webhooks
  slug: open-todoist-asyncapi
- collection_type: open
  name: Todoist Comments API
  slug: open-todoist-comments-api
- collection_type: open
  name: Todoist Comments Labels API
  slug: open-todoist-labels-api
- collection_type: open
  name: Todoist Comments Projects API
  slug: open-todoist-projects-api
- collection_type: open
  name: Todoist Comments Reminders API
  slug: open-todoist-reminders-api
- collection_type: open
  name: Todoist Comments Sections API
  slug: open-todoist-sections-api
- collection_type: open
  name: Todoist Comments Sync API
  slug: open-todoist-sync-api
- collection_type: open
  name: Todoist Comments Tasks API
  slug: open-todoist-tasks-api
- collection_type: open
  name: Todoist Comments User API
  slug: open-todoist-user-api
- collection_type: open
  name: Todoist Comments Workspaces API
  slug: open-todoist-workspaces-api
- collection_type: open
  name: Todoist API
  slug: open-todoist
common:
- group: auth
  href: https://artifacts.apis.io/todoist/well-known/todoist-todoist-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/todoist-todoist-security.txt
- group: design
  href: https://artifacts.apis.io/todoist/rules/todoist-rules.yml
  title: ''
  type: Spectral
  url: rules/todoist-rules.yml
- group: design
  href: https://artifacts.apis.io/todoist/rules/todoist-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/todoist-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/todoist/json-ld/todoist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/todoist-context.jsonld
- group: design
  href: https://artifacts.apis.io/todoist/vocabulary/todoist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/todoist-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/todoist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/todoist/asyncapi/todoist-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/todoist-webhooks.yml
- group: design
  href: https://artifacts.apis.io/todoist/data-model/todoist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/todoist-data-model.yml
- group: build
  href: https://artifacts.apis.io/todoist/cli/todoist-cli.yml
  title: ''
  type: CLI
  url: cli/todoist-cli.yml
- group: design
  href: https://artifacts.apis.io/todoist/conventions/todoist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/todoist-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.todoist.com/security
- group: design
  href: https://artifacts.apis.io/todoist/errors/todoist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/todoist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/todoist/conformance/todoist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/todoist-conformance.yml
- group: other
  href: https://artifacts.apis.io/todoist/overlays/todoist-comments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/todoist-comments-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/todoist/llms/todoist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/todoist-llms.txt
- group: auth
  href: https://artifacts.apis.io/todoist/well-known/todoist-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/todoist-www-security.txt
- group: auth
  href: https://artifacts.apis.io/todoist/well-known/todoist-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/todoist-security.txt
- group: agent
  href: https://artifacts.apis.io/todoist/well-known/todoist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/todoist-well-known.yml
- group: other
  href: https://artifacts.apis.io/todoist/hosts/todoist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/todoist-hosts.yml
- group: build
  href: https://artifacts.apis.io/todoist/integrations/todoist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/todoist-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/todoist/vendors/todoist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/todoist-vendors.yml
- group: build
  href: https://artifacts.apis.io/todoist/packages/todoist-packages.yml
  title: ''
  type: Packages
  url: packages/todoist-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.todoist.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.todoist.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.todoist.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://www.todoist.com/help/automations/get-started
- group: commercial
  href: https://artifacts.apis.io/todoist/plans/todoist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todoist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/todoist/rate-limits/todoist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/todoist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/todoist/finops/todoist-finops.yml
  title: ''
  type: FinOps
  url: finops/todoist-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/todoist/overview
- group: agent
  href: https://artifacts.apis.io/todoist/agentic-access/todoist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/todoist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/todoist/security/todoist-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/todoist-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/todoist/security/todoist-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/todoist-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/todoist/security/todoist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todoist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/todoist/authentication/todoist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/todoist-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doist
- group: company
  title: ''
  type: Website
  url: https://todoist.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.todoist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.todoist.com/api/v1/
- group: start
  title: ''
  type: Login
  url: https://todoist.com/auth/login
- group: auth
  title: ''
  type: Authentication
  url: https://developer.todoist.com/guides/#oauth
- group: design
  title: ''
  type: Webhooks
  url: https://developer.todoist.com/api/v1/#webhooks
- group: build
  title: ''
  type: SDKs
  url: https://developer.todoist.com/guides/#sdks
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/Doist/todoist-api-python
- group: build
  title: ''
  type: TypeScript SDK
  url: https://github.com/Doist/todoist-sdk-typescript
- group: agent
  title: ''
  type: MCP Server
  url: https://github.com/doist/todoist-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Doist
- group: company
  title: ''
  type: Blog
  url: https://doist.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://todoist.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doist.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doist.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.todoist.com/integrations
created: '2025-01-08'
description: Todoist is a productivity platform that offers a suite of task management APIs enabling developers to integrate robust to‑do list functionality into their applications. The service provides REST and Sync APIs for creating, updating, and retrieving tasks, projects, sections, labels, reminders, comments, and workspaces, along with webhook support for real‑time event handling. SDKs are available for Python and TypeScript, and the platform emphasizes simplicity, cross‑platform availability, and AI‑enhanced automation features. The company’s mission is to empower individuals and teams worldwide to organize work and life efficiently, as described on its About Us page.
examples:
- key_count: 2
  name: Todoist Create Project Example
  slug: todoist-create-project-example
- key_count: 2
  name: Todoist Create Task Example
  slug: todoist-create-task-example
- key_count: 2
  name: Todoist List Tasks Example
  slug: todoist-list-tasks-example
finops:
- has_sources: true
  method: derived
  name: Todoist Finops
  primary_unit: user
  service_category: ''
  slug: todoist-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/todoist.png
json_schemas:
- name: _BackupResponse
  property_count: 2
  slug: todoist-backup-response
- name: Body
  property_count: 2
  slug: todoist-body-0dc72dfd
- name: Body
  property_count: 3
  slug: todoist-body-2013c505
- name: Body
  property_count: 7
  slug: todoist-body-4c96330f
- name: Body
  property_count: 2
  slug: todoist-body-7afc8315
- name: Body
  property_count: 2
  slug: todoist-body-8e7e8a3c
- name: Body
  property_count: 4
  slug: todoist-body-999fd79a
- name: Body
  property_count: 6
  slug: todoist-body-9c2f879b
- name: Body
  property_count: 4
  slug: todoist-body-b48755ce
- name: Body
  property_count: 11
  slug: todoist-body-b628cfc1
- name: Body
  property_count: 9
  slug: todoist-body-e1a528d7
- name: Body
  property_count: 4
  slug: todoist-body-e4b32da9
- name: Body_upload_file_api_v1_uploads_post
  property_count: 3
  slug: todoist-body-upload-file-api-v1-uploads-post
- name: CreateFromTemplateIdResponse
  property_count: 14
  slug: todoist-create-from-template-id-response
- name: CreateUserTemplateResponse
  property_count: 31
  slug: todoist-create-user-template-response
- name: _CreditStateResponse
  property_count: 12
  slug: todoist-credit-state-response
- name: _EmailResponse
  property_count: 1
  slug: todoist-email-response
- name: FolderOrderKeyRestView
  property_count: 5
  slug: todoist-folder-order-key-rest-view
- name: _HistoryResponse
  property_count: 4
  slug: todoist-history-response
- name: IDMappingsMultipleResponse
  property_count: 0
  slug: todoist-idmappings-multiple-response
- name: _MigratePersonalTokenResponse
  property_count: 3
  slug: todoist-migrate-personal-token-response
- name: NotificationLocationSyncView
  property_count: 11
  slug: todoist-notification-location-sync-view
- name: PaginatedList
  property_count: 2
  slug: todoist-paginated-list-activity-events
- name: PaginatedList
  property_count: 2
  slug: todoist-paginated-list-folder-order-key-rest-view
- name: PaginatedList
  property_count: 2
  slug: todoist-paginated-list-notification-location-sync-view
- name: _PlanDetailsResponse
  property_count: 16
  slug: todoist-plan-details-response
- name: ProjectImportCreateResponseWithObjects
  property_count: 11
  slug: todoist-project-import-create-response-with-objects
- name: ProjectImportResponse
  property_count: 10
  slug: todoist-project-import-response
- name: Todoist Project
  property_count: 12
  slug: todoist-project
- name: _ProjectsResponse
  property_count: 3
  slug: todoist-projects-response
- name: PublicTemplate
  property_count: 31
  slug: todoist-public-template
- name: _StatusOkResponse
  property_count: 1
  slug: todoist-status-ok-response
- name: SubscriptionInfo
  property_count: 11
  slug: todoist-subscription-info
- name: Todoist Task
  property_count: 18
  slug: todoist-task
- name: UpdateUserTemplateResponse
  property_count: 32
  slug: todoist-update-user-template-response
- name: UploadResult
  property_count: 9
  slug: todoist-upload-result
- name: _UsageSummaryResponse
  property_count: 5
  slug: todoist-usage-summary-response
- name: WorkspaceInvitationView
  property_count: 6
  slug: todoist-workspace-invitation-view
- name: WorkspaceSyncView
  property_count: 32
  slug: todoist-workspace-sync-view
json_structures:
- name: Todoist Task Structure
  property_count: 0
  slug: todoist-task-structure
jsonld:
- class_count: 21
  name: Todoist Context
  property_count: 7
  slug: todoist-context
layout: provider
modified: '2026-05-30'
name: Todoist
nav: Providers
network: true
overview: 'Todoist publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Comments API, Labels API, Projects API, and 20 more. Tagged areas include Productivity, Task, To-Do, Task Management, and Collaboration.


  The Todoist catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Todoist''s developer surface includes CLI, support, getting-started guide, authentication, documentation, engineering blog, pricing, and 45 more developer resources.'
plans:
- name: Todoist Plans Pricing
  plan_count: 3
  slug: todoist-plans-pricing
- name: Todoist Price Estimates
  plan_count: 0
  slug: todoist-price-estimates
random_paper: 14
rate_limits:
- limit_count: 3
  name: Todoist Rate Limits
  slug: todoist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Todoist — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: todoist-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Todoist API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: todoist-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.24
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.4
    catalog_earned_first_party: 12.0
    catalog_gap: 34.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 71.5
    developer_ergonomics: 72.7
    discoverability: 91.1
    operational_transparency: 28.6
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/todoist/todoist-2026-06-20T195429.png
security:
- kind: authentication
  name: Todoist Authentication
  slug: todoist-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Todoist Domain Security
  slug: todoist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Todoist Vulnerability Disclosure
  slug: todoist-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Todoist Trust Center
  slug: todoist-trust-center
  summary_line: GDPR
skill_count: 6
skills:
- name: todoist-comments-create-and-retrieve
  slug: todoist-comments-create-and-retrieve
  url: https://artifacts.apis.io/todoist/skills/todoist-comments-create-and-retrieve.md
- name: todoist-create-and-close-task
  slug: todoist-create-and-close-task
  url: https://artifacts.apis.io/todoist/skills/todoist-create-and-close-task.md
- name: todoist-create-and-list-labels
  slug: todoist-create-and-list-labels
  url: https://artifacts.apis.io/todoist/skills/todoist-create-and-list-labels.md
- name: todoist-create-project
  slug: todoist-create-project
  url: https://artifacts.apis.io/todoist/skills/todoist-create-project.md
- name: todoist-sections-create-and-list
  slug: todoist-sections-create-and-list
  url: https://artifacts.apis.io/todoist/skills/todoist-sections-create-and-list.md
- name: task-management
  slug: todoist-task-management
  url: https://artifacts.apis.io/todoist/skills/todoist-task-management.md
slug: todoist
tags:
- Productivity
- Task
- To-Do
- Task Management
- Collaboration
website: https://todoist.com/
---
