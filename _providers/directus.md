---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Auto-generated REST API built on top of any SQL database schema. Provides full CRUD operations on all collections, authentication endpoints, file management, user and role management, and system confi
  name: Directus REST API
  slug: rest-api
- description: Auto-generated GraphQL API that mirrors the REST API surface, providing strongly-typed queries and mutations for all collections and system endpoints. Supports nested relational queries, filtering, so
  name: Directus GraphQL API
  slug: graphql-api
artifact_total: 4
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/directus/directus/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/directus/directus/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/directus/directus/blob/main/code_of_conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/directus/directus/blob/main/contributing.md
- group: auth
  href: https://artifacts.apis.io/directus/security/directus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/directus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://directus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://directus.com/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/directus-io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/directus
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/directus/directus
- group: company
  title: ''
  type: Blog
  url: https://directus.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://directus.com/pricing
- group: commercial
  href: https://artifacts.apis.io/directus/plans/directus-plans.md
  title: ''
  type: Plans
  url: plans/directus-plans.md
- group: operate
  href: https://artifacts.apis.io/directus/rate-limits/directus-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/directus-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/directus/finops/directus-finops.md
  title: ''
  type: FinOps
  url: finops/directus-finops.md
- group: start
  title: ''
  type: GettingStarted
  url: https://directus.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://directus.com/docs/api
- group: operate
  title: ''
  type: Community
  url: https://community.directus.io
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/directus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DirectusVideos
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/directus
- group: commercial
  title: ''
  type: License
  url: https://github.com/directus/directus/blob/main/license
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.directus.io
- group: commercial
  href: https://artifacts.apis.io/directus/terms/directus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/directus-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/directus/data-license/directus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/directus-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/directus/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/directus/monospace-agent-skills
created: '2026-06-14'
description: Open-source data platform that wraps any SQL database with a REST and GraphQL API, auto-generated from the schema, plus a no-code admin app for data management. Directus turns any new or existing SQL database (PostgreSQL, MySQL, SQLite, MS SQL, OracleDB, CockroachDB) into an instant REST and GraphQL API with a visual Data Studio for non-technical users. The platform includes policy-based access control, an automation engine (Flows), a built-in AI assistant, digital asset management, real-time WebSockets, and an MCP server for AI agent integration. Deployable as a self-hosted open-source project or as Directus Cloud.
graphqls:
- description: Auto-generated GraphQL API that mirrors the REST API surface, providing strongly-typed queries and mutations for all collections and system endpoints in a connected SQL database.
  name: Directus GraphQL API
  slug: directus-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/directus.png
layout: provider
modified: '2026-06-14'
name: Directus
nav: Providers
network: true
overview: 'Directus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, REST API, Headless CMS, Data Platform, and Open Source.


  Directus'' developer surface includes documentation, engineering blog, pricing, getting-started guide, API reference, YouTube channel, sandbox, and 20 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 28.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 27.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/directus/directus-2026-06-20T180049.png
security:
- kind: domain-security
  name: Directus Domain Security
  slug: directus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: directus
tags:
- GraphQL
- REST API
- Headless CMS
- Data Platform
- Open Source
- SQL Database
- No-Code
- Content Management
- Real-Time
- MCP
website: https://directus.com/
---
