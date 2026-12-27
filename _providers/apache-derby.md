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
api_count: 1
apis:
- description: Derby provides a standard JDBC API for database operations in both embedded (org.apache.derby.jdbc.EmbeddedDriver) and client/server (org.apache.derby.jdbc.ClientDriver) modes, supporting full SQL, st
  name: Apache Derby
  slug: apache-derby
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/apache-derby/plans/apache-derby-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-derby-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-derby/rate-limits/apache-derby-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-derby-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-derby/finops/apache-derby-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-derby-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/derby/blob/trunk/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-derby/security/apache-derby-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-derby-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-derby/security/apache-derby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-derby-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://db.apache.org/derby/
- group: docs
  title: ''
  type: Documentation
  url: https://db.apache.org/derby/manuals/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://db.apache.org/derby/quick_start.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/derby
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/apache-derby
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-derby/refs/heads/main/vocabulary/apache-derby-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-derby/terms/apache-derby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-derby-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-derby/data-license/apache-derby-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-derby-data-license.yml
created: '2026-03-16'
description: Apache Derby is an open-source relational database implemented entirely in Java, formerly governed by the Apache Software Foundation (retired October 2025). It provides a small-footprint (~3.5MB) database engine with full SQL support, JDBC compliance, ACID transactions, stored procedures, and triggers. Derby operates in both embedded mode (bundled inside Java applications) and client/server mode via the Derby Network Server.
examples:
- key_count: 10
  name: Apache Derby Connection Config Example
  slug: apache-derby-connection-config-example
- key_count: 4
  name: Apache Derby Table Info Example
  slug: apache-derby-table-info-example
features:
- description: Derby can be embedded directly in Java applications as a library, providing a zero-administration database with no separate server process required.
  name: Embedded Mode
- description: Derby Network Server supports multiple concurrent JDBC clients connecting over TCP/IP using the Derby Network Client driver.
  name: Client/Server Mode
- description: Supports ANSI SQL-92 with extensions including subqueries, joins, constraints, triggers, views, stored procedures, and user-defined functions.
  name: Full SQL Support
- description: Full ACID transaction support with row-level locking, MVCC-style isolation levels, and savepoints.
  name: ACID Transactions
- description: The base Derby engine and embedded JDBC driver is approximately 3.5MB, making it suitable for desktop and embedded applications.
  name: Small Footprint
- description: Supports Java-based stored procedures and functions callable directly from SQL using standard JDBC interfaces.
  name: Java Stored Procedures
finops:
- has_sources: false
  method: generated
  name: Apache Derby Finops
  primary_unit: request
  service_category: API
  slug: apache-derby-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-derby.png
integrations:
- description: Derby provides JDBC 4.0/4.1/4.2 compliant embedded and network client drivers.
  name: JDBC
- description: Commonly used with Spring DataSource and JPA/Hibernate for test database configuration.
  name: Spring Framework
- description: Derby has a Hibernate dialect (DerbyDialect) for ORM integration.
  name: Hibernate / JPA
- description: Derby artifacts are available on Maven Central under org.apache.derby group ID.
  name: Apache Maven
- description: Eclipse IDE includes Derby as a built-in SQL explorer and development database.
  name: Eclipse IDE
json_schemas:
- name: ConnectionConfig
  property_count: 10
  slug: apache-derby-connection-config
- name: TableInfo
  property_count: 5
  slug: apache-derby-table-info
json_structures:
- name: Apache Derby Connection Config Structure
  property_count: 10
  slug: apache-derby-connection-config-structure
- name: Apache Derby Table Info Structure
  property_count: 5
  slug: apache-derby-table-info-structure
jsonld:
- class_count: 2
  name: Apache Derby Context
  property_count: 15
  slug: apache-derby-context
layout: provider
modified: '2026-09-16'
name: Apache Derby
nav: Providers
network: true
overview: 'Apache Derby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Database, Embedded, Java, and JDBC.


  The Apache Derby catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Derby''s developer surface includes developer portal, documentation, getting-started guide, Stack Overflow tag, and 13 more developer resources.'
plans:
- name: Apache Derby Plans Pricing
  plan_count: 3
  slug: apache-derby-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Apache Derby Rate Limits
  slug: apache-derby-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Derby — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-derby-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: -1.52
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 30.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 34.8
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 29.5
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-derby/apache-derby-2026-06-20T172052.png
security:
- kind: domain-security
  name: Apache Derby Domain Security
  slug: apache-derby-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Derby Vulnerability Disclosure
  slug: apache-derby-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-derby
tags:
- Apache
- Database
- Embedded
- Java
- JDBC
- Open Source
- Relational
- SQL
use_cases:
- description: Embed Derby in desktop Java applications, IDEs, or tools that need a local SQL database without a separate server.
  name: Embedded Application Database
- description: Use Derby as an in-memory or on-disk test database for Java application integration tests with JDBC.
  name: Unit and Integration Testing
- description: Use Derby as a development database when production uses a heavier RDBMS, without installing MySQL or PostgreSQL.
  name: Lightweight Development Database
- description: Use Derby as a staging database for ETL processes in Java-based data pipelines.
  name: Data Migration and ETL
website: https://apache.org
---
