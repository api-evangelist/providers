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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public JSON API for querying collections, feeds, and items. Documentation at https://nichedb.dev/docs/api
  name: NicheDB API
  slug: nichedb-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nichedb-dev/llms/nichedb-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nichedb-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/nichedb-dev/mcp/nichedb-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nichedb-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/nichedb-dev/hosts/nichedb-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nichedb-dev-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://nichedb.dev/login
- group: auth
  href: https://artifacts.apis.io/nichedb-dev/security/nichedb-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nichedb-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nichedb.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://nichedb.dev/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://nichedb.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nichedb.dev/about
- group: operate
  title: ''
  type: Support
  url: https://nichedb.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://nichedb.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/profullstack
- group: commercial
  title: ''
  type: Pricing
  url: https://nichedb.dev/premium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nichedb.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nichedb.dev/privacy
coverage:
  checked: '2026-11-19'
  detail: API documentation page returns HTML shell; no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://nichedb.dev/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NicheDB is an open‑source platform that aggregates ever‑growing public data sources into searchable collections and feeds. It provides a JSON API, RSS and CLI tools for developers to query, subscribe to, and script data across domains such as games, packages, business filings, and more. The service runs on PostgreSQL and Redis, is MIT‑licensed, and offers premium plans for higher limits.
image: https://nichedb.dev/icons/icon-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at nichedb.dev.
  name: NicheDB MCP Server
  slug: nichedb-dev-mcp-yml
modified: '2026-11-19'
name: NicheDB
nav: Providers
network: true
overview: 'NicheDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Feed, Public Data, Open Source, Market Data, and Weather Alerts.


  NicheDB''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.6
      score: 7.0
      weight: 0.15
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NicheDB Domain Security
  slug: nichedb-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nichedb-dev
tags:
- Data Feed
- Public Data
- Open Source
- Market Data
- Weather Alerts
- Automotive Data
- SEC Filings
website: https://nichedb.dev/
---
