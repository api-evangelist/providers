---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: BigML Agentic Access
  operation_count: 108
  slug: bigml-agentic-access
  summary_line: 108 operations · 63 acting
api_count: 1
apis:
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Detect anomalies in datasets using Isolation Forest
  name: BigML Anomaly Detection API
  slug: bigml-anomaly-detection-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Run predictions, centroid assignments, and anomaly scoring on full datasets
  name: BigML Batch Operations API
  slug: bigml-batch-operations-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Create unsupervised cluster models and assign centroids
  name: BigML Clustering API
  slug: bigml-clustering-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Connect to external databases and data sources
  name: BigML Data Connectors API
  slug: bigml-data-connectors-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Create and manage training datasets from sources
  name: BigML Datasets API
  slug: bigml-datasets-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Train and manage ensemble models (random forests, gradient boosted trees)
  name: BigML Ensembles API
  slug: bigml-ensembles-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Evaluate model performance against a test dataset
  name: BigML Evaluations API
  slug: bigml-evaluations-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Train and manage decision tree models
  name: BigML Models API
  slug: bigml-models-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Generate individual predictions from trained models
  name: BigML Predictions API
  slug: bigml-predictions-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Organize resources into projects
  name: BigML Projects API
  slug: bigml-projects-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Upload and manage raw data sources (CSV, JSON, Excel, etc.)
  name: BigML Sources API
  slug: bigml-sources-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Logistic regression, linear regression, and deep neural network models
  name: BigML Supervised Learning API
  slug: bigml-supervised-learning-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Time series forecasting models and forecasts
  name: BigML Time Series API
  slug: bigml-time-series-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Topic models, association rules, and PCA
  name: BigML Unsupervised Learning API
  slug: bigml-unsupervised-learning-api
- baseURL: https://bigml.io
  baseurl_source: declared
  description: Automate ML workflows with WhizzML scripts and executions
  name: BigML WhizzML Scripting API
  slug: bigml-whizzml-scripting-api
artifact_total: 45
collections:
- collection_type: open
  name: BigML REST Anomaly Detection API
  slug: open-bigml-anomaly-detection-api
- collection_type: open
  name: BigML REST Anomaly Detection Batch Operations API
  slug: open-bigml-batch-operations-api
- collection_type: open
  name: BigML REST Anomaly Detection Clustering API
  slug: open-bigml-clustering-api
- collection_type: open
  name: BigML REST Anomaly Detection Data Connectors API
  slug: open-bigml-data-connectors-api
- collection_type: open
  name: BigML REST Anomaly Detection Datasets API
  slug: open-bigml-datasets-api
- collection_type: open
  name: BigML REST Anomaly Detection Ensembles API
  slug: open-bigml-ensembles-api
- collection_type: open
  name: BigML REST Anomaly Detection Evaluations API
  slug: open-bigml-evaluations-api
- collection_type: open
  name: BigML REST Anomaly Detection Models API
  slug: open-bigml-models-api
- collection_type: open
  name: BigML REST Anomaly Detection Predictions API
  slug: open-bigml-predictions-api
- collection_type: open
  name: BigML REST Anomaly Detection Projects API
  slug: open-bigml-projects-api
- collection_type: open
  name: BigML REST Anomaly Detection Sources API
  slug: open-bigml-sources-api
- collection_type: open
  name: BigML REST Anomaly Detection Supervised Learning API
  slug: open-bigml-supervised-learning-api
- collection_type: open
  name: BigML REST Anomaly Detection Time Series API
  slug: open-bigml-time-series-api
- collection_type: open
  name: BigML REST Anomaly Detection Unsupervised Learning API
  slug: open-bigml-unsupervised-learning-api
- collection_type: open
  name: BigML REST Anomaly Detection WhizzML Scripting API
  slug: open-bigml-whizzml-scripting-api
common:
- group: other
  href: https://artifacts.apis.io/bigml/capabilities/bigml-capability-edges.yml
  title: BigML Business Capability Map
  type: CapabilityMap
  url: capabilities/bigml-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bigml/agentic-access/bigml-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigml-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigml/security/bigml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigml-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bigml/authentication/bigml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigml-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bigml.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bigml.com/documentation/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/bigmlcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bigml-inc
- group: company
  title: ''
  type: Blog
  url: https://blog.bigml.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://bigml.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigml.com/
- group: other
  title: ''
  type: X
  url: https://x.com/bigmlcom
- group: commercial
  href: https://artifacts.apis.io/bigml/plans/bigml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bigml-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bigml/rate-limits/bigml-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bigml-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bigml/finops/bigml-finops.yml
  title: ''
  type: FinOps
  url: finops/bigml-finops.yml
created: '2026-06-13'
description: BigML is a machine learning platform with a comprehensive REST API for creating datasets, training models, making predictions, running batch predictions, and managing ML workflows. The platform supports supervised and unsupervised learning including decision trees, ensembles, deepnets, linear and logistic regression, clustering, anomaly detection, topic models, and time series forecasting.
examples:
- key_count: 4
  name: Create Cluster
  slug: create-cluster
- key_count: 4
  name: Create Dataset
  slug: create-dataset
- key_count: 4
  name: Create Ensemble
  slug: create-ensemble
- key_count: 4
  name: Create Model
  slug: create-model
- key_count: 4
  name: Create Prediction
  slug: create-prediction
- key_count: 4
  name: Create Source
  slug: create-source
finops:
- has_sources: false
  method: generated
  name: BigML Finops
  primary_unit: ''
  service_category: ''
  slug: bigml-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigml.png
json_schemas:
- name: BigML Resource
  property_count: 7
  slug: bigml-resource
jsonld:
- class_count: 41
  name: Bigml Context
  property_count: 43
  slug: bigml-context
layout: provider
modified: '2026-06-13'
name: BigML
nav: Providers
network: true
overview: 'BigML publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Anomaly Detection API, Batch Operations API, Clustering API, and 12 more. Tagged areas include Machine Learning, Artificial Intelligence, Predictions, Datasets, and Models.


  The BigML catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BigML''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: BigML Plans Pricing
  plan_count: 4
  slug: bigml-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: BigML Rate Limits
  slug: bigml-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: BigML — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: bigml-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.01
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.2
    catalog_earned_first_party: 0.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 62.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigml/bigml-2026-06-20T173236.png
security:
- kind: authentication
  name: BigML Authentication
  slug: bigml-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BigML Domain Security
  slug: bigml-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bigml
tags:
- Machine Learning
- Artificial Intelligence
- Predictions
- Datasets
- Models
- Clustering
- Anomaly Detection
- Time Series
- Deep Learning
website: https://bigml.com/
---
