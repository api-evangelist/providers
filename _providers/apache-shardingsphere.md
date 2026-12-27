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
- acting_count: 3
  human_in_the_loop: 0
  name: Apache ShardingSphere Agentic Access
  operation_count: 9
  slug: apache-shardingsphere-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://shardingsphere.example.com/api
  baseurl_source: spec
  description: The Cluster API from Apache ShardingSphere — 1 operation(s) for cluster.
  name: Apache ShardingSphere Cluster API
  slug: apache-shardingsphere-cluster-api
- baseURL: https://shardingsphere.example.com/api
  baseurl_source: spec
  description: The Databases API from Apache ShardingSphere — 2 operation(s) for databases.
  name: Apache ShardingSphere Databases API
  slug: apache-shardingsphere-databases-api
- baseURL: https://shardingsphere.example.com/api
  baseurl_source: spec
  description: The ReadwriteSplitting API from Apache ShardingSphere — 1 operation(s) for readwritesplitting.
  name: Apache ShardingSphere ReadwriteSplitting API
  slug: apache-shardingsphere-readwritesplitting-api
- baseURL: https://shardingsphere.example.com/api
  baseurl_source: spec
  description: The ShardingRules API from Apache ShardingSphere — 1 operation(s) for shardingrules.
  name: Apache ShardingSphere ShardingRules API
  slug: apache-shardingsphere-shardingrules-api
- baseURL: https://shardingsphere.example.com/api
  baseurl_source: spec
  description: The Data Sources API from Apache ShardingSphere — 1 operation(s) for data sources.
  name: Apache ShardingSphere Data Sources API
  slug: apache-shardingsphere-data-sources-api
artifact_total: 77
collections:
- collection_type: open
  name: Apache ShardingSphere REST Cluster API
  slug: open-apache-shardingsphere-cluster-api
- collection_type: open
  name: Apache ShardingSphere REST Cluster Databases API
  slug: open-apache-shardingsphere-databases-api
- collection_type: open
  name: Apache ShardingSphere REST Cluster DataSources API
  slug: open-apache-shardingsphere-datasources-api
- collection_type: open
  name: Apache ShardingSphere REST Cluster ReadwriteSplitting API
  slug: open-apache-shardingsphere-readwritesplitting-api
- collection_type: open
  name: Apache ShardingSphere REST Cluster ShardingRules API
  slug: open-apache-shardingsphere-shardingrules-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-shardingsphere/plans/apache-shardingsphere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-shardingsphere-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-shardingsphere/rate-limits/apache-shardingsphere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-shardingsphere-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-shardingsphere/finops/apache-shardingsphere-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-shardingsphere-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: agent
  href: https://artifacts.apis.io/apache-shardingsphere/agentic-access/apache-shardingsphere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-shardingsphere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-shardingsphere/security/apache-shardingsphere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-shardingsphere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-shardingsphere/security/apache-shardingsphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-shardingsphere-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/apache-shardingsphere
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/shardingsphere
- group: docs
  title: ''
  type: Documentation
  url: https://shardingsphere.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-shardingsphere/rules/apache-shardingsphere-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-shardingsphere-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-shardingsphere/vocabulary/apache-shardingsphere-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-shardingsphere-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-shardingsphere/json-ld/apache-shardingsphere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-shardingsphere-context.jsonld
created: '2026-03-16'
description: Apache ShardingSphere is an open-source ecosystem for distributed database systems providing data sharding, distributed transactions, and database governance. It supports MySQL, PostgreSQL, and other databases with transparent sharding capabilities.
examples:
- key_count: 2
  name: Apache ShardingSphere Cluster Status Example
  slug: apache-shardingsphere-cluster-status-example
- key_count: 6
  name: Apache ShardingSphere Data Source Example
  slug: apache-shardingsphere-data-source-example
- key_count: 1
  name: Apache ShardingSphere Data Source List Example
  slug: apache-shardingsphere-data-source-list-example
- key_count: 5
  name: Apache ShardingSphere Data Source Request Example
  slug: apache-shardingsphere-data-source-request-example
- key_count: 2
  name: Apache ShardingSphere Database Example
  slug: apache-shardingsphere-database-example
- key_count: 1
  name: Apache ShardingSphere Database List Example
  slug: apache-shardingsphere-database-list-example
- key_count: 1
  name: Apache ShardingSphere Database Request Example
  slug: apache-shardingsphere-database-request-example
- key_count: 4
  name: Apache ShardingSphere Instance Example
  slug: apache-shardingsphere-instance-example
- key_count: 4
  name: Apache ShardingSphere Readwrite Splitting Rule Example
  slug: apache-shardingsphere-readwrite-splitting-rule-example
- key_count: 1
  name: Apache ShardingSphere Readwrite Splitting Rule List Example
  slug: apache-shardingsphere-readwrite-splitting-rule-list-example
- key_count: 3
  name: Apache ShardingSphere Sharding Rule Example
  slug: apache-shardingsphere-sharding-rule-example
- key_count: 1
  name: Apache ShardingSphere Sharding Rule List Example
  slug: apache-shardingsphere-sharding-rule-list-example
- key_count: 3
  name: Apache ShardingSphere Sharding Strategy Example
  slug: apache-shardingsphere-sharding-strategy-example
- key_count: 4
  name: Apache ShardingSphere Sharding Table Example
  slug: apache-shardingsphere-sharding-table-example
features:
- description: Horizontal database sharding with flexible sharding algorithms
  name: Database Sharding
- description: Transparent primary/replica read-write splitting
  name: Read-Write Splitting
- description: XA and BASE distributed transaction support
  name: Distributed Transactions
- description: Transparent data encryption at the SQL layer
  name: Data Encryption
- description: Shadow database for production traffic testing
  name: Shadow Database
- description: SQL-based distributed database management language
  name: DistSQL
- description: Query across heterogeneous database instances
  name: Database Federation
finops:
- has_sources: false
  method: generated
  name: Apache ShardingSphere Finops
  primary_unit: request
  service_category: API
  slug: apache-shardingsphere-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-shardingsphere.png
integrations:
- description: MySQL-compatible sharding and proxy
  name: MySQL
- description: PostgreSQL protocol support for sharding
  name: PostgreSQL
- description: Cluster coordination and configuration storage
  name: Apache ZooKeeper
- description: ShardingSphere Spring Boot starter for Java applications
  name: Spring Boot
- description: Kubernetes operator for cloud-native deployment
  name: Kubernetes
json_schemas:
- name: ClusterStatus
  property_count: 2
  slug: apache-shardingsphere-cluster-status
- name: DataSourceList
  property_count: 1
  slug: apache-shardingsphere-data-source-list
- name: DataSourceRequest
  property_count: 5
  slug: apache-shardingsphere-data-source-request
- name: DataSource
  property_count: 6
  slug: apache-shardingsphere-data-source
- name: DatabaseList
  property_count: 1
  slug: apache-shardingsphere-database-list
- name: DatabaseRequest
  property_count: 1
  slug: apache-shardingsphere-database-request
- name: Database
  property_count: 2
  slug: apache-shardingsphere-database
- name: Instance
  property_count: 4
  slug: apache-shardingsphere-instance
- name: ReadwriteSplittingRuleList
  property_count: 1
  slug: apache-shardingsphere-readwrite-splitting-rule-list
- name: ReadwriteSplittingRule
  property_count: 4
  slug: apache-shardingsphere-readwrite-splitting-rule
- name: ShardingRuleList
  property_count: 1
  slug: apache-shardingsphere-sharding-rule-list
- name: ShardingRule
  property_count: 3
  slug: apache-shardingsphere-sharding-rule
- name: ShardingStrategy
  property_count: 3
  slug: apache-shardingsphere-sharding-strategy
- name: ShardingTable
  property_count: 4
  slug: apache-shardingsphere-sharding-table
json_structures:
- name: Apache ShardingSphere Cluster Status Structure
  property_count: 2
  slug: apache-shardingsphere-cluster-status-structure
- name: Apache ShardingSphere Data Source List Structure
  property_count: 1
  slug: apache-shardingsphere-data-source-list-structure
- name: Apache ShardingSphere Data Source Request Structure
  property_count: 5
  slug: apache-shardingsphere-data-source-request-structure
- name: Apache ShardingSphere Data Source Structure
  property_count: 6
  slug: apache-shardingsphere-data-source-structure
- name: Apache ShardingSphere Database List Structure
  property_count: 1
  slug: apache-shardingsphere-database-list-structure
- name: Apache ShardingSphere Database Request Structure
  property_count: 1
  slug: apache-shardingsphere-database-request-structure
- name: Apache ShardingSphere Database Structure
  property_count: 2
  slug: apache-shardingsphere-database-structure
- name: Apache ShardingSphere Instance Structure
  property_count: 4
  slug: apache-shardingsphere-instance-structure
- name: Apache ShardingSphere Readwrite Splitting Rule List Structure
  property_count: 1
  slug: apache-shardingsphere-readwrite-splitting-rule-list-structure
- name: Apache ShardingSphere Readwrite Splitting Rule Structure
  property_count: 4
  slug: apache-shardingsphere-readwrite-splitting-rule-structure
- name: Apache ShardingSphere Sharding Rule List Structure
  property_count: 1
  slug: apache-shardingsphere-sharding-rule-list-structure
- name: Apache ShardingSphere Sharding Rule Structure
  property_count: 3
  slug: apache-shardingsphere-sharding-rule-structure
- name: Apache ShardingSphere Sharding Strategy Structure
  property_count: 3
  slug: apache-shardingsphere-sharding-strategy-structure
- name: Apache ShardingSphere Sharding Table Structure
  property_count: 4
  slug: apache-shardingsphere-sharding-table-structure
jsonld:
- class_count: 14
  name: Apache Shardingsphere Context
  property_count: 27
  slug: apache-shardingsphere-context
layout: provider
modified: '2026-09-16'
name: Apache ShardingSphere
nav: Providers
network: true
overview: 'Apache ShardingSphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cluster API, Databases API, ReadwriteSplitting API, and 2 more. Tagged areas include Database, Distributed SQL, Read-Write Splitting, Sharding, and SQL.


  The Apache ShardingSphere catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache ShardingSphere''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: Apache ShardingSphere Plans Pricing
  plan_count: 3
  slug: apache-shardingsphere-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Apache ShardingSphere Rate Limits
  slug: apache-shardingsphere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache ShardingSphere — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-shardingsphere-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache ShardingSphere API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 7
  slug: apache-shardingsphere-spectral-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 52.1
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-shardingsphere/apache-shardingsphere-2026-06-20T172141.png
security:
- kind: domain-security
  name: Apache ShardingSphere Domain Security
  slug: apache-shardingsphere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache ShardingSphere Vulnerability Disclosure
  slug: apache-shardingsphere-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-shardingsphere
tags:
- Database
- Distributed SQL
- Read-Write Splitting
- Sharding
- SQL
- Apache
- Open Source
use_cases:
- description: Horizontally scale relational databases without changing application code
  name: Database Scale-Out
- description: Shard data by tenant ID for SaaS applications
  name: Multi-Tenant Sharding
- description: Scale read traffic with primary/replica splitting
  name: Read Scaling
- description: Online data migration between database clusters
  name: Data Migration
website: https://apache.org
---
