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
    mcp_server: documented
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Kubeflow Agentic Access
  operation_count: 13
  slug: kubeflow-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- description: API for tracking and managing metadata, artifacts, and lineage for ML workflows running on Kubeflow.
  name: Kubeflow Metadata API
  slug: metadata-api
- description: Katib is the Kubeflow component for hyperparameter tuning, neural architecture search, and AutoML, exposing a Kubernetes-native API for defining and running tuning experiments.
  name: Katib API
  slug: katib-api
- description: API for managing Jupyter notebook server instances within a Kubeflow cluster, providing isolated, browser-based development environments.
  name: Kubeflow Notebooks API
  slug: notebooks-api
- description: API supporting the Kubeflow central dashboard and UI components, which provide a unified interface to all installed Kubeflow components.
  name: Kubeflow Central Dashboard API
  slug: central-dashboard
- baseURL: https://your-kubeflow-instance/pipeline
  baseurl_source: declared
  description: Group runs and recurring jobs into logical experiments
  name: Kubeflow Experiments API
  slug: kubeflow-experiments-api
- baseURL: https://your-kubeflow-instance/pipeline
  baseurl_source: declared
  description: Health and auth checks
  name: Kubeflow Health API
  slug: kubeflow-health-api
- baseURL: https://your-kubeflow-instance/pipeline
  baseurl_source: declared
  description: Manage pipeline definitions
  name: Kubeflow Pipelines API
  slug: kubeflow-pipelines-api
- baseURL: https://your-kubeflow-instance/pipeline
  baseurl_source: declared
  description: Manage versions of pipelines
  name: Kubeflow Pipeline Versions API
  slug: kubeflow-pipeline-versions-api
artifact_total: 21
collections:
- collection_type: open
  name: Kubeflow Pipelines Experiments API
  slug: open-kubeflow-experiments-api
- collection_type: open
  name: Kubeflow Pipelines Experiments Health API
  slug: open-kubeflow-health-api
- collection_type: open
  name: Kubeflow Experiments Pipelines API
  slug: open-kubeflow-pipelines-api
- collection_type: open
  name: Kubeflow Pipelines Experiments PipelineVersions API
  slug: open-kubeflow-pipelineversions-api
- collection_type: open
  name: Kubeflow Pipelines API
  slug: open-kubeflow
common:
- group: commercial
  href: https://artifacts.apis.io/kubeflow/plans/kubeflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubeflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubeflow/rate-limits/kubeflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubeflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubeflow/finops/kubeflow-finops.yml
  title: ''
  type: FinOps
  url: finops/kubeflow-finops.yml
- group: other
  href: https://artifacts.apis.io/kubeflow/capabilities/kubeflow-capability-edges.yml
  title: Kubeflow Business Capability Map
  type: CapabilityMap
  url: capabilities/kubeflow-capability-edges.yml
- group: agent
  title: Kubeflow MCP Server
  type: MCPServer
  url: https://github.com/kubeflow/mcp-server
- group: docs
  title: Kubeflow MCP Server Documentation
  type: MCPDocumentation
  url: https://github.com/kubeflow/mcp-server/blob/main/README.md
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/google/ml-metadata/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/google/ml-metadata/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/google/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/google/ml-metadata/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/google/ml-metadata/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/kubeflow/agentic-access/kubeflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubeflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kubeflow/security/kubeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubeflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kubeflow/authentication/kubeflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubeflow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kubeflow
- group: company
  title: ''
  type: Website
  url: https://www.kubeflow.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.kubeflow.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kubeflow.org/docs/started/
- group: company
  title: ''
  type: Blog
  url: https://blog.kubeflow.org/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kubeflow
- group: operate
  title: ''
  type: Community
  url: https://www.kubeflow.org/docs/about/community/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kubeflow/trainer
created: '2024-01-15'
description: Kubeflow is an open-source machine learning platform for Kubernetes, designed to make deployments of ML workflows on Kubernetes simple, portable, and scalable. It provides tools for training, serving, tuning, and managing ML models across the full lifecycle.
finops:
- has_sources: false
  method: generated
  name: Kubeflow Finops
  primary_unit: request
  service_category: API
  slug: kubeflow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubeflow.png
layout: provider
mcp_servers:
- description: ''
  name: Kubeflow MCP Server
  slug: kubeflow-mcp-server
modified: '2026-08-15'
name: Kubeflow
nav: Providers
network: true
overview: 'Kubeflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Experiments API, Health API, Pipelines API, and 5 more. Tagged areas include Artificial Intelligence, Deep Learning, Kubernetes, Machine Learning, and MLOps.


  The Kubeflow catalog on APIs.io includes 1 Spectral governance ruleset.


  Kubeflow''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Kubeflow Plans Pricing
  plan_count: 3
  slug: kubeflow-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Kubeflow Rate Limits
  slug: kubeflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kubeflow API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: kubeflow-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: base
      contribution: 3.17
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 45.8
    discoverability: 56.7
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kubeflow/kubeflow-2026-06-20T184203.png
security:
- kind: authentication
  name: Kubeflow Authentication
  slug: kubeflow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kubeflow Domain Security
  slug: kubeflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kubeflow
tags:
- Artificial Intelligence
- Deep Learning
- Kubernetes
- Machine Learning
- MLOps
- Model Serving
- Model Training
- Open Source
website: https://www.kubeflow.org
---
