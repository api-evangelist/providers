---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
- acting_count: 6
  human_in_the_loop: 0
  name: TensorFlow Agentic Access
  operation_count: 11
  slug: tensorflow-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: The foundational Python and C++ API for building and training machine learning models using TensorFlow.
  name: TensorFlow Core API
  slug: tensorflow-core
- description: A JavaScript library for training and deploying ML models in the browser and on Node.js.
  name: TensorFlow.js API
  slug: tensorflow-js
- description: Lightweight solution for ML inference on mobile and embedded devices, optimized for on-device model execution.
  name: TensorFlow Lite API
  slug: tensorflow-lite
- description: A library and repository of reusable pre-trained machine learning modules, enabling transfer learning across text, image, video, and audio domains.
  name: TensorFlow Hub API
  slug: tensorflow-hub
- description: TensorFlow's visualization toolkit for experiment tracking, model debugging, and performance profiling via an embedded web server with REST endpoints.
  name: TensorBoard API
  slug: tensorboard
- baseURL: http://host:8501
  baseurl_source: declared
  description: Model inference operations including classify, regress, and predict
  name: TensorFlow Inference API
  slug: tensorflow-inference-api
- baseURL: http://host:8501
  baseurl_source: declared
  description: Model status and metadata operations
  name: TensorFlow Models API
  slug: tensorflow-models-api
arazzos:
- description: Confirm a model is loaded and its signature is known before running classification inference.
  name: TensorFlow Serving Preflight and Classify
  slug: tensorflow-classify-preflight-workflow
- description: Resolve a version label such as stable or canary to a concrete version, then run inference pinned to it.
  name: TensorFlow Serving Route Inference by Version Label
  slug: tensorflow-label-routed-inference-workflow
- description: Pin a model version and score the same tf.Example inputs through both its classify and regress signatures.
  name: TensorFlow Serving Pinned Reproducible Example Scoring
  slug: tensorflow-pinned-example-scoring-workflow
- description: Confirm a model is loaded and its signature is known before running prediction inference.
  name: TensorFlow Serving Preflight and Predict
  slug: tensorflow-predict-preflight-workflow
- description: Confirm a model is loaded and its signature is known before running regression inference.
  name: TensorFlow Serving Preflight and Regress
  slug: tensorflow-regress-preflight-workflow
- description: Poll a newly exported model version until it reports AVAILABLE, then smoke test it before traffic is shifted.
  name: TensorFlow Serving Gate a Rollout on Version Readiness
  slug: tensorflow-rollout-readiness-workflow
- description: Score the same instances against a pinned candidate version and the default version to measure rollout drift.
  name: TensorFlow Serving Compare a Candidate Version Against the Default
  slug: tensorflow-version-canary-compare-workflow
artifact_total: 41
collections:
- collection_type: open
  name: TensorFlow Serving REST Inference API
  slug: open-tensorflow-inference-api
- collection_type: open
  name: TensorFlow Serving REST Inference Models API
  slug: open-tensorflow-models-api
- collection_type: open
  name: TensorFlow Serving REST API
  slug: open-tensorflow-serving
common:
- group: design
  href: https://artifacts.apis.io/tensorflow/rules/tensorflow-serving-rules.yml
  title: ''
  type: Spectral
  url: rules/tensorflow-serving-rules.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/rules/tensorflow-rules.yml
  title: ''
  type: Spectral
  url: rules/tensorflow-rules.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/rules/tensorflow-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tensorflow-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/json-ld/tensorflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tensorflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/tensorflow/vocabulary/tensorflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tensorflow-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.tensorflow.org/guide/versions
- group: other
  href: https://artifacts.apis.io/tensorflow/hosts/tensorflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tensorflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/tensorflow/integrations/tensorflow-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tensorflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tensorflow/vendors/tensorflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tensorflow-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.tensorflow.org/api_docs/python/tf/RegisterGradient
- group: build
  title: ''
  type: SDKs
  url: https://www.tensorflow.org/tfx/model_analysis/api_docs/python/tfma/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tensorflow.org/ranking/tutorials/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://www.tensorflow.org/cloud/guides/run_guide
- group: commercial
  href: https://artifacts.apis.io/tensorflow/plans/tensorflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tensorflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tensorflow/rate-limits/tensorflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tensorflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tensorflow/finops/tensorflow-finops.yml
  title: ''
  type: FinOps
  url: finops/tensorflow-finops.yml
- group: other
  href: https://artifacts.apis.io/tensorflow/capabilities/tensorflow-capability-edges.yml
  title: TensorFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/tensorflow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://tensorflow.org
- group: agent
  href: https://artifacts.apis.io/tensorflow/agentic-access/tensorflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tensorflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tensorflow/security/tensorflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensorflow-domain-security.yml
- group: build
  href: https://artifacts.apis.io/tensorflow/packages/tensorflow-packages.yml
  title: ''
  type: Packages
  url: packages/tensorflow-packages.yml
- group: agent
  href: https://artifacts.apis.io/tensorflow/mcp/tensorflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tensorflow-mcp.yml
- group: other
  href: https://artifacts.apis.io/tensorflow/overlays/tensorflow-serving-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tensorflow-serving-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tensorflow/grpc/tensorflow-prediction-service.proto
  title: ''
  type: Protobuf
  url: grpc/tensorflow-prediction-service.proto
- group: other
  href: https://artifacts.apis.io/tensorflow/grpc/tensorflow-model-service.proto
  title: ''
  type: Protobuf
  url: grpc/tensorflow-model-service.proto
- group: design
  href: https://artifacts.apis.io/tensorflow/conformance/tensorflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tensorflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/errors/tensorflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tensorflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/lifecycle/tensorflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tensorflow-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tensorflow/sandbox/tensorflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tensorflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/conventions/tensorflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tensorflow-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tensorflow/changelog/tensorflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tensorflow-changelog.yml
- group: build
  href: https://artifacts.apis.io/tensorflow/cli/tensorflow-cli.yml
  title: ''
  type: CLI
  url: cli/tensorflow-cli.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/data-model/tensorflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tensorflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-predict-preflight-workflow.yml
  title: TensorFlow Preflight a Model and Run Prediction
  type: Arazzo
  url: arazzo/tensorflow-predict-preflight-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-classify-preflight-workflow.yml
  title: TensorFlow Preflight a Model and Run Classification
  type: Arazzo
  url: arazzo/tensorflow-classify-preflight-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-regress-preflight-workflow.yml
  title: TensorFlow Preflight a Model and Run Regression
  type: Arazzo
  url: arazzo/tensorflow-regress-preflight-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-version-canary-compare-workflow.yml
  title: TensorFlow Compare a Candidate Version Against the Default
  type: Arazzo
  url: arazzo/tensorflow-version-canary-compare-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-label-routed-inference-workflow.yml
  title: TensorFlow Route Inference by Version Label
  type: Arazzo
  url: arazzo/tensorflow-label-routed-inference-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-pinned-example-scoring-workflow.yml
  title: TensorFlow Pinned Reproducible Example Scoring
  type: Arazzo
  url: arazzo/tensorflow-pinned-example-scoring-workflow.yml
- group: design
  href: https://artifacts.apis.io/tensorflow/arazzo/tensorflow-rollout-readiness-workflow.yml
  title: TensorFlow Gate a Rollout on Version Readiness
  type: Arazzo
  url: arazzo/tensorflow-rollout-readiness-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/tensorflowdev
- group: company
  title: ''
  type: Blog
  url: https://blog.tensorflow.org/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tensorflow
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tensorflow
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/tensorflow
- group: commercial
  title: ''
  type: License
  url: https://github.com/tensorflow/tensorflow/blob/master/LICENSE
- group: operate
  title: ''
  type: Forums
  url: https://discuss.tensorflow.org/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/tensorflow
- group: commercial
  href: https://artifacts.apis.io/tensorflow/data-license/tensorflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tensorflow-data-license.yml
created: '2024-01-15'
description: TensorFlow is an end-to-end open source machine learning platform developed by Google. It provides a comprehensive ecosystem of tools, libraries, and community resources for building and deploying ML-powered applications, including model training, serving, mobile/edge deployment, and a hub of pre-trained models. TensorFlow Serving exposes REST and gRPC APIs for production model inference.
examples:
- key_count: 4
  name: TensorFlow Serving Model Status Example
  slug: tensorflow-serving-model-status-example
- key_count: 4
  name: TensorFlow Serving Predict Example
  slug: tensorflow-serving-predict-example
finops:
- has_sources: true
  method: generated
  name: TensorFlow Finops
  primary_unit: ''
  service_category: Machine Learning Framework
  slug: tensorflow-finops
  template: false
image: https://www.tensorflow.org/images/tf_logo_social.png
json_schemas:
- name: ClassifyRequest
  property_count: 2
  slug: tensorflow-classify-request
- name: ClassifyResponse
  property_count: 1
  slug: tensorflow-classify-response
- name: ModelMetadataResponse
  property_count: 2
  slug: tensorflow-model-metadata-response
- name: ModelStatusResponse
  property_count: 1
  slug: tensorflow-model-status-response
- name: PredictRequest
  property_count: 3
  slug: tensorflow-predict-request
- name: PredictResponse
  property_count: 2
  slug: tensorflow-predict-response
- name: RegressRequest
  property_count: 2
  slug: tensorflow-regress-request
- name: RegressResponse
  property_count: 1
  slug: tensorflow-regress-response
- name: TensorFlow Serving Model Status Response
  property_count: 1
  slug: tensorflow-serving-model-status
- name: TensorFlow Serving Prediction Request
  property_count: 3
  slug: tensorflow-serving-prediction-request
- name: TensorFlow Serving Prediction Response
  property_count: 3
  slug: tensorflow-serving-prediction-response
json_structures:
- name: TensorFlow Serving Prediction Request Structure
  property_count: 0
  slug: tensorflow-serving-prediction-request-structure
jsonld:
- class_count: 4
  name: Tensorflow Context
  property_count: 15
  slug: tensorflow-context
layout: provider
modified: '2026-09-16'
name: TensorFlow
nav: Providers
network: true
overview: 'TensorFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Inference API, Models API, and 5 more. Tagged areas include Artificial Intelligence, Deep Learning, JavaScript, Machine Learning, and Model Serving.


  The TensorFlow catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  TensorFlow''s developer surface includes signup flow, getting-started guide, documentation, sandbox, changelog, CLI, engineering blog, and 42 more developer resources.'
plans:
- name: TensorFlow Plans Pricing
  plan_count: 1
  slug: tensorflow-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: TensorFlow Rate Limits
  slug: tensorflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TensorFlow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tensorflow-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: TensorFlow API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: tensorflow-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: TensorFlow — serving rules
  rule_count: 13
  severity_counts:
    error: 5
    warn: 7
    info: 0
    hint: 0
    false: 1
  slug: tensorflow-serving-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.82
  coverage:
    artifact_dirs: 40
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 31.0
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tensorflow/tensorflow-2026-06-20T195120.png
security:
- kind: authentication
  name: TensorFlow Authentication
  slug: tensorflow-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TensorFlow Domain Security
  slug: tensorflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tensorflow
tags:
- Artificial Intelligence
- Deep Learning
- JavaScript
- Machine Learning
- Model Serving
- Neural Networks
- Open Source
- Python
website: https://tensorflow.org
---
