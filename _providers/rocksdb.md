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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RocksDB C++ library API providing key-value storage operations including Get, Put, Delete, Merge, iterators, snapshots, column families, transactions, compaction, and backup. The primary interface for
  name: RocksDB Embedded API
  slug: rocksdb-embedded-api
- description: Official Java bindings for RocksDB providing full access to the RocksDB feature set from Java applications. Used in distributed systems like Apache Kafka Streams, Flink, and Cassandra as the underlyin
  name: RocksJava API
  slug: rocksjava-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/rocksdb/plans/rocksdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocksdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rocksdb/rate-limits/rocksdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rocksdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rocksdb/finops/rocksdb-finops.yml
  title: ''
  type: FinOps
  url: finops/rocksdb-finops.yml
- group: auth
  href: https://artifacts.apis.io/rocksdb/security/rocksdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocksdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rocksdb.org/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/facebook/rocksdb
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/facebook/rocksdb/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://rocksdb.org/docs/getting-started.html
- group: build
  title: ''
  type: Examples
  url: https://github.com/facebook/rocksdb/tree/main/examples
- group: build
  title: ''
  type: PackageManager
  url: https://mvnrepository.com/artifact/org.rocksdb/rocksdbjni
- group: docs
  href: https://artifacts.apis.io/rocksdb/json-schema/rocksdb-options-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rocksdb-options-schema.json
- group: docs
  href: https://artifacts.apis.io/rocksdb/json-schema/rocksdb-key-value-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rocksdb-key-value-schema.json
- group: design
  href: https://artifacts.apis.io/rocksdb/json-structure/rocksdb-options-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/rocksdb-options-structure.json
- group: design
  href: https://artifacts.apis.io/rocksdb/json-ld/rocksdb-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rocksdb-context.jsonld
- group: design
  href: https://artifacts.apis.io/rocksdb/vocabulary/rocksdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rocksdb-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://rocksdb.org/feed.xml
created: '2025-01-01'
description: RocksDB is an embeddable persistent key-value store for fast storage, developed at Facebook (Meta) based on LevelDB. It uses a Log-Structured Merge (LSM) tree design optimized for fast, low-latency storage on flash and RAM. RocksDB provides a C++ library with language bindings for Java, Python, Ruby, Rust, and other languages, and is widely used as the storage engine inside databases, data streaming systems, and distributed key-value stores.
examples:
- key_count: 6
  name: RocksDB Get Example
  slug: rocksdb-get-example
- key_count: 6
  name: RocksDB Put Example
  slug: rocksdb-put-example
finops:
- has_sources: false
  method: generated
  name: RocksDB Finops
  primary_unit: request
  service_category: API
  slug: rocksdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocksdb.png
json_schemas:
- name: RocksDB Key-Value Entry
  property_count: 7
  slug: rocksdb-key-value
- name: RocksDB Options
  property_count: 18
  slug: rocksdb-options
json_structures:
- name: RocksDB Options Structure
  property_count: 0
  slug: rocksdb-options-structure
jsonld:
- class_count: 13
  name: Rocksdb Context
  property_count: 14
  slug: rocksdb-context
layout: provider
modified: '2026-05-02'
name: RocksDB
nav: Providers
network: true
overview: 'RocksDB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include RocksDB, Key-Value Store, Embedded Database, Storage Engine, and Open Source.


  The RocksDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RocksDB''s developer surface includes documentation, getting-started guide, code examples, engineering blog, and 12 more developer resources.'
plans:
- name: RocksDB Plans Pricing
  plan_count: 3
  slug: rocksdb-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: RocksDB Rate Limits
  slug: rocksdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RocksDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rocksdb-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 25.2
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rocksdb/rocksdb-2026-06-20T193155.png
security:
- kind: domain-security
  name: RocksDB Domain Security
  slug: rocksdb-domain-security
  summary_line: TLSv1.3
slug: rocksdb
tags:
- RocksDB
- Key-Value Store
- Embedded Database
- Storage Engine
- Open Source
website: https://rocksdb.org/
---
