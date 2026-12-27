---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sportradar Agentic Access
  operation_count: 25
  slug: sportradar-agentic-access
  summary_line: 25 operations
api_count: 2
apis:
- description: Provides comprehensive NBA data including real-time play-by-play, box scores, standings, team and player statistics, schedules, and injury reports. Covers both regular season and playoffs with live ga
  name: Sportradar NBA API
  slug: nba-api
- description: Delivers detailed NFL data including game summaries, play-by-play, drive charts, team and player statistics, schedules, standings, and depth charts. Supports live feeds and historical season data.
  name: Sportradar NFL API
  slug: nfl-api
- description: Covers 500+ soccer competitions globally, providing live match data, match timelines, team and player statistics, standings, tournament coverage, and detailed competition data for leagues like Premier
  name: Sportradar Soccer API
  slug: soccer-api
- description: Provides pre-match and live odds comparison data from major sportsbooks worldwide, including opening lines, closing lines, and line movement history for sports betting applications and analytics platf
  name: Sportradar Odds API
  slug: odds-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: Team and player profiles, rosters, and biographical information.
  name: Sportradar Competitors API
  slug: sportradar-competitors-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: NBA Push Feeds deliver real-time play-by-play events, statistics, clock updates, and draft activity over HTTP chunked streaming.
  name: Sportradar NBA Push API
  slug: sportradar-nba-push-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: NFL Push Feeds deliver real-time game events, statistics, pulse messages, and draft activity over HTTP chunked streaming.
  name: Sportradar NFL Push API
  slug: sportradar-nfl-push-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: NHL Push Feeds deliver real-time game events, statistics, and enriched clock data over HTTP chunked streaming.
  name: Sportradar NHL Push API
  slug: sportradar-nhl-push-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: Retrieve daily, weekly, and seasonal schedules for sports competitions.
  name: Sportradar Schedules API
  slug: sportradar-schedules-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: Access live and historical game scores and match results.
  name: Sportradar Scores API
  slug: sportradar-scores-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: Soccer Push Feeds deliver real-time match events and statistics over HTTP chunked streaming for 500+ competitions worldwide.
  name: Sportradar Soccer Push API
  slug: sportradar-soccer-push-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: League and tournament standings, rankings, and tables.
  name: Sportradar Standings API
  slug: sportradar-standings-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: Team and player performance statistics across competitions and seasons.
  name: Sportradar Statistics API
  slug: sportradar-statistics-api
- baseURL: https://api.sportradar.com
  baseurl_source: spec
  description: WNBA Push Feeds deliver real-time game events, statistics, and clock updates over HTTP chunked streaming.
  name: Sportradar WNBA Push API
  slug: sportradar-wnba-push-api
artifact_total: 61
collections:
- collection_type: open
  name: Sportradar Push Feeds Competitors API
  slug: open-sportradar-competitors-api
- collection_type: open
  name: Sportradar Push Feeds Competitors NBA Push API
  slug: open-sportradar-nba-push-api
- collection_type: open
  name: Sportradar Push Feeds Competitors NFL Push API
  slug: open-sportradar-nfl-push-api
- collection_type: open
  name: Sportradar Push Feeds Competitors NHL Push API
  slug: open-sportradar-nhl-push-api
- collection_type: open
  name: Sportradar Push Feeds API
  slug: open-sportradar-push-feeds
- collection_type: open
  name: Sportradar Push Feeds Competitors Schedules API
  slug: open-sportradar-schedules-api
- collection_type: open
  name: Sportradar Push Feeds Competitors Scores API
  slug: open-sportradar-scores-api
- collection_type: open
  name: Sportradar Push Feeds Competitors Soccer Push API
  slug: open-sportradar-soccer-push-api
- collection_type: open
  name: Sportradar Sports Data API
  slug: open-sportradar-sports-data
- collection_type: open
  name: Sportradar Push Feeds Competitors Standings API
  slug: open-sportradar-standings-api
- collection_type: open
  name: Sportradar Push Feeds Competitors Statistics API
  slug: open-sportradar-statistics-api
- collection_type: open
  name: Sportradar Push Feeds Competitors WNBA Push API
  slug: open-sportradar-wnba-push-api
common:
- group: agent
  href: https://artifacts.apis.io/sportradar/mcp/sportradar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sportradar-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://sportradar.com/tag/blog/
- group: design
  href: https://artifacts.apis.io/sportradar/rules/sportradar-rules.yml
  title: ''
  type: Spectral
  url: rules/sportradar-rules.yml
- group: design
  href: https://artifacts.apis.io/sportradar/rules/sportradar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sportradar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sportradar/data-model/sportradar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportradar-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sportradar/changelog/sportradar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sportradar-changelog.yml
- group: design
  href: https://artifacts.apis.io/sportradar/conventions/sportradar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sportradar-conventions.yml
- group: start
  href: https://artifacts.apis.io/sportradar/sandbox/sportradar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sportradar-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sportradar/errors/sportradar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sportradar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sportradar/conformance/sportradar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportradar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sportradar/llms/sportradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportradar-llms.txt
- group: auth
  href: https://artifacts.apis.io/sportradar/well-known/sportradar-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sportradar-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/sportradar/well-known/sportradar-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sportradar-apidocs-security.txt
- group: agent
  href: https://artifacts.apis.io/sportradar/well-known/sportradar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sportradar-well-known.yml
- group: other
  href: https://artifacts.apis.io/sportradar/hosts/sportradar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportradar-hosts.yml
- group: build
  href: https://artifacts.apis.io/sportradar/integrations/sportradar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sportradar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sportradar/vendors/sportradar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportradar-vendors.yml
- group: build
  href: https://artifacts.apis.io/sportradar/packages/sportradar-packages.yml
  title: ''
  type: SDKs
  url: packages/sportradar-packages.yml
- group: build
  href: https://artifacts.apis.io/sportradar/packages/sportradar-packages.yml
  title: ''
  type: Packages
  url: packages/sportradar-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportradar.com/ads-challenge/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportradar.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://sportradar.com/tag/news/
- group: other
  href: https://artifacts.apis.io/sportradar/capabilities/sportradar-capability-edges.yml
  title: Sportradar Business Capability Map
  type: CapabilityMap
  url: capabilities/sportradar-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sportradar/plans/sportradar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportradar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sportradar/rate-limits/sportradar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sportradar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sportradar/finops/sportradar-finops.yml
  title: ''
  type: FinOps
  url: finops/sportradar-finops.yml
- group: agent
  href: https://artifacts.apis.io/sportradar/agentic-access/sportradar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sportradar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sportradar/security/sportradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportradar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sportradar/authentication/sportradar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportradar-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sportradar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sportradar
- group: start
  title: ''
  type: Portal
  url: https://developer.sportradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sportradar.com/docs/read/Home
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sportradar.com/getting-started/docs/get-started
- group: company
  title: ''
  type: Website
  url: https://sportradar.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sportradar.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.sportradar.com/docs/read/Home#support
- group: docs
  href: https://artifacts.apis.io/sportradar/json-schema/sportradar-sport-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportradar-sport-event-schema.json
- group: docs
  href: https://artifacts.apis.io/sportradar/json-schema/sportradar-competitor-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportradar-competitor-schema.json
- group: design
  href: https://artifacts.apis.io/sportradar/json-structure/sportradar-sport-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sportradar-sport-event-structure.json
- group: design
  href: https://artifacts.apis.io/sportradar/json-ld/sportradar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportradar-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportradar/rules/sportradar-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sportradar-rules.yml
- group: design
  href: https://artifacts.apis.io/sportradar/vocabulary/sportradar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportradar-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.sportradar.com/llms.txt
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.sportradar.com/getting-started/docs/get-started.md
  reason: js-rendered-docs
  state: unreadable
created: '2024-12-25'
description: Sportradar is the world's leading sports technology company, providing comprehensive sports data APIs delivering real-time scores, statistics, odds, and content for over 80 sports and 500 leagues worldwide. Their APIs serve media companies, sportsbooks, fantasy sports platforms, and sports technology companies with structured data covering NBA, NFL, MLB, NHL, soccer, tennis, golf, esports, and hundreds of other sports. Sportradar APIs use REST with API key authentication and deliver JSON and XML responses.
examples:
- key_count: 2
  name: Sportradar Get Nba Daily Schedule Example
  slug: sportradar-get-nba-daily-schedule-example
- key_count: 2
  name: Sportradar Get Nba Game Summary Example
  slug: sportradar-get-nba-game-summary-example
- key_count: 2
  name: Sportradar Get Soccer Match Summary Example
  slug: sportradar-get-soccer-match-summary-example
finops:
- has_sources: true
  method: generated
  name: Sportradar Finops
  primary_unit: ''
  service_category: Sports Data Licensing
  slug: sportradar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportradar.png
json_schemas:
- name: Competition
  property_count: 3
  slug: sportradar-competition
- name: Sportradar Competitor
  property_count: 11
  slug: sportradar-competitor
- name: ConferenceStandings
  property_count: 3
  slug: sportradar-conferencestandings
- name: DailySchedule
  property_count: 2
  slug: sportradar-daily-schedule
- name: DailySchedule
  property_count: 2
  slug: sportradar-dailyschedule
- name: GameSummary
  property_count: 6
  slug: sportradar-game-summary
- name: GameSummary
  property_count: 6
  slug: sportradar-gamesummary
- name: PlayerProfile
  property_count: 8
  slug: sportradar-player-profile
- name: PlayerProfile
  property_count: 8
  slug: sportradar-playerprofile
- name: ScheduledGame
  property_count: 6
  slug: sportradar-scheduledgame
- name: Sportradar Sport Event
  property_count: 10
  slug: sportradar-sport-event
- name: SportEventSummary
  property_count: 2
  slug: sportradar-sport-event-summary
- name: SportEvent
  property_count: 4
  slug: sportradar-sportevent
- name: SportEventStatus
  property_count: 4
  slug: sportradar-sporteventstatus
- name: SportEventSummary
  property_count: 2
  slug: sportradar-sporteventsummary
- name: Standings
  property_count: 2
  slug: sportradar-standings
- name: TeamRef
  property_count: 3
  slug: sportradar-teamref
- name: TeamScore
  property_count: 4
  slug: sportradar-teamscore
- name: TeamStanding
  property_count: 6
  slug: sportradar-teamstanding
- name: Venue
  property_count: 5
  slug: sportradar-venue
json_structures:
- name: Sportradar Sport Event Structure
  property_count: 0
  slug: sportradar-sport-event-structure
- name: Sportradar Structure
  property_count: 0
  slug: sportradar-structure
jsonld:
- class_count: 42
  name: Sportradar Context
  property_count: 3
  slug: sportradar-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.sportradar.com requiring an API key.
  name: Sportradar MCP Server
  slug: sportradar-mcp-yml
modified: '2026-05-29'
name: Sportradar
nav: Providers
network: true
overview: 'Sportradar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Competitors API, NBA Push API, NFL Push API, and 11 more. Tagged areas include Data, Esports, Fantasy Sports, HTTP Chunked, and Media.


  The Sportradar catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sportradar''s developer surface includes engineering blog, changelog, sandbox, authentication, developer portal, documentation, getting-started guide, and 37 more developer resources.'
plans:
- name: Sportradar Plans Pricing
  plan_count: 1
  slug: sportradar-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Sportradar Rate Limits
  slug: sportradar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Sportradar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: sportradar-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Sportradar API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 5
  slug: sportradar-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 50.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 55.8
    discoverability: 78.3
    operational_transparency: 40.5
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sportradar/sportradar-2026-06-20T194345.png
security:
- kind: authentication
  name: Sportradar Authentication
  slug: sportradar-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sportradar Domain Security
  slug: sportradar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportradar
tags:
- Data
- Esports
- Fantasy Sports
- HTTP Chunked
- Media
- Push
- Real-Time
- Sports
- Sports Data
- Statistics
- Streaming
website: https://sportradar.com/
---
