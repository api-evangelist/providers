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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TheSportsDB Agentic Access
  operation_count: 28
  slug: sportsdb-agentic-access
  summary_line: 28 operations
api_count: 3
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
artifact_total: 27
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
- group: other
  href: https://artifacts.apis.io/sportsdb/capabilities/sportsdb-capability-edges.yml
  title: ''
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
  type: LinkedIn
  url: https://www.linkedin.com/company/thesportsdb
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
  title: ''
  type: AgentSkills
  url: https://www.thesportsdb.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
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
- name: TheSportsDB Team
  property_count: 16
  slug: thesportsdb-team
json_structures:
- name: Thesportsdb Structure
  property_count: 0
  slug: thesportsdb-structure
jsonld:
- class_count: 0
  name: Thesportsdb Context
  property_count: 4
  slug: thesportsdb-context
layout: provider
modified: '2026-06-25'
name: TheSportsDB
nav: Providers
network: true
overview: 'TheSportsDB publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Events API, Leagues API, Livescores API, and 6 more. Tagged areas include Sports, Sports Data, Team, Player, and Event.


  The TheSportsDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TheSportsDB''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: TheSportsDB Plans Pricing
  plan_count: 3
  slug: sportsdb-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: TheSportsDB Rate Limits
  slug: sportsdb-rate-limits
rules:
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
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 34.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 63.5
    developer_ergonomics: 28.4
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
  summary_line: TLSv1.3
slug: sportsdb
tags:
- Sports
- Sports Data
- Team
- Player
- Event
website: https://www.thesportsdb.com
---
