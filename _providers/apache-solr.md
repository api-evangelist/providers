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
    agent_skills: verified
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Apache Solr Agentic Access
  operation_count: 21
  slug: apache-solr-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- description: The Solr Search API provides HTTP endpoints for full-text document search, including query parsers (Standard, DisMax, Extended DisMax), JSON Query DSL, faceting and JSON Facet API, spell checking, sug
  name: Apache Solr Search API
  slug: apache-solr-search-api
- description: The Solr Indexing API provides HTTP endpoints for adding, updating, and deleting documents from the search index. It supports JSON, XML, CSV, and binary Solr formats via the /update handler, atomic up
  name: Apache Solr Indexing API
  slug: apache-solr-indexing-api
- description: The Solr Config API and Request Parameters API provide REST endpoints for managing Solr's solrconfig.xml settings at runtime without server restart, including request handler configuration, search com
  name: Apache Solr Config API
  slug: apache-solr-config-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: Cluster status and properties
  name: Apache Solr Cluster API
  slug: apache-solr-cluster-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Solr Collections API provides REST endpoints for managing SolrCloud collections, shards, replicas, and aliases. It supports collection creation, deletion, modification, shard splitting, replica ma
  name: Apache Solr Collections API
  slug: apache-solr-collections-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: Search a collection
  name: Apache Solr Query API
  slug: apache-solr-query-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Solr Schema API provides REST endpoints for managing the schema of a Solr collection, including field types, fields, dynamic fields, and copy fields. The Managed Schema approach allows runtime sch
  name: Apache Solr Schema API
  slug: apache-solr-schema-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: Index, update, and delete documents
  name: Apache Solr Update API
  slug: apache-solr-update-api
artifact_total: 43
collections:
- collection_type: open
  name: Apache Solr HTTP Cluster API
  slug: open-apache-solr-cluster-api
- collection_type: open
  name: Apache Solr HTTP Cluster Collections API
  slug: open-apache-solr-collections-api
- collection_type: open
  name: Apache Solr HTTP Cluster Query API
  slug: open-apache-solr-query-api
- collection_type: open
  name: Apache Solr HTTP Cluster Schema API
  slug: open-apache-solr-schema-api
- collection_type: open
  name: Apache Solr HTTP Cluster Update API
  slug: open-apache-solr-update-api
- collection_type: open
  name: Apache Solr HTTP API
  slug: open-apache-solr
common:
- group: commercial
  href: https://artifacts.apis.io/apache-solr/plans/apache-solr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-solr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-solr/rate-limits/apache-solr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-solr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-solr/finops/apache-solr-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-solr-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-solr/capabilities/apache-solr-capability-edges.yml
  title: Apache Solr Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-solr-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/solr/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/solr/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/solr/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-solr/agentic-access/apache-solr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-solr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-solr/security/apache-solr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-solr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-solr/security/apache-solr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-solr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-solr/authentication/apache-solr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-solr-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/solr
- group: docs
  title: ''
  type: Documentation
  url: https://solr.apache.org/guide/solr/latest/
- group: start
  title: ''
  type: Portal
  url: https://solr.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://solr.apache.org/guide/solr/latest/getting-started/introduction.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/solr/releases
- group: operate
  title: ''
  type: Support
  url: https://solr.apache.org/community.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: build
  title: SolrJ Java Client
  type: SDKs
  url: https://solr.apache.org/guide/solr/latest/deployment-guide/solrj.html
- group: build
  title: Solr Kubernetes Operator
  type: SDKs
  url: https://github.com/apache/solr-operator
- group: company
  title: ''
  type: Blog
  url: https://solr.apache.org/news.html
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apache/solr-mcp
created: '2026-03-16'
description: Apache Solr is an open-source enterprise search platform built on Apache Lucene. It provides distributed indexing, replication, load-balanced querying, automated failover and recovery, and centralized configuration through SolrCloud. Solr exposes comprehensive REST/HTTP APIs for document indexing, full-text search with faceting and highlighting, schema management, collections management, and cluster operations. It is an Apache Software Foundation project used by major organizations for enterprise-scale search solutions.
features:
- description: Comprehensive full-text search with tokenization, stemming, synonyms, and relevance scoring.
  name: Full-Text Search
- description: Distributed search and indexing with automatic sharding, replication, and ZooKeeper coordination.
  name: SolrCloud
- description: Dynamic faceting including field facets, range facets, pivot facets, and JSON Facet API.
  name: Faceted Search
- description: SQL-like streaming expressions for distributed corpus analytics and aggregations.
  name: Streaming Expressions
- description: Approximate nearest neighbor (ANN) search for AI/ML vector embeddings using HNSW algorithm.
  name: Dense Vector Search
- description: Machine learning-based relevancy tuning with custom feature extraction and model training.
  name: Learning to Rank
- description: Near-real-time document retrieval before documents are committed to the index.
  name: Real-Time Get
- description: Geographic and spatial search with distance filtering and bounding box queries.
  name: Spatial Search
- description: SQL query language with JDBC support for analytics tools like Zeppelin and R.
  name: SQL Interface
finops:
- has_sources: false
  method: generated
  name: Apache Solr Finops
  primary_unit: request
  service_category: API
  slug: apache-solr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-solr.png
integrations:
- description: Distributed coordination service for SolrCloud cluster management and configuration.
  name: Apache ZooKeeper
- description: Stream ingestion via Kafka connector for real-time document indexing.
  name: Apache Kafka
- description: Solr Kubernetes Operator for cloud-native deployment and management.
  name: Kubernetes
- description: Metrics integration via Prometheus exporter for Solr cluster monitoring.
  name: Grafana
- description: Document parsing for indexing rich content like PDFs, Word documents, and HTML.
  name: Apache Tika
- description: Data flow integration for automated document ingestion pipelines.
  name: Apache NiFi
- description: Natural language processing integration for text analysis and named entity recognition.
  name: OpenNLP
layout: provider
modified: '2026-04-19'
name: Apache Solr
nav: Providers
network: true
overview: 'Apache Solr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cluster API, Collections API, Query API, and 5 more. Tagged areas include Enterprise Search, Full-Text Search, Lucene, Search, and Solr Cloud.


  The Apache Solr catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Solr''s developer surface includes authentication, documentation, developer portal, getting-started guide, release notes, support, engineering blog, and 17 more developer resources.'
plans:
- name: Apache Solr Plans Pricing
  plan_count: 3
  slug: apache-solr-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Apache Solr Rate Limits
  slug: apache-solr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Apache Solr API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: apache-solr-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: base
      contribution: 3.61
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 62.1
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 43.2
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
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-solr/apache-solr-2026-06-20T172145.png
security:
- kind: authentication
  name: Apache Solr Authentication
  slug: apache-solr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Solr Domain Security
  slug: apache-solr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Solr Vulnerability Disclosure
  slug: apache-solr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-solr
tags:
- Enterprise Search
- Full-Text Search
- Lucene
- Search
- Solr Cloud
- Open Source
- Java
use_cases:
- description: Unified enterprise search across documents, databases, web content, and file systems.
  name: Enterprise Search
- description: Product catalog search with faceting, filtering, and recommendation engines.
  name: E-Commerce Product Search
- description: Log ingestion and search for operational intelligence and security analysis.
  name: Log Analytics
- description: Semantic and similarity search using dense vector embeddings from AI models.
  name: AI/ML Vector Search
- description: Full-text search backend for CMS platforms and digital asset management systems.
  name: Content Management Search
website: https://www.apache.org/
---
