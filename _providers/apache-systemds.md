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
- description: The SystemDS Python API (systemds) provides a Python interface for building end-to-end ML pipelines. It includes Matrix and Frame types for distributed data manipulation, built-in algorithms for prepr
  name: Apache SystemDS Python API
  slug: apache-systemds-python-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/apache-systemds/plans/apache-systemds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-systemds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-systemds/rate-limits/apache-systemds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-systemds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-systemds/finops/apache-systemds-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-systemds-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.github.io
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/systemds/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/systemds/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-systemds/security/apache-systemds-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-systemds-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-systemds/security/apache-systemds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-systemds-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/systemds
- group: docs
  title: ''
  type: Documentation
  url: https://apache.github.io/systemds/
- group: start
  title: ''
  type: Portal
  url: https://systemds.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://apache.github.io/systemds/get-started
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/systemds/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-systemds/terms/apache-systemds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-systemds-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-systemds/data-license/apache-systemds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-systemds-data-license.yml
created: '2026-03-16'
description: Apache SystemDS is an open-source ML system for the end-to-end data science lifecycle from data integration, cleaning, and feature engineering to model training, debugging, and deployment. It provides a declarative machine learning language (DML), automatic optimization for different execution backends (local, distributed Spark), and a Python API (SystemDS Python). SystemDS is an Apache Software Foundation top-level project designed for scalable ML workflows.
features:
- description: High-level R-like language for specifying ML algorithms with automatic optimization.
  name: Declarative ML Language (DML)
- description: Query optimization, memory management, and execution plan selection for ML workloads.
  name: Automatic Optimization
- description: Privacy-preserving federated ML across distributed data silos without data sharing.
  name: Federated Learning
- description: 50+ built-in ML algorithms including linear models, neural networks, clustering, and ensemble methods.
  name: Built-In Algorithms
- description: Pythonic API for ML pipeline development with lazy evaluation and distributed execution.
  name: Python API
- description: Automated data cleaning, imputation, encoding, and normalization pipelines.
  name: Data Cleaning Pipelines
finops:
- has_sources: false
  method: generated
  name: Apache SystemDS Finops
  primary_unit: request
  service_category: API
  slug: apache-systemds-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-systemds.png
integrations:
- description: Native Spark backend for distributed matrix operations and ML training.
  name: Apache Spark
- description: Python API with NumPy-compatible Matrix type for local and distributed computation.
  name: Python
- description: Kubernetes deployment support for SystemDS runtime via Helm charts.
  name: Kubernetes
layout: provider
modified: '2026-09-16'
name: Apache SystemDS
nav: Providers
network: true
overview: 'Apache SystemDS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AutoML, Data Science, Distributed Computing, Machine Learning, and Open Source.


  Apache SystemDS''s developer surface includes documentation, developer portal, getting-started guide, release notes, and 13 more developer resources.'
plans:
- name: Apache SystemDS Plans Pricing
  plan_count: 3
  slug: apache-systemds-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Apache SystemDS Rate Limits
  slug: apache-systemds-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: 8.03
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 28.2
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
screenshot: https://apis.io/screenshots/apache-systemds/apache-systemds-2026-06-20T172150.png
security:
- kind: domain-security
  name: Apache SystemDS Domain Security
  slug: apache-systemds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache SystemDS Vulnerability Disclosure
  slug: apache-systemds-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-systemds
tags:
- AutoML
- Data Science
- Distributed Computing
- Machine Learning
- Open Source
use_cases:
- description: Train large-scale ML models distributed across Apache Spark clusters.
  name: Distributed ML Training
- description: Cross-silo federated learning for privacy-sensitive healthcare and finance data.
  name: Federated Machine Learning
- description: Integrated data preparation, feature engineering, training, and serving pipelines.
  name: End-to-End ML Pipelines
website: https://apache.github.io
---
