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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 5
apis:
- description: Core Spark functionality including RDDs, SparkContext, and basic operations.
  name: PySpark Core API
  slug: pyspark-core-api
- description: Structured data processing with DataFrame and SQL operations.
  name: PySpark SQL
  slug: pyspark-sql
- description: Real-time stream processing capabilities using DStreams and Structured Streaming.
  name: PySpark Streaming
  slug: pyspark-streaming
- description: Machine learning library with scalable algorithms for classification, regression, clustering, and more.
  name: PySpark MLlib
  slug: pyspark-mllib
- description: DataFrame-based machine learning API with pipelines and feature transformers.
  name: PySpark ML (DataFrame-based)
  slug: pyspark-ml
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/pyspark/plans/pyspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyspark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pyspark/rate-limits/pyspark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pyspark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pyspark/finops/pyspark-finops.yml
  title: ''
  type: FinOps
  url: finops/pyspark-finops.yml
- group: auth
  href: https://artifacts.apis.io/pyspark/security/pyspark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pyspark-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pyspark/security/pyspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyspark-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apachespark
- group: company
  title: ''
  type: Website
  url: https://spark.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/spark
- group: start
  title: ''
  type: GettingStarted
  url: https://spark.apache.org/docs/latest/api/python/getting_started/install.html
- group: start
  title: ''
  type: GettingStarted
  url: https://spark.apache.org/docs/latest/quick-start.html
- group: other
  title: ''
  type: Downloads
  url: https://spark.apache.org/downloads.html
- group: operate
  title: ''
  type: Community
  url: https://spark.apache.org/community.html
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/projects/SPARK
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://spark.apache.org/releases/
- group: auth
  title: ''
  type: Security
  url: https://spark.apache.org/security.html
created: '2024-01-01'
description: Python API for Apache Spark - A unified analytics engine for large-scale data processing supporting batch processing, streaming, machine learning, and graph computing.
finops:
- has_sources: false
  method: generated
  name: Apache PySpark Finops
  primary_unit: request
  service_category: API
  slug: pyspark-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pyspark.png
layout: provider
modified: '2026-04-28'
name: Apache PySpark
nav: Providers
network: true
overview: 'Apache PySpark is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Big Data, Data Processing, Distributed Computing, Machine Learning, and Python.


  Apache PySpark''s developer surface includes getting-started guide, release notes, and 13 more developer resources.'
plans:
- name: Apache PySpark Plans Pricing
  plan_count: 3
  slug: pyspark-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Apache PySpark Rate Limits
  slug: pyspark-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 17.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 35.7
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pyspark/pyspark-2026-06-20T192331.png
security:
- kind: domain-security
  name: Apache PySpark Domain Security
  slug: pyspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache PySpark Vulnerability Disclosure
  slug: pyspark-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pyspark
tags:
- Big Data
- Data Processing
- Distributed Computing
- Machine Learning
- Python
- Streaming
website: https://spark.apache.org/
---
