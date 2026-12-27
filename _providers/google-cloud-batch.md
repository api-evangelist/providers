---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Google Cloud Batch Agentic Access
  operation_count: 14
  slug: google-cloud-batch-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://batch.googleapis.com
  baseurl_source: declared
  description: The Cloud Batch Projects API from Google Cloud Batch — 11 operation(s) for cloud batch projects.
  name: Google Cloud Batch Cloud Batch Projects API
  phrasing_intents:
  - id: batch.projects.locations.list
    intent: List Batch locations
    question: Which regions and zones can I submit Batch jobs to?
  - id: batch.projects.locations.get
    intent: Get a Batch location
    question: What details are available for one Batch location?
  - id: batch.projects.locations.jobs.delete
    intent: Delete a Batch job
    question: How do I delete a Batch job I no longer need?
  - id: batch.projects.locations.jobs.get
    intent: Get a Batch job
    question: How do I see the status of one Batch job?
  - id: batch.projects.locations.jobs.list
    intent: List Batch jobs in a region
    question: Which Batch jobs are running in a particular region?
  - id: batch.projects.locations.jobs.create
    intent: Create a Batch job
    question: How do I submit a new job to Batch?
  - id: batch.projects.locations.jobs.cancel
    intent: Cancel a Batch job
    question: How do I cancel a Batch job that is still running?
  - id: batch.projects.locations.jobs.taskGroups.tasks.list
    intent: List tasks in a job's task group
    question: Which tasks are running in a particular task group of a job?
  phrasing_ops: 14
  slug: google-cloud-batch-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Batch Jobs API
  slug: postman-google-cloud-batch-jobs-api
- collection_type: postman
  name: Google Cloud Batch Jobs Tasks API
  slug: postman-google-cloud-batch-tasks-api
- collection_type: open
  name: Google Cloud Batch API
  slug: open-batch
- collection_type: open
  name: Google Cloud Batch Jobs API
  slug: open-google-cloud-batch-jobs-api
- collection_type: open
  name: Google Cloud Batch Jobs Tasks API
  slug: open-google-cloud-batch-tasks-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/rules/google-cloud-batch-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-batch-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/rules/google-cloud-batch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-batch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/json-ld/google-cloud-batch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-batch-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/vocabulary/google-cloud-batch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-batch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-batch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/data-model/google-cloud-batch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-batch-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-batch/cli/google-cloud-batch-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-batch-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-batch/changelog/google-cloud-batch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-batch-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/conventions/google-cloud-batch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-batch-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/conventions/google-cloud-batch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-batch-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/batch/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/lifecycle/google-cloud-batch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-batch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/errors/google-cloud-batch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-batch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/conformance/google-cloud-batch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-batch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-batch/llms/google-cloud-batch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-batch-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-batch/well-known/google-cloud-batch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-batch-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-batch/well-known/google-cloud-batch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-batch-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-batch/hosts/google-cloud-batch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-batch-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-batch/packages/google-cloud-batch-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-batch-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-batch/packages/google-cloud-batch-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-batch-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-30846822:1794446608501257
- group: commercial
  href: https://artifacts.apis.io/google-cloud-batch/plans/google-cloud-batch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-batch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-batch/rate-limits/google-cloud-batch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-batch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-batch/finops/google-cloud-batch-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-batch-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-batch/capabilities/google-cloud-batch-capability-edges.yml
  title: Google Cloud Batch Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-batch-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-batch/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-batch/agentic-access/google-cloud-batch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-batch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-batch/security/google-cloud-batch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-batch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-batch/security/google-cloud-batch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-batch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-batch/authentication/google-cloud-batch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-batch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-batch/scopes/google-cloud-batch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-batch-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/batch
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/batch/docs/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/batch/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/batch/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/batch/docs/reference/rest
- group: operate
  title: ''
  type: Quotas
  url: https://docs.cloud.google.com/batch/quotas
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/batch/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-batch/json-ld/batch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/batch-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/batch-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-batch/terms/google-cloud-batch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-batch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-batch/privacy/google-cloud-batch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-cloud-batch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-batch/eligibility/google-cloud-batch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-batch-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-batch/data-license/google-cloud-batch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-batch-data-license.yml
created: '2026-03-13'
description: Google Cloud Batch is a fully managed service for scheduling, queuing, and executing batch processing workloads on Google Cloud compute resources. It handles provisioning of resources, job queuing, and execution, enabling large-scale data processing, scientific computing, and HPC workloads without managing infrastructure.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Batch Finops
  primary_unit: ''
  service_category: ''
  slug: google-cloud-batch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-batch.png
json_schemas:
- name: Google Cloud Batch Job
  property_count: 8
  slug: batch-job
- name: CancelJobRequest
  property_count: 1
  slug: google-cloud-batch-cancel-job-request
- name: Job
  property_count: 11
  slug: google-cloud-batch-job
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-batch-list-operations-response
- name: Location
  property_count: 5
  slug: google-cloud-batch-location
- name: Operation
  property_count: 5
  slug: google-cloud-batch-operation
- name: ReportAgentStateResponse
  property_count: 4
  slug: google-cloud-batch-report-agent-state-response
jsonld:
- class_count: 9
  name: Batch Context
  property_count: 4
  slug: batch-context
- class_count: 63
  name: Google Cloud Batch Context
  property_count: 168
  slug: google-cloud-batch-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Batch
nav: Providers
network: true
overview: 'Google Cloud Batch is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Batch Projects API. Tagged areas include Batch Processing, Compute, Google Cloud, HPC, and Job.


  The Google Cloud Batch catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Batch''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 46 more developer resources.'
plans:
- name: Google Cloud Batch Plans Pricing
  plan_count: 1
  slug: google-cloud-batch-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Google Cloud Batch Rate Limits
  slug: google-cloud-batch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Batch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-batch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Batch API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-batch-rules
scopes:
- name: Google Cloud Batch Scopes
  scope_count: 1
  slug: google-cloud-batch-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 74.5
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
    base: 71.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.48
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 80.3
    discoverability: 83.9
    operational_transparency: 78.6
  previous_composite: 74.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-batch/google-cloud-batch-2026-06-20T182044.png
security:
- kind: authentication
  name: Google Cloud Batch Authentication
  slug: google-cloud-batch-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Batch Domain Security
  slug: google-cloud-batch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Batch Vulnerability Disclosure
  slug: google-cloud-batch-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: run-batch-job
  slug: google-cloud-batch-run-job
  url: https://artifacts.apis.io/google-cloud-batch/skills/google-cloud-batch-run-job.md
slug: google-cloud-batch
tags:
- Batch Processing
- Compute
- Google Cloud
- HPC
- Job
website: https://www.google.com/
---
