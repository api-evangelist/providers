---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Google Tasks Agentic Access
  operation_count: 13
  slug: google-tasks-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 2
apis:
- baseURL: https://tasks.googleapis.com
  baseurl_source: declared
  description: The Tasks Tasklists API from Google Tasks — 2 operation(s) for tasks tasklists.
  name: Google Tasks Tasks Tasklists API
  phrasing_intents:
  - id: tasks.tasklists.get
    intent: Get a task list
    question: How do I read one of my task lists by its ID?
  - id: tasks.tasklists.patch
    intent: Rename a task list
    question: How do I change just the title of a task list?
  - id: tasks.tasklists.update
    intent: Replace a task list's title
    question: How do I rename a task list by replacing its whole record?
  - id: tasks.tasklists.delete
    intent: Delete a task list
    question: How do I delete a task list I no longer use?
  - id: tasks.tasklists.list
    intent: List my task lists
    question: What task lists do I have?
  - id: tasks.tasklists.insert
    intent: Create a task list
    question: How do I create a new task list?
  phrasing_ops: 6
  slug: google-tasks-tasklists-api
- baseURL: https://tasks.googleapis.com
  baseurl_source: declared
  description: The Tasks Tasks API from Google Tasks — 4 operation(s) for tasks tasks.
  name: Google Tasks Tasks Tasks API
  phrasing_intents:
  - id: tasks.tasks.patch
    intent: Change part of a task
    question: How do I mark a task as completed without replacing it?
  - id: tasks.tasks.update
    intent: Replace a task's details
    question: How do I overwrite a task's title and notes in full?
  - id: tasks.tasks.delete
    intent: Delete a task
    question: How do I delete a task from a task list?
  - id: tasks.tasks.get
    intent: Get a task
    question: How do I read one task from a task list?
  - id: tasks.tasks.move
    intent: Move a task to another list or position
    question: How do I move a task to a different task list?
  - id: tasks.tasks.list
    intent: List tasks in a task list
    question: How do I list all tasks in a task list?
  - id: tasks.tasks.insert
    intent: Add a task to a task list
    question: How do I add a new task to a task list?
  - id: tasks.tasks.clear
    intent: Clear completed tasks from a list
    question: How do I clear all completed tasks from a task list?
  phrasing_ops: 8
  slug: google-tasks-tasks-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Tasks Lists API
  slug: postman-google-tasks-lists-api
- collection_type: postman
  name: Google Tasks Lists Users API
  slug: postman-google-tasks-users-api
- collection_type: open
  name: Google Tasks Lists API
  slug: open-google-tasks-lists-api
- collection_type: open
  name: Google Tasks Lists Users API
  slug: open-google-tasks-users-api
- collection_type: open
  name: Google Tasks API
  slug: open-tasks
common:
- group: design
  href: https://artifacts.apis.io/google-tasks/rules/google-tasks-rules.yml
  title: ''
  type: Spectral
  url: rules/google-tasks-rules.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/rules/google-tasks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-tasks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/json-ld/google-tasks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-tasks-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-tasks/vocabulary/google-tasks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-tasks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-tasks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/data-model/google-tasks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-tasks-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-tasks/changelog/google-tasks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-tasks-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/conventions/google-tasks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-tasks-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/lifecycle/google-tasks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-tasks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/errors/google-tasks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-tasks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-tasks/conformance/google-tasks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-tasks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-tasks/llms/google-tasks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-tasks-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-tasks/well-known/google-tasks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-tasks-security.txt
- group: agent
  href: https://artifacts.apis.io/google-tasks/well-known/google-tasks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-tasks-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-tasks/hosts/google-tasks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-tasks-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-tasks/integrations/google-tasks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-tasks-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-tasks/packages/google-tasks-packages.yml
  title: ''
  type: SDKs
  url: packages/google-tasks-packages.yml
- group: build
  href: https://artifacts.apis.io/google-tasks/packages/google-tasks-packages.yml
  title: ''
  type: Packages
  url: packages/google-tasks-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794453674867793
- group: operate
  href: https://artifacts.apis.io/google-tasks/rate-limits/google-tasks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-tasks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-tasks/finops/google-tasks-finops.yml
  title: ''
  type: FinOps
  url: finops/google-tasks-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-tasks/overview
- group: agent
  href: https://artifacts.apis.io/google-tasks/agentic-access/google-tasks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-tasks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-tasks/security/google-tasks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-tasks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-tasks/security/google-tasks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-tasks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-tasks/authentication/google-tasks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-tasks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-tasks/scopes/google-tasks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-tasks-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/tasks
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/tasks/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/tasks
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/workspace/tasks/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/workspace/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/tasks/support
- group: design
  href: https://artifacts.apis.io/google-tasks/json-ld/tasks.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tasks.jsonld
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/feeds/posts/default?alt=rss
- group: other
  href: https://artifacts.apis.io/google-tasks/privacy/google-tasks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-tasks-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/google-tasks/data-license/google-tasks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-tasks-data-license.yml
created: '2026-03-13'
description: The Google Tasks API lets you search, read, and update Google Tasks content and metadata. You can create, update, delete, and organize tasks across multiple task lists, move tasks between positions, and manage task completion status programmatically.
finops:
- has_sources: false
  method: generated
  name: Google Tasks Finops
  primary_unit: request
  service_category: API
  slug: google-tasks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-tasks.png
json_schemas:
- name: TaskList
  property_count: 6
  slug: google-tasks-task-list
- name: TaskLists
  property_count: 4
  slug: google-tasks-task-lists
- name: Task
  property_count: 17
  slug: google-tasks-task
- name: Tasks
  property_count: 4
  slug: google-tasks-tasks
- name: Google Task
  property_count: 15
  slug: tasks
jsonld:
- class_count: 8
  name: Google Tasks Context
  property_count: 27
  slug: google-tasks-context
- class_count: 9
  name: Tasks Context
  property_count: 4
  slug: tasks
layout: provider
modified: '2026-11-11'
name: Google Tasks
nav: Providers
network: true
overview: 'Google Tasks is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Tasks Tasklists API and Tasks Tasks API. Tagged areas include Google, Productivity, Task Management, Task, and To-Do.


  The Google Tasks catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Tasks'' developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, support, and 36 more developer resources.'
plans:
- name: Google Tasks Plans Pricing
  plan_count: 0
  slug: google-tasks-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Google Tasks Rate Limits
  slug: google-tasks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Tasks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: google-tasks-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Google Tasks API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: google-tasks-rules
scopes:
- name: Google Tasks Scopes
  scope_count: 2
  slug: google-tasks-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 85.6
    developer_ergonomics: 68.7
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-tasks/google-tasks-2026-06-20T182240.png
security:
- kind: authentication
  name: Google Tasks Authentication
  slug: google-tasks-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Tasks Domain Security
  slug: google-tasks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Tasks Vulnerability Disclosure
  slug: google-tasks-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-tasks-manage-tasklists
  slug: google-tasks-manage-tasklists
  url: https://artifacts.apis.io/google-tasks/skills/google-tasks-manage-tasklists.md
- name: google-tasks-manage-tasks
  slug: google-tasks-manage-tasks
  url: https://artifacts.apis.io/google-tasks/skills/google-tasks-manage-tasks.md
slug: google-tasks
tags:
- Google
- Productivity
- Task Management
- Task
- To-Do
- Workspace
website: https://www.google.com/
---
