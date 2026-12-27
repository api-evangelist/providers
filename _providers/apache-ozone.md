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
- acting_count: 4
  human_in_the_loop: 0
  name: Apache Ozone Agentic Access
  operation_count: 9
  slug: apache-ozone-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 2
apis:
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Buckets API from Apache Ozone — 2 operation(s) for buckets.
  name: Apache Ozone Buckets API
  slug: apache-ozone-buckets-api
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Objects API from Apache Ozone — 1 operation(s) for objects.
  name: Apache Ozone Objects API
  slug: apache-ozone-objects-api
artifact_total: 43
collections:
- collection_type: open
  name: Apache Ozone S3-Compatible Buckets API
  slug: open-apache-ozone-buckets-api
- collection_type: open
  name: Apache Ozone S3-Compatible Buckets Objects API
  slug: open-apache-ozone-objects-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-ozone/plans/apache-ozone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-ozone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-ozone/rate-limits/apache-ozone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-ozone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-ozone/finops/apache-ozone-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-ozone-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-ozone/agentic-access/apache-ozone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-ozone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-ozone/security/apache-ozone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-ozone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-ozone/security/apache-ozone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-ozone-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/ozone
- group: docs
  title: ''
  type: Documentation
  url: https://ozone.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-ozone/rules/apache-ozone-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-ozone-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-ozone/vocabulary/apache-ozone-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-ozone-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-ozone/json-ld/apache-ozone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-ozone-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://ozone.apache.org/blog/rss.xml
created: '2026-03-16'
description: Apache Ozone is a scalable, redundant, and distributed object store optimized for big data workloads. It provides an S3-compatible interface and a Hadoop-compatible file system interface for seamless integration with existing big data tools.
examples:
- key_count: 3
  name: Apache Ozone Bucket Example
  slug: apache-ozone-bucket-example
- key_count: 2
  name: Apache Ozone List All My Buckets Result Example
  slug: apache-ozone-list-all-my-buckets-result-example
- key_count: 6
  name: Apache Ozone List Objects Result Example
  slug: apache-ozone-list-objects-result-example
- key_count: 6
  name: Apache Ozone Object Example
  slug: apache-ozone-object-example
- key_count: 2
  name: Apache Ozone Owner Example
  slug: apache-ozone-owner-example
features:
- description: Fully compatible with Amazon S3 API for object storage operations
  name: S3-Compatible API
- description: Hadoop-compatible file system interface (o3fs, ofs) for existing Hadoop workloads
  name: HDFS-Compatible
- description: Volume/bucket hierarchy with multi-tenant access controls
  name: Multi-Tenant
- description: Configurable replication for data durability
  name: Replication
- description: Erasure coding support for storage efficiency
  name: Erasure Coding
- description: Scale to billions of files with petabytes of data
  name: Scalability
finops:
- has_sources: false
  method: generated
  name: Apache Ozone Finops
  primary_unit: request
  service_category: API
  slug: apache-ozone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-ozone.png
integrations:
- description: Native HDFS-compatible file system integration
  name: Apache Hadoop
- description: Direct Spark data source for reading and writing ORC/Parquet
  name: Apache Spark
- description: Hive metastore integration for data lake querying
  name: Apache Hive
- description: Compatible with AWS SDK for S3 operations
  name: Amazon S3 SDK
- description: Container-native deployment with CSI driver support
  name: Kubernetes
json_schemas:
- name: Bucket
  property_count: 3
  slug: apache-ozone-bucket
- name: ListAllMyBucketsResult
  property_count: 2
  slug: apache-ozone-list-all-my-buckets-result
- name: ListObjectsResult
  property_count: 6
  slug: apache-ozone-list-objects-result
- name: Object
  property_count: 6
  slug: apache-ozone-object
- name: Owner
  property_count: 2
  slug: apache-ozone-owner
json_structures:
- name: Apache Ozone Bucket Structure
  property_count: 3
  slug: apache-ozone-bucket-structure
- name: Apache Ozone List All My Buckets Result Structure
  property_count: 2
  slug: apache-ozone-list-all-my-buckets-result-structure
- name: Apache Ozone List Objects Result Structure
  property_count: 6
  slug: apache-ozone-list-objects-result-structure
- name: Apache Ozone Object Structure
  property_count: 6
  slug: apache-ozone-object-structure
- name: Apache Ozone Owner Structure
  property_count: 2
  slug: apache-ozone-owner-structure
jsonld:
- class_count: 5
  name: Apache Ozone Context
  property_count: 16
  slug: apache-ozone-context
layout: provider
modified: '2026-05-19'
name: Apache Ozone
nav: Providers
network: true
overview: 'Apache Ozone is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Buckets API and Objects API. Tagged areas include Distributed Storage, Hadoop, Object Storage, S3 Compatible, and Apache.


  The Apache Ozone catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Ozone''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Apache Ozone Plans Pricing
  plan_count: 3
  slug: apache-ozone-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Apache Ozone Rate Limits
  slug: apache-ozone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Ozone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-ozone-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache Ozone API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 5
  slug: apache-ozone-spectral-rules
score:
  band: emerging
  composite: 21.3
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
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 23.6
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 21.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
screenshot: https://apis.io/screenshots/apache-ozone/apache-ozone-2026-06-20T172131.png
security:
- kind: domain-security
  name: Apache Ozone Domain Security
  slug: apache-ozone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Ozone Vulnerability Disclosure
  slug: apache-ozone-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-ozone
tags:
- Distributed Storage
- Hadoop
- Object Storage
- S3 Compatible
- Apache
- Open Source
use_cases:
- description: Store raw data in a highly scalable and S3-compatible data lake
  name: Data Lake Storage
- description: Replace HDFS with Ozone for petabyte-scale Hadoop clusters
  name: Hadoop Migration
- description: Use S3-compatible API for application file and media storage
  name: Application Object Storage
- description: Cost-effective backup and long-term data archival
  name: Backup and Archive
website: https://www.apache.org/
---
