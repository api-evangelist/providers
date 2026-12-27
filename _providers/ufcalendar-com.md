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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: UFC Calendar Agentic Access
  operation_count: 64
  slug: ufcalendar-com-agentic-access
  summary_line: 64 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Account API from UFC Calendar — 4 operation(s) for account.
  name: UFC Calendar Account API
  slug: ufcalendar-com-account-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: UFCalendar's own editorial archive — previews, recaps, investigations.
  name: UFC Calendar Articles API
  slug: ufcalendar-com-articles-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Broadcast API from UFC Calendar — 2 operation(s) for broadcast.
  name: UFC Calendar Broadcast API
  slug: ufcalendar-com-broadcast-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: Open endpoints that need no credential.
  name: UFC Calendar Discovery API
  slug: ufcalendar-com-discovery-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Events API from UFC Calendar — 11 operation(s) for events.
  name: UFC Calendar Events API
  slug: ufcalendar-com-events-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Fighters API from UFC Calendar — 9 operation(s) for fighters.
  name: UFC Calendar Fighters API
  slug: ufcalendar-com-fighters-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Fights API from UFC Calendar — 6 operation(s) for fights.
  name: UFC Calendar Fights API
  slug: ufcalendar-com-fights-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: UFCalendar's matchmaker — the fights worth making, scored by our own engine. Not a list of bookings.
  name: UFC Calendar Matchmaker API
  slug: ufcalendar-com-matchmaker-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: 'The UFCalendar consensus line: one anonymised line per corner across the sportsbooks we track. Information only, not betting advice.'
  name: UFC Calendar Odds API
  slug: ufcalendar-com-odds-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Orgs API from UFC Calendar — 4 operation(s) for orgs.
  name: UFC Calendar Orgs API
  slug: ufcalendar-com-orgs-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Power Index API from UFC Calendar — 1 operation(s) for power index.
  name: UFC Calendar Power Index API
  slug: ufcalendar-com-power-index-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Predictions API from UFC Calendar — 1 operation(s) for predictions.
  name: UFC Calendar Predictions API
  slug: ufcalendar-com-predictions-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Rankings API from UFC Calendar — 3 operation(s) for rankings.
  name: UFC Calendar Rankings API
  slug: ufcalendar-com-rankings-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The referee on every settled bout, derived from the bout record.
  name: UFC Calendar Referees API
  slug: ufcalendar-com-referees-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: 'A promotion''s roster as published by the promotion itself (UFC): who it lists as active, off its roster or retired, and the confirmed moves between those. The `roster` field and filter on fighters are'
  name: UFC Calendar Rosters API
  slug: ufcalendar-com-rosters-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Scorecards API from UFC Calendar — 5 operation(s) for scorecards.
  name: UFC Calendar Scorecards API
  slug: ufcalendar-com-scorecards-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Search API from UFC Calendar — 1 operation(s) for search.
  name: UFC Calendar Search API
  slug: ufcalendar-com-search-api
- baseURL: https://api.ufcalendar.com
  baseurl_source: declared
  description: The Record Book (statistical leaderboards per promotion) and the year in review.
  name: UFC Calendar Stats API
  slug: ufcalendar-com-stats-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/ufcalendar-com/capabilities/ufcalendar-com-capability-edges.yml
  title: UFC Calendar Business Capability Map
  type: CapabilityMap
  url: capabilities/ufcalendar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ufcalendar-com/agentic-access/ufcalendar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ufcalendar-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/rules/ufcalendar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ufcalendar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/json-ld/ufcalendar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ufcalendar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/vocabulary/ufcalendar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ufcalendar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/data-model/ufcalendar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ufcalendar-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/security/ufcalendar-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ufcalendar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/authentication/ufcalendar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ufcalendar-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/errors/ufcalendar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ufcalendar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ufcalendar-com/conformance/ufcalendar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ufcalendar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ufcalendar-com/llms/ufcalendar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ufcalendar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ufcalendar-com/mcp/ufcalendar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ufcalendar-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/well-known/ufcalendar-com-ufcalendar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ufcalendar-com-ufcalendar-security.txt
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/well-known/ufcalendar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ufcalendar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ufcalendar-com/well-known/ufcalendar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ufcalendar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ufcalendar-com/hosts/ufcalendar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ufcalendar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ufcalendar-com/vendors/ufcalendar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ufcalendar-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ufcalendar-com/packages/ufcalendar-com-packages.yml
  title: ''
  type: Packages
  url: packages/ufcalendar-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ufcalendar.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ufcalendar.com/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@ufcalendar/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ufcalendar.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ufcalendar.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.ufcalendar.com/docs
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/security/ufcalendar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ufcalendar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ufcalendar-com/security/ufcalendar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ufcalendar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ufcalendar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ufcalendar.com/blog
created: '2026-11-27'
description: UFC Calendar provides a comprehensive MMA event calendar covering UFC, PFL, ONE, RIZIN, KSW and other promotions. It aggregates schedules, results, rankings and fighter information from official announcements and public records, offering developers a reliable API for building MMA apps, analytics, and fan experiences.
image: https://www.ufcalendar.com/opengraph-image
json_schemas:
- name: EventLiveResponse
  property_count: 2
  slug: ufcalendar-com-event-live-response
- name: FighterDisciplineResponse
  property_count: 2
  slug: ufcalendar-com-fighter-discipline-response
- name: LeaderboardResponse
  property_count: 2
  slug: ufcalendar-com-leaderboard-response
- name: PowerIndexBoardResponse
  property_count: 2
  slug: ufcalendar-com-power-index-board-response
- name: RecordBookResponse
  property_count: 2
  slug: ufcalendar-com-record-book-response
- name: RosterMovesResponse
  property_count: 2
  slug: ufcalendar-com-roster-moves-response
jsonld:
- class_count: 120
  name: Ufcalendar Com Context
  property_count: 351
  slug: ufcalendar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ufcalendar.com.
  name: UFC Calendar MCP Server
  slug: ufcalendar-com-mcp-yml
modified: '2026-11-27'
name: UFC Calendar
nav: Providers
network: true
overview: 'UFC Calendar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Articles API, Broadcast API, and 15 more. Tagged areas include MMA, Sports, Calendar, and Data.


  The UFC Calendar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UFC Calendar''s developer surface includes authentication, API reference, engineering blog, and 25 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: UFC Calendar API Rules
  rule_count: 65
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 13
  slug: ufcalendar-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 41.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: UFC Calendar Authentication
  slug: ufcalendar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UFC Calendar Domain Security
  slug: ufcalendar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UFC Calendar Vulnerability Disclosure
  slug: ufcalendar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ufcalendar-com
tags:
- MMA
- Sports
- Calendar
- Data
website: https://ufcalendar.com/
---
