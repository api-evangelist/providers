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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DuckDB ships as a library with first-class bindings for Python, R, Java (JDBC), Node.js, C/C++, Go, Rust, Swift, Julia, and the browser via DuckDB-Wasm. There is no network REST API; clients call Duck
  name: DuckDB In-Process Library
  slug: duckdb-library
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://duckdb.org/news/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/duckdb/duckdb/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/duckdb/duckdb/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/duckdb/duckdb/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/duckdb/duckdb/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/duckdb/duckdb/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/duckdb/security/duckdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duckdb-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duckdb
- group: company
  title: ''
  type: Website
  url: https://duckdb.org/
- group: start
  title: ''
  type: Portal
  url: https://duckdb.org/docs/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/duckdb/duckdb
- group: other
  title: ''
  type: Foundation
  url: https://duckdb.org/foundation/
- group: other
  title: MotherDuck (cloud DuckDB)
  type: CommercialOffering
  url: https://motherduck.com/
- group: commercial
  href: https://artifacts.apis.io/duckdb/plans/duckdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duckdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/duckdb/rate-limits/duckdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duckdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duckdb/finops/duckdb-finops.yml
  title: ''
  type: FinOps
  url: finops/duckdb-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://duckdb.org/feed.xml
- group: build
  title: ''
  type: Integrations
  url: https://duckdb.org/ecosystem/
- group: agent
  title: ''
  type: LlmsText
  url: https://duckdb.org/llms.txt
- group: commercial
  href: https://artifacts.apis.io/duckdb/data-license/duckdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duckdb-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duckdb/duckdb-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duckdb/duckdb-claude-plugin
created: '2026-05-08'
description: DuckDB is an in-process, MIT-licensed analytical SQL database with no external dependencies. It runs as a library embedded in the host application (CLI, Python, Node.js, R, Java/JDBC, Go, Wasm, etc.) and does not expose a network REST API.
finops:
- has_sources: false
  method: generated
  name: DuckDB Finops
  primary_unit: request
  service_category: API
  slug: duckdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duckdb.png
layout: provider
modified: '2026-10-06'
name: DuckDB
nav: Providers
network: true
overview: 'DuckDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Analytics, OLAP, Embedded, and Open Source.


  DuckDB''s developer surface includes engineering blog, developer portal, and 20 more developer resources.'
plans:
- name: DuckDB Plans Pricing
  plan_count: 3
  slug: duckdb-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: DuckDB Rate Limits
  slug: duckdb-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 7.76
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 22.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 73.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 28.9
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duckdb/duckdb-2026-06-20T180308.png
security:
- kind: domain-security
  name: DuckDB Domain Security
  slug: duckdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: duckdb
tags:
- Database
- Analytics
- OLAP
- Embedded
- Open Source
website: https://duckdb.org/
---
