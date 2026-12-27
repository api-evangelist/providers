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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: Apache Zeppelin Agentic Access
  operation_count: 31
  slug: apache-zeppelin-agentic-access
  summary_line: 31 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Notebook API from Apache Zeppelin — 18 operation(s) for notebook.
  name: Apache Zeppelin Notebook API
  slug: apache-zeppelin-notebook-api
artifact_total: 26
collections:
- collection_type: open
  name: Apache Zeppelin REST Notebook API
  slug: open-apache-zeppelin-notebook-api
- collection_type: open
  name: Apache Zeppelin Notebook REST API
  slug: open-apache-zeppelin
common:
- group: commercial
  href: https://artifacts.apis.io/apache-zeppelin/plans/apache-zeppelin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-zeppelin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-zeppelin/rate-limits/apache-zeppelin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-zeppelin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-zeppelin/finops/apache-zeppelin-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-zeppelin-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-zeppelin/capabilities/apache-zeppelin-capability-edges.yml
  title: Apache Zeppelin Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-zeppelin-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/zeppelin/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/zeppelin/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-zeppelin/agentic-access/apache-zeppelin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-zeppelin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-zeppelin/security/apache-zeppelin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-zeppelin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-zeppelin/security/apache-zeppelin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-zeppelin-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/zeppelin
- group: docs
  title: ''
  type: Documentation
  url: https://zeppelin.apache.org/docs/latest/
- group: start
  title: ''
  type: Portal
  url: https://zeppelin.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://zeppelin.apache.org/docs/latest/quickstart/install.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/zeppelin/releases
- group: operate
  title: ''
  type: Support
  url: https://zeppelin.apache.org/community.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-zeppelin/data-license/apache-zeppelin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-zeppelin-data-license.yml
created: '2026-03-16'
description: Apache Zeppelin is a web-based notebook that enables data-driven, interactive data analytics and collaborative documents with SQL, Scala, Python, R, and more. It provides built-in data visualization, collaboration features, and interpreter integration with Apache Spark, JDBC, Python, R, Shell, and 20+ other backends. Zeppelin exposes a REST API for notebook management, interpreter configuration, and job execution. It is maintained by the Apache Software Foundation.
features:
- description: Execute code in Scala, Python, R, SQL, Shell, and 20+ languages in the same notebook.
  name: Multi-Language Support
- description: Bar, line, pie, scatter, and map charts from query results without additional tools.
  name: Built-In Visualization
- description: Real-time collaborative editing of notebooks with user management and permissions.
  name: Collaborative Notebooks
- description: Native Apache Spark interpreter for Scala, Python (PySpark), and SQL queries.
  name: Spark Integration
- description: Universal JDBC interpreter for any SQL database including MySQL, PostgreSQL, Hive.
  name: JDBC Interpreter
- description: Schedule notebook paragraphs with cron expressions for automated execution.
  name: Paragraph Scheduling
- description: Interactive input forms within notebook paragraphs for parameterized execution.
  name: Dynamic Forms
finops:
- has_sources: false
  method: generated
  name: Apache Zeppelin Finops
  primary_unit: request
  service_category: API
  slug: apache-zeppelin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-zeppelin.png
integrations:
- description: Native Spark interpreter for Scala, PySpark, and SparkSQL workloads.
  name: Apache Spark
- description: Hive JDBC and HiveQL interpreter for Hive data warehouse queries.
  name: Apache Hive
- description: Apache Flink interpreter for stream processing in Zeppelin notebooks.
  name: Apache Flink
- description: Zeppelin on Kubernetes with per-notebook pod isolation for interpreter processes.
  name: Kubernetes
- description: Elasticsearch interpreter for indexing and querying Elasticsearch data.
  name: Elasticsearch
layout: provider
modified: '2026-05-19'
name: Apache Zeppelin
nav: Providers
network: true
overview: 'Apache Zeppelin is listed with 1 API on the [APIs.io](https://apis.io/) network: Notebook API. Tagged areas include Data Analytics, Interactive Computing, Notebooks, Visualization, and Open Source.


  The Apache Zeppelin catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Zeppelin''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, and 14 more developer resources.'
plans:
- name: Apache Zeppelin Plans Pricing
  plan_count: 3
  slug: apache-zeppelin-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Apache Zeppelin Rate Limits
  slug: apache-zeppelin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Apache Zeppelin API Rules
  rule_count: 31
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 2
  slug: apache-zeppelin-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 1.62
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 45.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-zeppelin/apache-zeppelin-2026-06-20T172200.png
security:
- kind: domain-security
  name: Apache Zeppelin Domain Security
  slug: apache-zeppelin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Zeppelin Vulnerability Disclosure
  slug: apache-zeppelin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-zeppelin
tags:
- Data Analytics
- Interactive Computing
- Notebooks
- Visualization
- Open Source
- Data Visualization
use_cases:
- description: Exploratory data analysis with Spark SQL, Python, and R in a collaborative notebook.
  name: Interactive Data Exploration
- description: Rapid ML prototyping and model development with live results visualization.
  name: Data Science Prototyping
- description: Interactive SQL queries against Hive, Spark SQL, or any JDBC database.
  name: SQL Analytics
- description: Scheduled notebook execution for automated data report generation.
  name: Automated Reporting
website: https://www.apache.org/
---
