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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Discussion entries on projects, tasks, and goals.
  name: Coordinate Comments API
  phrasing_intents:
  - id: listProjectDiscussionEntries
    intent: List a project's discussion entries
    question: What comments have been posted on a project's discussion page?
  - id: listTaskDiscussionEntries
    intent: List comments on a task
    question: How do I see the discussion on a specific task?
  - id: createTaskDiscussionEntry
    intent: Comment on a task
    question: How do I post a comment on a task?
  - id: listGoalDiscussionEntries
    intent: List comments on a goal
    question: What comments have been posted on a goal?
  - id: listProjectComments
    intent: List all comments on a project
    question: Can I see every comment across a project's tasks and goals in one list?
  phrasing_ops: 5
  slug: coordinate-comments-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Cross-entity bulk export firehose.
  name: Coordinate Entity API
  phrasing_intents:
  - id: listEntities
    intent: Export all entities across types
    question: How do I pull every project, task and stakeholder from Coordinate into my data warehouse?
  phrasing_ops: 1
  slug: coordinate-entity-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Project goals / milestones with target dates.
  name: Coordinate Goals API
  phrasing_intents:
  - id: listGoals
    intent: List a project's goals
    question: What goals are set for a project?
  - id: createGoal
    intent: Create a goal for a project
    question: How do I add a new goal to a project?
  - id: getGoal
    intent: Get one goal
    question: What are the details of a single goal?
  - id: updateGoal
    intent: Update a goal
    question: How do I change a goal's title or target date?
  - id: downloadGoalFile
    intent: Download a goal's file
    question: How do I download a file attached to a goal?
  phrasing_ops: 5
  slug: coordinate-goals-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Task groups (internally "Milestone").
  name: Coordinate Groups API
  phrasing_intents:
  - id: listGroups
    intent: List task groups in a project
    question: What task groups are in a project?
  - id: createGroup
    intent: Create a task group
    question: How do I create a task group in a project?
  - id: getGroup
    intent: Get one task group
    question: What is the title and target date of a task group?
  - id: updateGroup
    intent: Update a task group
    question: How do I rename a task group?
  phrasing_ops: 4
  slug: coordinate-groups-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Customer organizations linking projects and stakeholders.
  name: Coordinate Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations exist in my Coordinate account?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization for a client?
  - id: getOrganization
    intent: Get an organization
    question: What details are stored for one organization?
  - id: listOrganizationStakeholders
    intent: List stakeholders linked to an organization
    question: Who are the stakeholders linked to an organization?
  - id: addOrganizationStakeholder
    intent: Add a stakeholder to an organization
    question: How do I add a stakeholder to an organization?
  - id: removeOrganizationStakeholder
    intent: Remove a stakeholder from an organization
    question: How do I remove a stakeholder from an organization?
  - id: listOrganizationProjects
    intent: List projects linked to an organization
    question: Which projects are linked to an organization?
  - id: linkOrganizationProject
    intent: Link an existing project to an organization
    question: How do I attach an existing project to an organization?
  phrasing_ops: 9
  slug: coordinate-organizations-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Read-only progress reports on a project.
  name: Coordinate Progress Reports API
  phrasing_intents:
  - id: listProgressReports
    intent: List a project's progress reports
    question: What progress reports have been filed on a project?
  - id: getProgressReport
    intent: Get one progress report
    question: How do I read a single progress report?
  phrasing_ops: 2
  slug: coordinate-progress-reports-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Rich-text pages attached to a project.
  name: Coordinate Project Pages API
  phrasing_intents:
  - id: listProjectPages
    intent: List a project's page names
    question: What pages exist in a project?
  - id: getProjectPage
    intent: Get a project page
    question: How do I read the content of one page in a project?
  - id: upsertProjectPage
    intent: Create or overwrite a project page
    question: How do I create a new page in a project?
  phrasing_ops: 3
  slug: coordinate-project-pages-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Client projects (internally "Customer").
  name: Coordinate Projects API
  slug: coordinate-projects-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Client-side collaborators on a project.
  name: Coordinate Stakeholders API
  phrasing_intents:
  - id: listStakeholders
    intent: List stakeholders on a project
    question: Who are the stakeholders on a project?
  - id: inviteStakeholder
    intent: Invite a stakeholder to a project
    question: How do I invite a new person to a project?
  - id: getStakeholder
    intent: Get one stakeholder on a project
    question: What role and title does a specific stakeholder hold?
  phrasing_ops: 3
  slug: coordinate-stakeholders-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Per-vendor JSON scratch storage.
  name: Coordinate Storage API
  phrasing_intents:
  - id: getJsonStorage
    intent: Read the per-vendor JSON scratch blob
    question: What is stored in my vendor's JSON scratch blob?
  - id: setJsonStorage
    intent: Overwrite the per-vendor JSON scratch blob
    question: How do I save a JSON blob for my vendor?
  phrasing_ops: 2
  slug: coordinate-storage-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Tasks within a project.
  name: Coordinate Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks in a project
    question: What tasks are in my project?
  - id: createTask
    intent: Create a task in a project
    question: How do I add a new task to a project?
  - id: getTask
    intent: Get one task in a project
    question: What are the details of a specific task?
  - id: updateTask
    intent: Update a task in a project
    question: How do I change a task's status or description?
  - id: getTasksByExternalId
    intent: Find tasks by external object ID
    question: Can I look up tasks that were imported from another system?
  - id: attachTaskFiles
    intent: Attach files to a task
    question: How do I attach files to a task?
  - id: downloadTaskFile
    intent: Download a file attached to a task
    question: How do I download an attachment from a task?
  phrasing_ops: 7
  slug: coordinate-tasks-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Vendor users.
  name: Coordinate Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the vendor
    question: Which users exist in my vendor account?
  phrasing_ops: 1
  slug: coordinate-users-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Webhook subscription management.
  name: Coordinate Webhooks API
  phrasing_intents:
  - id: subscribeWebhook
    intent: Subscribe an HTTPS endpoint to events
    question: How do I get create and update events sent to my own HTTPS endpoint?
  - id: unsubscribeWebhook
    intent: Unsubscribe a webhook endpoint
    question: How do I stop events being sent to an endpoint I no longer use?
  phrasing_ops: 2
  slug: coordinate-webhooks-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: The Coordinate REST API API from Coordinate — 0 operation(s) for coordinate rest api.
  name: Coordinate REST API
  slug: coordinate-coordinate-rest-api-api
artifact_total: 35
asyncapis:
- description: ''
  name: Coordinate Webhooks
  slug: coordinate-webhooks
collections:
- collection_type: open
  name: Coordinate REST Comments API
  slug: open-coordinate-comments-api
- collection_type: open
  name: Coordinate REST Comments Entity API
  slug: open-coordinate-entity-api
- collection_type: open
  name: Coordinate REST Comments Goals API
  slug: open-coordinate-goals-api
- collection_type: open
  name: Coordinate REST Comments Groups API
  slug: open-coordinate-groups-api
- collection_type: open
  name: Coordinate REST Comments Organizations API
  slug: open-coordinate-organizations-api
- collection_type: open
  name: Coordinate REST Comments Progress Reports API
  slug: open-coordinate-progress-reports-api
- collection_type: open
  name: Coordinate REST Comments Project Pages API
  slug: open-coordinate-project-pages-api
- collection_type: open
  name: Coordinate REST Comments Projects API
  slug: open-coordinate-projects-api
- collection_type: open
  name: Coordinate REST Comments Stakeholders API
  slug: open-coordinate-stakeholders-api
- collection_type: open
  name: Coordinate REST Comments Storage API
  slug: open-coordinate-storage-api
- collection_type: open
  name: Coordinate REST Comments Tasks API
  slug: open-coordinate-tasks-api
- collection_type: open
  name: Coordinate REST Comments Users API
  slug: open-coordinate-users-api
- collection_type: open
  name: Coordinate REST Comments Webhooks API
  slug: open-coordinate-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/coordinate/plans/coordinate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coordinate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coordinate/capabilities/coordinate-capability-edges.yml
  title: Coordinate Business Capability Map
  type: CapabilityMap
  url: capabilities/coordinate-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://coordinatehq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.coordinatehq.com/static/API_Documentation.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.coordinatehq.com/library/integrating-with-coordinate
- group: docs
  title: ''
  type: APIReference
  url: https://app.coordinatehq.com/static/API_Documentation.html
- group: operate
  title: ''
  type: Support
  url: https://coordinatehqhelp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.coordinatehq.com/library
- group: commercial
  title: ''
  type: Pricing
  url: https://coordinatehq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.coordinatehq.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.coordinatehq.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coordinatehq.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coordinatehq.com/legal/privacy-policy
- group: docs
  href: https://artifacts.apis.io/coordinate/openapi/_original/coordinate-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/coordinate-openapi.yml
- group: auth
  href: https://artifacts.apis.io/coordinate/authentication/coordinate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coordinate-authentication.yml
- group: design
  href: https://artifacts.apis.io/coordinate/conventions/coordinate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coordinate-conventions.yml
- group: design
  href: https://artifacts.apis.io/coordinate/errors/coordinate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coordinate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coordinate/lifecycle/coordinate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coordinate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coordinate/data-model/coordinate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coordinate-data-model.yml
- group: design
  href: https://artifacts.apis.io/coordinate/conformance/coordinate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coordinate-conformance.yml
- group: design
  href: https://artifacts.apis.io/coordinate/asyncapi/coordinate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coordinate-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/mcp/coordinate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coordinate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/llms/coordinate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coordinate-llms.txt
- group: other
  href: https://artifacts.apis.io/coordinate/overlays/coordinate-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coordinate-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coordinate/well-known/coordinate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coordinate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coordinate/security/coordinate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coordinate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coordinate/terms/coordinate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coordinate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coordinate/privacy/coordinate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coordinate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coordinate/eligibility/coordinate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coordinate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coordinate/ai-preferences/coordinate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coordinate-ai-preferences.yml
created: '2026-07-17'
description: Coordinate (CoordinateHQ) is a client project-execution platform and branded client portal for client-facing businesses — agencies, professional services, and B2B onboarding teams. It turns repeatable workflows into automated, interactive projects with tasks, task groups, goals, progress reports, forms, eSignatures, time tracking, and in-project chat, while giving each client a simple password-free portal. Coordinate exposes a REST API (base https://app.coordinatehq.com/api/v1) for creating and syncing projects, tasks, groups, stakeholders, goals, comments, and organizations, an /entity export firehose for bulk sync, and a webhook API for real-time create/update events, alongside bi-directional Zapier integrations. This profile was enriched by the API Evangelist pipeline from Coordinate's published API reference.
finops:
- has_sources: true
  method: derived
  name: Coordinate Finops
  primary_unit: internal user
  service_category: ''
  slug: coordinate-finops
  template: false
image: https://cdn.prod.website-files.com/639cbe2ae16424db11366965/68c4925a9be35099761c7e7a_coordinatehq-opengraph-sept-2025.jpg
layout: provider
modified: '2026-09-16'
name: Coordinate
nav: Providers
network: true
overview: 'Coordinate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Comments API, Entity API, Goals API, and 11 more. Tagged areas include Company, Enterprise Saas, Project Management, Client Portal, and Client Onboarding.


  The Coordinate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coordinate''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Coordinate Plans Pricing
  plan_count: 6
  slug: coordinate-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Coordinate API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 5
  slug: coordinate-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 50.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coordinate/coordinate-2026-07-25T210404.png
security:
- kind: authentication
  name: Coordinate Authentication
  slug: coordinate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coordinate Domain Security
  slug: coordinate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Onboard a client project
  slug: coordinate-onboard-client-project
  url: https://artifacts.apis.io/coordinate/skills/coordinate-onboard-client-project.md
- name: Sync activity and track task progress
  slug: coordinate-sync-and-track
  url: https://artifacts.apis.io/coordinate/skills/coordinate-sync-and-track.md
slug: coordinate
tags:
- Company
- Enterprise Saas
- Project Management
- Client Portal
- Client Onboarding
- Professional Services
- Workflow Automation
- Collaboration
- Webhook
website: https://coordinatehq.com/
---
