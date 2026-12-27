---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 7
  name: Stardog Agentic Access
  operation_count: 201
  slug: stardog-agentic-access
  summary_line: 201 operations · 108 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Comprehensive HTTP API for managing Stardog databases, executing SPARQL queries, running transactions, managing users and roles, and administering the server. Authentication supports HTTP Basic over S
  name: Stardog HTTP API
  slug: http-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for database checkpoints
  name: Stardog Checkpoints API
  slug: stardog-checkpoints-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Cluster administration operations
  name: Stardog Cluster Admin API
  slug: stardog-cluster-admin-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for working with cached data
  name: Stardog Data Caching API
  slug: stardog-data-caching-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for managing data sources, which are used by virtual graphs
  name: Stardog Data Sources API
  slug: stardog-data-sources-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Database administration operations
  name: Stardog DB Admin API
  slug: stardog-db-admin-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations on named graphs as detailed in https://www.w3.org/TR/sparql11-http-rdf-update/
  name: Stardog Graph Store Protocol API
  slug: stardog-graph-store-protocol-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: The Integrity Constraints / SHACL API from Stardog — 5 operation(s) for integrity constraints / shacl.
  name: Stardog Integrity Constraints / SHACL API
  slug: stardog-integrity-constraints-shacl-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for managing the Knowledge Catalog module
  name: Stardog Knowledge Catalog API
  slug: stardog-knowledge-catalog-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: The Matcher, aligning schemas from various data sources API from Stardog — 1 operation(s) for matcher, aligning schemas from various data sources.
  name: Stardog Matcher, aligning schemas from various data sources API
  slug: stardog-matcher-aligning-schemas-from-various-data-sources-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations relating to monitoring processes on the server
  name: Stardog Monitoring API
  slug: stardog-monitoring-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations on system permissions
  name: Stardog Permissions API
  slug: stardog-permissions-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations relating to queries running on the server
  name: Stardog Queries API
  slug: stardog-queries-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for interacting with the inference engine
  name: Stardog Reasoning API
  slug: stardog-reasoning-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations on system roles
  name: Stardog Roles API
  slug: stardog-roles-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Server administration operations. May require superuser permissions
  name: Stardog Server Admin API
  slug: stardog-server-admin-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: The Server Status/Metrics API from Stardog — 3 operation(s) for server status/metrics.
  name: Stardog Server Status/Metrics API
  slug: stardog-server-status-metrics-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: SPARQL Update Queries
  name: Stardog SPARQL API
  slug: stardog-sparql-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations relating to user-defined functions stored on the server
  name: Stardog Stored Functions API
  slug: stardog-stored-functions-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Transactional operations
  name: Stardog Transactions API
  slug: stardog-transactions-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations on system users
  name: Stardog Users API
  slug: stardog-users-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for virtualizing structured data
  name: Stardog Virtual Graphs API
  slug: stardog-virtual-graphs-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for virtualizing structured data on external compute engines
  name: Stardog Virtual Graphs External Compute API
  slug: stardog-virtual-graphs-external-compute-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: Operations for running Entity Resolution
  name: Stardog Entity Resolution API
  slug: stardog-entity-resolution-api
- baseURL: https://cloud.stardog.com
  baseurl_source: declared
  description: GraphQL Queries
  name: Stardog Graph QL API
  slug: stardog-graph-ql-api
artifact_total: 54
collections:
- collection_type: open
  name: Stardog HTTP Checkpoints API
  slug: open-stardog-checkpoints-api
- collection_type: open
  name: Stardog HTTP Checkpoints Cluster Admin API
  slug: open-stardog-cluster-admin-api
- collection_type: open
  name: Stardog HTTP Checkpoints Data Caching API
  slug: open-stardog-data-caching-api
- collection_type: open
  name: Stardog HTTP Checkpoints Data Sources API
  slug: open-stardog-data-sources-api
- collection_type: open
  name: Stardog HTTP Checkpoints DB Admin API
  slug: open-stardog-db-admin-api
- collection_type: open
  name: Stardog HTTP Checkpoints EntityResolution API
  slug: open-stardog-entityresolution-api
- collection_type: open
  name: Stardog HTTP Checkpoints Graph Store Protocol API
  slug: open-stardog-graph-store-protocol-api
- collection_type: open
  name: Stardog HTTP Checkpoints GraphQL API
  slug: open-stardog-graphql-api
- collection_type: open
  name: Stardog HTTP Checkpoints Integrity Constraints / SHACL API
  slug: open-stardog-integrity-constraints-shacl-api
- collection_type: open
  name: Stardog HTTP Checkpoints Knowledge Catalog API
  slug: open-stardog-knowledge-catalog-api
- collection_type: open
  name: Stardog HTTP Checkpoints Matcher, aligning schemas from various data sources API
  slug: open-stardog-matcher-aligning-schemas-from-various-data-sources-api
- collection_type: open
  name: Stardog HTTP Checkpoints Monitoring API
  slug: open-stardog-monitoring-api
- collection_type: open
  name: Stardog HTTP Checkpoints Permissions API
  slug: open-stardog-permissions-api
- collection_type: open
  name: Stardog HTTP Checkpoints Queries API
  slug: open-stardog-queries-api
- collection_type: open
  name: Stardog HTTP Checkpoints Reasoning API
  slug: open-stardog-reasoning-api
- collection_type: open
  name: Stardog HTTP Checkpoints Roles API
  slug: open-stardog-roles-api
- collection_type: open
  name: Stardog HTTP Checkpoints Server Admin API
  slug: open-stardog-server-admin-api
- collection_type: open
  name: Stardog HTTP Checkpoints Server Status/Metrics API
  slug: open-stardog-server-status-metrics-api
- collection_type: open
  name: Stardog HTTP Checkpoints SPARQL API
  slug: open-stardog-sparql-api
- collection_type: open
  name: Stardog HTTP Checkpoints Stored Functions API
  slug: open-stardog-stored-functions-api
- collection_type: open
  name: Stardog HTTP Checkpoints Transactions API
  slug: open-stardog-transactions-api
- collection_type: open
  name: Stardog HTTP Checkpoints Users API
  slug: open-stardog-users-api
- collection_type: open
  name: Stardog HTTP Checkpoints Virtual Graphs API
  slug: open-stardog-virtual-graphs-api
- collection_type: open
  name: Stardog HTTP Checkpoints Virtual Graphs External Compute API
  slug: open-stardog-virtual-graphs-external-compute-api
- collection_type: open
  name: Stardog HTTP API
  slug: open-stardog
common:
- group: other
  href: https://artifacts.apis.io/stardog/capabilities/stardog-capability-edges.yml
  title: Stardog Business Capability Map
  type: CapabilityMap
  url: capabilities/stardog-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stardog/agentic-access/stardog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stardog-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stardog/security/stardog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stardog-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stardog/security/stardog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stardog-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stardog-union
- group: company
  title: ''
  type: Website
  url: https://www.stardog.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stardog.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stardog.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://cloud.stardog.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/stardog-union
- group: company
  title: ''
  type: Blog
  url: https://www.stardog.com/blog/
created: '2026-05-11'
description: Stardog is an enterprise knowledge graph platform that unifies data across silos using a semantic data layer combining knowledge graphs, virtualization, inference, and AI. The platform enables organizations to query data via SPARQL, GraphQL, and natural language while supporting RDF, OWL reasoning, and virtual graphs over relational sources. Stardog exposes a comprehensive HTTP API for database, query, transaction, and admin operations using HTTP Basic or OAuth Bearer authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stardog.png
layout: provider
modified: '2026-05-11'
name: Stardog
nav: Providers
network: true
overview: 'Stardog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Checkpoints API, Cluster Admin API, Data Caching API, and 22 more. Tagged areas include Knowledge Graph, Graph Database, Semantic Web, SPARQL, and Data Virtualization.


  The Stardog catalog on APIs.io includes 1 Spectral governance ruleset.


  Stardog''s developer surface includes documentation, pricing, signup flow, GitHub presence, engineering blog, and 6 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Stardog API Rules
  rule_count: 46
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 6
  slug: stardog-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 50.1
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 24
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stardog/stardog-2026-06-20T194510.png
security:
- kind: domain-security
  name: Stardog Domain Security
  slug: stardog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stardog Trust Center
  slug: stardog-trust-center
  summary_line: SOC 2
slug: stardog
tags:
- Knowledge Graph
- Graph Database
- Semantic Web
- SPARQL
- Data Virtualization
- Enterprise Data
website: https://www.stardog.com
---
