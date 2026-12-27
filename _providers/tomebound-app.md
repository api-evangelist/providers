---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Tomebound provides a REST API for managing Magic: The Gathering collections, decks, and integrations. Documentation is available at the features page.'
  name: Tomebound API
  slug: tomebound-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/tomebound-app/changelog/tomebound-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tomebound-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tomebound-app/authentication/tomebound-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tomebound-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tomebound-app/llms/tomebound-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomebound-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/tomebound-app/mcp/tomebound-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tomebound-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tomebound-app/well-known/tomebound-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tomebound-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tomebound-app/hosts/tomebound-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tomebound-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tomebound-app/vendors/tomebound-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tomebound-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tomebound-app/security/tomebound-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomebound-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomebound.app/
- group: company
  title: ''
  type: Blog
  url: https://tomebound.app/blog
- group: operate
  title: ''
  type: Changelog
  url: https://tomebound.app/changelog
- group: operate
  title: ''
  type: Help
  url: https://tomebound.app/help
- group: build
  title: ''
  type: Integrations
  url: https://tomebound.app/integrations
- group: commercial
  title: ''
  type: Legal
  url: https://tomebound.app/legal
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.tomebound.app/mcp
  - status: 200
    url: https://tomebound.app/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: 'Tomebound is a focused home for Magic: The Gathering collectors, offering tools to track owned cards, assess their value, organize decks and storage, and interact via collection chat. Built by Benson Perry, it provides powerful yet intuitive features for serious hobbyists without sacrificing the feel of browsing a real collection. The platform includes deck management, price tracking, and integration guides, aiming to be the central hub for MTG enthusiasts.'
image: https://tomebound.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.tomebound.app.
  name: Tomebound MCP Server
  slug: tomebound-app-mcp-yml
modified: '2026-11-26'
name: Tomebound
nav: Providers
network: true
overview: 'Tomebound is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Magic, Collectibles, Deck Management, Price Tracking, and Community.


  Tomebound''s developer surface includes changelog, authentication, engineering blog, legal docs, and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: first-party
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
security:
- kind: authentication
  name: Tomebound Authentication
  slug: tomebound-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tomebound Domain Security
  slug: tomebound-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tomebound-app
tags:
- Magic
- Collectibles
- Deck Management
- Price Tracking
- Community
website: https://tomebound.app/
---
