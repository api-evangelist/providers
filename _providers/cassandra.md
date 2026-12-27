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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Apache Cassandra Agentic Access
  operation_count: 26
  slug: cassandra-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- description: Cassandra Query Language (CQL) is the primary interface to Apache Cassandra. Clients speak the binary CQL native protocol over TCP (default port 9042). Official drivers are maintained for Java, Python
  name: Apache Cassandra CQL Native Protocol
  slug: cassandra-cql-native-protocol
- description: HTTP/JSON REST API for Cassandra provided by the Stargate data gateway. Enables CRUD operations and SQL-like query via REST without the CQL driver.
  name: Cassandra REST API (Stargate)
  slug: cassandra-rest-api-stargate
- description: GraphQL endpoint for Cassandra, enabling flexible, typed queries and mutations against Cassandra tables through the Stargate gateway.
  name: Cassandra GraphQL API (Stargate)
  slug: cassandra-graphql-api-stargate
- description: Schemaless Document API that stores JSON documents in Cassandra, offering a MongoDB-like developer experience backed by Cassandra.
  name: Cassandra Document API (Stargate)
  slug: cassandra-document-api-stargate
- description: High-performance gRPC API for Cassandra through Stargate, designed for low-latency service-to-service communication.
  name: Cassandra gRPC API (Stargate)
  slug: cassandra-grpc-api-stargate
- description: Java Management Extensions (JMX) interface for monitoring and administering Cassandra nodes, including metrics, compaction, repairs, and configuration.
  name: Cassandra JMX Management Interface
  slug: cassandra-jmx-metrics
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Columns API from Apache Cassandra — 2 operation(s) for columns.
  name: Apache Cassandra Columns API
  slug: cassandra-columns-api
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Indexes API from Apache Cassandra — 2 operation(s) for indexes.
  name: Apache Cassandra Indexes API
  slug: cassandra-indexes-api
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Keyspaces API from Apache Cassandra — 2 operation(s) for keyspaces.
  name: Apache Cassandra Keyspaces API
  slug: cassandra-keyspaces-api
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Rows API from Apache Cassandra — 3 operation(s) for rows.
  name: Apache Cassandra Rows API
  slug: cassandra-rows-api
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Tables API from Apache Cassandra — 2 operation(s) for tables.
  name: Apache Cassandra Tables API
  slug: cassandra-tables-api
- baseURL_template: http://{host}:8082
  baseurl_source: spec_template
  description: The Types API from Apache Cassandra — 2 operation(s) for types.
  name: Apache Cassandra Types API
  slug: cassandra-types-api
artifact_total: 61
collections:
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns API
  slug: open-cassandra-columns-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns Indexes API
  slug: open-cassandra-indexes-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns Keyspaces API
  slug: open-cassandra-keyspaces-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns Rows API
  slug: open-cassandra-rows-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns Tables API
  slug: open-cassandra-tables-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate) Columns Types API
  slug: open-cassandra-types-api
- collection_type: open
  name: Apache Cassandra REST API (via Stargate)
  slug: open-cassandra
common:
- group: commercial
  href: https://artifacts.apis.io/cassandra/plans/cassandra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cassandra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cassandra/rate-limits/cassandra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cassandra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cassandra/finops/cassandra-finops.yml
  title: ''
  type: FinOps
  url: finops/cassandra-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/cassandra/blob/trunk/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/cassandra/blob/trunk/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/cassandra/agentic-access/cassandra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cassandra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cassandra/security/cassandra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cassandra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cassandra/security/cassandra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cassandra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cassandra/authentication/cassandra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cassandra-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cassandra.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://cassandra.apache.org/doc/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://cassandra.apache.org/doc/latest/cassandra/getting_started/
- group: other
  title: ''
  type: Download
  url: https://cassandra.apache.org/download/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/apache/cassandra
- group: build
  title: ''
  type: GitHub
  url: https://github.com/apache/cassandra
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/projects/CASSANDRA
- group: company
  title: ''
  type: Blog
  url: https://cassandra.apache.org/blog/
- group: operate
  title: ''
  type: Community
  url: https://cassandra.apache.org/community/
- group: other
  title: ''
  type: MailingList
  url: https://cassandra.apache.org/community/#discussions
- group: operate
  title: ''
  type: Slack
  url: https://cassandra.apache.org/community/#slack
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/cassandra
- group: other
  title: ''
  type: X
  url: https://twitter.com/cassandra
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-cassandra/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PlanetCassandra
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/_/cassandra
- group: start
  title: ''
  type: PackageRegistry
  url: https://central.sonatype.com/artifact/org.apache.cassandra/cassandra-all
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: other
  title: ''
  type: Governance
  url: https://www.apache.org/foundation/governance/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://cassandra.apache.org/_/security.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apache.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/foundation/license-faq.html
- group: other
  title: ''
  type: Ecosystem
  url: https://cassandra.apache.org/_/ecosystem.html
- group: other
  title: ''
  type: ThirdParty
  url: https://cassandra.apache.org/_/ecosystem.html
created: '2024-01-01'
description: Apache Cassandra is a highly scalable, distributed open-source NoSQL database designed to handle massive amounts of data across many commodity servers, providing high availability with no single point of failure. It is governed by the Apache Software Foundation (ASF) under the Apache License 2.0 and is used in production by Netflix, Apple, Bloomberg, Backblaze, and many others. Cassandra exposes its CQL native protocol for clients and a family of HTTP, REST, GraphQL, Document, and gRPC APIs via the Stargate data gateway.
features:
- name: Distributed
- name: Masterless
- name: Linear Scalability
- name: Multi-Datacenter Replication
- name: High Availability
- name: Fault Tolerance
- name: Tunable Consistency
- name: CQL Query Language
- name: Secondary Indexes
- name: Materialized Views
- name: User Defined Types
- name: User Defined Functions
- name: Vector Search
- name: Time Series Storage
- name: Cross-Region Replication
- name: Role Based Access Control
- name: TLS/SSL Encryption
- name: At-Rest Encryption
- name: Snapshot Backups
- name: Incremental Repairs
- name: Apache License 2.0
finops:
- has_sources: false
  method: generated
  name: Apache Cassandra Finops
  primary_unit: request
  service_category: API
  slug: cassandra-finops
  template: true
graphqls:
- description: GraphQL endpoint for Cassandra, enabling flexible, typed queries and mutations against Cassandra tables through the Stargate gateway.
  name: Apache Cassandra GraphQL API
  slug: cassandra-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cassandra.png
layout: provider
modified: '2026-04-23'
name: Apache Cassandra
nav: Providers
network: true
overview: 'Apache Cassandra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cassandra REST API (Stargate), Columns API, Indexes API, and 9 more. Tagged areas include Apache, Big Data, Database, Distributed, and NoSQL.


  The Apache Cassandra catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Cassandra''s developer surface includes authentication, documentation, getting-started guide, GitHub presence, engineering blog, Stack Overflow tag, YouTube channel, and 27 more developer resources.'
plans:
- name: Apache Cassandra Plans Pricing
  plan_count: 3
  slug: cassandra-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Apache Cassandra Rate Limits
  slug: cassandra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Apache Cassandra API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: cassandra-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    - against: base
      contribution: 4.29
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 75.0
  previous_composite: 39.2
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
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cassandra/cassandra-2026-06-20T174035.png
security:
- kind: authentication
  name: Apache Cassandra Authentication
  slug: cassandra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apache Cassandra Domain Security
  slug: cassandra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Cassandra Vulnerability Disclosure
  slug: cassandra-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cassandra
tags:
- Apache
- Big Data
- Database
- Distributed
- NoSQL
- Open Source
use_cases:
- name: Event Logging
- name: IoT Telemetry
- name: Time Series Data
- name: Product Catalogs
- name: Messaging Platforms
- name: Fraud Detection
- name: Recommendation Engines
- name: Activity Feeds
- name: Audit Logs
- name: Real-Time Analytics
- name: Mobile Application Backends
- name: Vector Similarity Search
website: https://cassandra.apache.org/
---
