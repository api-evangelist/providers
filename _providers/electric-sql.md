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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ElectricSQL Agentic Access
  operation_count: 3
  slug: electric-sql-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: 'The official @electric-sql/client NPM package that wraps the HTTP Sync API with two high-level primitives: ShapeStream (low-level message stream) and Shape (materialized view). Supports SSE, long-poll'
  name: Electric TypeScript Client
  slug: typescript-client
- description: 'Environment-variable-driven configuration interface for the Electric sync service (Elixir/Docker). Controls database connectivity, storage backends, concurrent request limits (initial: 300, live: 10 0'
  name: Electric Sync Service Configuration API
  slug: sync-service-config-api
- baseURL: https://api.electric-sql.cloud
  baseurl_source: declared
  description: The Shape API from ElectricSQL — 1 operation(s) for shape.
  name: ElectricSQL Shape API
  slug: electric-sql-shape-api
artifact_total: 16
collections:
- collection_type: open
  name: Electric HTTP Shape API
  slug: open-electric-sql-shape-api
common:
- group: agent
  href: https://artifacts.apis.io/electric-sql/agentic-access/electric-sql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/electric-sql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/electric-sql/security/electric-sql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electric-sql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electric.ax
- group: docs
  title: ''
  type: Documentation
  url: https://electric.ax/docs/sync/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/electric-sql
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electric-sql
- group: company
  title: ''
  type: Blog
  url: https://electric.ax/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://electric.ax/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://electric.ax/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/ElectricSQL
- group: operate
  title: ''
  type: Discord
  url: https://discord.electric-sql.com
- group: commercial
  href: https://artifacts.apis.io/electric-sql/plans/electric-sql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electric-sql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/electric-sql/rate-limits/electric-sql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/electric-sql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/electric-sql/finops/electric-sql-finops.yml
  title: ''
  type: FinOps
  url: finops/electric-sql-finops.yml
- group: docs
  href: https://artifacts.apis.io/electric-sql/json-schema/electric-sql-shape-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/electric-sql-shape-message-schema.json
- group: docs
  href: https://artifacts.apis.io/electric-sql/json-schema/electric-sql-subset-snapshot-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/electric-sql-subset-snapshot-schema.json
- group: design
  href: https://artifacts.apis.io/electric-sql/json-ld/electric-sql-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/electric-sql-context.jsonld
- group: design
  href: https://artifacts.apis.io/electric-sql/vocabulary/electric-sql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/electric-sql-vocabulary.yml
created: '2026-06-12'
description: ElectricSQL (Electric) is a local-first sync engine for Postgres that streams live database changes to embedded clients in browsers, apps, and AI agents via an HTTP-based Shape sync protocol. It exposes a low-level HTTP API and TypeScript, Elixir, and other client SDKs that materialize real-time Postgres data into local state with sub-millisecond reactivity. Developers can run Electric self-hosted as a Docker service or use Electric Cloud, a managed offering with pay-as-you-go and subscription plans. The platform also underpins PGlite (an embeddable Postgres under 3 MB) and Durable Streams for reliable agent messaging, making it a broader data-infrastructure toolkit for building collaborative and multi-agent systems.
examples:
- key_count: 3
  name: ElectricSQL Delete Shape Example
  slug: electric-sql-delete-shape-example
- key_count: 3
  name: ElectricSQL Get Shape Example
  slug: electric-sql-get-shape-example
- key_count: 3
  name: ElectricSQL Post Shape Subset Example
  slug: electric-sql-post-shape-subset-example
finops:
- has_sources: true
  method: generated
  name: ElectricSQL Finops
  primary_unit: ''
  service_category: Database / Data Synchronization
  slug: electric-sql-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/electric-sql.png
json_schemas:
- name: ShapeMessage
  property_count: 4
  slug: electric-sql-shape-message
- name: SubsetSnapshot
  property_count: 2
  slug: electric-sql-subset-snapshot
jsonld:
- class_count: 4
  name: Electric Sql Context
  property_count: 25
  slug: electric-sql-context
layout: provider
modified: '2026-06-12'
name: ElectricSQL
nav: Providers
network: true
overview: 'ElectricSQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Shape API, and 2 more. Tagged areas include Developer Tools, Database, Sync, Local-First, and PostgreSQL.


  The ElectricSQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ElectricSQL''s developer surface includes documentation, engineering blog, changelog, pricing, and 14 more developer resources.'
plans:
- name: ElectricSQL Plans Pricing
  plan_count: 4
  slug: electric-sql-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: ElectricSQL Rate Limits
  slug: electric-sql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ElectricSQL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: electric-sql-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.4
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
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 53.9
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/electric-sql/electric-sql-2026-06-20T180546.png
security:
- kind: domain-security
  name: ElectricSQL Domain Security
  slug: electric-sql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electric-sql
tags:
- Developer Tools
- Database
- Sync
- Local-First
- PostgreSQL
- Real-Time
- Open Source
website: https://electric.ax
---
