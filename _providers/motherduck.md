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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Clients connect to MotherDuck through DuckDB's native protocol using a connection string of the form `md:` plus an access token. Officially supported clients include DuckDB CLI, Python, Node.js, JDBC,
  name: MotherDuck DuckDB Connection
  slug: motherduck-duckdb-protocol
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/motherduck/security/motherduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motherduck-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/motherduckdb/agent-skills
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/motherduckdb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/motherduck
- group: company
  title: ''
  type: Website
  url: https://motherduck.com/
- group: start
  title: ''
  type: Portal
  url: https://motherduck.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://motherduck.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/motherduck/plans/motherduck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motherduck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motherduck/rate-limits/motherduck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motherduck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motherduck/finops/motherduck-finops.yml
  title: ''
  type: FinOps
  url: finops/motherduck-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://motherduck.com/ecosystem/
- group: agent
  title: ''
  type: LlmsText
  url: https://motherduck.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://motherduck.com/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/motherduckdb/agentic-analytics-workshop-dataoutpost
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/motherduckdb/motherduck-cookbook
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://motherduck.com/.well-known/agent-skills/index.json
created: '2026-05-08'
description: MotherDuck is a serverless cloud data warehouse built on DuckDB. Connectivity is via DuckDB clients (Python, Node.js, Wasm, Go, JDBC) using access tokens or SSO; the service does not publicly document a separate REST management API.
finops:
- has_sources: false
  method: generated
  name: MotherDuck Finops
  primary_unit: request
  service_category: API
  slug: motherduck-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motherduck.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.motherduck.com over HTTP.
  name: MotherDuck MCP Server
  slug: motherduck
modified: '2026-05-08'
name: MotherDuck
nav: Providers
network: true
overview: 'MotherDuck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Warehouse, Serverless, DuckDB, SQL, and Analytics.


  MotherDuck''s developer surface includes developer portal, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: MotherDuck Plans Pricing
  plan_count: 3
  slug: motherduck-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: MotherDuck Rate Limits
  slug: motherduck-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 18.9
  provenance:
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motherduck/motherduck-2026-06-20T185824.png
security:
- kind: domain-security
  name: MotherDuck Domain Security
  slug: motherduck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 56
skills:
- name: motherduck-build-cfa-app
  slug: motherduck-build-cfa-app-2
- name: motherduck-build-cfa-app
  slug: motherduck-build-cfa-app-3
- name: motherduck-build-cfa-app
  slug: motherduck-build-cfa-app
- name: motherduck-build-dashboard
  slug: motherduck-build-dashboard-2
- name: motherduck-build-dashboard
  slug: motherduck-build-dashboard-3
- name: motherduck-build-dashboard
  slug: motherduck-build-dashboard
- name: motherduck-build-data-pipeline
  slug: motherduck-build-data-pipeline-2
- name: motherduck-build-data-pipeline
  slug: motherduck-build-data-pipeline-3
- name: motherduck-build-data-pipeline
  slug: motherduck-build-data-pipeline
- name: motherduck-connect
  slug: motherduck-connect-2
- name: motherduck-connect
  slug: motherduck-connect-3
- name: motherduck-connect
  slug: motherduck-connect
- name: motherduck-create-dive
  slug: motherduck-create-dive-2
- name: motherduck-create-dive
  slug: motherduck-create-dive-3
- name: motherduck-create-dive
  slug: motherduck-create-dive
- name: motherduck-create-flight
  slug: motherduck-create-flight-2
- name: motherduck-create-flight
  slug: motherduck-create-flight
- name: motherduck-duckdb-sql
  slug: motherduck-duckdb-sql-2
- name: motherduck-duckdb-sql
  slug: motherduck-duckdb-sql-3
- name: motherduck-duckdb-sql
  slug: motherduck-duckdb-sql
- name: motherduck-ducklake
  slug: motherduck-ducklake-2
- name: motherduck-ducklake
  slug: motherduck-ducklake-3
- name: motherduck-ducklake
  slug: motherduck-ducklake
- name: motherduck-enable-self-serve-analytics
  slug: motherduck-enable-self-serve-analytics-2
slug: motherduck
tags:
- Data Warehouse
- Serverless
- DuckDB
- SQL
- Analytics
website: https://motherduck.com/
---
