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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://app.prophecy.io/api
  baseurl_source: declared
  description: The Connections API from Prophecy.io — 2 operation(s) for connections.
  name: Prophecy.io Connections API
  phrasing_intents:
  - id: listConnectionsByFabric
    intent: List connections in a fabric
    question: Which data connections exist in my fabric?
  - id: createConnection
    intent: Add a connection to a fabric
    question: How do I add a new connection to a fabric?
  - id: getConnectionByName
    intent: Get a connection's details
    question: What are the details of a connection by name?
  - id: updateConnection
    intent: Update a connection's properties
    question: How do I change the properties of an existing connection?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I remove a connection from a fabric?
  phrasing_ops: 5
  slug: prophecyio-connections-api
- baseURL: https://app.prophecy.io/api
  baseurl_source: declared
  description: The Fabrics API from Prophecy.io — 2 operation(s) for fabrics.
  name: Prophecy.io Fabrics API
  phrasing_intents:
  - id: createFabric
    intent: Create a fabric
    question: How do I create a new fabric for my team?
  - id: getFabricById
    intent: Get a fabric's details
    question: What warehouse provider and team does a fabric belong to?
  - id: updateFabric
    intent: Rename or redescribe a fabric
    question: Can I rename an existing fabric?
  - id: deleteFabric
    intent: Delete a fabric
    question: How do I delete a fabric?
  phrasing_ops: 4
  slug: prophecyio-fabrics-api
- baseURL: https://app.prophecy.io/api
  baseurl_source: declared
  description: The Pipeline Runs API from Prophecy.io — 3 operation(s) for pipeline runs.
  name: Prophecy.io Pipeline Runs API
  phrasing_intents:
  - id: triggerPipelineRun
    intent: Trigger a pipeline run
    question: How do I kick off a pipeline run on demand instead of waiting for a schedule?
  - id: getPipelineRunStatus
    intent: Check a pipeline run's status
    question: Did my triggered pipeline run succeed or fail?
  - id: runDataTests
    intent: Run a project's data tests
    question: How do I run the data tests for a project?
  phrasing_ops: 3
  slug: prophecyio-pipeline-runs-api
- baseURL: https://app.prophecy.io/api
  baseurl_source: declared
  description: The Project Deployment API from Prophecy.io — 1 operation(s) for project deployment.
  name: Prophecy.io Project Deployment API
  phrasing_intents:
  - id: deployProject
    intent: Deploy a project to a fabric
    question: How do I deploy a project to a specific fabric with a git tag?
  phrasing_ops: 1
  slug: prophecyio-project-deployment-api
- baseURL: https://app.prophecy.io/api
  baseurl_source: declared
  description: The Secrets API from Prophecy.io — 2 operation(s) for secrets.
  name: Prophecy.io Secrets API
  phrasing_intents:
  - id: listSecretsByFabric
    intent: List secrets in a fabric
    question: Which secrets are stored in a particular fabric?
  - id: createSecret
    intent: Create a secret in a fabric
    question: How do I add a new secret to a fabric?
  - id: getSecretById
    intent: Get a secret's details
    question: What are the details of one secret in a fabric?
  - id: updateSecret
    intent: Update a secret's properties
    question: How do I change the properties of an existing secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I delete a secret from a fabric?
  phrasing_ops: 5
  slug: prophecyio-secrets-api
artifact_total: 19
collections:
- collection_type: open
  name: Prophecy Connections API
  slug: open-prophecyio-connections-api
- collection_type: open
  name: Prophecy Connections Fabrics API
  slug: open-prophecyio-fabrics-api
- collection_type: open
  name: Prophecy Connections Pipeline Runs API
  slug: open-prophecyio-pipeline-runs-api
- collection_type: open
  name: Prophecy Connections Project Deployment API
  slug: open-prophecyio-project-deployment-api
- collection_type: open
  name: Prophecy Connections Secrets API
  slug: open-prophecyio-secrets-api
common:
- group: commercial
  href: https://artifacts.apis.io/prophecyio/plans/prophecyio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prophecyio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/prophecyio/capabilities/prophecyio-capability-edges.yml
  title: Prophecy.io Business Capability Map
  type: CapabilityMap
  url: capabilities/prophecyio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/prophecyio/security/prophecyio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prophecyio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prophecyio/security/prophecyio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prophecyio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prophecy.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prophecy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prophecy.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prophecy.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prophecy.ai/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.prophecy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prophecy.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.prophecy.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prophecy-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prophecy.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.prophecy.ai/administration/getting-help/get-in-touch
- group: auth
  href: https://artifacts.apis.io/prophecyio/authentication/prophecyio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prophecyio-authentication.yml
- group: docs
  href: https://artifacts.apis.io/prophecyio/openapi/_original/prophecyio-connections-openapi.json
  title: Prophecy Connections API
  type: OpenAPI
  url: openapi/_original/prophecyio-connections-openapi.json
- group: agent
  href: https://artifacts.apis.io/prophecyio/llms/prophecyio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prophecyio-llms.txt
- group: build
  href: https://artifacts.apis.io/prophecyio/packages/prophecyio-packages.yml
  title: ''
  type: Packages
  url: packages/prophecyio-packages.yml
- group: build
  href: https://artifacts.apis.io/prophecyio/packages/prophecyio-packages.yml
  title: ''
  type: SDKs
  url: packages/prophecyio-packages.yml
- group: build
  href: https://artifacts.apis.io/prophecyio/cli/prophecyio-cli.yml
  title: ''
  type: CLI
  url: cli/prophecyio-cli.yml
- group: agent
  href: https://artifacts.apis.io/prophecyio/mcp/prophecyio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/prophecyio-mcp.yml
- group: design
  href: https://artifacts.apis.io/prophecyio/lifecycle/prophecyio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prophecyio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.prophecy.ai/releases/version-support
- group: operate
  href: https://artifacts.apis.io/prophecyio/changelog/prophecyio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prophecyio-changelog.yml
- group: design
  href: https://artifacts.apis.io/prophecyio/errors/prophecyio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prophecyio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prophecyio/conformance/prophecyio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prophecyio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.prophecy.ai/
- group: design
  href: https://artifacts.apis.io/prophecyio/conventions/prophecyio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prophecyio-conventions.yml
- group: design
  href: https://artifacts.apis.io/prophecyio/data-model/prophecyio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prophecyio-data-model.yml
- group: other
  href: https://artifacts.apis.io/prophecyio/overlays/prophecyio-connections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prophecyio-connections-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/prophecyio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/prophecyio/deprecation/prophecyio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/prophecyio-deprecation-policy.yml
created: '2026-07-17'
description: Prophecy is an AI-native, low-code data engineering and analytics platform for building, running, and managing data pipelines across SQL and Apache Spark environments on Databricks, Snowflake, and BigQuery. Data teams compose pipelines visually with gems (or natural language via the AI Copilot), and Prophecy generates clean Spark/SQL code committed to Git. The platform exposes a REST API (the Prophecy Orchestration/Deployment API) for programmatically managing fabrics, connections, secrets, deploying projects, and triggering pipeline runs and data tests, authenticated with per-user Personal Access Tokens. A companion CLI, the Prophecy Build Tool (PBT), integrates Prophecy projects into external CI/CD such as GitHub Actions and Jenkins.
finops:
- has_sources: true
  method: derived
  name: Prophecy.io Finops
  primary_unit: user
  service_category: ''
  slug: prophecyio-finops
  template: false
image: https://www.prophecy.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Prophecy.io
nav: Providers
network: true
overview: 'Prophecy.io publishes 5 API contracts indexed on the [APIs.io](https://apis.io/) network, including Connections API, Fabrics API, Pipeline Runs API, and 2 more. Tagged areas include Company, Data Engineering, Data Pipeline, ETL, and Apache Spark.


  The Prophecy.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Prophecy.io''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Prophecy.io Plans Pricing
  plan_count: 4
  slug: prophecyio-plans-pricing
- name: Prophecy.io Price Estimates
  plan_count: 0
  slug: prophecyio-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Prophecy.io API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: prophecyio-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 44.8
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 49.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prophecyio/prophecyio-2026-08-17T081352.png
security:
- kind: authentication
  name: Prophecy.io Authentication
  slug: prophecyio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prophecy.io Domain Security
  slug: prophecyio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prophecy.io Trust Center
  slug: prophecyio-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: Deploy a Prophecy project and run its pipeline
  slug: prophecyio-deploy-and-run-pipeline
  url: https://artifacts.apis.io/prophecyio/skills/prophecyio-deploy-and-run-pipeline.md
- name: Provision a Prophecy fabric with a connection and secret
  slug: prophecyio-provision-fabric
  url: https://artifacts.apis.io/prophecyio/skills/prophecyio-provision-fabric.md
slug: prophecyio
tags:
- Company
- Data Engineering
- Data Pipeline
- ETL
- Apache Spark
- Databricks
- Snowflake
- Low-Code
- Analytics
- Artificial Intelligence
- Data Transformation
website: https://www.prophecy.io/
---
