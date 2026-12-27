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
    cli: quarter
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
  score: 1.9
  scored_at: '2026-12-26'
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
- group: build
  href: https://artifacts.apis.io/pyspark/cli/pyspark-cli.yml
  title: ''
  type: CLI
  url: cli/pyspark-cli.yml
- group: auth
  href: https://artifacts.apis.io/pyspark/well-known/pyspark-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pyspark-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/pyspark/well-known/pyspark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pyspark-well-known.yml
- group: other
  href: https://artifacts.apis.io/pyspark/hosts/pyspark-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pyspark-hosts.yml
- group: other
  href: https://artifacts.apis.io/pyspark/vendors/pyspark-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pyspark-vendors.yml
- group: build
  href: https://artifacts.apis.io/pyspark/packages/pyspark-packages.yml
  title: ''
  type: SDKs
  url: packages/pyspark-packages.yml
- group: build
  href: https://artifacts.apis.io/pyspark/packages/pyspark-packages.yml
  title: ''
  type: Packages
  url: packages/pyspark-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: company
  title: ''
  type: Newsroom
  url: https://spark.apache.org/news/
- group: company
  title: ''
  type: Blog
  url: https://security.apache.org/blog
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
- group: docs
  title: ''
  type: Documentation
  url: https://spark.apache.org/docs/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://spark.apache.org/docs/latest/api/python/reference/pyspark.html
- group: start
  title: ''
  type: GettingStarted
  url: https://spark.apache.org/docs/latest/api/python/getting_started/install.html
- group: operate
  title: ''
  type: Support
  url: https://spark.apache.org/community.html
- group: auth
  title: ''
  type: Security
  url: https://spark.apache.org/security.html
coverage:
  checked: '2026-12-21'
  detail: Documentation pages are served as HTML with JavaScript rendering, no machine-readable OpenAPI spec was found.
  evidence:
  - status: 301
    url: https://spark.apache.org/docs
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Apache PySpark provides a powerful Python interface to Apache Spark, the unified analytics engine for large-scale data processing. It enables developers to write applications for batch processing, interactive queries, streaming analytics, machine learning, and graph computations using familiar Python syntax and libraries. PySpark integrates tightly with Spark's core components, offering high performance, scalability, and support for a wide range of data sources and formats, making it suitable for big data workloads across diverse environments.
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


  Apache PySpark''s developer surface includes CLI, engineering blog, getting-started guide, release notes, documentation, API reference, support, and 23 more developer resources.'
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
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.9
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 17.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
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
