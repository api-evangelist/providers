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
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Apache Hudi Agentic Access
  operation_count: 5
  slug: apache-hudi-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Java API for writing Hudi tables with upserts, inserts, and deletes, plus timeline management, compaction, and Spark/Flink DataSource integration APIs.
  name: Apache Hudi Java API
  slug: apache-hudi-java-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Hudi table management operations
  name: Apache Hudi Tables API
  slug: apache-hudi-tables-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Hudi timeline and commit operations
  name: Apache Hudi Timeline API
  slug: apache-hudi-timeline-api
artifact_total: 51
collections:
- collection_type: open
  name: Apache Hudi Timeline Server Tables API
  slug: open-apache-hudi-tables-api
- collection_type: open
  name: Apache Hudi Server Tables Timeline API
  slug: open-apache-hudi-timeline-api
- collection_type: open
  name: Apache Hudi Timeline Server API
  slug: open-apache-hudi-timeline
common:
- group: commercial
  href: https://artifacts.apis.io/apache-hudi/plans/apache-hudi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-hudi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-hudi/rate-limits/apache-hudi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-hudi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-hudi/finops/apache-hudi-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-hudi-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/hudi/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/hudi/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/hudi/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-hudi/agentic-access/apache-hudi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-hudi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-hudi/security/apache-hudi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-hudi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-hudi/security/apache-hudi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-hudi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-hudi
- group: docs
  title: ''
  type: Documentation
  url: https://hudi.apache.org/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://hudi.apache.org/docs/quick-start-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/hudi
- group: design
  href: https://artifacts.apis.io/apache-hudi/rules/apache-hudi-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-hudi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-hudi/vocabulary/apache-hudi-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-hudi-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://hudi.apache.org/ecosystem/
- group: company
  title: ''
  type: Blog
  url: https://hudi.apache.org/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/apache-hudi/terms/apache-hudi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-hudi-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-hudi/data-license/apache-hudi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-hudi-data-license.yml
created: '2026-03-16'
description: Apache Hudi is a data lake platform that provides incremental data processing primitives including upserts and incremental queries. It manages storage of large analytical datasets on distributed file systems with ACID transactions, timeline-based versioning, and integrations for Spark, Flink, and Hive.
examples:
- key_count: 4
  name: Hudi Cleanconfig Example
  slug: hudi-cleanconfig-example
- key_count: 6
  name: Hudi Commitmetadata Example
  slug: hudi-commitmetadata-example
- key_count: 7
  name: Hudi Huditable Example
  slug: hudi-huditable-example
- key_count: 4
  name: Hudi Queryconfig Example
  slug: hudi-queryconfig-example
- key_count: 3
  name: Hudi Timelineinstant Example
  slug: hudi-timelineinstant-example
- key_count: 5
  name: Hudi Writeconfig Example
  slug: hudi-writeconfig-example
features:
- description: Atomically insert or update records in data lake tables with ACID guarantees using record keys.
  name: ACID Upserts
- description: Immutable commit timeline tracking all mutations for time travel, rollback, and incremental queries.
  name: Hudi Timeline
- description: Query only the data changed since a given commit timestamp for efficient streaming ingestion.
  name: Incremental Queries
- description: COW table type rewrites entire Parquet files on upsert for read-optimized query performance.
  name: Copy-On-Write Tables
- description: MOR table type appends delta logs for fast writes with compaction-based read optimization.
  name: Merge-On-Read Tables
- description: Built-in cleaning, compaction, clustering, and indexing services for table maintenance.
  name: Table Services
- description: Read and write Hudi tables from Apache Spark, Flink, Hive, Presto, Trino, and Athena.
  name: Multi-Engine Support
- description: Support for adding, renaming, and dropping columns with backward-compatible schema evolution.
  name: Schema Evolution
finops:
- has_sources: false
  method: generated
  name: Apache Hudi Finops
  primary_unit: request
  service_category: API
  slug: apache-hudi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-hudi.png
integrations:
- description: Primary write and read engine with Hudi DataSource and Spark SQL extensions.
  name: Apache Spark
- description: Flink sink and source connectors for streaming writes and incremental reads.
  name: Apache Flink
- description: Hive Metastore sync for making Hudi tables queryable from HiveQL.
  name: Apache Hive
- description: Native Hudi input format support for querying Hudi tables from Presto and Trino.
  name: Presto / Trino
- description: Athena supports reading Hudi COW and MOR tables stored in Amazon S3.
  name: AWS Athena
json_schemas:
- name: CleanConfig
  property_count: 4
  slug: hudi-cleanconfig
- name: CommitMetadata
  property_count: 6
  slug: hudi-commitmetadata
- name: HudiTable
  property_count: 7
  slug: hudi-huditable
- name: QueryConfig
  property_count: 4
  slug: hudi-queryconfig
- name: TimelineInstant
  property_count: 3
  slug: hudi-timelineinstant
- name: WriteConfig
  property_count: 5
  slug: hudi-writeconfig
json_structures:
- name: Hudi Cleanconfig Structure
  property_count: 4
  slug: hudi-cleanconfig-structure
- name: Hudi Commitmetadata Structure
  property_count: 6
  slug: hudi-commitmetadata-structure
- name: Hudi Huditable Structure
  property_count: 7
  slug: hudi-huditable-structure
- name: Hudi Queryconfig Structure
  property_count: 4
  slug: hudi-queryconfig-structure
- name: Hudi Timelineinstant Structure
  property_count: 3
  slug: hudi-timelineinstant-structure
- name: Hudi Writeconfig Structure
  property_count: 5
  slug: hudi-writeconfig-structure
jsonld:
- class_count: 25
  name: Apache Hudi Timeline Context
  property_count: 0
  slug: apache-hudi-timeline-context
layout: provider
modified: '2026-05-19'
name: Apache Hudi
nav: Providers
network: true
overview: 'Apache Hudi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Tables API, Timeline API, and 1 more. Tagged areas include ACID, Apache, Big Data, Data Lake, and Incremental Processing.


  The Apache Hudi catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Hudi''s developer surface includes documentation, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: Apache Hudi Plans Pricing
  plan_count: 3
  slug: apache-hudi-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Apache Hudi Rate Limits
  slug: apache-hudi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Hudi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-hudi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache Hudi API Rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 9
  slug: apache-hudi-spectral-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 0.44
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 53.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 36.1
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
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-hudi/apache-hudi-2026-06-20T172109.png
security:
- kind: domain-security
  name: Apache Hudi Domain Security
  slug: apache-hudi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Hudi Vulnerability Disclosure
  slug: apache-hudi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-hudi
tags:
- ACID
- Apache
- Big Data
- Data Lake
- Incremental Processing
- Lakehouse
- Open Source
use_cases:
- description: Ingest change data capture (CDC) events from databases into data lake tables with upsert support.
  name: CDC Pipeline Ingestion
- description: Build near-real-time data lake pipelines with Spark Structured Streaming or Flink.
  name: Streaming Data Lake
- description: Manage storage costs with automated cleaning, compaction, and clustering of Hudi tables.
  name: Data Lake Maintenance
- description: Build incremental ETL pipelines that process only changed data since the last run.
  name: Incremental ETL
- description: Implement GDPR right-to-erasure by deleting records from Hudi tables with delete operations.
  name: Regulatory Data Retention
website: https://www.apache.org/
---
