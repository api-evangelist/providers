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
api_count: 2
apis:
- description: 'The Gremlin Server provides WebSocket and HTTP endpoints for submitting Gremlin traversals to a remote graph database. The HTTP API accepts POST requests with Gremlin traversal strings or bytecode at '
  name: Apache TinkerPop Gremlin Server API
  slug: apache-tinkerpop-gremlin-server-api
- description: The Gremlin graph traversal language and API provide a functional, data-flow-based language for expressing complex graph queries and mutations. Gremlin steps include vertex/edge traversals (V, E, out,
  name: Apache TinkerPop Gremlin Traversal API
  slug: apache-tinkerpop-gremlin-api
artifact_total: 24
common:
- group: commercial
  href: https://artifacts.apis.io/apache-tinkerpop/plans/apache-tinkerpop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tinkerpop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tinkerpop/rate-limits/apache-tinkerpop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tinkerpop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tinkerpop/finops/apache-tinkerpop-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tinkerpop-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/tinkerpop/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/tinkerpop/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/tinkerpop/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-tinkerpop/security/apache-tinkerpop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tinkerpop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tinkerpop/security/apache-tinkerpop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tinkerpop-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tinkerpop
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tinkerpop
- group: docs
  title: ''
  type: Documentation
  url: https://tinkerpop.apache.org/docs/current/reference/
- group: start
  title: ''
  type: Portal
  url: https://tinkerpop.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://tinkerpop.apache.org/docs/current/tutorials/getting-started/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/tinkerpop/releases
- group: operate
  title: ''
  type: Support
  url: https://groups.google.com/g/gremlin-users
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-tinkerpop/terms/apache-tinkerpop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-tinkerpop-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tinkerpop/data-license/apache-tinkerpop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-tinkerpop-data-license.yml
created: '2026-03-16'
description: Apache TinkerPop is a graph computing framework for both graph databases (OLTP) and graph analytic systems (OLAP). It provides the Gremlin graph traversal language which works with any TinkerPop-enabled graph system. TinkerPop abstracts the underlying graph database, allowing applications to work with Neo4j, Amazon Neptune, Azure Cosmos DB, JanusGraph, Amazon DynamoDB, and other graph databases using a single consistent API. It is maintained by the Apache Software Foundation.
features:
- description: Single API working across Neo4j, JanusGraph, Amazon Neptune, Azure Cosmos DB, and 20+ graph systems.
  name: Graph Database Abstraction
- description: Expressive functional graph traversal language for both queries and mutations.
  name: Gremlin Language
- description: Bulk/analytical graph processing via SparkGraphComputer for large-scale graph algorithms.
  name: OLAP Graph Processing
- description: Compact binary serialization format for efficient Gremlin traversal encoding.
  name: GraphBinary Serialization
- description: JSON-based graph serialization format for human-readable graph data exchange.
  name: GraphSON Format
- description: Standalone server hosting Gremlin traversal execution over WebSocket or HTTP.
  name: Gremlin Server
- description: Official Gremlin SDKs for Java, Python, JavaScript, Go, and .NET.
  name: Multi-Language SDKs
finops:
- has_sources: false
  method: generated
  name: Apache TinkerPop Finops
  primary_unit: request
  service_category: API
  slug: apache-tinkerpop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-tinkerpop.png
integrations:
- description: AWS managed graph database with full TinkerPop and Gremlin compatibility.
  name: Amazon Neptune
- description: Azure Cosmos DB Gremlin API for TinkerPop-compatible graph storage.
  name: Azure Cosmos DB
- description: Distributed graph database with TinkerPop/Gremlin interface and Cassandra/HBase backend.
  name: JanusGraph
- description: Neo4j TinkerPop plugin for Gremlin traversal on Neo4j graph data.
  name: Neo4j
- description: SparkGraphComputer for OLAP graph analytics on Spark clusters.
  name: Apache Spark
layout: provider
modified: '2026-04-19'
name: Apache TinkerPop
nav: Providers
network: true
overview: 'Apache TinkerPop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Graph Computing, Graph Database, Gremlin, OLAP, and OLTP.


  Apache TinkerPop''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, and 15 more developer resources.'
plans:
- name: Apache TinkerPop Plans Pricing
  plan_count: 3
  slug: apache-tinkerpop-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Apache TinkerPop Rate Limits
  slug: apache-tinkerpop-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 5.01
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 30.5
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
screenshot: https://apis.io/screenshots/apache-tinkerpop/apache-tinkerpop-2026-06-20T172154.png
security:
- kind: domain-security
  name: Apache TinkerPop Domain Security
  slug: apache-tinkerpop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache TinkerPop Vulnerability Disclosure
  slug: apache-tinkerpop-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tinkerpop
tags:
- Graph Computing
- Graph Database
- Gremlin
- OLAP
- OLTP
- Open Source
use_cases:
- description: Build and query knowledge graphs for entity relationship modeling.
  name: Knowledge Graphs
- description: Traverse and analyze social graph relationships and influence patterns.
  name: Social Network Analysis
- description: Detect fraud rings and suspicious patterns via graph relationship traversal.
  name: Fraud Detection
- description: Graph-based collaborative filtering and content recommendation.
  name: Recommendation Engines
- description: Model and query complex permission hierarchies and role relationships.
  name: Identity and Access Management
website: https://www.apache.org/
---
