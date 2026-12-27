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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Riak KV Agentic Access
  operation_count: 25
  slug: riak-agentic-access
  summary_line: 25 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: RESTful HTTP API for Riak KV providing GET, PUT, POST, and DELETE access to buckets, objects, secondary indexes, search, MapReduce, and CRDT data types. Default port is 8098. Authentication and author
  name: Riak KV HTTP API
  slug: http-api
- description: Higher-performance binary client API for Riak KV using Protocol Buffers messages encoded over a long-lived TCP connection. Default port is 8087. Each request message produces one or more response mess
  name: Riak Protocol Buffers Client API
  slug: protocol-buffers
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Mapred API from Riak KV — 1 operation(s) for mapred.
  name: Riak KV Mapred API
  slug: riak-mapred-api
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Ping API from Riak KV — 1 operation(s) for ping.
  name: Riak KV Ping API
  slug: riak-ping-api
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Riak KV HTTP API API from Riak KV — 1 operation(s) for riak kv http api.
  name: Riak KV Riak KV HTTP API
  slug: riak-riak-kv-http-api-api
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Search API from Riak KV — 4 operation(s) for search.
  name: Riak KV Search API
  slug: riak-search-api
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Stats API from Riak KV — 1 operation(s) for stats.
  name: Riak KV Stats API
  slug: riak-stats-api
- baseURL: http://<your-riak-host>:8098
  baseurl_source: declared
  description: The Types API from Riak KV — 7 operation(s) for types.
  name: Riak KV Types API
  slug: riak-types-api
artifact_total: 19
collections:
- collection_type: open
  name: Riak KV HTTP Mapred API
  slug: open-riak-mapred-api
- collection_type: open
  name: Riak KV HTTP Mapred Ping API
  slug: open-riak-ping-api
- collection_type: open
  name: Riak KV HTTP Mapred Riak KV HTTP API API
  slug: open-riak-riak-kv-http-api-api
- collection_type: open
  name: Riak KV HTTP Mapred Search API
  slug: open-riak-search-api
- collection_type: open
  name: Riak KV HTTP Mapred Stats API
  slug: open-riak-stats-api
- collection_type: open
  name: Riak KV HTTP Mapred Types API
  slug: open-riak-types-api
- collection_type: open
  name: Riak KV HTTP API
  slug: open-riak
common:
- group: design
  href: https://artifacts.apis.io/riak/rules/riak-rules.yml
  title: ''
  type: Spectral
  url: rules/riak-rules.yml
- group: design
  href: https://artifacts.apis.io/riak/vocabulary/riak-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riak-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/riak/errors/riak-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riak-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riak/conformance/riak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riak-conformance.yml
- group: other
  href: https://artifacts.apis.io/riak/hosts/riak-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riak-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://riak.com/blog/
- group: agent
  href: https://artifacts.apis.io/riak/agentic-access/riak-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riak-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/riak/security/riak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riak-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/riak/authentication/riak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riak-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://riak.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.riak.com/riak/kv/latest/
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.riak.com/riak/kv/latest/developing/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/basho
- group: build
  title: ''
  type: Source Code
  url: https://github.com/basho/riak
- group: other
  title: ''
  type: Protocol Buffers Repo
  url: https://github.com/basho/riak_pb
- group: build
  title: ''
  type: Client Libraries
  url: https://docs.riak.com/riak/kv/latest/developing/client-libraries/
- group: other
  title: ''
  type: Download
  url: https://docs.riak.com/riak/kv/latest/setup/installing/
- group: commercial
  title: ''
  type: License
  url: https://github.com/basho/riak/blob/develop/LICENSE
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.riak.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/riak/terms/riak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riak-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/riak/data-license/riak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riak-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: Documentation pages exist but no machine-readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://docs.riak.com/riak/kv/latest/developing/api/http
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: 'Riak KV is a distributed NoSQL key-value database originally developed by Basho Technologies, designed for high availability, fault tolerance, and horizontal scalability across commodity hardware. Riak exposes two client-facing APIs: a RESTful HTTP API for basic GET, PUT, POST, and DELETE operations, and a higher-performance Protocol Buffers (PBC) API spoken over TCP. Both APIs support buckets, objects, secondary indexes, search, MapReduce, and CRDT data types.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riak.png
layout: provider
modified: '2026-10-06'
name: Riak KV
nav: Providers
network: true
overview: 'Riak KV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Mapred API, Ping API, Riak KV HTTP API, and 5 more. Tagged areas include Database, NoSQL, Key-Value Store, Distributed Systems, and Open Source.


  The Riak KV catalog on APIs.io includes 1 Spectral governance ruleset.


  Riak KV''s developer surface includes engineering blog, authentication, documentation, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Riak KV API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: riak-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 46.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/riak/riak-2026-06-20T193107.png
security:
- kind: authentication
  name: Riak KV Authentication
  slug: riak-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Riak KV Domain Security
  slug: riak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: riak
tags:
- Database
- NoSQL
- Key-Value Store
- Distributed Systems
- Open Source
- Basho
- CRDT
website: https://riak.com
---
