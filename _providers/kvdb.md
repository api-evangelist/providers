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
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: KVdb Agentic Access
  operation_count: 10
  slug: kvdb-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 1
apis:
- baseURL: https://kvdb.io
  baseurl_source: spec
  description: Bucket lifecycle operations
  name: KVdb Buckets API
  slug: kvdb-buckets-api
- baseURL: https://kvdb.io
  baseurl_source: spec
  description: Key-value operations within a bucket
  name: KVdb Keys API
  slug: kvdb-keys-api
- baseURL: https://kvdb.io
  baseurl_source: spec
  description: Custom Lua script management and execution
  name: KVdb Scripts API
  slug: kvdb-scripts-api
artifact_total: 14
collections:
- collection_type: open
  name: KVdb Buckets API
  slug: open-kvdb-buckets-api
- collection_type: open
  name: KVdb Buckets Keys API
  slug: open-kvdb-keys-api
- collection_type: open
  name: KVdb Buckets Scripts API
  slug: open-kvdb-scripts-api
- collection_type: open
  name: KVdb API
  slug: open-kvdb
common:
- group: commercial
  href: https://artifacts.apis.io/kvdb/plans/kvdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kvdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kvdb/rate-limits/kvdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kvdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kvdb/finops/kvdb-finops.yml
  title: ''
  type: FinOps
  url: finops/kvdb-finops.yml
- group: agent
  href: https://artifacts.apis.io/kvdb/agentic-access/kvdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kvdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kvdb/security/kvdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kvdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kvdb/authentication/kvdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kvdb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kvdb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kvdb.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.kvdb.io/feed.rss
created: '2025-02-08'
description: Stop wasting time setting up NoSQL databases. KVdb is a hosted serverless key-value database with a simple HTTPS REST API. Buckets act as namespaces for keys, with built-in access control via secret, read, and write keys, custom Lua scripts, and per-bucket TTLs.
finops:
- has_sources: false
  method: generated
  name: KVdb Finops
  primary_unit: request
  service_category: API
  slug: kvdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kvdb.png
layout: provider
modified: '2026-05-19'
name: KVdb
nav: Providers
network: true
overview: 'KVdb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Buckets API, Keys API, and Scripts API. Tagged areas include Database, Key-Value Store, NoSQL, and Serverless.


  The KVdb catalog on APIs.io includes 1 Spectral governance ruleset.


  KVdb''s developer surface includes authentication, documentation, engineering blog, and 6 more developer resources.'
plans:
- name: KVdb Plans Pricing
  plan_count: 3
  slug: kvdb-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: KVdb Rate Limits
  slug: kvdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: KVdb API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: kvdb-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kvdb/kvdb-2026-06-20T184222.png
security:
- kind: authentication
  name: KVdb Authentication
  slug: kvdb-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: KVdb Domain Security
  slug: kvdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kvdb
tags:
- Database
- Key-Value Store
- NoSQL
- Serverless
website: https://kvdb.io/
---
