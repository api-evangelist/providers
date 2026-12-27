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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TheSportsDB Agentic Access
  operation_count: 28
  slug: sportsdb-agentic-access
  summary_line: 28 operations
api_count: 4
apis:
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Events API from TheSportsDB — 5 operation(s) for events.
  name: TheSportsDB Events API
  phrasing_intents:
  - id: eventsNext
    intent: List a team's next five upcoming events
    question: What does my team have coming up in the next five events?
  - id: eventsLast
    intent: Show a team's last five results
    question: What were my team's last five match results?
  - id: eventsDay
    intent: List events on a specific date
    question: Which games were played on a given date?
  - id: eventsSeason
    intent: List all events in a league season
    question: What fixtures make up a whole league season?
  - id: eventsHighlights
    intent: List video highlights of events
    question: Where can I watch video highlights of games?
  phrasing_ops: 5
  slug: sportsdb-events-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Leagues API from TheSportsDB — 5 operation(s) for leagues.
  name: TheSportsDB Leagues API
  phrasing_intents:
  - id: lookupTable
    intent: Get a league's standings for a season
    question: Where can I find a league's table for a given season?
  - id: allSports
    intent: List all sports
    question: What sports does TheSportsDB cover?
  - id: allCountries
    intent: List all countries
    question: Which countries are in the database?
  - id: allLeagues
    intent: List all leagues
    question: What leagues are available across all sports?
  - id: searchAllSeasons
    intent: List all seasons for a league
    question: Which seasons exist for a given league?
  phrasing_ops: 5
  slug: sportsdb-leagues-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Livescores API from TheSportsDB — 1 operation(s) for livescores.
  name: TheSportsDB Livescores API
  phrasing_intents:
  - id: livescoreBySport
    intent: Get live scores for a sport
    question: How do I get live scores for a sport?
  phrasing_ops: 1
  slug: sportsdb-livescores-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Lookup API from TheSportsDB — 5 operation(s) for lookup.
  name: TheSportsDB Lookup API
  phrasing_intents:
  - id: lookupLeague
    intent: Look up a league by ID
    question: How do I get the details of a league from its ID?
  - id: lookupTeam
    intent: Look up a team by ID
    question: How do I get the details of a team from its ID?
  - id: lookupPlayer
    intent: Look up a player by ID
    question: How do I get the details of a player from its ID?
  - id: lookupEvent
    intent: Look up an event by ID
    question: How do I get the details of an event from its ID?
  - id: lookupVenue
    intent: Look up a venue by ID
    question: How do I get the details of a venue from its ID?
  phrasing_ops: 5
  slug: sportsdb-lookup-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Players API from TheSportsDB — 1 operation(s) for players.
  name: TheSportsDB Players API
  phrasing_intents:
  - id: lookupAllPlayers
    intent: List every player on a team
    question: Which players are on a given team?
  phrasing_ops: 1
  slug: sportsdb-players-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Search API from TheSportsDB — 4 operation(s) for search.
  name: TheSportsDB Search API
  phrasing_intents:
  - id: searchTeams
    intent: Find a team by name
    question: How do I look up a sports team by name?
  - id: searchPlayers
    intent: Find players by name
    question: How do I look up athletes by name?
  - id: searchEvents
    intent: Find sports events by name
    question: How do I find an event like a game by name?
  - id: searchVenues
    intent: Find sports venues by name
    question: How do I look up the venue of a game?
  phrasing_ops: 4
  slug: sportsdb-search-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: The Teams API from TheSportsDB — 1 operation(s) for teams.
  name: TheSportsDB Teams API
  phrasing_intents:
  - id: searchAllTeams
    intent: Find teams by league, sport or country
    question: Which teams play in the Premier League?
  phrasing_ops: 1
  slug: sportsdb-teams-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: List leagues, teams, players, and events.
  name: TheSportsDB Lists API
  phrasing_intents:
  - id: listAllLeagues
    intent: List all sports leagues
    question: Which sports leagues are in the database?
  - id: listAllSports
    intent: List all sports categories
    question: What sports categories does the database cover?
  - id: listAllTeams
    intent: List all teams in a league
    question: Which teams play in a particular league?
  phrasing_ops: 3
  slug: sportsdb-lists-api
- baseURL: https://www.thesportsdb.com/api/v1/json
  baseurl_source: declared
  description: Season standings and results.
  name: TheSportsDB Seasons API
  phrasing_intents:
  - id: getSeasonEvents
    intent: List a league's events in a season
    question: What events happened in a league during a given season?
  - id: lookupTable
    intent: Get a league's season standings
    question: Where can I see the current standings for a league?
  - id: listAllSeasons
    intent: List all seasons for a league
    question: Which seasons are available for a league?
  phrasing_ops: 3
  slug: sportsdb-seasons-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Retrieve all supported countries, sports, or leagues. This endpoint provides a comprehensive list of all entities available in the API.
  name: TheSportsDB V2 API All API
  slug: sportsdb-v2-api-all-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Filter events by date, country, sport, or channel. This endpoint allows you to narrow down events based on specific criteria such as date or country.
  name: TheSportsDB V2 API Filter API
  slug: sportsdb-v2-api-filter-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: List all teams, seasons, players, or venues for a specific league or team. This endpoint allows you to retrieve collections of entities related to a specific league or team.
  name: TheSportsDB V2 API List API
  slug: sportsdb-v2-api-list-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Livescores endpoints to retrieve live scores for specific sports or leagues. This endpoint provides real-time scores for ongoing matches or events.
  name: TheSportsDB V2 API Livescores API
  slug: sportsdb-v2-api-livescores-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Lookup for any sports league, team, player, event, or venue using their unique IDs. This endpoint provides detailed information about specific entities based on their IDs.
  name: TheSportsDB V2 API Lookup API
  slug: sportsdb-v2-api-lookup-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Schedule endpoints to retrieve upcoming or previous events for leagues, teams, or venues. This endpoint allows you to get scheduled events based on specific criteria such as league or team.
  name: TheSportsDB V2 API Schedule API
  slug: sportsdb-v2-api-schedule-api
- baseURL: https://www.thesportsdb.com/api/v2/json
  baseurl_source: declared
  description: Search for any sports league, team, player, event, or venue using a text string. This endpoint allows you to find specific entities based on their names.
  name: TheSportsDB V2 API Search API
  slug: sportsdb-v2-api-search-api
artifact_total: 43
collections:
- collection_type: open
  name: TheSportsDB Events API
  slug: open-sportsdb-events-api
- collection_type: open
  name: TheSportsDB Events Leagues API
  slug: open-sportsdb-leagues-api
- collection_type: open
  name: TheSportsDB Events Livescores API
  slug: open-sportsdb-livescores-api
- collection_type: open
  name: TheSportsDB Events Lookup API
  slug: open-sportsdb-lookup-api
- collection_type: open
  name: TheSportsDB Events Players API
  slug: open-sportsdb-players-api
- collection_type: open
  name: TheSportsDB Events Search API
  slug: open-sportsdb-search-api
- collection_type: open
  name: TheSportsDB Events Teams API
  slug: open-sportsdb-teams-api
- collection_type: open
  name: TheSportsDB API
  slug: open-sportsdb
common:
- group: design
  href: https://artifacts.apis.io/sportsdb/rules/thesportsdb-rules.yml
  title: ''
  type: Spectral
  url: rules/thesportsdb-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsdb/rules/sportsdb-rules.yml
  title: ''
  type: Spectral
  url: rules/sportsdb-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsdb/json-ld/sportsdb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportsdb-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportsdb/vocabulary/sportsdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportsdb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sportsdb/data-model/sportsdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportsdb-data-model.yml
- group: design
  href: https://artifacts.apis.io/sportsdb/errors/sportsdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sportsdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sportsdb/conformance/sportsdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportsdb-conformance.yml
- group: other
  href: https://artifacts.apis.io/sportsdb/overlays/sportsdb-events-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sportsdb-events-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sportsdb/llms/sportsdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportsdb-llms.txt
- group: agent
  href: https://artifacts.apis.io/sportsdb/mcp/sportsdb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sportsdb-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sportsdb/well-known/sportsdb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sportsdb-well-known.yml
- group: other
  href: https://artifacts.apis.io/sportsdb/hosts/sportsdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportsdb-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportsdb/vendors/sportsdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportsdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/sportsdb/packages/sportsdb-packages.yml
  title: ''
  type: SDKs
  url: packages/sportsdb-packages.yml
- group: build
  href: https://artifacts.apis.io/sportsdb/packages/sportsdb-packages.yml
  title: ''
  type: Packages
  url: packages/sportsdb-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thesportsdb.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://r2.thesportsdb.com/images/media/league/fanart/xpwsrw1421853005.jpg
- group: other
  href: https://artifacts.apis.io/sportsdb/capabilities/sportsdb-capability-edges.yml
  title: TheSportsDB Business Capability Map
  type: CapabilityMap
  url: capabilities/sportsdb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sportsdb/agentic-access/sportsdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sportsdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sportsdb/security/sportsdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sportsdb/authentication/sportsdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportsdb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.thesportsdb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.thesportsdb.com/documentation
- group: commercial
  href: https://artifacts.apis.io/sportsdb/plans/sportsdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportsdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sportsdb/rate-limits/sportsdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sportsdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sportsdb/finops/sportsdb-finops.yml
  title: ''
  type: FinOps
  url: finops/sportsdb-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.thesportsdb.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://thesportsdb.com/.well-known/agent-skills/index.json
created: '2026-06-25'
description: TheSportsDB is an open, crowd-sourced database of sports artwork and metadata with a free REST API in JSON. It provides data on leagues, teams, players, events, venues, schedules, and season standings across soccer, basketball, baseball, American football, hockey, tennis, and many other sports worldwide, with premium V2 livescores and video highlights for supporters.
finops:
- has_sources: true
  method: generated
  name: TheSportsDB Finops
  primary_unit: ''
  service_category: Sports Data and Media
  slug: sportsdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportsdb.png
json_schemas:
- name: EventBroadcast
  property_count: 1
  slug: sportsdb-event-broadcast
- name: EventLookup
  property_count: 1
  slug: sportsdb-event-lookup
- name: EventScheduleList
  property_count: 1
  slug: sportsdb-event-schedule-list
- name: EventTimeline
  property_count: 1
  slug: sportsdb-event-timeline
- name: PlayerLookup
  property_count: 1
  slug: sportsdb-player-lookup
- name: TeamInfo
  property_count: 1
  slug: sportsdb-team-info
- name: TheSportsDB Team
  property_count: 16
  slug: thesportsdb-team
json_structures:
- name: Thesportsdb Structure
  property_count: 0
  slug: thesportsdb-structure
jsonld:
- class_count: 43
  name: Sportsdb Context
  property_count: 64
  slug: sportsdb-context
- class_count: 0
  name: Thesportsdb Context
  property_count: 4
  slug: thesportsdb-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.thesportsdb.com requiring an API key.
  name: TheSportsDB MCP Server
  slug: sportsdb-mcp-yml
modified: '2026-06-25'
name: TheSportsDB
nav: Providers
network: true
overview: 'TheSportsDB publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Events API, Leagues API, Livescores API, and 13 more. Tagged areas include Sports, Sports Data, Team, Player, and Event.


  The TheSportsDB catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  TheSportsDB''s developer surface includes pricing, authentication, documentation, and 25 more developer resources.'
plans:
- name: TheSportsDB Plans Pricing
  plan_count: 3
  slug: sportsdb-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: TheSportsDB Rate Limits
  slug: sportsdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TheSportsDB API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: sportsdb-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: TheSportsDB — thesportsdb rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: thesportsdb-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 42.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.35
  coverage:
    artifact_dirs: 30
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 35.6
    contract_quality: 73.4
    developer_ergonomics: 35.3
    discoverability: 91.7
    operational_transparency: 7.1
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sportsdb/sportsdb-2026-09-02T160548.png
security:
- kind: authentication
  name: TheSportsDB Authentication
  slug: sportsdb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TheSportsDB Domain Security
  slug: sportsdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sportsdb
tags:
- Sports
- Sports Data
- Team
- Player
- Event
website: https://www.thesportsdb.com
---
