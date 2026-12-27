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
  name: Apache ORC Agentic Access
  operation_count: 6
  slug: apache-orc-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 3
apis:
- baseURL_template: https://{host}/orc
  baseurl_source: spec_template
  description: The Conversion API from Apache ORC — 1 operation(s) for conversion.
  name: Apache ORC Conversion API
  slug: apache-orc-conversion-api
- baseURL_template: https://{host}/orc
  baseurl_source: spec_template
  description: The Files API from Apache ORC — 4 operation(s) for files.
  name: Apache ORC Files API
  slug: apache-orc-files-api
- baseURL_template: https://{host}/orc
  baseurl_source: spec_template
  description: The Operations API from Apache ORC — 1 operation(s) for operations.
  name: Apache ORC Operations API
  slug: apache-orc-operations-api
artifact_total: 66
collections:
- collection_type: open
  name: Apache ORC Tools Conversion API
  slug: open-apache-orc-conversion-api
- collection_type: open
  name: Apache ORC Tools Conversion Files API
  slug: open-apache-orc-files-api
- collection_type: open
  name: Apache ORC Tools Conversion Operations API
  slug: open-apache-orc-operations-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-orc/plans/apache-orc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-orc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-orc/rate-limits/apache-orc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-orc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-orc/finops/apache-orc-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-orc-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-orc/agentic-access/apache-orc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-orc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-orc/security/apache-orc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-orc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-orc/security/apache-orc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-orc-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/orc
- group: docs
  title: ''
  type: Documentation
  url: https://orc.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-orc/rules/apache-orc-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-orc-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-orc/vocabulary/apache-orc-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-orc-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-orc/json-ld/apache-orc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-orc-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://orc.apache.org/news/
created: '2026-03-16'
description: Apache ORC is a self-describing, type-aware columnar file format designed for Hadoop workloads. It provides high compression ratios and fast read performance for large-scale data processing with support for complex data types.
examples:
- key_count: 7
  name: Apache ORC Column Statistics Example
  slug: apache-orc-column-statistics-example
- key_count: 2
  name: Apache ORC Column Statistics Response Example
  slug: apache-orc-column-statistics-response-example
- key_count: 4
  name: Apache ORC Column Type Example
  slug: apache-orc-column-type-example
- key_count: 5
  name: Apache ORC Conversion Request Example
  slug: apache-orc-conversion-request-example
- key_count: 4
  name: Apache ORC Conversion Result Example
  slug: apache-orc-conversion-result-example
- key_count: 4
  name: Apache ORC File Info Example
  slug: apache-orc-file-info-example
- key_count: 1
  name: Apache ORC File List Example
  slug: apache-orc-file-list-example
- key_count: 9
  name: Apache ORC File Metadata Example
  slug: apache-orc-file-metadata-example
- key_count: 2
  name: Apache ORC Merge Request Example
  slug: apache-orc-merge-request-example
- key_count: 3
  name: Apache ORC Operation Result Example
  slug: apache-orc-operation-result-example
- key_count: 2
  name: Apache ORC Orc Schema Example
  slug: apache-orc-orc-schema-example
- key_count: 4
  name: Apache ORC Stripe Info Example
  slug: apache-orc-stripe-info-example
features:
- description: Stores data by column for efficient compression and query performance
  name: Columnar Storage
- description: Skip reading data that does not match query predicates
  name: Predicate Pushdown
- description: Read only the columns needed for a query
  name: Column Projection
- description: Full ACID transactional support when used with Apache Hive
  name: ACID Support
- description: Add, rename, and remove columns while preserving backward compatibility
  name: Schema Evolution
- description: Supports ZLIB, Snappy, LZO, LZ4, and ZSTD compression codecs
  name: Compression
finops:
- has_sources: false
  method: generated
  name: Apache ORC Finops
  primary_unit: request
  service_category: API
  slug: apache-orc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-orc.png
integrations:
- description: Native ORC support as default Hive storage format
  name: Apache Hive
- description: ORC data source support in Spark SQL
  name: Apache Spark
- description: Fast ORC reading with native vectorized reader
  name: Presto/Trino
- description: ORC file format support for batch and streaming
  name: Apache Flink
- description: ORC to Arrow conversion for in-memory analytics
  name: Apache Arrow
json_schemas:
- name: ColumnStatisticsResponse
  property_count: 2
  slug: apache-orc-column-statistics-response
- name: ColumnStatistics
  property_count: 7
  slug: apache-orc-column-statistics
- name: ColumnType
  property_count: 4
  slug: apache-orc-column-type
- name: ConversionRequest
  property_count: 5
  slug: apache-orc-conversion-request
- name: ConversionResult
  property_count: 4
  slug: apache-orc-conversion-result
- name: FileInfo
  property_count: 4
  slug: apache-orc-file-info
- name: FileList
  property_count: 1
  slug: apache-orc-file-list
- name: FileMetadata
  property_count: 9
  slug: apache-orc-file-metadata
- name: MergeRequest
  property_count: 2
  slug: apache-orc-merge-request
- name: OperationResult
  property_count: 3
  slug: apache-orc-operation-result
- name: OrcSchema
  property_count: 2
  slug: apache-orc-orc-schema
- name: StripeInfo
  property_count: 4
  slug: apache-orc-stripe-info
json_structures:
- name: Apache ORC Column Statistics Response Structure
  property_count: 2
  slug: apache-orc-column-statistics-response-structure
- name: Apache ORC Column Statistics Structure
  property_count: 7
  slug: apache-orc-column-statistics-structure
- name: Apache ORC Column Type Structure
  property_count: 4
  slug: apache-orc-column-type-structure
- name: Apache ORC Conversion Request Structure
  property_count: 5
  slug: apache-orc-conversion-request-structure
- name: Apache ORC Conversion Result Structure
  property_count: 4
  slug: apache-orc-conversion-result-structure
- name: Apache ORC File Info Structure
  property_count: 4
  slug: apache-orc-file-info-structure
- name: Apache ORC File List Structure
  property_count: 1
  slug: apache-orc-file-list-structure
- name: Apache ORC File Metadata Structure
  property_count: 9
  slug: apache-orc-file-metadata-structure
- name: Apache ORC Merge Request Structure
  property_count: 2
  slug: apache-orc-merge-request-structure
- name: Apache ORC Operation Result Structure
  property_count: 3
  slug: apache-orc-operation-result-structure
- name: Apache ORC Orc Schema Structure
  property_count: 2
  slug: apache-orc-orc-schema-structure
- name: Apache ORC Stripe Info Structure
  property_count: 4
  slug: apache-orc-stripe-info-structure
jsonld:
- class_count: 12
  name: Apache Orc Context
  property_count: 37
  slug: apache-orc-context
layout: provider
modified: '2026-05-19'
name: Apache ORC
nav: Providers
network: true
overview: 'Apache ORC is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Conversion API, Files API, and Operations API. Tagged areas include Big Data, Columnar Storage, Compression, File Format, and Hadoop.


  The Apache ORC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache ORC''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Apache ORC Plans Pricing
  plan_count: 3
  slug: apache-orc-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Apache ORC Rate Limits
  slug: apache-orc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache ORC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-orc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Apache ORC API Rules
  rule_count: 14
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 7
  slug: apache-orc-spectral-rules
score:
  band: emerging
  composite: 21.7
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
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 23.1
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/apache-orc/apache-orc-2026-06-20T172130.png
security:
- kind: domain-security
  name: Apache ORC Domain Security
  slug: apache-orc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache ORC Vulnerability Disclosure
  slug: apache-orc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-orc
tags:
- Big Data
- Columnar Storage
- Compression
- File Format
- Hadoop
- Apache
- Open Source
use_cases:
- description: Store Hive tables in highly efficient ORC format
  name: Hive Data Warehousing
- description: Process large ORC datasets with Apache Spark SQL
  name: Spark Analytics
- description: Fast analytical queries over ORC files with Presto or Trino
  name: Presto/Trino Queries
- description: Efficient columnar storage for data lake architectures
  name: Data Lake Storage
website: https://www.apache.org/
---
