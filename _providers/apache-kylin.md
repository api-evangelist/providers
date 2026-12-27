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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Apache Kylin Agentic Access
  operation_count: 11
  slug: apache-kylin-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: The Kylin JDBC driver provides SQL-over-Kylin access for BI tools and SQL clients, enabling standard JDBC connectivity to Kylin OLAP cubes.
  name: Apache Kylin JDBC Driver
  slug: jdbc-driver
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: User authentication
  name: Apache Kylin Authentication API
  slug: apache-kylin-authentication-api
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: Build job management
  name: Apache Kylin Jobs API
  slug: apache-kylin-jobs-api
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: Data model management
  name: Apache Kylin Models API
  slug: apache-kylin-models-api
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: Project management
  name: Apache Kylin Projects API
  slug: apache-kylin-projects-api
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: SQL query execution
  name: Apache Kylin Query API
  slug: apache-kylin-query-api
- baseURL: http://localhost:7070/kylin/api
  baseurl_source: spec
  description: Table and datasource management
  name: Apache Kylin Tables API
  slug: apache-kylin-tables-api
artifact_total: 65
collections:
- collection_type: open
  name: Apache Kylin REST Authentication API
  slug: open-apache-kylin-authentication-api
- collection_type: open
  name: Apache Kylin REST Authentication Jobs API
  slug: open-apache-kylin-jobs-api
- collection_type: open
  name: Apache Kylin REST Authentication Models API
  slug: open-apache-kylin-models-api
- collection_type: open
  name: Apache Kylin REST Authentication Projects API
  slug: open-apache-kylin-projects-api
- collection_type: open
  name: Apache Kylin REST Authentication Query API
  slug: open-apache-kylin-query-api
- collection_type: open
  name: Apache Kylin REST Authentication Tables API
  slug: open-apache-kylin-tables-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apache-kylin/overview
- group: commercial
  href: https://artifacts.apis.io/apache-kylin/plans/apache-kylin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-kylin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-kylin/rate-limits/apache-kylin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-kylin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-kylin/finops/apache-kylin-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-kylin-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-kylin/capabilities/apache-kylin-capability-edges.yml
  title: Apache Kylin Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-kylin-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/kylin/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/kylin/blob/kylin5/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-kylin/agentic-access/apache-kylin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-kylin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-kylin/security/apache-kylin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-kylin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-kylin/security/apache-kylin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-kylin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-kylin/authentication/apache-kylin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-kylin-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/kylin
- group: docs
  title: ''
  type: Documentation
  url: https://kylin.apache.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://kylin.apache.org/docs/tutorial/kylin_sample.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  title: ''
  type: Versioning
  url: https://kylin.apache.org/download/
- group: design
  href: https://artifacts.apis.io/apache-kylin/rules/apache-kylin-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-kylin-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-kylin/vocabulary/apache-kylin-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-kylin-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-kylin/terms/apache-kylin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-kylin-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-kylin/data-license/apache-kylin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-kylin-data-license.yml
created: '2026-03-16'
description: Apache Kylin is an open-source distributed analytics engine designed to provide a SQL interface and multi-dimensional analysis (OLAP) on large-scale datasets. It provides sub-second query latency on trillion-record datasets via pre-computed cubes and works on top of Hadoop, Spark, and cloud storage.
examples:
- key_count: 2
  name: Rest Api Auth Response Example
  slug: rest-api-auth-response-example
- key_count: 9
  name: Rest Api Job Example
  slug: rest-api-job-example
- key_count: 4
  name: Rest Api Model Example
  slug: rest-api-model-example
- key_count: 3
  name: Rest Api Project Example
  slug: rest-api-project-example
- key_count: 2
  name: Rest Api Project Request Example
  slug: rest-api-project-request-example
- key_count: 5
  name: Rest Api Query Request Example
  slug: rest-api-query-request-example
- key_count: 10
  name: Rest Api Query Response Example
  slug: rest-api-query-response-example
- key_count: 4
  name: Rest Api Table Example
  slug: rest-api-table-example
features:
- description: Pre-computed cubes enable sub-second query response on trillion-record datasets.
  name: Sub-Second OLAP Queries
- description: ANSI SQL interface for business analysts using existing SQL skills.
  name: SQL Interface
- description: Build cubes with aggregates pre-calculated for instant query response.
  name: Cube Pre-computation
- description: Works on top of Hadoop, Spark, and cloud object storage.
  name: Hadoop and Cloud Integration
- description: Standard JDBC and ODBC drivers for BI tool integration.
  name: JDBC/ODBC Drivers
- description: Incremental cube building with date-range segment management.
  name: Segment Management
- description: Project-based multi-tenancy for isolating datasets and access.
  name: Multi-Tenancy
finops:
- has_sources: false
  method: generated
  name: Apache Kylin Finops
  primary_unit: request
  service_category: API
  slug: apache-kylin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-kylin.png
integrations:
- description: Reads from HDFS and executes MapReduce cube builds on Hadoop.
  name: Apache Hadoop
- description: Spark-based cube building for faster and more efficient data processing.
  name: Apache Spark
- description: Hive metastore integration for table schema and metadata.
  name: Apache Hive
- description: HBase storage for pre-computed cube data.
  name: Apache HBase
- description: Native Tableau connector via Kylin JDBC driver.
  name: Tableau
- description: Apache Superset integration via JDBC for self-service analytics.
  name: Apache Superset
- type: Blog
  url: https://kylin.apache.org/blog/rss.xml
json_schemas:
- name: AuthResponse
  property_count: 2
  slug: rest-api-auth-response
- name: Job
  property_count: 9
  slug: rest-api-job
- name: Model
  property_count: 4
  slug: rest-api-model
- name: ProjectRequest
  property_count: 2
  slug: rest-api-project-request
- name: Project
  property_count: 3
  slug: rest-api-project
- name: QueryRequest
  property_count: 5
  slug: rest-api-query-request
- name: QueryResponse
  property_count: 10
  slug: rest-api-query-response
- name: Table
  property_count: 4
  slug: rest-api-table
json_structures:
- name: Rest Api Auth Response Structure
  property_count: 2
  slug: rest-api-auth-response-structure
- name: Rest Api Job Structure
  property_count: 9
  slug: rest-api-job-structure
- name: Rest Api Model Structure
  property_count: 4
  slug: rest-api-model-structure
- name: Rest Api Project Request Structure
  property_count: 2
  slug: rest-api-project-request-structure
- name: Rest Api Project Structure
  property_count: 3
  slug: rest-api-project-structure
- name: Rest Api Query Request Structure
  property_count: 5
  slug: rest-api-query-request-structure
- name: Rest Api Query Response Structure
  property_count: 10
  slug: rest-api-query-response-structure
- name: Rest Api Table Structure
  property_count: 4
  slug: rest-api-table-structure
jsonld:
- class_count: 10
  name: Apache Kylin Rest Api Context
  property_count: 29
  slug: apache-kylin-rest-api-context
layout: provider
modified: '2026-05-19'
name: Apache Kylin
nav: Providers
network: true
overview: 'Apache Kylin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Jobs API, Models API, and 4 more. Tagged areas include Analytics, Big Data, cube, OLAP, and Open Source.


  The Apache Kylin catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Kylin''s developer surface includes authentication, documentation, getting-started guide, and 20 more developer resources.'
plans:
- name: Apache Kylin Plans Pricing
  plan_count: 3
  slug: apache-kylin-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Apache Kylin Rate Limits
  slug: apache-kylin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Kylin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-kylin-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Apache Kylin API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 6
  slug: apache-kylin-spectral-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: 0.31
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 58.4
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-kylin/apache-kylin-2026-06-20T172119.png
security:
- kind: authentication
  name: Apache Kylin Authentication
  slug: apache-kylin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Kylin Domain Security
  slug: apache-kylin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Kylin Vulnerability Disclosure
  slug: apache-kylin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-kylin
tags:
- Analytics
- Big Data
- cube
- OLAP
- Open Source
- SQL
use_cases:
- description: Accelerate slow Hive or Spark queries with Kylin cube pre-computation.
  name: Data Warehouse Query Acceleration
- description: Connect Tableau, PowerBI, and Superset to Kylin via JDBC for analytics.
  name: BI Tool Integration
- description: Stream data into Kylin incrementally for near-real-time OLAP analytics.
  name: Real-Time OLAP
- description: Generate business reports over trillion-record datasets in seconds.
  name: Large-Scale Reporting
website: https://www.apache.org/
---
