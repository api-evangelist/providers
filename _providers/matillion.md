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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Matillion Agentic Access
  operation_count: 44
  slug: matillion-agentic-access
  summary_line: 44 operations · 18 acting
api_count: 1
apis:
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Data Productivity Cloud Agents (hybrid runtime).
  name: Matillion DPC Agents API
  phrasing_intents:
  - id: listAgents
    intent: List Data Productivity Cloud Agents
    question: Which Data Productivity Cloud Agents are registered?
  - id: createAgent
    intent: Register a Data Productivity Cloud Agent
    question: How do I register a new agent for Data Productivity Cloud?
  - id: getAgent
    intent: Get a Data Productivity Cloud Agent
    question: What are the details of one Data Productivity Cloud Agent?
  - id: getAgentCredentials
    intent: Get an agent's credentials
    question: Where do I find the credentials for a Data Productivity Cloud Agent?
  phrasing_ops: 4
  slug: matillion-dpc-agents-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Data Productivity Cloud environments (warehouse connection contexts).
  name: Matillion DPC Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in a project
    question: What environments exist in my Data Productivity Cloud project?
  - id: createEnvironment
    intent: Create an environment in a project
    question: How do I add a new environment to a Data Productivity Cloud project?
  phrasing_ops: 2
  slug: matillion-dpc-environments-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Launch, inspect, and cancel Data Productivity Cloud pipeline executions.
  name: Matillion DPC Pipeline Executions API
  phrasing_intents:
  - id: createPipelineExecution
    intent: Launch a pipeline execution
    question: How do I start a pipeline run in a project?
  - id: listPipelineExecutions
    intent: List pipeline executions in a project
    question: Which pipeline executions have run in a project?
  - id: getPipelineExecutionStatus
    intent: Check a pipeline execution's status
    question: Is my pipeline run still running?
  - id: getPipelineExecutionSteps
    intent: List the steps of a pipeline execution
    question: What steps did my pipeline run go through?
  - id: cancelPipelineExecution
    intent: Cancel a running pipeline execution
    question: How do I stop a pipeline run that is still running?
  phrasing_ops: 5
  slug: matillion-dpc-pipeline-executions-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Data Productivity Cloud projects.
  name: Matillion DPC Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Data Productivity Cloud projects
    question: Which Data Productivity Cloud projects exist?
  - id: createProject
    intent: Create a Data Productivity Cloud project
    question: How do I create a new Data Productivity Cloud project?
  - id: deleteProject
    intent: Delete a Data Productivity Cloud project
    question: How do I delete a Data Productivity Cloud project?
  phrasing_ops: 3
  slug: matillion-dpc-projects-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Data Productivity Cloud pipeline schedules.
  name: Matillion DPC Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List a project's schedules
    question: Which pipelines are scheduled to run in my project?
  - id: createSchedule
    intent: Schedule a pipeline to run on a cron
    question: How do I run a pipeline on a recurring schedule?
  - id: getSchedule
    intent: Get a schedule
    question: What cron and pipeline does a specific schedule use?
  - id: updateSchedule
    intent: Change a schedule's cron or pipeline
    question: Can I change the cron of an existing schedule?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I stop a pipeline from running on a schedule?
  phrasing_ops: 5
  slug: matillion-dpc-schedules-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Legacy Matillion ETL groups, projects, and versions.
  name: Matillion ETL Groups & Projects API
  phrasing_intents:
  - id: listEtlGroups
    intent: List ETL groups (legacy)
    question: Which ETL groups exist in my legacy Matillion account?
  - id: importEtlGroup
    intent: Import an ETL group (legacy)
    question: How do I import a legacy ETL group from a file?
  - id: getEtlGroup
    intent: Get an ETL group by name (legacy)
    question: What are the details of one legacy ETL group?
  - id: exportEtlGroup
    intent: Export an ETL group by name (legacy)
    question: How do I download a legacy ETL group as a file?
  - id: listEtlProjects
    intent: List projects in a group (legacy)
    question: Which projects are in a given legacy ETL group?
  - id: getEtlProject
    intent: Get a project by name (legacy)
    question: What are the details of one legacy ETL project?
  - id: exportEtlProject
    intent: Export a project by name (legacy)
    question: How do I download a legacy ETL project as a file?
  - id: deleteEtlProject
    intent: Delete a project by name (legacy)
    question: How do I delete a legacy ETL project?
  phrasing_ops: 14
  slug: matillion-etl-groups-projects-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Legacy Matillion ETL job execution and validation.
  name: Matillion ETL Jobs & Runs API
  phrasing_intents:
  - id: runEtlJob
    intent: Run an ETL job
    question: How do I kick off a transformation job in a specific environment?
  - id: validateEtlJob
    intent: Validate an ETL job
    question: Can I check an ETL job for errors before running it?
  phrasing_ops: 2
  slug: matillion-etl-jobs-runs-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Legacy Matillion ETL schedules.
  name: Matillion ETL Schedules API
  phrasing_intents:
  - id: getEtlSchedule
    intent: Get a legacy ETL schedule by name
    question: How do I look up a legacy ETL schedule by its name?
  - id: exportEtlSchedule
    intent: Export a legacy ETL schedule by name
    question: How do I export a legacy ETL schedule by name?
  - id: importEtlSchedule
    intent: Import a legacy ETL schedule
    question: How do I import a legacy ETL schedule from a file?
  - id: updateEtlSchedule
    intent: Update a legacy ETL schedule by name
    question: How do I change a legacy ETL schedule by name?
  - id: deleteEtlSchedule
    intent: Delete a legacy ETL schedule by name
    question: How do I delete a legacy ETL schedule by name?
  phrasing_ops: 5
  slug: matillion-etl-schedules-api
- baseURL: https://eu1.api.matillion.com/dpc
  baseurl_source: declared
  description: Legacy Matillion ETL task monitoring and control.
  name: Matillion ETL Tasks API
  phrasing_intents:
  - id: listEtlRunningTasks
    intent: List currently running ETL tasks
    question: Which ETL tasks are running right now?
  - id: getEtlTask
    intent: Get an ETL task by id
    question: How do I look up one ETL task by its id?
  - id: cancelEtlTask
    intent: Cancel an ETL task
    question: How do I stop an ETL task that is still running?
  - id: listEtlTaskHistory
    intent: List ETL task history
    question: What ETL tasks have run in the past?
  phrasing_ops: 4
  slug: matillion-etl-tasks-api
artifact_total: 50
collections:
- collection_type: open
  name: Matillion DPC Agents API
  slug: open-matillion-dpc-agents-api
- collection_type: open
  name: Matillion DPC Agents DPC Environments API
  slug: open-matillion-dpc-environments-api
- collection_type: open
  name: Matillion DPC Agents DPC Pipeline Executions API
  slug: open-matillion-dpc-pipeline-executions-api
- collection_type: open
  name: Matillion DPC Agents DPC Projects API
  slug: open-matillion-dpc-projects-api
- collection_type: open
  name: Matillion DPC Agents DPC Schedules API
  slug: open-matillion-dpc-schedules-api
- collection_type: open
  name: Matillion DPC Agents ETL Groups & Projects API
  slug: open-matillion-etl-groups-projects-api
- collection_type: open
  name: Matillion DPC Agents ETL Jobs & Runs API
  slug: open-matillion-etl-jobs-runs-api
- collection_type: open
  name: Matillion DPC Agents ETL Schedules API
  slug: open-matillion-etl-schedules-api
- collection_type: open
  name: Matillion DPC Agents ETL Tasks API
  slug: open-matillion-etl-tasks-api
- collection_type: open
  name: Matillion API
  slug: open-matillion
common:
- group: auth
  href: https://artifacts.apis.io/matillion/well-known/matillion-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matillion-status-security.txt
- group: agent
  href: https://artifacts.apis.io/matillion/well-known/matillion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matillion-well-known.yml
- group: design
  href: https://artifacts.apis.io/matillion/rules/matillion-rules.yml
  title: ''
  type: Spectral
  url: rules/matillion-rules.yml
- group: design
  href: https://artifacts.apis.io/matillion/json-ld/matillion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/matillion-context.jsonld
- group: design
  href: https://artifacts.apis.io/matillion/vocabulary/matillion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/matillion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/matillion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/matillion/data-model/matillion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matillion-data-model.yml
- group: design
  href: https://artifacts.apis.io/matillion/conformance/matillion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matillion-conformance.yml
- group: other
  href: https://artifacts.apis.io/matillion/hosts/matillion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matillion-hosts.yml
- group: other
  href: https://artifacts.apis.io/matillion/vendors/matillion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matillion-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.matillion.com/trust-center
- group: operate
  title: ''
  type: Support
  url: https://support.matillion.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matillion.com/
- group: auth
  title: ''
  type: Security
  url: https://www.matillion.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matillion.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.matillion.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.matillion.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.matillion.com/leadership/tim-oneil
- group: operate
  title: ''
  type: ChangeLog
  url: https://roadmap.matillion.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.matillion.com/data-productivity-cloud/cdc/docs/cdc-getting-started/
- group: agent
  href: https://artifacts.apis.io/matillion/agentic-access/matillion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matillion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/matillion/security/matillion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matillion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/matillion/authentication/matillion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matillion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/matillion/scopes/matillion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/matillion-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matillion
- group: company
  title: ''
  type: Website
  url: https://www.matillion.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.matillion.com
- group: commercial
  href: https://artifacts.apis.io/matillion/plans/matillion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matillion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/matillion/rate-limits/matillion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matillion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matillion/finops/matillion-finops.yml
  title: ''
  type: FinOps
  url: finops/matillion-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.matillion.com/blog
- group: other
  href: https://artifacts.apis.io/matillion/privacy/matillion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matillion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matillion/compliance/matillion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/matillion-compliance.yml
coverage:
  checked: '2026-10-04'
  detail: Documentation site renders via JavaScript, preventing retrieval of machine-readable specs.
  evidence:
  - status: 200
    url: https://docs.matillion.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-01'
description: Matillion is a data integration and transformation (ETL/ELT) company whose Data Productivity Cloud (DPC) lets teams build, orchestrate, and schedule data pipelines against cloud data warehouses. The DPC API is an OAuth2-secured REST control plane for projects, environments, pipeline executions, schedules, and Agents, while the legacy instance-hosted Matillion ETL API exposes groups, projects, versions, jobs, tasks, and schedules over HTTP Basic auth.
finops:
- has_sources: true
  method: derived
  name: Matillion Finops
  primary_unit: ''
  service_category: ''
  slug: matillion-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matillion.png
json_schemas:
- name: AgentCreate
  property_count: 1
  slug: matillion-agent-create
- name: AgentCredentials
  property_count: 2
  slug: matillion-agent-credentials
- name: AgentList
  property_count: 1
  slug: matillion-agent-list
- name: Agent
  property_count: 3
  slug: matillion-agent
- name: EnvironmentCreate
  property_count: 2
  slug: matillion-environment-create
- name: EnvironmentList
  property_count: 1
  slug: matillion-environment-list
- name: Environment
  property_count: 3
  slug: matillion-environment
- name: EtlJobRunRequest
  property_count: 2
  slug: matillion-etl-job-run-request
- name: EtlJobRunResponse
  property_count: 2
  slug: matillion-etl-job-run-response
- name: PipelineExecutionList
  property_count: 1
  slug: matillion-pipeline-execution-list
- name: PipelineExecutionRequest
  property_count: 3
  slug: matillion-pipeline-execution-request
- name: PipelineExecution
  property_count: 3
  slug: matillion-pipeline-execution
- name: PipelineExecutionStatus
  property_count: 2
  slug: matillion-pipeline-execution-status
- name: PipelineExecutionSteps
  property_count: 1
  slug: matillion-pipeline-execution-steps
- name: ProjectCreate
  property_count: 2
  slug: matillion-project-create
- name: ProjectList
  property_count: 1
  slug: matillion-project-list
- name: Project
  property_count: 3
  slug: matillion-project
- name: ScheduleCreate
  property_count: 5
  slug: matillion-schedule-create
- name: ScheduleList
  property_count: 1
  slug: matillion-schedule-list
- name: Schedule
  property_count: 6
  slug: matillion-schedule
jsonld:
- class_count: 20
  name: Matillion Context
  property_count: 18
  slug: matillion-context
layout: provider
modified: '2026-07-01'
name: Matillion
nav: Providers
network: true
overview: 'Matillion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including DPC Agents API, DPC Environments API, DPC Pipeline Executions API, and 6 more. Tagged areas include Data Integration, ETL, ELT, Data Pipeline, and Cloud Data Warehouse.


  The Matillion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Matillion''s developer surface includes support, pricing, changelog, getting-started guide, authentication, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Matillion Plans Pricing
  plan_count: 3
  slug: matillion-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Matillion Rate Limits
  slug: matillion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Matillion API Rules
  rule_count: 13
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 0
  slug: matillion-rules
scopes:
- name: Matillion Scopes
  scope_count: 1
  slug: matillion-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.0
    catalog_earned_first_party: 12.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 19.7
    contract_quality: 57.7
    developer_ergonomics: 41.3
    discoverability: 80.4
    operational_transparency: 50.0
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/matillion/matillion-2026-07-25T230414.png
security:
- kind: authentication
  name: Matillion Authentication
  slug: matillion-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Matillion Domain Security
  slug: matillion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: matillion-launch-pipeline-execution
  slug: matillion-launch-pipeline-execution
  url: https://artifacts.apis.io/matillion/skills/matillion-launch-pipeline-execution.md
- name: matillion-run-etl-job
  slug: matillion-run-etl-job
  url: https://artifacts.apis.io/matillion/skills/matillion-run-etl-job.md
slug: matillion
tags:
- Data Integration
- ETL
- ELT
- Data Pipeline
- Cloud Data Warehouse
website: https://www.matillion.com
---
