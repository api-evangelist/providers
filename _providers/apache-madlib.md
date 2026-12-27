---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MADlib provides SQL-callable functions for classification, regression, clustering, dimensionality reduction, graph analytics, time series analysis, deep learning with Keras/TensorFlow backend, and oth
  name: Apache MADlib
  slug: apache-madlib
artifact_total: 25
common:
- group: commercial
  href: https://artifacts.apis.io/apache-madlib/plans/apache-madlib-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-madlib-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-madlib/rate-limits/apache-madlib-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-madlib-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-madlib/finops/apache-madlib-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-madlib-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/madlib/blob/madlib2-master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-madlib/security/apache-madlib-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-madlib-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-madlib/security/apache-madlib-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-madlib-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://madlib.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/madlib
- group: other
  title: ''
  type: Wiki
  url: https://cwiki.apache.org/confluence/display/MADLIB/
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/browse/MADLIB
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: commercial
  href: https://artifacts.apis.io/apache-madlib/data-license/apache-madlib-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-madlib-data-license.yml
created: '2026-03-16'
description: Apache MADlib is an open-source library for scalable in-database analytics. It provides data-parallel implementations of mathematical, statistical, and machine learning methods for structured and unstructured data, executed within PostgreSQL or Greenplum Database. MADlib enables data scientists to run machine learning algorithms directly in the database using SQL.
features:
- description: Run machine learning algorithms directly within PostgreSQL or Greenplum Database using SQL, eliminating data movement overhead.
  name: In-Database Machine Learning
- description: Support for logistic regression, linear regression, naive Bayes, decision trees, random forests, support vector machines, and more.
  name: Classification and Regression
- description: K-Means, DBSCAN, and other clustering algorithms for unsupervised learning within the database.
  name: Clustering Algorithms
- description: Train and serve deep learning models using Keras and TensorFlow backends with GPU acceleration support.
  name: Deep Learning with Keras/TensorFlow
- description: Built-in graph algorithms for network analysis, path finding, and community detection on graph data stored in the database.
  name: Graph Analytics
- description: ARIMA, SARIMA, and other time series forecasting models running in-database.
  name: Time Series Analysis
- description: PCA and SVD implementations for dimensionality reduction and feature extraction.
  name: Dimensionality Reduction
- description: Cross-validation and hyperparameter optimization frameworks for model selection.
  name: Model Selection and Hyperparameter Tuning
- description: FP-Growth and Apriori algorithms for market basket analysis and association rule mining.
  name: Association Rules
finops:
- has_sources: false
  method: generated
  name: Apache MADlib Finops
  primary_unit: request
  service_category: API
  slug: apache-madlib-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-madlib.png
integrations:
- description: Primary execution environment supporting PostgreSQL versions 11 through 15.
  name: PostgreSQL
- description: Native support for Greenplum Database GP6 and GP7 for massively parallel processing.
  name: Greenplum Database
- description: Deep learning backend integration for training neural networks within the database.
  name: TensorFlow
- description: High-level deep learning API integration for building and training models with GPU acceleration.
  name: Keras
- description: Gradient boosting framework integration for high-performance tree-based models.
  name: XGBoost
layout: provider
modified: '2026-04-19'
name: Apache MADlib
nav: Providers
network: true
overview: 'Apache MADlib is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include In-Database Analytics, Machine Learning, PostgreSQL, SQL, and Statistics.


  Apache MADlib''s developer surface includes developer portal and 14 more developer resources.'
plans:
- name: Apache MADlib Plans Pricing
  plan_count: 3
  slug: apache-madlib-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Apache MADlib Rate Limits
  slug: apache-madlib-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: -0.29
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-madlib/apache-madlib-2026-06-20T172118.png
security:
- kind: domain-security
  name: Apache MADlib Domain Security
  slug: apache-madlib-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache MADlib Vulnerability Disclosure
  slug: apache-madlib-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-madlib
tags:
- In-Database Analytics
- Machine Learning
- PostgreSQL
- SQL
- Statistics
- Deep Learning
use_cases:
- description: Build predictive models for churn prediction, fraud detection, and demand forecasting directly on database data.
  name: Predictive Analytics
- description: Implement collaborative filtering and content-based recommendation algorithms using in-database machine learning.
  name: Recommendation Systems
- description: Cluster customers using K-Means and other algorithms to identify segments for targeted marketing.
  name: Customer Segmentation
- description: Detect anomalies in time series and transactional data using statistical models running in-database.
  name: Anomaly Detection
- description: Analyze social networks, supply chains, and communication graphs using built-in graph algorithms.
  name: Network Analysis
website: https://www.apache.org/
---
