---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: partial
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: MLflow Agentic Access
  operation_count: 23
  slug: mlflow-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- description: The MLflow tracking server exposes a REST API for experiments, runs, parameters, metrics, tags, registered models, model versions, model aliases, and artifacts, plus newer endpoints for traces, prompt
  name: MLflow REST API
  slug: mlflow-tracking-rest-api
- description: The MLflow AI Gateway provides a unified HTTP interface to LLM providers with routing, rate-limiting, and secret management features.
  name: MLflow AI Gateway API
  slug: mlflow-gateway-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: List and obtain presigned URLs for run artifacts.
  name: MLflow Artifacts API
  slug: mlflow-artifacts-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: Manage MLflow experiments.
  name: MLflow Experiments API
  slug: mlflow-experiments-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: Log and retrieve metric history for runs.
  name: MLflow Metrics API
  slug: mlflow-metrics-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: Manage versions of registered models.
  name: MLflow Model Versions API
  slug: mlflow-model-versions-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: Manage registered models in the MLflow Model Registry.
  name: MLflow Registered Models API
  slug: mlflow-registered-models-api
- baseURL: http://{tracking_server}/api/2.0/mlflow
  baseurl_source: declared
  description: Create and manage runs within an experiment.
  name: MLflow Runs API
  slug: mlflow-runs-api
artifact_total: 22
collections:
- collection_type: open
  name: MLflow Tracking REST Artifacts API
  slug: open-mlflow-artifacts-api
- collection_type: open
  name: MLflow Tracking REST Artifacts Experiments API
  slug: open-mlflow-experiments-api
- collection_type: open
  name: MLflow Tracking REST Artifacts Metrics API
  slug: open-mlflow-metrics-api
- collection_type: open
  name: MLflow Tracking REST Artifacts Model Versions API
  slug: open-mlflow-model-versions-api
- collection_type: open
  name: MLflow Tracking REST Artifacts Registered Models API
  slug: open-mlflow-registered-models-api
- collection_type: open
  name: MLflow Tracking REST Artifacts Runs API
  slug: open-mlflow-runs-api
- collection_type: open
  name: MLflow Tracking REST API
  slug: open-mlflow
common:
- group: other
  href: https://artifacts.apis.io/mlflow/capabilities/mlflow-capability-edges.yml
  title: MLflow Business Capability Map
  type: CapabilityMap
  url: capabilities/mlflow-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mlflow/mlflow/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mlflow/mlflow/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mlflow/mlflow/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mlflow/mlflow/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/mlflow/agentic-access/mlflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mlflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mlflow/security/mlflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mlflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mlflow/authentication/mlflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mlflow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mlflow-org
- group: company
  title: ''
  type: Website
  url: https://mlflow.org/
- group: start
  title: ''
  type: Portal
  url: https://mlflow.org/docs/latest/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mlflow/mlflow
- group: commercial
  title: ''
  type: License
  url: https://github.com/mlflow/mlflow/blob/master/LICENSE.txt
- group: other
  title: Databricks Managed MLflow
  type: CommercialOffering
  url: https://www.databricks.com/product/managed-mlflow
- group: commercial
  href: https://artifacts.apis.io/mlflow/plans/mlflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mlflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mlflow/rate-limits/mlflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mlflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mlflow/finops/mlflow-finops.yml
  title: ''
  type: FinOps
  url: finops/mlflow-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://mlflow.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://mlflow.org/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/mlflow/terms/mlflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mlflow-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mlflow/data-license/mlflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mlflow-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mlflow/skills
created: '2026-05-08'
description: 'MLflow is an Apache 2.0 open-source platform for the end-to-end ML and GenAI lifecycle: tracking, model registry, deployment, evaluation, traces, prompts, and GenAI gateway. The tracking server exposes a REST API under `/api/2.0/mlflow`.'
finops:
- has_sources: true
  method: generated
  name: MLflow Finops
  primary_unit: ''
  service_category: ML
  slug: mlflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mlflow.png
layout: provider
modified: '2026-05-08'
name: MLflow
nav: Providers
network: true
overview: 'MLflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Artifacts API, Experiments API, Metrics API, and 5 more. Tagged areas include Machine Learning, MLOps, Generative AI, Experiment Tracking, and Open Source.


  The MLflow catalog on APIs.io includes 1 Spectral governance ruleset.


  MLflow''s developer surface includes authentication, developer portal, engineering blog, and 19 more developer resources.'
plans:
- name: MLflow Plans Pricing
  plan_count: 1
  slug: mlflow-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: MLflow Rate Limits
  slug: mlflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MLflow API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 2
  slug: mlflow-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 17.9
      score: 10.3
      weight: 0.15
    - against: base
      contribution: 4.71
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 85.0
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mlflow/mlflow-2026-06-20T185626.png
security:
- kind: authentication
  name: MLflow Authentication
  slug: mlflow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MLflow Domain Security
  slug: mlflow-domain-security
  summary_line: TLSv1.3
slug: mlflow
tags:
- Machine Learning
- MLOps
- Generative AI
- Experiment Tracking
- Open Source
website: https://mlflow.org/
---
