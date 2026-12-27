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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: Seldon Agentic Access
  operation_count: 145
  slug: seldon-agentic-access
  summary_line: 145 operations · 77 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Seldon Inference API provides REST and gRPC endpoints for serving machine learning model predictions at scale. Following the Open Inference Protocol (V2), the API exposes standardized endpoints fo
  name: Seldon Inference API
  slug: seldon-inference-api
- description: Seldon integrates Alibi-Detect drift detection models that can be deployed as standard Seldon models, providing REST endpoints for monitoring incoming request distribution against reference training d
  name: Seldon Drift Detection API
  slug: seldon-drift-detection-api
- description: Seldon provides a dedicated /explain REST endpoint alongside each deployed model, powered by the Alibi explainability library. The endpoint supports multiple explanation algorithms including SHAP, int
  name: Seldon Explainability API
  slug: seldon-explainability-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The AlertingService API from Seldon — 2 operation(s) for alertingservice.
  name: Seldon AlertingService API
  slug: seldon-alertingservice-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Drift Detector APIs for Seldon Deploy
  name: Seldon DriftDetector API
  slug: seldon-driftdetector-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Environment APIs for Seldon Deploy
  name: Seldon Environment API
  slug: seldon-environment-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Seldon Core Experiment APIs for Seldon Deploy
  name: Seldon Experiments API
  slug: seldon-experiments-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Explanation APIs for Seldon Deploy
  name: Seldon Explain API
  slug: seldon-explain-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The health API from Seldon — 4 operation(s) for health.
  name: Seldon Health API
  slug: seldon-health-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The InferenceLogsService API from Seldon — 4 operation(s) for inferencelogsservice.
  name: Seldon InferenceLogsService API
  slug: seldon-inferencelogsservice-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The Internal API from Seldon — 6 operation(s) for internal.
  name: Seldon Internal API
  slug: seldon-internal-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: KubernetesResources APIs for Seldon Deploy
  name: Seldon KubernetesResources API
  slug: seldon-kubernetesresources-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Loadtest Jobs APIs for Seldon Deploy
  name: Seldon LoadtestJobs API
  slug: seldon-loadtestjobs-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The metadata API from Seldon — 3 operation(s) for metadata.
  name: Seldon Metadata API
  slug: seldon-metadata-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Metrics Server APIs for Seldon Deploy
  name: Seldon MetricsServer API
  slug: seldon-metricsserver-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The ModelMetadataService API from Seldon — 2 operation(s) for modelmetadataservice.
  name: Seldon ModelMetadataService API
  slug: seldon-modelmetadataservice-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Seldon Core Model APIs for Seldon Deploy
  name: Seldon Models API
  slug: seldon-models-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The Monitor API from Seldon — 4 operation(s) for monitor.
  name: Seldon Monitor API
  slug: seldon-monitor-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Outlier Detector APIs for Seldon Deploy
  name: Seldon OutlierDetector API
  slug: seldon-outlierdetector-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The PermissionManagementService API from Seldon — 11 operation(s) for permissionmanagementservice.
  name: Seldon PermissionManagementService API
  slug: seldon-permissionmanagementservice-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Seldon Core Pipeline APIs for Seldon Deploy
  name: Seldon Pipelines API
  slug: seldon-pipelines-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Prediction APIs for Seldon Deploy
  name: Seldon Predict API
  slug: seldon-predict-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The SecretsService API from Seldon — 6 operation(s) for secretsservice.
  name: Seldon SecretsService API
  slug: seldon-secretsservice-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: SeldonDeployments APIs for Seldon Deploy
  name: Seldon SeldonDeployments API
  slug: seldon-seldondeployments-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: ApplicationLogs APIs for Seldon Deploy
  name: Seldon Application Logs API
  slug: seldon-application-logs-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: Batch Jobs APIs for Seldon Deploy
  name: Seldon Batch Jobs API
  slug: seldon-batch-jobs-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: GitOps APIs for Seldon Deploy
  name: Seldon Git Ops API
  slug: seldon-git-ops-api
- baseURL: https://docs.seldon.ai
  baseurl_source: declared
  description: The Health Check Service API from Seldon — 1 operation(s) for health check service.
  name: Seldon Health Check Service API
  slug: seldon-health-check-service-api
artifact_total: 73
collections:
- collection_type: open
  name: Seldon Deploy AlertingService API
  slug: open-seldon-alertingservice-api
- collection_type: open
  name: Seldon Deploy AlertingService ApplicationLogs API
  slug: open-seldon-applicationlogs-api
- collection_type: open
  name: Seldon Deploy AlertingService BatchJobs API
  slug: open-seldon-batchjobs-api
- collection_type: open
  name: Seldon Deploy AlertingService DriftDetector API
  slug: open-seldon-driftdetector-api
- collection_type: open
  name: Seldon Deploy AlertingService Environment API
  slug: open-seldon-environment-api
- collection_type: open
  name: Seldon Deploy AlertingService Experiments API
  slug: open-seldon-experiments-api
- collection_type: open
  name: Seldon Deploy AlertingService Explain API
  slug: open-seldon-explain-api
- collection_type: open
  name: Seldon Deploy AlertingService External Ambassador API API
  slug: open-seldon-external-ambassador-api-api
- collection_type: open
  name: Seldon Deploy AlertingService GitOps API
  slug: open-seldon-gitops-api
- collection_type: open
  name: Seldon Deploy AlertingService health API
  slug: open-seldon-health-api
- collection_type: open
  name: Seldon Deploy AlertingService HealthcheckService API
  slug: open-seldon-healthcheckservice-api
- collection_type: open
  name: Seldon Deploy AlertingService inference API
  slug: open-seldon-inference-api
- collection_type: open
  name: Seldon Deploy AlertingService InferenceLogsService API
  slug: open-seldon-inferencelogsservice-api
- collection_type: open
  name: Seldon Deploy AlertingService Internal API
  slug: open-seldon-internal-api
- collection_type: open
  name: Seldon Deploy AlertingService KubernetesResources API
  slug: open-seldon-kubernetesresources-api
- collection_type: open
  name: Seldon Deploy AlertingService LoadtestJobs API
  slug: open-seldon-loadtestjobs-api
- collection_type: open
  name: Seldon Deploy AlertingService metadata API
  slug: open-seldon-metadata-api
- collection_type: open
  name: Seldon Deploy AlertingService MetricsServer API
  slug: open-seldon-metricsserver-api
- collection_type: open
  name: Seldon Deploy AlertingService model API
  slug: open-seldon-model-api
- collection_type: open
  name: Seldon Deploy AlertingService ModelMetadataService API
  slug: open-seldon-modelmetadataservice-api
- collection_type: open
  name: Seldon Deploy AlertingService Models API
  slug: open-seldon-models-api
- collection_type: open
  name: Seldon Deploy AlertingService Monitor API
  slug: open-seldon-monitor-api
- collection_type: open
  name: Seldon Deploy AlertingService OutlierDetector API
  slug: open-seldon-outlierdetector-api
- collection_type: open
  name: Seldon Deploy AlertingService PermissionManagementService API
  slug: open-seldon-permissionmanagementservice-api
- collection_type: open
  name: Seldon Deploy AlertingService Pipelines API
  slug: open-seldon-pipelines-api
- collection_type: open
  name: Seldon Deploy AlertingService Predict API
  slug: open-seldon-predict-api
- collection_type: open
  name: Seldon Deploy AlertingService SecretsService API
  slug: open-seldon-secretsservice-api
- collection_type: open
  name: Seldon Deploy AlertingService SeldonDeployments API
  slug: open-seldon-seldondeployments-api
- collection_type: open
  name: Seldon Deploy AlertingService server API
  slug: open-seldon-server-api
common:
- group: other
  href: https://artifacts.apis.io/seldon/capabilities/seldon-capability-edges.yml
  title: Seldon Business Capability Map
  type: CapabilityMap
  url: capabilities/seldon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seldon/agentic-access/seldon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seldon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seldon/security/seldon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seldon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seldon/authentication/seldon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seldon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seldon/scopes/seldon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/seldon-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.seldon.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seldon.ai/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SeldonIO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seldon
- group: other
  title: ''
  type: X
  url: https://x.com/seldon_io
- group: company
  title: ''
  type: Blog
  url: https://www.seldon.io/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seldon.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seldon.io
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SeldonIO/seldon-deploy-sdk
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/plans/seldon-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/rate-limits/seldon-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/finops/seldon-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/vocabulary/seldon-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/json-ld/seldon-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/json-schema/seldon-inference-request.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/json-schema/seldon-inference-response.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/json-schema/seldon-deployment.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/examples/seldon-inference-request-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/examples/seldon-v2-inference-request-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/examples/seldon-deployment-canary-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/seldon/refs/heads/main/examples/seldon-explainability-request-example.json
created: 2026-06-12
description: Seldon is a Kubernetes-native MLOps platform that enables enterprises to deploy, monitor, manage, and explain machine learning models at scale. The platform provides REST and gRPC inference APIs that follow the Open Inference Protocol, enabling standardized model serving across frameworks including TensorFlow, PyTorch, and scikit-learn. Seldon Core 2 supports advanced deployment strategies such as A/B testing, canary rollouts, and shadow deployments through its Kubernetes-native architecture. The Seldon Enterprise Platform extends the open source core with a comprehensive REST API for managing deployments programmatically, including model drift detection via Alibi-Detect and explainability via the Alibi library. Seldon Deploy SDK provides a Python client for integrating with the platform API using OIDC and session-based authentication workflows.
examples:
- key_count: 3
  name: Seldon Deployment Canary Example
  slug: seldon-deployment-canary-example
- key_count: 3
  name: Seldon Explainability Request Example
  slug: seldon-explainability-request-example
- key_count: 3
  name: Seldon Inference Request Example
  slug: seldon-inference-request-example
- key_count: 3
  name: Seldon V2 Inference Request Example
  slug: seldon-v2-inference-request-example
finops:
- has_sources: false
  method: generated
  name: Seldon Finops
  primary_unit: ''
  service_category: ''
  slug: seldon-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seldon.png
json_schemas:
- name: SeldonDeployment
  property_count: 5
  slug: seldon-deployment
- name: Seldon Inference Request (Open Inference Protocol V2)
  property_count: 4
  slug: seldon-inference-request
- name: Seldon Inference Response (Open Inference Protocol V2)
  property_count: 5
  slug: seldon-inference-response
jsonld:
- class_count: 42
  name: Seldon Context
  property_count: 2
  slug: seldon-context
layout: provider
modified: '2026-06-12'
name: Seldon
nav: Providers
network: true
overview: 'Seldon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Inference API, AlertingService API, DriftDetector API, and 25 more. Tagged areas include MLOps, Machine Learning, Model Serving, Inference, and Kubernetes.


  The Seldon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seldon''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, and 21 more developer resources.'
plans:
- name: Seldon Plans Pricing
  plan_count: 4
  slug: seldon-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Seldon Rate Limits
  slug: seldon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Seldon — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: seldon-jsonschema-spectral-rules
scopes:
- name: Seldon Scopes
  scope_count: 5
  slug: seldon-scopes
  summary_line: 5 scopes · password
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 55.0
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 26
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seldon/seldon-2026-06-20T193641.png
security:
- kind: authentication
  name: Seldon Authentication
  slug: seldon-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Seldon Domain Security
  slug: seldon-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seldon
tags:
- MLOps
- Machine Learning
- Model Serving
- Inference
- Kubernetes
- AI Operations
- Drift Detection
- Explainability
- Canary Deployment
- A/B Testing
- LLMOps
website: https://www.seldon.io
---
