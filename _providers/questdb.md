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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: QuestDB Agentic Access
  operation_count: 6
  slug: questdb-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: HTTP REST endpoints for SQL execution (/exec), CSV import (/imp), CSV export (/exp), health/metrics (/chk, /metrics) and runtime settings (/settings). Default port 9000.
  name: QuestDB HTTP REST API
  slug: rest-http
- description: InfluxDB Line Protocol over TCP for high-throughput, low-latency time-series ingestion. Default port 9009. Supports authentication and TLS in Enterprise.
  name: QuestDB ILP TCP Ingestion
  slug: ilp-tcp
- description: Influx Line Protocol over HTTP /write endpoint for ingestion clients that prefer HTTP (TLS, auth and ack semantics easier than the TCP variant). Served on the same port (9000) as the REST API.
  name: QuestDB ILP HTTP Ingestion
  slug: ilp-http
- description: PostgreSQL wire-protocol compatibility for queries via psql, JDBC and any Postgres-compatible client. Default port 8812. Supports a subset of Postgres features sufficient for SQL analytics on QuestDB.
  name: QuestDB PostgreSQL Wire Interface
  slug: postgres-wire
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Chk API from QuestDB — 1 operation(s) for chk.
  name: QuestDB Chk API
  slug: questdb-chk-api
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Exec API from QuestDB — 1 operation(s) for exec.
  name: QuestDB Exec API
  slug: questdb-exec-api
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Exp API from QuestDB — 1 operation(s) for exp.
  name: QuestDB Exp API
  slug: questdb-exp-api
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Imp API from QuestDB — 1 operation(s) for imp.
  name: QuestDB Imp API
  slug: questdb-imp-api
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Settings API from QuestDB — 1 operation(s) for settings.
  name: QuestDB Settings API
  slug: questdb-settings-api
- baseURL: http://<host>:9000
  baseurl_source: declared
  description: The Write API from QuestDB — 1 operation(s) for write.
  name: QuestDB Write API
  slug: questdb-write-api
artifact_total: 24
collections:
- collection_type: open
  name: QuestDB HTTP REST Chk API
  slug: open-questdb-chk-api
- collection_type: open
  name: QuestDB HTTP REST Chk Exec API
  slug: open-questdb-exec-api
- collection_type: open
  name: QuestDB HTTP REST Chk Exp API
  slug: open-questdb-exp-api
- collection_type: open
  name: QuestDB HTTP REST Chk Imp API
  slug: open-questdb-imp-api
- collection_type: open
  name: QuestDB HTTP REST Chk Settings API
  slug: open-questdb-settings-api
- collection_type: open
  name: QuestDB HTTP REST Chk Write API
  slug: open-questdb-write-api
- collection_type: open
  name: QuestDB HTTP REST API
  slug: open-questdb
common:
- group: agent
  href: https://artifacts.apis.io/questdb/agentic-access/questdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/questdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/questdb/security/questdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/questdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/questdb/authentication/questdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/questdb-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/questdb
- group: company
  title: ''
  type: Website
  url: https://questdb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://questdb.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://questdb.com/enterprise/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/questdb/questdb
- group: other
  title: ''
  type: BYOC
  url: https://questdb.com/byoc/
- group: commercial
  href: https://artifacts.apis.io/questdb/plans/questdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/questdb-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://questdb.com/rss.xml
- group: operate
  href: https://artifacts.apis.io/questdb/rate-limits/questdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/questdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/questdb/finops/questdb-finops.yml
  title: ''
  type: FinOps
  url: finops/questdb-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://questdb.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/questdb/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/questdb/tsbs-benchmark-agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/questdb/mcp-server-questdb
created: '2026-05-08'
description: QuestDB is a high-performance open-source time-series database. It exposes three programmatic surfaces — an HTTP REST API for SQL queries and CSV import/export, the InfluxDB Line Protocol (ILP) over TCP and HTTP for high-throughput ingestion, and the PostgreSQL wire protocol for compatibility with existing tooling. QuestDB is offered as open-source, Enterprise (self-hosted) and Bring-Your-Own-Cloud (BYOC).
finops:
- has_sources: true
  method: generated
  name: QuestDB Finops
  primary_unit: license-year
  service_category: Database (Time-Series)
  slug: questdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/questdb.png
layout: provider
modified: '2026-05-08'
name: QuestDB
nav: Providers
network: true
overview: 'QuestDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Chk API, Exec API, Exp API, and 7 more. Tagged areas include Database, Time Series, SQL, Open Source, and Performance.


  The QuestDB catalog on APIs.io includes 1 Spectral governance ruleset.


  QuestDB''s developer surface includes authentication, documentation, pricing, GitHub presence, engineering blog, and 12 more developer resources.'
plans:
- name: QuestDB Plans Pricing
  plan_count: 4
  slug: questdb-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: QuestDB Rate Limits
  slug: questdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: QuestDB API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 1
  slug: questdb-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 54.2
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 35.1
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/questdb/questdb-2026-06-20T192429.png
security:
- kind: authentication
  name: QuestDB Authentication
  slug: questdb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QuestDB Domain Security
  slug: questdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: questdb
tags:
- Database
- Time Series
- SQL
- Open Source
- Performance
- ILP
- PostgreSQL
website: https://questdb.com/
---
