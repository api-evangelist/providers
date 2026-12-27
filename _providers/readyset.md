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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://readyset.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://readyset.io
- group: docs
  title: ''
  type: Documentation
  url: https://readyset.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://readyset.io/docs/cache/install-rs
- group: company
  title: ''
  type: Blog
  url: https://readyset.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://readyset.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://readyset.cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/readysettech
- group: operate
  title: ''
  type: Support
  url: https://github.com/readysettech/readyset/issues
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://readyset.io/privacy-policy
- group: operate
  title: Readyset releases
  type: ChangeLog
  url: https://github.com/readysettech/readyset/releases
- group: agent
  href: https://artifacts.apis.io/readyset/mcp/readyset-mcp.yml
  title: Readyset MCP server (Readyset AI)
  type: MCPServer
  url: mcp/readyset-mcp.yml
- group: build
  href: https://artifacts.apis.io/readyset/cli/readyset-cli.yml
  title: rdst CLI + Readyset SQL command reference
  type: CLI
  url: cli/readyset-cli.yml
- group: build
  href: https://artifacts.apis.io/readyset/packages/readyset-packages.yml
  title: Readyset distribution and tooling packages
  type: Packages
  url: packages/readyset-packages.yml
- group: agent
  href: https://artifacts.apis.io/readyset/llms/readyset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readyset-llms.txt
- group: agent
  href: https://artifacts.apis.io/readyset/well-known/readyset-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readyset-well-known.yml
- group: other
  href: https://artifacts.apis.io/readyset/well-known/readyset-api-catalog.json
  title: RFC 9727 api-catalog linkset
  type: APICatalog
  url: well-known/readyset-api-catalog.json
- group: operate
  href: https://artifacts.apis.io/readyset/changelog/readyset-changelog.yml
  title: Readyset changelog (structured)
  type: ChangeLog
  url: changelog/readyset-changelog.yml
- group: design
  href: https://artifacts.apis.io/readyset/lifecycle/readyset-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/readyset-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/readyset/security/readyset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readyset-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/readyset/skills/_index.yml
  title: Readyset agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/readyset/privacy/readyset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/readyset-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://readyset.io/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Readyset is a realtime SQL caching engine for Postgres and MySQL. It sits between applications and the database as a wire-compatible proxy, automatically caching the results of costly SELECT queries and keeping them up to date from the database replication stream with no application code changes or manual invalidation. Written in Rust and available as open source (BSL 1.1), a self-managed Private deployment, and a fully managed Readyset Cloud offering on AWS, it also ships Readyset AI — an MCP server plus the rdst diagnostics CLI — so AI assistants and developers can inspect caches, analyze slow queries, and deploy caches directly. Backed by Amplify Partners and Index Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readyset.png
layout: provider
mcp_servers:
- description: 'Official Readyset MCP server ("Readyset AI"). Exposes a running Readyset caching engine over the Model Context Protocol so AI assistants can inspect caches, query performance, and replication health, '
  name: Readyset MCP server (Readyset AI)
  slug: readyset
modified: '2026-10-06'
name: ReadySet
nav: Providers
network: true
overview: 'ReadySet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Database, Caching, and SQL.


  ReadySet''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, changelog, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 19.9
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/readyset/readyset-2026-09-02T152950.png
security:
- kind: domain-security
  name: ReadySet Domain Security
  slug: readyset-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Cache a slow query with Readyset
  slug: readyset-cache-a-slow-query
  url: https://artifacts.apis.io/readyset/skills/readyset-cache-a-slow-query.md
slug: readyset
tags:
- Company
- Developer Tools
- Database
- Caching
- SQL
- PostgreSQL
- MySQL
- Performance
- MCP
website: https://readyset.io
---
