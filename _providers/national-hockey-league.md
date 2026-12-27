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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Hockey League Agentic Access
  operation_count: 15
  slug: national-hockey-league-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- description: Public but undocumented JSON API that powers NHL.com and the league's first-party web and mobile apps. Surfaces schedules, scores, play-by-play, standings, teams, players, draft, prospects, season sta
  name: NHL Web API
  slug: nhl-web-api
- description: 'Legacy statistics endpoint at api.nhle.com (and the older statsapi.web.nhl.com) used by community projects and analytics tools. Hosts deeper historical records, play-by-play, and shift data. Like the '
  name: NHL Stats API (Legacy)
  slug: nhl-stats-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Game Center API from National Hockey League — 2 operation(s) for game center.
  name: National Hockey League Game Center API
  slug: national-hockey-league-game-center-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  description: The Players API from National Hockey League — 2 operation(s) for players.
  name: National Hockey League Players API
  slug: national-hockey-league-players-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Schedule API from National Hockey League — 1 operation(s) for schedule.
  name: National Hockey League Schedule API
  slug: national-hockey-league-schedule-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Scores API from National Hockey League — 2 operation(s) for scores.
  name: National Hockey League Scores API
  slug: national-hockey-league-scores-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Standings API from National Hockey League — 2 operation(s) for standings.
  name: National Hockey League Standings API
  slug: national-hockey-league-standings-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from National Hockey League — 2 operation(s) for stats.
  name: National Hockey League Stats API
  slug: national-hockey-league-stats-api
- baseURL: https://api-web.nhle.com/
  baseurl_source: declared
  description: The Teams API from National Hockey League — 4 operation(s) for teams.
  name: National Hockey League Teams API
  slug: national-hockey-league-teams-api
artifact_total: 20
collections:
- collection_type: open
  name: NHL Web Game Center API
  slug: open-national-hockey-league-game-center-api
- collection_type: open
  name: NHL Web Game Center Players API
  slug: open-national-hockey-league-players-api
- collection_type: open
  name: NHL Web Game Center Schedule API
  slug: open-national-hockey-league-schedule-api
- collection_type: open
  name: NHL Web Game Center Scores API
  slug: open-national-hockey-league-scores-api
- collection_type: open
  name: NHL Web Game Center Standings API
  slug: open-national-hockey-league-standings-api
- collection_type: open
  name: NHL Web Game Center Stats API
  slug: open-national-hockey-league-stats-api
- collection_type: open
  name: NHL Web Game Center Teams API
  slug: open-national-hockey-league-teams-api
- collection_type: open
  name: NHL Web API
  slug: open-national-hockey-league
common:
- group: design
  href: https://artifacts.apis.io/national-hockey-league/rules/national-hockey-league-rules.yml
  title: ''
  type: Spectral
  url: rules/national-hockey-league-rules.yml
- group: design
  href: https://artifacts.apis.io/national-hockey-league/vocabulary/national-hockey-league-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/national-hockey-league-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/national-hockey-league/conformance/national-hockey-league-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-hockey-league-conformance.yml
- group: other
  href: https://artifacts.apis.io/national-hockey-league/hosts/national-hockey-league-hosts.yml
  title: ''
  type: Hosts
  url: hosts/national-hockey-league-hosts.yml
- group: other
  href: https://artifacts.apis.io/national-hockey-league/vendors/national-hockey-league-vendors.yml
  title: ''
  type: Vendors
  url: vendors/national-hockey-league-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nhl.com/info/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nhl.com/info/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nhl.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nhl
- group: other
  href: https://artifacts.apis.io/national-hockey-league/capabilities/national-hockey-league-capability-edges.yml
  title: National Hockey League Business Capability Map
  type: CapabilityMap
  url: capabilities/national-hockey-league-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nhl.com/news/
- group: agent
  href: https://artifacts.apis.io/national-hockey-league/agentic-access/national-hockey-league-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-hockey-league-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-hockey-league/security/national-hockey-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-hockey-league-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-hockey-league
- group: company
  title: ''
  type: Website
  url: https://www.nhl.com/
- group: other
  title: ''
  type: Stats
  url: https://www.nhl.com/stats/
- group: other
  title: ''
  type: NHLEdge
  url: https://edge.nhl.com/
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on documented API hosts.
  evidence:
  - status: 404
    url: https://api.nhle.com/openapi.json
  - status: 404
    url: https://api-web.nhle.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: The National Hockey League (NHL) is the premier professional ice hockey league in North America, comprised of 32 franchises across the United States and Canada. The NHL produces the Stanley Cup playoffs and is one of the major North American professional sports leagues. The NHL does not publish an officially documented developer portal; the league operates undocumented JSON endpoints used by its first-party web and mobile apps (api-web.nhle.com) and provides advanced statistics through NHL EDGE. Commercial data feeds are licensed through SMT, Sportradar, and other approved partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-hockey-league.png
layout: provider
modified: '2026-10-06'
name: National Hockey League
nav: Providers
network: true
overview: 'National Hockey League publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Game Center API, Players API, Schedule API, and 6 more. Tagged areas include Sports, Hockey, Entertainment, Professional League, and Tickets.


  The National Hockey League catalog on APIs.io includes 1 Spectral governance ruleset.


  National Hockey League''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: National Hockey League API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: national-hockey-league-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 47.8
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-hockey-league/national-hockey-league-2026-06-20T190023.png
security:
- kind: domain-security
  name: National Hockey League Domain Security
  slug: national-hockey-league-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: national-hockey-league
tags:
- Sports
- Hockey
- Entertainment
- Professional League
- Tickets
- Fantasy - Sports - Hockey - Entertainment - Professional League
website: https://www.nhl.com/
---
