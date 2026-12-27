---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.processmaker.com'', ''status'': 307, ''note'': ''declared website redirects to https://decisions.com/ — a different registrable domain (processmaker.com -> decisions.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: ProcessMaker Agentic Access
  operation_count: 64
  slug: processmaker-agentic-access
  summary_line: 64 operations · 37 acting
api_count: 1
apis:
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Environment variable management
  name: ProcessMaker Environment Variables API
  phrasing_intents:
  - id: getEnvironmentVariables
    intent: List environment variables
    question: What environment variables are set in ProcessMaker?
  - id: createEnvironmentVariable
    intent: Create an environment variable
    question: How do I add a new environment variable?
  - id: getEnvironmentVariableById
    intent: Get an environment variable
    question: What value is stored in a specific environment variable?
  - id: updateEnvironmentVariable
    intent: Update an environment variable
    question: How do I change the value of an existing environment variable?
  - id: deleteEnvironmentVariable
    intent: Delete an environment variable
    question: How do I remove an environment variable?
  phrasing_ops: 5
  slug: processmaker-environment-variables-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: File and media management
  name: ProcessMaker Files API
  phrasing_intents:
  - id: getFiles
    intent: List files I own
    question: Which files have I uploaded to ProcessMaker?
  - id: createFile
    intent: Upload a new file
    question: How do I upload a document to a case?
  - id: getFileById
    intent: Get one file
    question: What are the details of a specific file?
  - id: updateFile
    intent: Update a file
    question: Can I rename or edit an existing file?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file I no longer need?
  phrasing_ops: 5
  slug: processmaker-files-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Group and membership management
  name: ProcessMaker Groups API
  phrasing_intents:
  - id: getGroups
    intent: List user-accessible groups
    question: Which user groups can I see in ProcessMaker?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new group for users?
  - id: getGroupById
    intent: Get a group by ID
    question: What are the details of one group?
  - id: updateGroup
    intent: Update a group
    question: How do I rename or deactivate a group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: getGroupUsers
    intent: List users in a group
    question: Who are the users in a particular group?
  - id: getGroupGroups
    intent: List sub-groups of a group
    question: What sub-groups belong to a group?
  phrasing_ops: 7
  slug: processmaker-groups-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Notification management
  name: ProcessMaker Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my notifications
    question: What notifications have I received in ProcessMaker?
  - id: createNotification
    intent: Send a notification
    question: How do I send a notification to a user?
  - id: getNotificationsById
    intent: Get a notification
    question: How do I read a single notification?
  - id: updateNotification
    intent: Mark a notification read or update it
    question: How do I mark a notification as read?
  - id: deleteNotification
    intent: Delete a notification
    question: How do I delete a notification?
  phrasing_ops: 5
  slug: processmaker-notifications-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: BPMN 2.0 process design and management
  name: ProcessMaker Processes API
  phrasing_intents:
  - id: getProcesses
    intent: List processes I can access
    question: Which business processes can I access in ProcessMaker?
  - id: createProcess
    intent: Create a new process
    question: How do I create a new business process from a BPMN diagram?
  - id: getProcessById
    intent: Get a process by ID
    question: How do I view the details of one process?
  - id: updateProcess
    intent: Update an existing process
    question: How do I change the BPMN of a process that is already published?
  - id: deleteProcess
    intent: Delete a process
    question: How do I permanently delete a process?
  - id: updateDraftProcess
    intent: Edit a process draft
    question: How do I edit a process while it is still a draft?
  - id: restoreProcess
    intent: Reactivate an inactive process
    question: How do I bring an inactive process back to life?
  - id: exportProcess
    intent: Export a process as a file
    question: How do I download a process as a BPMN file?
  phrasing_ops: 14
  slug: processmaker-processes-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Process request (case) management
  name: ProcessMaker Requests API
  phrasing_intents:
  - id: getProcessesRequests
    intent: List process requests
    question: Which process requests are open or in progress?
  - id: getProcessRequestById
    intent: Get a process request
    question: How do I look up one process request by ID?
  - id: updateProcessRequest
    intent: Update a process request
    question: Can I change the status of a process request?
  - id: deleteProcessRequest
    intent: Delete a process request
    question: How do I delete a process request?
  - id: updateProcessRequestEvent
    intent: Trigger an intermediate catch event
    question: How do I fire an intermediate catch event in a process request?
  phrasing_ops: 5
  slug: processmaker-requests-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Form screen design and management
  name: ProcessMaker Screens API
  phrasing_intents:
  - id: getScreens
    intent: List screens I can access
    question: Which screens have I been given access to?
  - id: createScreen
    intent: Create a new screen
    question: How do I create a new screen with a configuration?
  - id: getScreensById
    intent: Get a screen by ID
    question: What are the details of one screen?
  - id: updateScreen
    intent: Update a published screen
    question: How do I change the configuration of a screen that is already published?
  - id: deleteScreen
    intent: Delete a screen
    question: How do I delete a screen?
  - id: updateDraftScreen
    intent: Edit a screen's draft
    question: How do I edit the draft of a screen before it goes live?
  - id: duplicateScreen
    intent: Duplicate a screen
    question: How do I copy an existing screen?
  - id: exportScreen
    intent: Export a screen
    question: How do I export a screen to a file?
  phrasing_ops: 11
  slug: processmaker-screens-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: System settings management
  name: ProcessMaker Settings API
  phrasing_intents:
  - id: getSettings
    intent: List all system settings
    question: What system settings are configured on my ProcessMaker instance?
  - id: updateSetting
    intent: Update a system setting
    question: How do I change a system setting's value?
  phrasing_ops: 2
  slug: processmaker-settings-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: Task and token management
  name: ProcessMaker Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: What tasks are waiting for me to act on?
  - id: getTasksById
    intent: Get a task
    question: How do I look up one task by its ID?
  - id: updateTask
    intent: Update a task's status
    question: How do I mark a task as done?
  phrasing_ops: 3
  slug: processmaker-tasks-api
- baseURL: https://{organization}.processmaker.net/api
  baseurl_source: declared
  description: User account management
  name: ProcessMaker Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all users in ProcessMaker?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to ProcessMaker?
  - id: getUserById
    intent: Get a user
    question: How do I look up one user by ID?
  - id: updateUser
    intent: Update a user
    question: How do I change an existing user's details?
  - id: deleteUser
    intent: Delete a user
    question: How do I delete a user?
  - id: restoreUser
    intent: Restore a soft-deleted user
    question: How do I bring back a user I soft-deleted?
  - id: getUsersTaskCount
    intent: List users with their task totals
    question: Which users have the most tasks assigned to them?
  phrasing_ops: 7
  slug: processmaker-users-api
artifact_total: 34
collections:
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables API
  slug: open-processmaker-environment-variables-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Files API
  slug: open-processmaker-files-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Groups API
  slug: open-processmaker-groups-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Notifications API
  slug: open-processmaker-notifications-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Processes API
  slug: open-processmaker-processes-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Requests API
  slug: open-processmaker-requests-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Screens API
  slug: open-processmaker-screens-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Settings API
  slug: open-processmaker-settings-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Tasks API
  slug: open-processmaker-tasks-api
- collection_type: open
  name: ProcessMaker Platform RESTful Environment Variables Users API
  slug: open-processmaker-users-api
common:
- group: other
  href: https://artifacts.apis.io/processmaker/capabilities/processmaker-capability-edges.yml
  title: ProcessMaker Business Capability Map
  type: CapabilityMap
  url: capabilities/processmaker-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ProcessMaker/processmaker/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ProcessMaker/processmaker/releases
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/ProcessMaker/processmaker/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/processmaker/agentic-access/processmaker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/processmaker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/processmaker/security/processmaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/processmaker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/processmaker/authentication/processmaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/processmaker-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.processmaker.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.processmaker.com
- group: docs
  title: ''
  type: Documentation
  url: https://processmaker.gitbook.io/developer-documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ProcessMaker
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ProcessMaker/processmaker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/processmaker
- group: other
  title: ''
  type: X
  url: https://twitter.com/processmaker
- group: company
  title: ''
  type: Blog
  url: https://www.processmaker.com/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.processmaker.com/docs/release-notes
- group: operate
  title: ''
  type: Forums
  url: https://forum.processmaker.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.processmaker.com/products/pricing/
- group: commercial
  href: https://artifacts.apis.io/processmaker/plans/processmaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/processmaker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/processmaker/rate-limits/processmaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/processmaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/processmaker/finops/processmaker-finops.yml
  title: ''
  type: FinOps
  url: finops/processmaker-finops.yml
created: '2026-06-13'
description: ProcessMaker is an intelligent BPM and workflow automation platform that provides a REST API for designing processes, managing cases, handling tasks, and integrating with enterprise systems. The platform offers a BPMN 2.0 compliant workflow engine accessible via a RESTful API that is compliant with the OpenAPI specification with documentation auto-generated by Swagger.
examples:
- key_count: 2
  name: ProcessMaker Complete Task Example
  slug: processmaker-complete-task-example
- key_count: 5
  name: ProcessMaker Create Process Example
  slug: processmaker-create-process-example
- key_count: 2
  name: ProcessMaker Start Process Example
  slug: processmaker-start-process-example
finops:
- has_sources: false
  method: generated
  name: ProcessMaker Finops
  primary_unit: ''
  service_category: ''
  slug: processmaker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/processmaker.png
json_schemas:
- name: ProcessMaker Process
  property_count: 15
  slug: processmaker-process
- name: ProcessMaker Process Request
  property_count: 11
  slug: processmaker-request
- name: ProcessMaker Task
  property_count: 13
  slug: processmaker-task
jsonld:
- class_count: 14
  name: Processmaker Context
  property_count: 62
  slug: processmaker-context
layout: provider
modified: '2026-06-13'
name: ProcessMaker
nav: Providers
network: true
overview: 'ProcessMaker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Environment Variables API, Files API, Groups API, and 7 more. Tagged areas include Business Process Management, Workflow Automation, BPMN 2.0, Low-Code, and Intelligent Automation.


  The ProcessMaker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProcessMaker''s developer surface includes authentication, documentation, engineering blog, release notes, pricing, and 16 more developer resources.'
plans:
- name: ProcessMaker Plans Pricing
  plan_count: 3
  slug: processmaker-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: ProcessMaker Rate Limits
  slug: processmaker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ProcessMaker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: processmaker-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: base
      contribution: -0.7
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 61.4
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 30.5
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
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/processmaker/processmaker-2026-06-20T192125.png
security:
- kind: authentication
  name: ProcessMaker Authentication
  slug: processmaker-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProcessMaker Domain Security
  slug: processmaker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: processmaker
tags:
- Business Process Management
- Workflow Automation
- BPMN 2.0
- Low-Code
- Intelligent Automation
- Process Design
- Case Management
- Task Management
- Enterprise Integration
website: https://www.processmaker.com
---
