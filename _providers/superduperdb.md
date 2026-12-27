---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 6
apis:
- description: Open-source Python framework (superduper-framework) for declaring AI models, embeddings, vector indexes, RAG pipelines, and listeners directly on top of an existing database. Apache 2.0 licensed.
  name: Superduper Framework
  slug: framework
- description: Database backend plugin (superduper-mongodb) that turns a MongoDB cluster into a Superduper-managed AI datastore with vector search and model listeners.
  name: Superduper MongoDB Plugin
  slug: mongodb-plugin
- description: Database backend plugin (superduper-sql) for SQL databases - PostgreSQL, MySQL, SQLite, DuckDB, and other SQLAlchemy-supported engines.
  name: Superduper SQL Plugin
  slug: sql-plugin
- description: Database backend plugin (superduper-snowflake) that runs Superduper against a Snowflake account, including the Snowflake Marketplace distribution path for Superduper Agents.
  name: Superduper Snowflake Plugin
  slug: snowflake-plugin
- description: Database backend plugin (superduper-redis) for Redis-backed Superduper deployments.
  name: Superduper Redis Plugin
  slug: redis-plugin
- description: Commercial enterprise AI agent orchestration product for BI and data operations. Connects to 40+ databases, data warehouses, and business tools - PostgreSQL, MongoDB, Snowflake, Salesforce, Slack, Hub
  name: Superduper Agents
  slug: agents
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/superduperdb/plans/superduperdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superduperdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superduperdb/rate-limits/superduperdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superduperdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superduperdb/finops/superduperdb-finops.yml
  title: ''
  type: FinOps
  url: finops/superduperdb-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/superduper-io/superduper/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/superduper-io/superduper/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/superduper-io/superduper/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/superduper-io/superduper/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/superduper-io/superduper/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/superduperdb/security/superduperdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superduperdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superduper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superduper.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/superduper-io
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/superduper-public/shared_invite/zt-1yodhtx8y-KxzECued5QBtT6JFnsSNrQ
- group: commercial
  href: https://artifacts.apis.io/superduperdb/data-license/superduperdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superduperdb-data-license.yml
created: '2026-05-23'
description: Superduper (formerly SuperDuperDB) is an open-source Python framework for building database-integrated AI agents and applications directly on top of existing databases - MongoDB, SQL databases, Snowflake, and Redis - without separate vector stores or ETL. It supports semantic / vector search, RAG, transformer and PyTorch model integration, LLM serving, and distributed ML workflows. The commercial side, Superduper Agents, is an enterprise AI agent orchestration platform for BI and data operations, distributed via the Snowflake Marketplace and self-hosted enterprise installs.
finops:
- has_sources: false
  method: generated
  name: Superduper Finops
  primary_unit: ''
  service_category: API
  slug: superduperdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superduperdb.png
layout: provider
modified: '2026-05-23'
name: Superduper
nav: Providers
network: true
overview: 'Superduper is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Framework, Vector Search, RAG, LLM, and MLOps.


  Superduper''s developer surface includes documentation, GitHub presence, and 12 more developer resources.'
plans:
- name: Superduper Plans Pricing
  plan_count: 1
  slug: superduperdb-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Superduper Rate Limits
  slug: superduperdb-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: base
      contribution: 5.16
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superduperdb/superduperdb-2026-06-20T194712.png
security:
- kind: domain-security
  name: Superduper Domain Security
  slug: superduperdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superduperdb
tags:
- AI Framework
- Vector Search
- RAG
- LLM
- MLOps
- Open Source
- AI Agents
website: https://superduper.io/
---
