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
- description: Apache Sqoop provides a command-line interface for bulk data transfer between Hadoop and relational databases. Commands include sqoop-import for loading data into HDFS or Hive, sqoop-export for writin
  name: Apache Sqoop CLI
  slug: apache-sqoop-cli
artifact_total: 17
common:
- group: commercial
  href: https://artifacts.apis.io/apache-sqoop/plans/apache-sqoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-sqoop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-sqoop/rate-limits/apache-sqoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-sqoop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-sqoop/finops/apache-sqoop-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-sqoop-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/sqoop/blob/trunk/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-sqoop/security/apache-sqoop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-sqoop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-sqoop/security/apache-sqoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-sqoop-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/sqoop
- group: docs
  title: ''
  type: Documentation
  url: https://sqoop.apache.org/docs/1.4.7/
- group: start
  title: ''
  type: Portal
  url: https://sqoop.apache.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
created: '2026-03-16'
description: 'Apache Sqoop is a command-line tool designed for efficiently transferring bulk data between Apache Hadoop and structured data stores such as relational databases. It supports parallel import and export of data, incremental loads, and direct database connectors for MySQL, PostgreSQL, Oracle, SQL Server, and DB2. Note: Apache Sqoop has been retired to the Apache Attic as of 2021. Users are encouraged to migrate to Apache Spark or Apache NiFi.'
features:
- description: High-throughput parallel import from RDBMS to HDFS, Hive, or HBase.
  name: Bulk Import
- description: Export data from HDFS back to relational database tables.
  name: Bulk Export
- description: Delta-based incremental loading using append or lastmodified strategies.
  name: Incremental Loads
- description: Native database utility-based transfers for MySQL and PostgreSQL.
  name: Direct Import Mode
- description: Auto-create Hive tables and load imported data directly into Hive.
  name: Hive Integration
finops:
- has_sources: false
  method: generated
  name: Apache Sqoop Finops
  primary_unit: request
  service_category: API
  slug: apache-sqoop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-sqoop.png
integrations:
- description: Primary target storage for Sqoop imports via HDFS.
  name: Apache Hadoop
- description: Create and populate Hive tables from RDBMS imports.
  name: Apache Hive
- description: MySQL JDBC and direct mysqldump-based connector.
  name: MySQL
- description: Oracle JDBC connector for enterprise database data transfer.
  name: Oracle
layout: provider
modified: '2026-04-19'
name: Apache Sqoop
nav: Providers
network: true
overview: 'Apache Sqoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Big Data, Data Transfer, ETL, Hadoop, and RDBMS.


  Apache Sqoop''s developer surface includes documentation, developer portal, and 10 more developer resources.'
plans:
- name: Apache Sqoop Plans Pricing
  plan_count: 3
  slug: apache-sqoop-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Apache Sqoop Rate Limits
  slug: apache-sqoop-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: -0.02
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 15.8
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-sqoop/apache-sqoop-2026-06-20T172147.png
security:
- kind: domain-security
  name: Apache Sqoop Domain Security
  slug: apache-sqoop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Sqoop Vulnerability Disclosure
  slug: apache-sqoop-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-sqoop
tags:
- Big Data
- Data Transfer
- ETL
- Hadoop
- RDBMS
- Retired
use_cases:
- description: Load relational database data into Hadoop-based data warehouses.
  name: Data Warehouse Loading
- description: Move historical data from RDBMS to HDFS for cost-effective storage.
  name: Database Offloading
website: https://www.apache.org/
---
