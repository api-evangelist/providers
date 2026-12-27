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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Trigger.dev Agentic Access
  operation_count: 44
  slug: trigger-dev-agentic-access
  summary_line: 44 operations · 26 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: The Trigger.dev Realtime API streams live run state and typed stream data to backend and frontend clients. Backend SDK methods include runs.subscribeToRun, runs.subscribeToRunsWithTag, and runs.subscr
  name: Trigger.dev Realtime API
  slug: trigger-dev-realtime
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Create and retrieve large-scale batch runs.
  name: Trigger.dev Batches API
  phrasing_intents:
  - id: createBatch
    intent: Create a batch of task runs
    question: How do I start a large batch of task runs that I stream in later?
  - id: getBatchById
    intent: Get a batch's status and run count
    question: Has my batch finished processing and how many runs did it have?
  phrasing_ops: 2
  slug: trigger-dev-batches-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: List deployments and promote versions to production.
  name: Trigger.dev Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List deployments in the project
    question: Which deployments exist in my project?
  - id: getDeploymentById
    intent: Get a deployment
    question: How do I see the details of one deployment?
  - id: getLatestDeployment
    intent: Get the most recent deployment
    question: What is the latest deployment for my project?
  - id: promoteDeployment
    intent: Promote a deployment to production
    question: How do I promote a staging deployment to production?
  phrasing_ops: 4
  slug: trigger-dev-deployments-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Create, read, update, delete, and import environment variables per project and environment.
  name: Trigger.dev Environment Variables API
  phrasing_intents:
  - id: listEnvVars
    intent: List environment variables
    question: Which environment variables are set in my project?
  - id: createEnvVar
    intent: Create an environment variable
    question: How do I add a new environment variable to my project?
  - id: importEnvVars
    intent: Import many environment variables at once
    question: Can I load a batch of environment variables in one request?
  - id: getEnvVarByName
    intent: Get an environment variable's value
    question: What is the current value of a specific environment variable?
  - id: updateEnvVar
    intent: Update an environment variable's value
    question: How do I change the value of an existing environment variable?
  - id: deleteEnvVar
    intent: Delete an environment variable
    question: How do I remove an environment variable from my project?
  phrasing_ops: 6
  slug: trigger-dev-environment-variables-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Execute TRQL queries against runs, tasks, and metrics for dashboards and analytics.
  name: Trigger.dev Query API
  phrasing_intents:
  - id: executeQuery
    intent: Run a TRQL query against runs, tasks and metrics
    question: How do I query my workflow runs and tasks with TRQL?
  phrasing_ops: 1
  slug: trigger-dev-query-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Manage task queues including pause, resume, and concurrency overrides.
  name: Trigger.dev Queues API
  phrasing_intents:
  - id: listQueues
    intent: List task queues
    question: What task queues exist in my project?
  - id: getQueueByName
    intent: Get a task queue's depth and concurrency
    question: How many tasks are waiting in a queue right now?
  - id: pauseQueue
    intent: Pause a task queue
    question: How do I stop new runs from starting on a queue?
  - id: resumeQueue
    intent: Resume a paused task queue
    question: How do I restart a queue that was paused?
  - id: overrideQueueConcurrency
    intent: Override a queue's concurrency limit
    question: How do I temporarily raise a queue's concurrency limit?
  - id: resetQueueConcurrency
    intent: Reset a queue's concurrency to default
    question: How do I restore a queue's concurrency to its default value?
  phrasing_ops: 6
  slug: trigger-dev-queues-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: List, retrieve, cancel, replay, reschedule, tag, and inspect run events, results, and traces.
  name: Trigger.dev Runs API
  phrasing_intents:
  - id: listRuns
    intent: List workflow runs
    question: Which workflow runs failed or are still running?
  - id: getRunById
    intent: Get a workflow run
    question: What status, output and cost did a specific run have?
  - id: cancelRun
    intent: Cancel a queued or executing run
    question: How do I stop a run that is still queued or executing?
  - id: replayRun
    intent: Replay a completed run
    question: Can I rerun a completed workflow run with the same payload?
  - id: rescheduleRun
    intent: Reschedule a delayed run
    question: How do I move a delayed run to a later time?
  - id: addTagsToRun
    intent: Tag a workflow run
    question: How do I tag a run so I can filter it later?
  - id: retrieveRunEvents
    intent: Get the events of a run
    question: What happened inside a run, step by step?
  - id: retrieveRunResult
    intent: Get the result of a completed run
    question: What did a completed run return as output?
  phrasing_ops: 10
  slug: trigger-dev-runs-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Create and manage cron schedules with IANA timezone support.
  name: Trigger.dev Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List cron schedules
    question: Which cron schedules are configured in my project?
  - id: createSchedule
    intent: Schedule a recurring task
    question: How do I run a task on a recurring schedule?
  - id: getScheduleById
    intent: Get a schedule's details
    question: When does a specific schedule run next?
  - id: updateSchedule
    intent: Change a schedule's cron or timezone
    question: How do I change when an existing schedule runs?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I permanently remove a schedule?
  - id: activateSchedule
    intent: Reactivate a deactivated schedule
    question: How do I turn a paused schedule back on?
  - id: deactivateSchedule
    intent: Pause a schedule
    question: How do I stop a schedule from running without deleting it?
  - id: getTimezones
    intent: List valid timezone identifiers
    question: Which IANA timezones can I use for schedules?
  phrasing_ops: 8
  slug: trigger-dev-schedules-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Trigger individual or batched task runs.
  name: Trigger.dev Tasks API
  phrasing_intents:
  - id: triggerTask
    intent: Trigger a single task run
    question: How do I kick off a single task run with a payload?
  - id: batchTriggerTask
    intent: Trigger many runs of the same task at once
    question: Can I fire off a batch of task runs in one request?
  phrasing_ops: 2
  slug: trigger-dev-tasks-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: Create, list, retrieve, and complete waitpoint tokens for human-in-the-loop workflows.
  name: Trigger.dev Waitpoints API
  phrasing_intents:
  - id: createWaitpointToken
    intent: Create a waitpoint token
    question: How do I pause a run until a human approves it?
  - id: getWaitpointToken
    intent: Check a waitpoint token
    question: Has a waitpoint token been completed yet?
  - id: completeWaitpointToken
    intent: Complete a waitpoint token
    question: How do I resume a run after a human-in-the-loop step?
  - id: listWaitpointTokens
    intent: List waitpoint tokens
    question: Which waitpoint tokens are still pending?
  - id: completeWaitpointTokenCallback
    intent: Complete a waitpoint by callback
    question: Can an external system complete a waitpoint token without the run calling it?
  phrasing_ops: 5
  slug: trigger-dev-waitpoints-api
- baseURL: https://api.trigger.dev
  baseurl_source: declared
  description: The Events API from Trigger.dev, for events.
  name: Trigger.dev Events API
  slug: trigger-dev-events-api
artifact_total: 58
collections:
- collection_type: postman
  name: Trigger.dev Management Batches API
  slug: postman-trigger-dev-batches-api
- collection_type: postman
  name: Trigger.dev Management Batches Deployments API
  slug: postman-trigger-dev-deployments-api
- collection_type: postman
  name: Trigger.dev Management Batches Environment Variables API
  slug: postman-trigger-dev-environment-variables-api
- collection_type: postman
  name: Trigger.dev Management Batches Query API
  slug: postman-trigger-dev-query-api
- collection_type: postman
  name: Trigger.dev Management Batches Queues API
  slug: postman-trigger-dev-queues-api
- collection_type: postman
  name: Trigger.dev Management Batches Runs API
  slug: postman-trigger-dev-runs-api
- collection_type: postman
  name: Trigger.dev Management Batches Schedules API
  slug: postman-trigger-dev-schedules-api
- collection_type: postman
  name: Trigger.dev Management Batches Tasks API
  slug: postman-trigger-dev-tasks-api
- collection_type: postman
  name: Trigger.dev Management Batches Waitpoints API
  slug: postman-trigger-dev-waitpoints-api
- collection_type: open
  name: Trigger.dev Management Batches API
  slug: open-trigger-dev-batches-api
- collection_type: open
  name: Trigger.dev Management Batches Deployments API
  slug: open-trigger-dev-deployments-api
- collection_type: open
  name: Trigger.dev Management Batches Environment Variables API
  slug: open-trigger-dev-environment-variables-api
- collection_type: open
  name: Trigger.dev Management API
  slug: open-trigger-dev-management
- collection_type: open
  name: Trigger.dev Management Batches Query API
  slug: open-trigger-dev-query-api
- collection_type: open
  name: Trigger.dev Management Batches Queues API
  slug: open-trigger-dev-queues-api
- collection_type: open
  name: Trigger.dev Management Batches Runs API
  slug: open-trigger-dev-runs-api
- collection_type: open
  name: Trigger.dev Management Batches Schedules API
  slug: open-trigger-dev-schedules-api
- collection_type: open
  name: Trigger.dev Management Batches Tasks API
  slug: open-trigger-dev-tasks-api
- collection_type: open
  name: Trigger.dev Management Batches Waitpoints API
  slug: open-trigger-dev-waitpoints-api
common:
- group: design
  href: https://artifacts.apis.io/trigger-dev/rules/trigger-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/trigger-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/rules/trigger-dev-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trigger-dev-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/trigger-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/data-model/trigger-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trigger-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trigger-dev/changelog/trigger-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trigger-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/conventions/trigger-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trigger-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/conventions/trigger-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trigger-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trigger.dev/security
- group: design
  href: https://artifacts.apis.io/trigger-dev/lifecycle/trigger-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trigger-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/errors/trigger-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trigger-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/conformance/trigger-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trigger-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/trigger-dev/overlays/trigger-dev-batches-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trigger-dev-batches-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trigger-dev/llms/trigger-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trigger-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/trigger-dev/a2a/trigger-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trigger-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/trigger-dev/well-known/trigger-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trigger-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/trigger-dev/well-known/trigger-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trigger-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/trigger-dev/hosts/trigger-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trigger-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/trigger-dev/vendors/trigger-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trigger-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/trigger-dev/packages/trigger-dev-packages.yml
  title: ''
  type: Packages
  url: packages/trigger-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://trigger.dev/product/webhooks
- group: auth
  title: ''
  type: Security
  url: https://trigger.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.trigger.dev/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trigger.dev/legal/privacy
- group: auth
  href: https://artifacts.apis.io/trigger-dev/security/trigger-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trigger-dev-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/trigger-dev/plans/trigger-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trigger-dev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trigger-dev/capabilities/trigger-dev-capability-edges.yml
  title: Trigger.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/trigger-dev-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/triggerdev/overview
- group: agent
  href: https://artifacts.apis.io/trigger-dev/agentic-access/trigger-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trigger-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trigger-dev/security/trigger-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trigger-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trigger-dev/security/trigger-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trigger-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trigger-dev/authentication/trigger-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trigger-dev-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triggerdotdev
- group: company
  title: ''
  type: Website
  url: https://trigger.dev
- group: docs
  title: ''
  type: Documentation
  url: https://trigger.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://trigger.dev/docs/introduction
- group: build
  title: ''
  type: GitHub
  url: https://github.com/triggerdotdev
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@trigger.dev/sdk
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/trigger.dev
- group: start
  title: ''
  type: Signup
  url: https://cloud.trigger.dev/login
- group: commercial
  title: ''
  type: Pricing
  url: https://trigger.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/trigger-dev/plans/trigger-dev-plans-pricing.yml
  title: ''
  type: PricingPlans
  url: plans/trigger-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trigger-dev/rate-limits/trigger-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trigger-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trigger-dev/finops/trigger-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/trigger-dev-finops.yml
- group: other
  title: ''
  type: Limits
  url: https://trigger.dev/docs/limits
- group: company
  title: ''
  type: Blog
  url: https://trigger.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://trigger.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trigger.dev
- group: other
  title: ''
  type: SelfHosting
  url: https://github.com/triggerdotdev/docker
- group: design
  href: https://artifacts.apis.io/trigger-dev/vocabulary/trigger-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trigger-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trigger-dev/json-ld/trigger-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trigger-dev-context.jsonld
- group: other
  href: https://artifacts.apis.io/trigger-dev/compliance/trigger-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trigger-dev-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/triggerdotdev/agentcrumbs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/triggerdotdev/staff-engineering-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/triggerdotdev/trigger.dev-20260804
created: '2026-03-27'
description: Trigger.dev is an open source platform for building and deploying fully-managed AI agents and background workflows in TypeScript. It provides durable task execution without timeout constraints, automatic retries, scheduled cron tasks, queues with concurrency controls, real-time observability, React hooks for streaming run status, human-in-the-loop waitpoints, batch triggering, and a comprehensive Management API. Cloud-hosted at cloud.trigger.dev and self-hostable via Docker or Fly.io.
examples:
- key_count: 2
  name: Trigger.dev Create Schedule Example
  slug: trigger-dev-create-schedule-example
- key_count: 2
  name: Trigger.dev Create Waitpoint Example
  slug: trigger-dev-create-waitpoint-example
- key_count: 2
  name: Trigger.dev Execute Query Example
  slug: trigger-dev-execute-query-example
- key_count: 2
  name: Trigger.dev List Runs Example
  slug: trigger-dev-list-runs-example
- key_count: 2
  name: Trigger.dev Retrieve Run Events Example
  slug: trigger-dev-retrieve-run-events-example
- key_count: 2
  name: Trigger.dev Trigger Task Example
  slug: trigger-dev-trigger-task-example
finops:
- has_sources: true
  method: derived
  name: Trigger.dev Finops
  primary_unit: second (0.25 vcpu, 0.25 gb ram)
  service_category: ''
  slug: trigger-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trigger-dev.png
json_schemas:
- name: Trigger.dev Run
  property_count: 15
  slug: trigger-dev-run
- name: Trigger.dev Schedule
  property_count: 10
  slug: trigger-dev-schedule
- name: Trigger.dev Waitpoint Token
  property_count: 10
  slug: trigger-dev-waitpoint-token
json_structures:
- name: Trigger.dev Run Structure
  property_count: 0
  slug: trigger-dev-run-structure
jsonld:
- class_count: 10
  name: Trigger Dev Context
  property_count: 41
  slug: trigger-dev-context
layout: provider
modified: '2026-05-22'
name: Trigger.dev
nav: Providers
network: true
overview: 'Trigger.dev publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Batches API, Deployments API, Environment Variables API, and 8 more. Tagged areas include Workflow Automation, Background Jobs, Durable Execution, TypeScript, and AI Agents.


  The Trigger.dev catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trigger.dev''s developer surface includes changelog, authentication, documentation, getting-started guide, GitHub presence, CLI, signup flow, and 47 more developer resources.'
plans:
- name: Trigger.dev Plans Pricing
  plan_count: 12
  slug: trigger-dev-plans-pricing
- name: Trigger.dev Price Estimates
  plan_count: 0
  slug: trigger-dev-price-estimates
random_paper: 0
rate_limits:
- limit_count: 23
  name: Trigger.dev Rate Limits
  slug: trigger-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trigger.dev — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trigger-dev-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Trigger.dev API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 5
  slug: trigger-dev-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 65.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.83
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 45.5
    contract_quality: 67.2
    developer_ergonomics: 58.6
    discoverability: 80.4
    operational_transparency: 59.5
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/trigger-dev/trigger-dev-2026-06-20T195710.png
security:
- kind: authentication
  name: Trigger.dev Authentication
  slug: trigger-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trigger.dev Domain Security
  slug: trigger-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trigger.dev Vulnerability Disclosure
  slug: trigger-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trigger.dev Trust Center
  slug: trigger-dev-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 6
skills:
- name: trigger-dev-activate-schedule
  slug: trigger-dev-activate-schedule
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-activate-schedule.md
- name: trigger-dev-create-and-retrieve-batch
  slug: trigger-dev-create-and-retrieve-batch
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-create-and-retrieve-batch.md
- name: trigger-dev-manage-queues
  slug: trigger-dev-manage-queues
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-manage-queues.md
- name: trigger-dev-run-management
  slug: trigger-dev-run-management
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-run-management.md
- name: run-workflow
  slug: trigger-dev-run-workflow
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-run-workflow.md
- name: trigger-dev-trigger-tasks
  slug: trigger-dev-trigger-tasks
  url: https://artifacts.apis.io/trigger-dev/skills/trigger-dev-trigger-tasks.md
slug: trigger-dev
tags:
- Workflow Automation
- Background Jobs
- Durable Execution
- TypeScript
- AI Agents
- Real-Time
- Open Source
website: https://trigger.dev
---
