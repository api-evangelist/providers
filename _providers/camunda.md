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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: na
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Camunda Agentic Access
  operation_count: 23
  slug: camunda-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Cluster API from Camunda — 1 operation(s) for cluster.
  name: Camunda Cluster API
  phrasing_intents:
  - id: getTopology
    intent: Get the cluster topology
    question: Which nodes are in my Camunda cluster right now?
  phrasing_ops: 1
  slug: camunda-cluster-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Decisions API from Camunda — 2 operation(s) for decisions.
  name: Camunda Decisions API
  phrasing_intents:
  - id: searchDecisionDefinitions
    intent: Search DMN decision definitions
    question: Which decision tables are available to evaluate?
  - id: evaluateDecision
    intent: Evaluate a DMN decision
    question: How do I run a decision table with input variables?
  phrasing_ops: 2
  slug: camunda-decisions-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Deployments API from Camunda — 2 operation(s) for deployments.
  name: Camunda Deployments API
  phrasing_intents:
  - id: createDeployment
    intent: Deploy BPMN, DMN and forms
    question: How do I deploy a BPMN process or DMN decision to Camunda 8?
  - id: searchDeployments
    intent: Search deployments
    question: Which deployments have been made in my tenant?
  phrasing_ops: 2
  slug: camunda-deployments-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Incidents API from Camunda — 2 operation(s) for incidents.
  name: Camunda Incidents API
  phrasing_intents:
  - id: searchIncidents
    intent: Search process engine incidents
    question: Which process engine incidents are still open?
  - id: resolveIncident
    intent: Resolve an incident to retry
    question: How do I retry a failed operation by resolving its incident?
  phrasing_ops: 2
  slug: camunda-incidents-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Jobs API from Camunda — 4 operation(s) for jobs.
  name: Camunda Jobs API
  phrasing_intents:
  - id: activateJobs
    intent: Activate jobs of a type for processing
    question: How do I activate jobs of a certain type so they can be processed?
  - id: completeJob
    intent: Complete a job in a decision engine
    question: How do I finish a decision job and pass it variables?
  - id: failJob
    intent: Fail a job and set retry count
    question: How do I report a job as failed so it retries?
  - id: throwError
    intent: Throw a BPMN error for a job
    question: How do I throw a BPMN error from a job?
  phrasing_ops: 4
  slug: camunda-jobs-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Messages API from Camunda — 1 operation(s) for messages.
  name: Camunda Messages API
  phrasing_intents:
  - id: publishMessage
    intent: Publish a message to correlate with waiting subscriptions
    question: How do I publish a message so waiting process instances can correlate with it?
  phrasing_ops: 1
  slug: camunda-messages-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Process Definitions API from Camunda — 3 operation(s) for process definitions.
  name: Camunda Process Definitions API
  phrasing_intents:
  - id: searchProcessDefinitions
    intent: Search process definitions
    question: Which process definitions match a given filter?
  - id: getProcessDefinition
    intent: Get a process definition by key
    question: How do I look up a process definition by its key?
  - id: getProcessDefinitionXml
    intent: Get a process definition's BPMN XML
    question: Where do I get the BPMN XML of a process definition?
  phrasing_ops: 3
  slug: camunda-process-definitions-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Process Instances API from Camunda — 3 operation(s) for process instances.
  name: Camunda Process Instances API
  phrasing_intents:
  - id: createProcessInstance
    intent: Start a process instance
    question: How do I start a new instance of a process definition?
  - id: searchProcessInstances
    intent: Search process instances
    question: Which process instances are currently running?
  - id: getProcessInstance
    intent: Get a process instance
    question: What is the current state of a process instance?
  - id: cancelProcessInstance
    intent: Cancel a running process instance
    question: How do I stop a process instance that is still running?
  phrasing_ops: 4
  slug: camunda-process-instances-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The Signals API from Camunda — 1 operation(s) for signals.
  name: Camunda Signals API
  phrasing_intents:
  - id: broadcastSignal
    intent: Broadcast a signal to all matching subscriptions
    question: How do I broadcast a signal so every process instance waiting on it resumes?
  phrasing_ops: 1
  slug: camunda-signals-api
- baseURL_template: '{baseUrl}/v2'
  baseurl_source: spec_template
  description: The User Tasks API from Camunda — 3 operation(s) for user tasks.
  name: Camunda User Tasks API
  phrasing_intents:
  - id: searchUserTasks
    intent: Find user tasks
    question: Which user tasks are waiting for me to act on?
  - id: assignUserTask
    intent: Assign a user task
    question: How do I assign a user task to a colleague?
  - id: completeUserTask
    intent: Complete a user task
    question: How do I mark a user task as done?
  phrasing_ops: 3
  slug: camunda-user-tasks-api
artifact_total: 30
collections:
- collection_type: open
  name: Camunda 8 REST API
  slug: open-camunda-8-api
- collection_type: open
  name: Camunda 8 REST Cluster API
  slug: open-camunda-cluster-api
- collection_type: open
  name: Camunda 8 REST Cluster Decisions API
  slug: open-camunda-decisions-api
- collection_type: open
  name: Camunda 8 REST Cluster Deployments API
  slug: open-camunda-deployments-api
- collection_type: open
  name: Camunda 8 REST Cluster Incidents API
  slug: open-camunda-incidents-api
- collection_type: open
  name: Camunda 8 REST Cluster Jobs API
  slug: open-camunda-jobs-api
- collection_type: open
  name: Camunda 8 REST Cluster Messages API
  slug: open-camunda-messages-api
- collection_type: open
  name: Camunda 8 REST Cluster Process Definitions API
  slug: open-camunda-process-definitions-api
- collection_type: open
  name: Camunda 8 REST Cluster Process Instances API
  slug: open-camunda-process-instances-api
- collection_type: open
  name: Camunda 8 REST Cluster Signals API
  slug: open-camunda-signals-api
- collection_type: open
  name: Camunda 8 REST Cluster User Tasks API
  slug: open-camunda-user-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/camunda/plans/camunda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camunda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/camunda/rate-limits/camunda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/camunda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/camunda/finops/camunda-finops.yml
  title: ''
  type: FinOps
  url: finops/camunda-finops.yml
- group: other
  href: https://artifacts.apis.io/camunda/capabilities/camunda-capability-edges.yml
  title: Camunda Business Capability Map
  type: CapabilityMap
  url: capabilities/camunda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/camunda/agentic-access/camunda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/camunda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/camunda/security/camunda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/camunda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/camunda/security/camunda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/camunda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/camunda/security/camunda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camunda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/camunda/authentication/camunda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camunda-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/camunda
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/camunda
- group: company
  title: ''
  type: Website
  url: https://camunda.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.camunda.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.camunda.io/docs/apis-tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.camunda.io/docs/guides/
- group: company
  title: ''
  type: Blog
  url: https://camunda.com/blog/
- group: operate
  title: ''
  type: Community
  url: https://forum.camunda.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://camunda.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://camunda.com/legal/terms/
- group: build
  title: ''
  type: Integrations
  url: https://camunda.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.camunda.io/llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/camunda/camunda/blob/bb9c4b0c35d450622e77f151a814bf3c1c6a27e8/zeebe/gateway-protocol/.spectral.yaml
- group: other
  href: https://artifacts.apis.io/camunda/privacy/camunda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camunda-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/camunda/terms/camunda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/camunda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/camunda/compliance/camunda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/camunda-compliance.yml
- group: other
  href: https://artifacts.apis.io/camunda/eligibility/camunda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/camunda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/camunda/data-license/camunda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/camunda-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/camunda/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/camunda/c8ctl
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/camunda/spm-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/camunda/camunda-7-to-8-migration-tooling
created: '2026-03-16'
description: Camunda is a process orchestration platform that enables organizations to design, automate, and improve business processes using BPMN (Business Process Model and Notation). Camunda provides a complete solution for workflow automation, decision automation, and process monitoring.
finops:
- has_sources: true
  method: derived
  name: Camunda Finops
  primary_unit: ''
  service_category: ''
  slug: camunda-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/camunda.png
layout: provider
modified: '2026-05-19'
name: Camunda
nav: Providers
network: true
overview: 'Camunda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cluster API, Decisions API, Deployments API, and 7 more. Tagged areas include BPMN, Business Process Management, Process Automation, Workflows, and Workflow Automation.


  The Camunda catalog on APIs.io includes 1 Spectral governance ruleset.


  Camunda''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: Camunda Plans Pricing
  plan_count: 3
  slug: camunda-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Camunda Rate Limits
  slug: camunda-rate-limits
rules:
- authorship: provider
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Camunda — camunda rules
  rule_count: 30
  severity_counts:
    error: 30
    hint: 0
    info: 0
    warn: 3
  slug: camunda-camunda-spectral-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.0
    catalog_earned_first_party: 27.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 45.5
    contract_quality: 52.0
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/camunda/camunda-2026-06-20T173920.png
security:
- kind: authentication
  name: Camunda Authentication
  slug: camunda-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Camunda Domain Security
  slug: camunda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Camunda Vulnerability Disclosure
  slug: camunda-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Camunda Trust Center
  slug: camunda-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: camunda
tags:
- BPMN
- Business Process Management
- Process Automation
- Workflows
- Workflow Automation
website: https://camunda.com/
---
