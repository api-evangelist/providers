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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: API key management, quota monitoring, and trial activation.
  name: PlayCaller Account API
  slug: playcallerapp-com-account-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: College football scoreboard, standings, and rankings.
  name: PlayCaller CFB API
  slug: playcallerapp-com-cfb-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: Formula 1 race weekend results (per-session finishing position) and computed driver standings. No team/constructor data or lap telemetry — not available from the source.
  name: PlayCaller F1 API
  slug: playcallerapp-com-f1-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: PGA/LPGA tournament schedules and live leaderboards.
  name: PlayCaller Golf API
  slug: playcallerapp-com-golf-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: Beat reporter injury signals and news refreshed every 2 hours — NFL, MLB, NBA. No /v1 prefix. Core input for fantasy waiver wire, start/sit, and DFS lineup decisions.
  name: PlayCaller Intelligence API
  slug: playcallerapp-com-intelligence-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: Model Context Protocol server — register PlayCaller as a tool in Claude Desktop, Cursor, Windsurf, or any MCP-compatible AI agent. Query live NFL injury reports, player stats, and anomaly scores direc
  name: PlayCaller MCP API
  slug: playcallerapp-com-mcp-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: MLB player data, game states, standings, pitcher form scores, park factors, and fantasy scoring. Pitcher form model walk-forward validated.
  name: PlayCaller MLB API
  slug: playcallerapp-com-mlb-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: Multi-sport discovery, trending players, cross-sport player search, and public stats endpoints.
  name: PlayCaller Multi API
  slug: playcallerapp-com-multi-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: NASCAR Cup Series race results and computed driver standings (2026 points table). No manufacturer/team data or stage points — not available from the source.
  name: PlayCaller NASCAR API
  slug: playcallerapp-com-nascar-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: NBA game scores, standings, teams, player profiles, game logs (5 seasons / 127k rows), and confidence scores (AUC 0.847).
  name: PlayCaller NBA API
  slug: playcallerapp-com-nba-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: NFL players, games, standings, team rosters, injury reports, consensus ADP, opportunity trend scores, and start/sit signals. 2024 season backfilled; 2025 schedule live.
  name: PlayCaller NFL API
  slug: playcallerapp-com-nfl-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: NHL game scores and standings.
  name: PlayCaller NHL API
  slug: playcallerapp-com-nhl-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: Soccer match scores and league tables — EPL, MLS, La Liga, Bundesliga, Serie A, Champions League.
  name: PlayCaller Soccer API
  slug: playcallerapp-com-soccer-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: ATP and WTA match results and schedules.
  name: PlayCaller Tennis API
  slug: playcallerapp-com-tennis-api
- baseURL: https://api.playcallerapp.com
  baseurl_source: declared
  description: UFC fight cards, bout results, and fighter rosters.
  name: PlayCaller UFC API
  slug: playcallerapp-com-ufc-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/playcallerapp-com/capabilities/playcallerapp-com-capability-edges.yml
  title: PlayCaller Business Capability Map
  type: CapabilityMap
  url: capabilities/playcallerapp-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/playcallerapp-com/plans/playcallerapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playcallerapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/playcallerapp-com/data-model/playcallerapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/playcallerapp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/playcallerapp-com/changelog/playcallerapp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/playcallerapp-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/playcallerapp-com/security/playcallerapp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/playcallerapp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/playcallerapp-com/errors/playcallerapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/playcallerapp-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/playcallerapp-com/llms/playcallerapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playcallerapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/playcallerapp-com/mcp/playcallerapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playcallerapp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/playcallerapp-com/well-known/playcallerapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/playcallerapp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/playcallerapp-com/well-known/playcallerapp-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/playcallerapp-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/playcallerapp-com/well-known/playcallerapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playcallerapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/playcallerapp-com/hosts/playcallerapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/playcallerapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/playcallerapp-com/vendors/playcallerapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/playcallerapp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/playcallerapp-com/packages/playcallerapp-com-packages.yml
  title: ''
  type: Packages
  url: packages/playcallerapp-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playcallerapp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://playcallerapp.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://playcallerapp.com/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@playcaller/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playcallerapp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://playcallerapp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://playcallerapp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://playcallerapp.com/developer/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://playcallerapp.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://playcallerapp.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.playcallerapp.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://playcallerapp.com/developer/
- group: auth
  href: https://artifacts.apis.io/playcallerapp-com/security/playcallerapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/playcallerapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/playcallerapp-com/security/playcallerapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playcallerapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playcallerapp.com/
created: '2026-11-21'
description: PlayCaller provides an AI‑driven fantasy sports platform that connects to major fantasy leagues (Sleeper, ESPN, Yahoo) and offers real‑time injury alerts, lineup optimization, waiver bidding, and trade analysis across NFL, MLB, NBA, NHL, golf and soccer. Users can start for free with no credit card, access a sandbox API, and integrate the validated sports intelligence API (120 endpoints) into their own apps.
image: https://playcallerapp.com/api/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.playcallerapp.com requiring an API key.
  name: PlayCaller MCP Server
  slug: playcallerapp-com-mcp-yml
modified: '2026-11-21'
name: PlayCaller
nav: Providers
network: true
overview: 'PlayCaller publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, CFB API, F1 API, and 12 more. Tagged areas include Sports, Fantasy, Data, and Artificial Intelligence.


  PlayCaller''s developer surface includes changelog, support, pricing, documentation, engineering blog, API reference, and 23 more developer resources.'
plans:
- name: PlayCaller Plans Pricing
  plan_count: 3
  slug: playcallerapp-com-plans-pricing
random_paper: 30
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 57.8
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PlayCaller Domain Security
  slug: playcallerapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PlayCaller Vulnerability Disclosure
  slug: playcallerapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: playcallerapp-com
tags:
- Sports
- Fantasy
- Data
- Artificial Intelligence
website: https://playcallerapp.com/
---
