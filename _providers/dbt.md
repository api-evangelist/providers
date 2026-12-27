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
  band: agent-aware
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
    error_semantics: false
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
    pagination_ratio: na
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
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: dbt Agentic Access
  operation_count: 17
  slug: dbt-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 3
apis:
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Accounts API from dbt — 1 operation(s) for accounts.
  name: dbt Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which accounts exist in my dbt Cloud organization?
  phrasing_ops: 1
  slug: dbt-accounts-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Environments API from dbt — 1 operation(s) for environments.
  name: dbt Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in an account
    question: What environments exist in my dbt Cloud account?
  phrasing_ops: 1
  slug: dbt-environments-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Jobs API from dbt — 1 operation(s) for jobs.
  name: dbt Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List scheduled jobs in an account
    question: Which scheduled jobs exist in my dbt Cloud account?
  - id: createJob
    intent: Create a scheduled job
    question: How do I schedule a job to run automatically?
  phrasing_ops: 2
  slug: dbt-jobs-api
- baseURL: https://semantic-layer.cloud.getdbt.com/api/graphql
  baseurl_source: contract
  description: The Metrics API from dbt — 1 operation(s) for metrics.
  name: dbt Metrics API
  phrasing_intents:
  - id: executeSemanticQuery
    intent: Run a Semantic Layer GraphQL query
    question: How do I run a MetricFlow query against the semantic layer?
  phrasing_ops: 1
  slug: dbt-metrics-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Projects API from dbt — 2 operation(s) for projects.
  name: dbt Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in an account
    question: Which dbt Cloud projects exist in my account?
  - id: getProject
    intent: Get a project
    question: What are the details of one project in my account?
  phrasing_ops: 2
  slug: dbt-projects-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Runs API from dbt — 4 operation(s) for runs.
  name: dbt Runs API
  phrasing_intents:
  - id: triggerJobRun
    intent: Trigger a job run
    question: How do I kick off a job run in dbt Cloud?
  - id: listRuns
    intent: List runs in an account
    question: Which runs have happened in my account?
  - id: getRun
    intent: Get a run
    question: What happened in a specific run?
  - id: listRunArtifacts
    intent: List artifacts from a run
    question: What artifacts came out of a run?
  phrasing_ops: 4
  slug: dbt-runs-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The FastAPI API from dbt — 1 operation(s) for fastapi.
  name: dbt Fast API
  phrasing_intents:
  - id: root__get
    intent: Check the Fast API health
    question: Is the Fast API up and responding?
  phrasing_ops: 1
  slug: dbt-fastapi-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Private API from dbt — 1 operation(s) for private.
  name: dbt Private API
  phrasing_intents:
  - id: handle_http_get_private_graphql_get
    intent: Run a private GraphQL query
    question: How do I run a private GraphQL query against the dbt Cloud API?
  - id: handle_http_post_private_graphql_post
    intent: Run a private GraphQL mutation
    question: How do I run a private GraphQL mutation?
  phrasing_ops: 2
  slug: dbt-private-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Ready API from dbt — 1 operation(s) for ready.
  name: dbt Ready API
  phrasing_intents:
  - id: ready____ready_get
    intent: Check the server is up
    question: Is the server up?
  phrasing_ops: 1
  slug: dbt-ready-api
- baseURL: https://cloud.getdbt.com/api/v3
  baseurl_source: declared
  description: The Graph QL API from dbt — 1 operation(s) for graph ql.
  name: dbt Graph QL API
  phrasing_intents:
  - id: handle_http_get_graphql_get
    intent: Run a GraphQL query over GET
    question: Can I send a dbt Cloud GraphQL query as a GET request?
  - id: handle_http_post_graphql_post
    intent: Run a GraphQL query over POST
    question: How do I send a GraphQL query to dbt Cloud with a POST body?
  phrasing_ops: 2
  slug: dbt-graph-ql-api
arazzos:
- description: Walk from the first account to its projects to its jobs to build a hierarchy snapshot.
  name: dbt Cloud Account, Project and Job Inventory
  slug: dbt-account-project-job-inventory-workflow
- description: Resolve account, project and environment, create a job, and trigger its first run.
  name: dbt Cloud Bootstrap From Account to First Run
  slug: dbt-bootstrap-account-and-run-workflow
- description: Create a new job in a project environment, then immediately trigger a run of it.
  name: dbt Cloud Create Job and Run It
  slug: dbt-create-job-and-run-workflow
- description: Create a job, trigger it, poll the run to success (status 10), and list artifacts.
  name: dbt Cloud Create, Run, Poll and Collect Artifacts
  slug: dbt-create-run-poll-artifacts-workflow
- description: Pick an environment, create a job in it, and trigger the job's first run.
  name: dbt Cloud Environment-Scoped Job Run
  slug: dbt-environment-job-run-workflow
- description: List jobs in an account, fetch the job's configuration, then trigger a run of it.
  name: dbt Cloud Find Job and Trigger Run
  slug: dbt-find-job-and-run-workflow
- description: List runs, read the most recent run, and fetch its artifacts when it succeeded.
  name: dbt Cloud Job Run History and Latest Artifacts
  slug: dbt-job-run-history-workflow
- description: Resolve a project and one of its environments, then create a job bound to both.
  name: dbt Cloud Provision a Job in a Project Environment
  slug: dbt-provision-job-in-environment-workflow
- description: Inspect the most recent run, and if it failed, re-trigger its job.
  name: dbt Cloud Re-run the Latest Failed Run
  slug: dbt-rerun-latest-failed-run-workflow
- description: Read a run, branch on whether it succeeded, and list its artifacts only on success.
  name: dbt Cloud Get Run and Fetch Its Artifacts
  slug: dbt-run-and-fetch-artifacts-workflow
- description: Confirm a run succeeded, then query the Discovery API for the models it produced.
  name: dbt Cloud Run Completion to Metadata Discovery
  slug: dbt-run-metadata-discovery-workflow
- description: Confirm a run succeeded, then query the Semantic Layer API for available metrics.
  name: dbt Cloud Run Completion to Semantic Layer Metrics
  slug: dbt-run-to-semantic-metrics-workflow
- description: Trigger a dbt Cloud job run, poll the run until it succeeds, then list its artifacts.
  name: dbt Cloud Trigger Run and Poll to Completion
  slug: dbt-trigger-run-and-poll-workflow
artifact_total: 50
collections:
- collection_type: postman
  name: dbt Cloud Administrative API
  slug: postman-dbt-cloud-administrative-api
- collection_type: postman
  name: dbt Cloud Discovery API
  slug: postman-dbt-cloud-discovery-api
- collection_type: postman
  name: dbt Cloud Semantic Layer API
  slug: postman-dbt-cloud-semantic-layer-api
- collection_type: open
  name: dbt Cloud Administrative Accounts API
  slug: open-dbt-accounts-api
- collection_type: open
  name: dbt Cloud Administrative API
  slug: open-dbt-cloud-administrative-api
- collection_type: open
  name: dbt Cloud Discovery API
  slug: open-dbt-cloud-discovery-api
- collection_type: open
  name: dbt Cloud Semantic Layer API
  slug: open-dbt-cloud-semantic-layer-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Environments API
  slug: open-dbt-environments-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Jobs API
  slug: open-dbt-jobs-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Metadata API
  slug: open-dbt-metadata-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Metrics API
  slug: open-dbt-metrics-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Projects API
  slug: open-dbt-projects-api
- collection_type: open
  name: dbt Cloud Administrative Accounts Runs API
  slug: open-dbt-runs-api
common:
- group: commercial
  href: https://artifacts.apis.io/dbt/plans/dbt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dbt/rate-limits/dbt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dbt/finops/dbt-finops.yml
  title: ''
  type: FinOps
  url: finops/dbt-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://docs.getdbt.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://docs.getdbt.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/dbt/capabilities/dbt-capability-edges.yml
  title: dbt Business Capability Map
  type: CapabilityMap
  url: capabilities/dbt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dbt/agentic-access/dbt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dbt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dbt/security/dbt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dbt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dbt/security/dbt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dbt/authentication/dbt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dbt-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dbt/overview
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-account-project-job-inventory-workflow.yml
  title: dbt Cloud Account, Project and Job Inventory
  type: Arazzo
  url: arazzo/dbt-account-project-job-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-bootstrap-account-and-run-workflow.yml
  title: dbt Cloud Bootstrap From Account to First Run
  type: Arazzo
  url: arazzo/dbt-bootstrap-account-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-create-job-and-run-workflow.yml
  title: dbt Cloud Create Job and Run It
  type: Arazzo
  url: arazzo/dbt-create-job-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-create-run-poll-artifacts-workflow.yml
  title: dbt Cloud Create, Run, Poll and Collect Artifacts
  type: Arazzo
  url: arazzo/dbt-create-run-poll-artifacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-environment-job-run-workflow.yml
  title: dbt Cloud Environment-Scoped Job Run
  type: Arazzo
  url: arazzo/dbt-environment-job-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-find-job-and-run-workflow.yml
  title: dbt Cloud Find Job and Trigger Run
  type: Arazzo
  url: arazzo/dbt-find-job-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-job-run-history-workflow.yml
  title: dbt Cloud Job Run History and Latest Artifacts
  type: Arazzo
  url: arazzo/dbt-job-run-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-provision-job-in-environment-workflow.yml
  title: dbt Cloud Provision a Job in a Project Environment
  type: Arazzo
  url: arazzo/dbt-provision-job-in-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-rerun-latest-failed-run-workflow.yml
  title: dbt Cloud Re-run the Latest Failed Run
  type: Arazzo
  url: arazzo/dbt-rerun-latest-failed-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-run-and-fetch-artifacts-workflow.yml
  title: dbt Cloud Get Run and Fetch Its Artifacts
  type: Arazzo
  url: arazzo/dbt-run-and-fetch-artifacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-run-to-semantic-metrics-workflow.yml
  title: dbt Cloud Run Completion to Semantic Layer Metrics
  type: Arazzo
  url: arazzo/dbt-run-to-semantic-metrics-workflow.yml
- group: design
  href: https://artifacts.apis.io/dbt/arazzo/dbt-trigger-run-and-poll-workflow.yml
  title: dbt Cloud Trigger Run and Poll to Completion
  type: Arazzo
  url: arazzo/dbt-trigger-run-and-poll-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dbtlabs
- group: company
  title: ''
  type: Website
  url: https://www.getdbt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getdbt.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.getdbt.com/docs/dbt-cloud-apis/overview
- group: auth
  title: ''
  type: Authentication
  url: https://docs.getdbt.com/docs/dbt-cloud-apis/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getdbt.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dbt-labs/dbt-core
- group: build
  title: ''
  type: SDKs
  url: https://docs.getdbt.com/docs/dbt-cloud-apis/sl-python
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdbt.com/cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdbt.com/cloud/privacy-policy
- group: design
  href: https://artifacts.apis.io/dbt/json-ld/dbt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dbt-context.jsonld
- group: design
  href: https://artifacts.apis.io/dbt/vocabulary/dbt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbt-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.getdbt.com/partners
- group: commercial
  href: https://artifacts.apis.io/dbt/terms/dbt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dbt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dbt/compliance/dbt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dbt-compliance.yml
- group: other
  href: https://artifacts.apis.io/dbt/eligibility/dbt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dbt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dbt/ai-preferences/dbt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dbt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dbt/data-license/dbt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dbt-data-license.yml
created: '2025-01-08'
description: dbt Labs operates dbt Cloud, the managed platform for the open-source dbt (data build tool) used to transform data inside cloud warehouses. dbt Cloud exposes a set of APIs for managing accounts, projects, jobs, and runs programmatically (Administrative API), inspecting project metadata (Discovery API), and querying governed metrics (Semantic Layer API).
finops:
- has_sources: true
  method: derived
  name: dbt Finops
  primary_unit: user
  service_category: ''
  slug: dbt-finops
  template: false
graphqls:
- description: Every time dbt Cloud runs a project, it generates and stores information about the project. The Discovery API exposes that metadata including details about models, sources, exposures, and execution re
  name: dbt GraphQL API
  slug: dbt-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dbt.png
json_schemas:
- name: dbt Cloud Job
  property_count: 12
  slug: dbt-job
- name: dbt Cloud Run
  property_count: 13
  slug: dbt-run
jsonld:
- class_count: 6
  name: Dbt Context
  property_count: 10
  slug: dbt-context
layout: provider
modified: '2026-10-06'
name: dbt
nav: Providers
network: true
overview: 'dbt publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Environments API, Jobs API, and 7 more. Tagged areas include Analytics Engineering, Data, ELT, Metrics, and Project.


  The dbt catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  dbt''s developer surface includes engineering blog, authentication, documentation, developer portal, pricing, GitHub presence, and 35 more developer resources.'
plans:
- name: dbt Plans Pricing
  plan_count: 6
  slug: dbt-plans-pricing
- name: dbt Price Estimates
  plan_count: 0
  slug: dbt-price-estimates
random_paper: 34
rate_limits:
- limit_count: 5
  name: dbt Rate Limits
  slug: dbt-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: dbt — cloud administrative api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dbt-cloud-administrative-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: dbt — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dbt-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.38
  coverage:
    artifact_dirs: 32
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 27.3
    contract_quality: 63.8
    developer_ergonomics: 40.7
    discoverability: 78.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 40.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dbt/dbt-2026-06-20T175739.png
security:
- kind: authentication
  name: dbt Authentication
  slug: dbt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dbt Domain Security
  slug: dbt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: dbt Trust Center
  slug: dbt-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: dbt
tags:
- Analytics Engineering
- Data
- ELT
- Metrics
- Project
- SQL
- Transformation
website: https://www.getdbt.com/
---
