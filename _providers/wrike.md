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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Wrike Agentic Access
  operation_count: 48
  slug: wrike-agentic-access
  summary_line: 48 operations · 23 acting
api_count: 1
apis:
- description: The Wrike DataHub Public API provides programmatic access to raw analytical data from Wrike, enabling custom reporting and integration with downstream analytics platforms.
  name: Wrike DataHub Public API
  slug: datahub
- description: The Wrike BI Export API lets you export Wrike data into business intelligence tools such as Tableau, Power BI, and Looker for enterprise-grade reporting and analysis.
  name: Wrike BI Export API
  slug: bi-export
- description: The Wrike Cloud Content Connector enables management of cloud-based content assets within Wrike workflows, integrating external content providers with Wrike tasks and projects.
  name: Wrike Cloud Content Connector
  slug: cloud-content-connector
- description: The Wrike MCP Server connects Wrike directly to AI assistants such as Claude, ChatGPT, and Microsoft Copilot Studio using the Model Context Protocol, enabling AI-driven workflows over Wrike data.
  name: Wrike MCP Server
  slug: mcp-server
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Access role and permission management
  name: Wrike Access Roles API
  phrasing_intents:
  - id: listAccessRoles
    intent: List access roles across accounts
    question: Which access roles can I assign to users across my accounts?
  phrasing_ops: 1
  slug: wrike-access-roles-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Account settings and configuration
  name: Wrike Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts I can access
    question: Which Wrike accounts can I see?
  - id: updateAccount
    intent: Update an account's settings
    question: How do I change settings for one of my accounts?
  phrasing_ops: 2
  slug: wrike-accounts-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Available color palette
  name: Wrike Colors API
  phrasing_intents:
  - id: listColors
    intent: List the Wrike color palette
    question: What colors are available for tasks and projects?
  phrasing_ops: 1
  slug: wrike-colors-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Task and folder comment management
  name: Wrike Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments across all accounts
    question: How do I see every comment across all my accounts?
  - id: listTaskComments
    intent: List comments on a task
    question: What has been said on a particular task?
  - id: createTaskComment
    intent: Comment on a task
    question: How do I add a comment to a task?
  - id: updateComment
    intent: Edit a comment
    question: How do I edit an existing comment?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 5
  slug: wrike-comments-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Users and user groups in Wrike accounts
  name: Wrike Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List all contacts across accounts
    question: Who are all the contacts across every account I can see?
  - id: getContact
    intent: Get contact information
    question: What is the email and name of a contact?
  - id: updateContact
    intent: Update my own contact information
    question: Can I change my own contact details?
  phrasing_ops: 3
  slug: wrike-contacts-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Custom field definitions and management
  name: Wrike Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom field definitions
    question: What custom fields are defined in my account?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a custom field to my account?
  phrasing_ops: 2
  slug: wrike-custom-fields-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Folder and project hierarchy management
  name: Wrike Folders And Projects API
  phrasing_intents:
  - id: listFolders
    intent: List folders and projects
    question: What folders and projects do I have access to?
  - id: getFolder
    intent: Get a folder or project
    question: What are the details of a specific folder?
  - id: updateFolder
    intent: Update a folder or project
    question: How do I rename a folder or project?
  - id: deleteFolder
    intent: Delete a folder or project
    question: How do I delete a folder?
  - id: listFolderSubfolders
    intent: List a folder's subfolders
    question: What folders sit inside a given folder?
  - id: createFolderInFolder
    intent: Create a folder inside another folder
    question: How do I create a new folder inside an existing folder?
  phrasing_ops: 6
  slug: wrike-folders-and-projects-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: User group management
  name: Wrike Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups
    question: Which user groups exist across my accounts?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new group of users?
  - id: getGroup
    intent: Get a user group
    question: What are the details of a specific user group?
  - id: updateGroup
    intent: Update a user group
    question: How do I rename an existing group?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 5
  slug: wrike-groups-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Task creation, retrieval, updates, and deletion
  name: Wrike Tasks API
  phrasing_intents:
  - id: listTasks
    intent: Search all tasks across accounts
    question: How do I find every task in my Wrike account?
  - id: getTask
    intent: Get one or more tasks
    question: How do I fetch the full details of a single task?
  - id: updateTask
    intent: Update a task's properties
    question: How do I change a task's due date or importance?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  - id: listFolderTasks
    intent: List tasks in a folder or project
    question: How do I list every task inside a folder?
  - id: createTask
    intent: Create a task in a folder
    question: How do I create a new task in a project?
  phrasing_ops: 6
  slug: wrike-tasks-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Time tracking and timelog records
  name: Wrike Time Logs API
  phrasing_intents:
  - id: listTimelogs
    intent: List time logs across all accounts
    question: How do I see every time log across all my accounts?
  - id: listContactTimelogs
    intent: List time logs by a user
    question: How do I see how much time a teammate has logged?
  - id: listFolderTimelogs
    intent: List time logs for a folder
    question: How do I see time logged on every task in a folder?
  - id: listTaskTimelogs
    intent: List time logs for a task
    question: How do I see how many hours were logged on a task?
  - id: listAccountTimelogs
    intent: List time logs for an account
    question: How do I see time logs for one account?
  - id: getTimelog
    intent: Get a time log
    question: How do I look up one time log by its ID?
  - id: updateTimelog
    intent: Edit a time log
    question: How do I change the hours on a time log?
  - id: deleteTimelog
    intent: Delete a time log
    question: How do I remove a time log I recorded by mistake?
  phrasing_ops: 8
  slug: wrike-time-logs-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: User management and profile operations
  name: Wrike Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: What role and email does a specific user have?
  - id: updateUser
    intent: Change a user's role
    question: How do I change a user's role?
  phrasing_ops: 2
  slug: wrike-users-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Event-driven webhook subscriptions
  name: Wrike Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List an account's webhooks
    question: Which webhooks are set up in my Wrike account?
  - id: createWebhook
    intent: Subscribe a URL to account-wide events
    question: How do I get notified at my own URL when account-wide events happen?
  - id: updateWebhook
    intent: Update a webhook's URL or status
    question: Can I point an existing webhook at a different URL?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 4
  slug: wrike-webhooks-api
- baseURL: https://www.wrike.com/api/v4
  baseurl_source: declared
  description: Workflow and status management
  name: Wrike Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List an account's workflows
    question: What workflows are defined in my account?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I define a new status workflow for tasks?
  - id: updateWorkflow
    intent: Update a workflow
    question: How do I rename an existing workflow?
  phrasing_ops: 3
  slug: wrike-workflows-api
artifact_total: 136
collections:
- collection_type: postman
  name: Wrike Access Roles API
  slug: postman-wrike-access-roles-api
- collection_type: postman
  name: Wrike Access Roles Accounts API
  slug: postman-wrike-accounts-api
- collection_type: postman
  name: Wrike Access Roles Colors API
  slug: postman-wrike-colors-api
- collection_type: postman
  name: Wrike Access Roles Comments API
  slug: postman-wrike-comments-api
- collection_type: postman
  name: Wrike Access Roles Contacts API
  slug: postman-wrike-contacts-api
- collection_type: postman
  name: Wrike Access Roles Custom Fields API
  slug: postman-wrike-custom-fields-api
- collection_type: postman
  name: Wrike Access Roles Folders And Projects API
  slug: postman-wrike-folders-and-projects-api
- collection_type: postman
  name: Wrike Access Roles Groups API
  slug: postman-wrike-groups-api
- collection_type: postman
  name: Wrike Access Roles Tasks API
  slug: postman-wrike-tasks-api
- collection_type: postman
  name: Wrike Access Roles Time Logs API
  slug: postman-wrike-time-logs-api
- collection_type: postman
  name: Wrike Access Roles Users API
  slug: postman-wrike-users-api
- collection_type: postman
  name: Wrike Access Roles Webhooks API
  slug: postman-wrike-webhooks-api
- collection_type: postman
  name: Wrike Access Roles Workflows API
  slug: postman-wrike-workflows-api
- collection_type: open
  name: Wrike Access Roles API
  slug: open-wrike-access-roles-api
- collection_type: open
  name: Wrike Access Roles Accounts API
  slug: open-wrike-accounts-api
- collection_type: open
  name: Wrike Access Roles Colors API
  slug: open-wrike-colors-api
- collection_type: open
  name: Wrike Access Roles Comments API
  slug: open-wrike-comments-api
- collection_type: open
  name: Wrike Access Roles Contacts API
  slug: open-wrike-contacts-api
- collection_type: open
  name: Wrike Access Roles Custom Fields API
  slug: open-wrike-custom-fields-api
- collection_type: open
  name: Wrike Access Roles Folders And Projects API
  slug: open-wrike-folders-and-projects-api
- collection_type: open
  name: Wrike Access Roles Groups API
  slug: open-wrike-groups-api
- collection_type: open
  name: Wrike Access Roles Tasks API
  slug: open-wrike-tasks-api
- collection_type: open
  name: Wrike Access Roles Time Logs API
  slug: open-wrike-time-logs-api
- collection_type: open
  name: Wrike Access Roles Users API
  slug: open-wrike-users-api
- collection_type: open
  name: Wrike Access Roles Webhooks API
  slug: open-wrike-webhooks-api
- collection_type: open
  name: Wrike Access Roles Workflows API
  slug: open-wrike-workflows-api
- collection_type: open
  name: Wrike API
  slug: open-wrike
common:
- group: commercial
  href: https://artifacts.apis.io/wrike/plans/wrike-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wrike-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wrike/rate-limits/wrike-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wrike-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wrike/finops/wrike-finops.yml
  title: ''
  type: FinOps
  url: finops/wrike-finops.yml
- group: other
  href: https://artifacts.apis.io/wrike/capabilities/wrike-capability-edges.yml
  title: Wrike Business Capability Map
  type: CapabilityMap
  url: capabilities/wrike-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.wrike.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wrike/overview
- group: agent
  href: https://artifacts.apis.io/wrike/agentic-access/wrike-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wrike-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wrike/security/wrike-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wrike-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wrike/security/wrike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wrike-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wrike/authentication/wrike-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wrike-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wrike/scopes/wrike-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wrike-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wrike
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wrike.com/
- group: start
  title: ''
  type: Signup
  url: https://www.wrike.com/free-trial/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wrike.com/price/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wrike.com/developer-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wrike.com/security/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wrike.com/
- group: operate
  title: ''
  type: Support
  url: https://help.wrike.com/hc/en-us/
- group: operate
  title: ''
  type: FAQ
  url: https://developers.wrike.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.wrike.com/blog/
- group: learn
  title: ''
  type: Webinars
  url: https://www.wrike.com/webinars/
- group: learn
  title: ''
  type: Training
  url: https://www.wrike.com/discover/
- group: other
  title: ''
  type: ProfessionalServices
  url: https://www.wrike.com/professional-services/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wrike
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.wrike.com/changelog/
- group: auth
  title: ''
  type: Compliance
  url: https://www.wrike.com/security/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/wrike/datahub-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.wrike.com/llms.txt
- group: other
  href: https://artifacts.apis.io/wrike/privacy/wrike-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wrike-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wrike/agent-skills
created: '2025-01-08'
description: Wrike is a collaborative work management platform used by 30,000+ organizations. The Wrike Developer Platform exposes a REST API v4 for building integrations and automations against tasks, folders, projects, contacts, workflows, time tracking, custom fields, audit logs, and webhooks. The platform also offers the DataHub Public API for raw analytical data, a BI Export API for piping data into Tableau, Power BI, or Looker, a Cloud Content Connector for managing cloud-based content assets, and a Wrike MCP Server for connecting Wrike to AI assistants such as Claude, ChatGPT, and Microsoft Copilot Studio. Authentication is handled via OAuth 2.0 or permanent access tokens.
features:
- description: Autonomous AI agents that execute Wrike workflows on behalf of users.
  name: AI Agents
- description: Built-in AI assistant for question answering, summarization, and in-context productivity inside Wrike.
  name: Wrike Copilot
- description: Assign, track, and complete tasks across teams and projects.
  name: Task Management
- description: Interactive timeline planning and dependency management.
  name: Gantt Charts
- description: Real-time reporting and analytics dashboards on Wrike data.
  name: Dashboards
- description: Visual collaboration space for brainstorming and planning.
  name: Wrike Whiteboard
- description: Workload balancing and capacity planning for teams.
  name: Resource Management
- description: Custom rule-based automation across Wrike entities.
  name: Workflow Automation
- description: Review, markup, and sign-off tools for creative deliverables.
  name: Proofing & Approvals
- description: Hour logging, timesheets, and timelog lock periods.
  name: Time Tracking
- description: Conditional logic forms for intake and request management.
  name: Custom Request Forms
- description: Native cross-device clients for iOS, Android, macOS, and Windows.
  name: Mobile and Desktop Apps
- description: Pre-built integrations with third-party SaaS and enterprise tools.
  name: 400+ Integrations
- description: Data-driven insights and predictive analytics across the platform.
  name: Wrike Work Intelligence
- description: Model Context Protocol server for AI assistant integration.
  name: MCP Server
- description: Subscribe to real-time event notifications from Wrike.
  name: Webhooks
- description: Standards-based authorization for third-party app integrations.
  name: OAuth 2.0
finops:
- has_sources: true
  method: derived
  name: Wrike Finops
  primary_unit: user
  service_category: ''
  slug: wrike-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wrike.png
integrations:
- description: Collaborate on Wrike tasks and projects from Microsoft Teams.
  name: Microsoft Teams
- description: Receive Wrike notifications and update tasks from Slack.
  name: Slack
- description: Connect Wrike work to Salesforce opportunities and accounts.
  name: Salesforce
- description: Integrate with Gmail, Google Calendar, and Google Drive for documents and scheduling.
  name: Google Workspace
- description: Integrate with Outlook, OneDrive, and SharePoint for email and document management.
  name: Microsoft 365
- description: Integrate with Photoshop, Illustrator, and InDesign for creative asset workflows.
  name: Adobe Creative Cloud
- description: Visualize Wrike data in Tableau via the BI Export API.
  name: Tableau
- description: Build BI reports on Wrike data via the BI Export API.
  name: Power BI
- description: Analyze Wrike data in Looker via the BI Export API.
  name: Looker
- description: Sync issues and tasks between Jira and Wrike.
  name: Jira
- description: Link development activity in GitHub to Wrike tasks.
  name: GitHub
- description: Connect Wrike with thousands of other apps via Zapier automations.
  name: Zapier
- description: Claude, ChatGPT, and Microsoft Copilot Studio connect to Wrike via the Wrike MCP Server.
  name: MCP Clients
json_schemas:
- name: AccessRole
  property_count: 4
  slug: wrike-accessrole
- name: AccessRoleListResponse
  property_count: 2
  slug: wrike-accessrolelistresponse
- name: Account
  property_count: 10
  slug: wrike-account
- name: AccountListResponse
  property_count: 2
  slug: wrike-accountlistresponse
- name: Color
  property_count: 2
  slug: wrike-color
- name: ColorListResponse
  property_count: 2
  slug: wrike-colorlistresponse
- name: Comment
  property_count: 7
  slug: wrike-comment
- name: CommentListResponse
  property_count: 2
  slug: wrike-commentlistresponse
- name: Contact
  property_count: 15
  slug: wrike-contact
- name: ContactListResponse
  property_count: 2
  slug: wrike-contactlistresponse
- name: CustomField
  property_count: 7
  slug: wrike-customfield
- name: CustomFieldListResponse
  property_count: 2
  slug: wrike-customfieldlistresponse
- name: CustomFieldValue
  property_count: 2
  slug: wrike-customfieldvalue
- name: Dates
  property_count: 4
  slug: wrike-dates
- name: Error
  property_count: 2
  slug: wrike-error
- name: Folder
  property_count: 13
  slug: wrike-folder
- name: FolderListResponse
  property_count: 2
  slug: wrike-folderlistresponse
- name: Group
  property_count: 7
  slug: wrike-group
- name: GroupListResponse
  property_count: 2
  slug: wrike-grouplistresponse
- name: Metadata
  property_count: 2
  slug: wrike-metadata
- name: Profile
  property_count: 6
  slug: wrike-profile
- name: Project
  property_count: 6
  slug: wrike-project
- name: Task
  property_count: 27
  slug: wrike-task
- name: TaskListResponse
  property_count: 4
  slug: wrike-tasklistresponse
- name: Timelog
  property_count: 7
  slug: wrike-timelog
- name: TimelogListResponse
  property_count: 2
  slug: wrike-timeloglistresponse
- name: User
  property_count: 10
  slug: wrike-user
- name: UserResponse
  property_count: 2
  slug: wrike-userresponse
- name: Webhook
  property_count: 10
  slug: wrike-webhook
- name: WebhookListResponse
  property_count: 2
  slug: wrike-webhooklistresponse
- name: Workflow
  property_count: 5
  slug: wrike-workflow
- name: WorkflowListResponse
  property_count: 2
  slug: wrike-workflowlistresponse
- name: WorkflowStatus
  property_count: 6
  slug: wrike-workflowstatus
json_structures:
- name: Wrike Structure
  property_count: 0
  slug: wrike-structure
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Wrike
nav: Providers
network: true
overview: 'Wrike publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access Roles API, Accounts API, Colors API, and 14 more. Tagged areas include Work Management, Project Management, Collaboration, Productivity, and Workflow Automation.


  The Wrike catalog on APIs.io includes 1 Spectral governance ruleset.


  Wrike''s developer surface includes authentication, signup flow, pricing, support, FAQ, engineering blog, training material, and 24 more developer resources.'
plans:
- name: Wrike Plans Pricing
  plan_count: 11
  slug: wrike-plans-pricing
- name: Wrike Price Estimates
  plan_count: 0
  slug: wrike-price-estimates
random_paper: 26
rate_limits:
- limit_count: 1
  name: Wrike Rate Limits
  slug: wrike-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wrike — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wrike-jsonschema-spectral-rules
scopes:
- name: Wrike Scopes
  scope_count: 6
  slug: wrike-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.18
  coverage:
    artifact_dirs: 32
    catalog_earned: 52.3
    catalog_earned_first_party: 12.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 9.8
    contract_quality: 61.5
    developer_ergonomics: 35.3
    discoverability: 66.7
    operational_transparency: 47.6
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wrike/wrike-2026-06-20T201636.png
security:
- kind: authentication
  name: Wrike Authentication
  slug: wrike-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Wrike Domain Security
  slug: wrike-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wrike Vulnerability Disclosure
  slug: wrike-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wrike
solutions:
- description: Solutions tailored for marketing operations and campaigns.
  name: Marketing Teams
- description: Solutions for product roadmaps and lifecycle management.
  name: Product Management Teams
- description: Project management office governance and portfolio reporting.
  name: PMO
- description: Streamline operational workflows across the business.
  name: Operations Teams
- description: Creative production, proofing, and asset management.
  name: Creative and Design Teams
- description: IT request intake, change management, and project delivery.
  name: IT Teams
- description: Manage client engagements, billable hours, and delivery.
  name: Professional Services
- description: Cross-functional business process management.
  name: Business Operations
tags:
- Work Management
- Project Management
- Collaboration
- Productivity
- Workflow Automation
- Task Management
use_cases:
- description: Plan, execute, and track projects end to end.
  name: Project Management
- description: Coordinate marketing campaigns across teams and channels.
  name: Campaign Management
- description: Manage client engagements, deliverables, and SLAs in agencies and professional services.
  name: Client Service Delivery
- description: Govern portfolios of projects with prioritization and reporting.
  name: Project Portfolio Management
- description: Manage product roadmaps, releases, and cross-functional delivery.
  name: Product Lifecycle Management
- description: Run creative briefs, asset production, proofing, and approvals.
  name: Creative Production
- description: Coordinate individual and team tasks at scale.
  name: Task Management
- description: Forecast and balance workload across people and teams.
  name: Resource Management
- description: Run a creative or marketing agency with billable time, projects, and client portals.
  name: Agency Management
website: https://www.wrike.com/
---
