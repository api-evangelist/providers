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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Materialize Agentic Access
  operation_count: 1
  slug: materialize-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Session-less HTTP API for executing SQL statements against a Materialize region. Authenticates with HTTP Basic (email + app password). Supports a simple mode with a single query and an extended mode t
  name: Materialize HTTP API
  slug: materialize-http-api
- description: Materialize speaks the PostgreSQL wire protocol on port 6875, so any psql or libpq-based client (Go, Java, Node.js, PHP, Python, Ruby, Rust) can connect and run streaming SQL.
  name: Materialize PostgreSQL Wire Protocol
  slug: materialize-pgwire
- baseURL: https://materialize.com/docs/
  baseurl_source: declared
  description: 'AsyncAPI 2.6 description of Materialize''s event-driven integration surface: Kafka sources (CREATE SOURCE ... FROM KAFKA), Kafka sinks (CREATE SINK ... INTO KAFKA), and HTTP webhook sources (CREATE SOU'
  name: Materialize Streaming Sources and Sinks (AsyncAPI)
  slug: materialize-streaming-asyncapi
- baseURL: https://{mz_host}/api/sql
  baseurl_source: declared
  description: The Sql API from Materialize — 1 operation(s) for sql.
  name: Materialize Sql API
  slug: materialize-sql-api
artifact_total: 15
asyncapis:
- description: AsyncAPI description of Materialize's streaming integration surface. Materialize is an operational data warehouse that ingests events from external message brokers and HTTP webhooks (sources) and emit
  name: Materialize Streaming Sources and Sinks
  slug: materialize-asyncapi
collections:
- collection_type: open
  name: Materialize HTTP Sql API
  slug: open-materialize-sql-api
- collection_type: open
  name: Materialize HTTP API
  slug: open-materialize
common:
- group: agent
  href: https://artifacts.apis.io/materialize/agentic-access/materialize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/materialize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/materialize/security/materialize-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/materialize-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/materialize/security/materialize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/materialize-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/materialize/authentication/materialize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/materialize-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MaterializeInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/materializeinc
- group: company
  title: ''
  type: Website
  url: https://materialize.com/
- group: start
  title: ''
  type: Portal
  url: https://materialize.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://materialize.com/pricing
- group: commercial
  href: https://artifacts.apis.io/materialize/plans/materialize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/materialize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/materialize/rate-limits/materialize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/materialize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/materialize/finops/materialize-finops.yml
  title: ''
  type: FinOps
  url: finops/materialize-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://materialize.com/rss.xml
- group: other
  href: https://artifacts.apis.io/materialize/compliance/materialize-compliance.yml
  title: ''
  type: Attestations
  url: compliance/materialize-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/materializeinc/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/materializeinc/materialize
created: '2026-05-08'
description: Materialize is an operational data warehouse that uses streaming SQL views maintained with sub-second latency. It exposes a PostgreSQL wire-compatible interface and a session-less HTTP API for SQL execution.
finops:
- has_sources: false
  method: generated
  name: Materialize Finops
  primary_unit: request
  service_category: API
  slug: materialize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/materialize.png
layout: provider
modified: '2026-05-29'
name: Materialize
nav: Providers
network: true
overview: 'Materialize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Streaming Sources and Sinks (AsyncAPI), Sql API, and 2 more. Tagged areas include Streaming, Data Warehouse, SQL, Real-Time, and PostgreSQL Compatible.


  The Materialize catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Materialize''s developer surface includes authentication, developer portal, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Materialize Plans Pricing
  plan_count: 3
  slug: materialize-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Materialize Rate Limits
  slug: materialize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Materialize — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: materialize-asyncapi-spectral-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 11.4
    contract_quality: 59.5
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/materialize/materialize-2026-06-20T185034.png
security:
- kind: authentication
  name: Materialize Authentication
  slug: materialize-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Materialize Domain Security
  slug: materialize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Materialize Trust Center
  slug: materialize-trust-center
  summary_line: SOC 2
slug: materialize
tags:
- Streaming
- Data Warehouse
- SQL
- Real-Time
- PostgreSQL Compatible
website: https://materialize.com/
---
