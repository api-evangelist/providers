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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Todoist Agentic Access
  operation_count: 41
  slug: todoist-agentic-access
  summary_line: 41 operations · 23 acting
api_count: 1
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
artifact_total: 49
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
  type: Signup
  url: https://todoist.com/users/showregister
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
created: '2025-01-08'
description: Todoist is a productivity platform providing task management APIs for developers. The Todoist API v1 unifies the Sync and REST APIs into a single interface, offering programmatic access to tasks, projects, sections, labels, reminders, comments, workspaces, and webhooks. SDKs are available in Python and TypeScript.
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
- name: Todoist Project
  property_count: 12
  slug: todoist-project
- name: Todoist Task
  property_count: 18
  slug: todoist-task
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
overview: 'Todoist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Comments API, Labels API, Projects API, and 8 more. Tagged areas include Productivity, Task, To-Do, Task Management, and Collaboration.


  The Todoist catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Todoist''s developer surface includes authentication, documentation, signup flow, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Todoist Plans Pricing
  plan_count: 5
  slug: todoist-plans-pricing
- name: Todoist Price Estimates
  plan_count: 0
  slug: todoist-price-estimates
random_paper: 18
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
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 45.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
slug: todoist
tags:
- Productivity
- Task
- To-Do
- Task Management
- Collaboration
website: https://todoist.com/
---
