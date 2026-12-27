---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aerospike Agentic Access
  operation_count: 3
  slug: aerospike-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: HTTP/JSON gateway that exposes Aerospike database operations including key-value reads/writes, batch, operate, scan, query, info, secondary indexes, and user-defined functions. Authentication is via H
  name: Aerospike REST Gateway
  slug: rest-gateway
- baseURL: http://localhost:8080/v1
  baseurl_source: declared
  description: Cluster topology and information operations
  name: Aerospike Cluster API
  slug: aerospike-cluster-api
- baseURL: http://localhost:8080/v1
  baseurl_source: declared
  description: Built-in interactive documentation and OpenAPI specification
  name: Aerospike Documentation API
  slug: aerospike-documentation-api
artifact_total: 10
collections:
- collection_type: open
  name: Aerospike REST Gateway Cluster API
  slug: open-aerospike-cluster-api
- collection_type: open
  name: Aerospike REST Gateway Cluster Documentation API
  slug: open-aerospike-documentation-api
- collection_type: open
  name: Aerospike REST Gateway
  slug: open-aerospike
common:
- group: agent
  href: https://artifacts.apis.io/aerospike/agentic-access/aerospike-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aerospike-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aerospike/security/aerospike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerospike-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aerospike/authentication/aerospike-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aerospike-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aerospike-inc-
- group: company
  title: ''
  type: Website
  url: https://aerospike.com
- group: docs
  title: ''
  type: Documentation
  url: https://aerospike.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.aerospike.com
- group: commercial
  title: ''
  type: Pricing
  url: https://aerospike.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://aerospike.com/lp/try-now/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aerospike
- group: operate
  title: ''
  type: Community
  url: https://discuss.aerospike.com
- group: operate
  title: ''
  type: Support
  url: https://aerospike.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aerospike.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aerospike/aerospike-connect-inbound-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aerospike/agent-skills
created: '2026-05-11'
description: Aerospike is a real-time, high-throughput, low-latency NoSQL database platform built on a hybrid memory architecture that powers operational systems handling petabytes of data at sub-millisecond latency. The platform supports key-value, document, graph, vector, and JSON workloads with strong consistency, cross-datacenter replication, and tiered storage on flash. The Aerospike REST Gateway exposes the full database API (info, scan, query, operate, batch, UDFs, secondary indexes) over HTTP/JSON with Basic authentication forwarded to the Aerospike security subsystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aerospike.png
layout: provider
modified: '2026-05-11'
name: Aerospike
nav: Providers
network: true
overview: 'Aerospike publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Cluster API, Documentation API, and 1 more. Tagged areas include Database, NoSQL, Real-Time, Key-Value Store, and In-Memory.


  The Aerospike catalog on APIs.io includes 1 Spectral governance ruleset.


  Aerospike''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Aerospike API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: aerospike-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 40.7
    developer_ergonomics: 43.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 28.0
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aerospike/aerospike-2026-06-20T165533.png
security:
- kind: authentication
  name: Aerospike Authentication
  slug: aerospike-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Aerospike Domain Security
  slug: aerospike-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aerospike
tags:
- Database
- NoSQL
- Real-Time
- Key-Value Store
- In-Memory
- Vector Search
- High Performance
website: https://aerospike.com
---
