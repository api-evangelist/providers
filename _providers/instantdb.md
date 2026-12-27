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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: InstantDB Agentic Access
  operation_count: 14
  slug: instantdb-agentic-access
  summary_line: 14 operations · 12 acting
api_count: 1
apis:
- baseURL: wss://api.instantdb.com/runtime/session
  baseurl_source: declared
  description: The realtime sync transport - a persistent WebSocket at wss://api.instantdb.com/runtime/session over which the client Reactor sends init, add-query, transact, and presence ops and the server streams q
  name: InstantDB Realtime Sync API
  slug: instantdb-realtime-sync-api
- baseURL: https://api.instantdb.com
  baseurl_source: declared
  description: Server-side authentication, tokens, and users.
  name: InstantDB Auth API
  slug: instantdb-auth-api
- baseURL: https://api.instantdb.com
  baseurl_source: declared
  description: Room presence lookups.
  name: InstantDB Presence API
  slug: instantdb-presence-api
- baseURL: https://api.instantdb.com
  baseurl_source: declared
  description: InstaQL read queries.
  name: InstantDB Query API
  slug: instantdb-query-api
- baseURL: https://api.instantdb.com
  baseurl_source: declared
  description: File upload, listing, and deletion.
  name: InstantDB Storage API
  slug: instantdb-storage-api
- baseURL: https://api.instantdb.com
  baseurl_source: declared
  description: InstaML transaction writes.
  name: InstantDB Transactions API
  slug: instantdb-transactions-api
artifact_total: 21
asyncapis:
- description: 'AsyncAPI 2.6 description of InstantDB''s **realtime sync** surface. Unlike a request/response REST API, InstantDB is a sync engine. The client SDK''s **Reactor** opens a persistent WebSocket connection '
  name: InstantDB Realtime Sync (WebSocket)
  slug: instantdb-asyncapi
collections:
- collection_type: open
  name: InstantDB Admin HTTP Auth API
  slug: open-instantdb-auth-api
- collection_type: open
  name: InstantDB Admin HTTP Auth Presence API
  slug: open-instantdb-presence-api
- collection_type: open
  name: InstantDB Admin HTTP Auth Query API
  slug: open-instantdb-query-api
- collection_type: open
  name: InstantDB Admin HTTP Auth Storage API
  slug: open-instantdb-storage-api
- collection_type: open
  name: InstantDB Admin HTTP Auth Transactions API
  slug: open-instantdb-transactions-api
- collection_type: open
  name: InstantDB Admin HTTP API
  slug: open-instantdb
common:
- group: other
  href: https://artifacts.apis.io/instantdb/capabilities/instantdb-capability-edges.yml
  title: InstantDB Business Capability Map
  type: CapabilityMap
  url: capabilities/instantdb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instantdb/agentic-access/instantdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instantdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instantdb/security/instantdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instantdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instantdb/authentication/instantdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instantdb-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instantdb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instantdb
- group: company
  title: ''
  type: Website
  url: https://www.instantdb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.instantdb.com/docs
- group: commercial
  href: https://artifacts.apis.io/instantdb/plans/instantdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instantdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instantdb/rate-limits/instantdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instantdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instantdb/finops/instantdb-finops.yml
  title: ''
  type: FinOps
  url: finops/instantdb-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.instantdb.com/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instantdb/skills
created: '2026-06-20'
description: InstantDB (Instant) is a realtime client-side database and Firebase alternative that gives apps a sync engine with multiplayer, offline mode, and optimistic updates by default. It exposes an HTTP Admin API (api.instantdb.com) for server-side InstaQL queries and InstaML transactions, plus auth, storage, presence, and a realtime WebSocket sync layer.
finops:
- has_sources: true
  method: generated
  name: InstantDB Finops
  primary_unit: ''
  service_category: Databases
  slug: instantdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instantdb.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.instantdb.com over HTTP.
  name: InstantDB MCP Server
  slug: instantdb
modified: '2026-06-20'
name: InstantDB
nav: Providers
network: true
overview: 'InstantDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Realtime Sync API, Auth API, Presence API, and 3 more. Tagged areas include Database, Real-Time, Sync, Backend, and Local-First.


  The InstantDB catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  InstantDB''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: InstantDB Plans Pricing
  plan_count: 4
  slug: instantdb-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: InstantDB Rate Limits
  slug: instantdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: InstantDB — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: instantdb-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instantdb/instantdb-2026-06-20T183415.png
security:
- kind: authentication
  name: InstantDB Authentication
  slug: instantdb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: InstantDB Domain Security
  slug: instantdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instantdb
tags:
- Database
- Real-Time
- Sync
- Backend
- Local-First
website: https://www.instantdb.com
---
