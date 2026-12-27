---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Current API identity, usage counters, and contract limits.
  name: Odds API Account API
  phrasing_intents:
  - id: me_me_get
    intent: Get my account identity and capabilities
    question: Which API key am I authenticated as?
  - id: usage_usage_get
    intent: Check my API credit usage
    question: How many API credits have I used so far?
  - id: limits_limits_get
    intent: Get my API limits
    question: What are my API-credit and request limits?
  phrasing_ops: 3
  slug: odds-api-account-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Positive EV, arbitrage, middle, and bonus-bet opportunity feeds.
  name: Odds API Betting opportunities API
  phrasing_intents:
  - id: snapshot_bets_snapshot_get
    intent: Get a snapshot of betting opportunities
    question: What betting opportunities are available right now for a given event?
  - id: stream_bets_stream_get
    intent: Stream live betting opportunities over SSE
    question: How do I get live betting opportunity updates without polling snapshots?
  - id: websocket_bets_ws
    intent: Stream live betting opportunities over WebSocket
    question: Is there a WebSocket feed for live betting lines?
  phrasing_ops: 3
  slug: odds-api-betting-opportunities-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Supported sports, leagues, bookmakers, and approximate market coverage.
  name: Odds API Catalog API
  phrasing_intents:
  - id: sports_sports_get
    intent: List sports with odds coverage
    question: Which sports does the odds catalog cover?
  - id: leagues_leagues_get
    intent: List leagues for a sport
    question: Which leagues are available for a given sport?
  - id: bookmakers_bookmakers_get
    intent: List bookmakers available in a country
    question: Which bookmakers accept bets in a given country?
  - id: bookmaker_countries_bookmakers_countries_get
    intent: List countries and bookmakers per country
    question: In which countries are bookmakers available?
  - id: coverage_coverage_get
    intent: Check bookmaker market coverage
    question: Which markets does a bookmaker cover for a sport?
  phrasing_ops: 5
  slug: odds-api-catalog-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Event-linked prediction-market order books with probability ladders, liquidity, and live updates.
  name: Odds API Prediction markets API
  phrasing_intents:
  - id: prediction_orderbook_snapshot_events__event_id__prediction_markets_orderbook_snapshot_get
    intent: Get a prediction market order book snapshot
    question: What are the Polymarket and Kalshi order books for a WagerWise event?
  - id: prediction_orderbook_stream_events__event_id__prediction_markets_orderbook_stream_get
    intent: Stream prediction market order book changes
    question: How do I get live prediction market order book changes for an event?
  - id: websocket_events_event_id_prediction_markets_orderbook_ws
    intent: Open a WebSocket for prediction market order books
    question: Can I open a WebSocket to receive prediction market order book updates?
  phrasing_ops: 3
  slug: odds-api-prediction-markets-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Racing event discovery and live racing event updates.
  name: Odds API Racing events API
  phrasing_intents:
  - id: list_racing_events_racing_events_get
    intent: Search horse, greyhound and harness races
    question: What horse races are starting in Australia today?
  - id: stream_racing_events_racing_events_stream_get
    intent: Stream racing events over Server-Sent Events
    question: How do I get racing event updates as they happen with Server-Sent Events?
  - id: websocket_racing_events_ws
    intent: Stream racing events over WebSocket
    question: Can I get racing event updates in real time over WebSocket?
  - id: get_racing_event_racing_events__event_id__get
    intent: Get one racing event's details
    question: What are the details of a specific race?
  phrasing_ops: 4
  slug: odds-api-racing-events-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Racing odds snapshots, home racing feeds, Server-Sent Events, and WebSocket updates.
  name: Odds API Racing odds API
  phrasing_intents:
  - id: get_racing_odds_snapshot_racing_events__event_id__odds_get
    intent: Get bookmaker odds snapshots for a race
    question: What are the current bookmaker prices for a horse race?
  - id: stream_racing_odds_racing_events__event_id__odds_stream_get
    intent: Stream race odds changes over SSE
    question: How do I get live race odds updates over server-sent events?
  - id: websocket_racing_events_event_id_odds_ws
    intent: Stream race odds changes over WebSocket
    question: Can I get live race odds over a WebSocket connection?
  phrasing_ops: 3
  slug: odds-api-racing-odds-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Sports event result lookup.
  name: Odds API Results API
  phrasing_intents:
  - id: get_event_results_events__event_id__results_get
    intent: Get the result of a sports event
    question: Has the match or race finished yet?
  phrasing_ops: 1
  slug: odds-api-results-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Upcoming and live sports events plus event metadata.
  name: Odds API Sports events API
  phrasing_intents:
  - id: list_events_events_get
    intent: Search sports and racing events
    question: Which football matches are scheduled for this weekend?
  - id: list_live_event_candidates_events_live_get
    intent: List events candidates for live play
    question: Which events are candidates for live play right now?
  - id: get_event_events__event_id__get
    intent: Get details of a sports event
    question: What are the current details of a specific event?
  - id: event_bookmakers_events__event_id__bookmakers_get
    intent: List bookmakers covering an event
    question: Which bookmakers offer odds on a given event?
  phrasing_ops: 4
  slug: odds-api-sports-events-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Sports betting exchange order books with back/lay ladders, liquidity, and live updates.
  name: Odds API Sports exchange API
  phrasing_intents:
  - id: exchange_orderbook_snapshot_events__event_id__exchange_orderbook_snapshot_get
    intent: Get a snapshot of an event's exchange order book
    question: What were the best back and lay prices on a horse race's exchange book at a given moment?
  - id: exchange_orderbook_stream_events__event_id__exchange_orderbook_stream_get
    intent: Stream an event's exchange order book changes
    question: How do I get live exchange book changes for an event after the initial snapshot?
  - id: websocket_events_event_id_exchange_orderbook_ws
    intent: Connect to an event's exchange book WebSocket
    question: How do I subscribe to live exchange book changes for a tennis match over WebSocket?
  - id: exchange_markets_events__event_id__exchange_markets_get
    intent: List an event's available Betfair markets
    question: Which Betfair markets are available for a soccer match?
  - id: betfair_event_markets_exchange_betfair_events__betfair_event_id__markets_get
    intent: List exchange markets for a Betfair event ID
    question: What markets exist on Betfair for a tennis match by its Betfair event ID?
  - id: websocket_exchange_orderbooks_ws
    intent: Subscribe to exchange order books over WebSocket
    question: How do I subscribe to up to five exchange order books on one WebSocket?
  - id: websocket_exchange_tennis_scores
    intent: Subscribe to live tennis scores over WebSocket
    question: How do I get live tennis scores over WebSocket?
  phrasing_ops: 7
  slug: odds-api-sports-exchange-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Sports odds snapshots, line movement, Server-Sent Events, and WebSocket updates.
  name: Odds API Sports odds API
  phrasing_intents:
  - id: odds_snapshot_events__event_id__odds_snapshot_get
    intent: Get the current odds snapshot for an event
    question: What are the current odds lines for a sporting event right now?
  - id: odds_stream_events__event_id__odds_stream_get
    intent: Stream live odds changes for an event
    question: How do I get live odds updates for a game as they happen?
  - id: websocket_events_event_id_odds_ws
    intent: Connect to an event's odds WebSocket
    question: Can I get live odds changes over a WebSocket instead of SSE?
  - id: odds_history_events__event_id__odds_history_get
    intent: Get odds history for a selection
    question: How has a particular selection's odds moved over time?
  - id: odds_history_stream_events__event_id__odds_history_stream_get
    intent: Stream line movement for a selection
    question: How do I chart a selection's odds movement live?
  - id: websocket_events_event_id_odds_history_ws
    intent: Connect to a selection's odds history WebSocket
    question: Can I get line movement for a selection over a WebSocket?
  phrasing_ops: 6
  slug: odds-api-sports-odds-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API identity, base URL, authentication, and reference links.
  name: Odds API Start here API
  phrasing_intents:
  - id: root__get
    intent: Get API metadata
    question: What version of the Odds API is this?
  phrasing_ops: 1
  slug: odds-api-start-here-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Buyer-facing API availability, latency, stream health, and rate-limit health.
  name: Odds API Status API
  phrasing_intents:
  - id: public_status_status_get
    intent: Check public API health
    question: Is the public odds API up right now?
  phrasing_ops: 1
  slug: odds-api-status-api
- baseURL: https://api.odds-api.net/v1
  baseurl_source: declared
  description: Public-safe embeddable widget feeds for approved API clients.
  name: Odds API Widgets API
  phrasing_intents:
  - id: odds_ticker_widgets_odds_ticker_get
    intent: Get an embeddable odds ticker
    question: How do I get a live odds ticker for a league and bookmaker?
  phrasing_ops: 1
  slug: odds-api-widgets-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/odds-api/capabilities/odds-api-capability-edges.yml
  title: Odds API Business Capability Map
  type: CapabilityMap
  url: capabilities/odds-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/odds-api/plans/odds-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odds-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/odds-api/rate-limits/odds-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/odds-api-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://odds-api.net/pricing
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/odds-api/odds-api/blob/main/AGENTS.md
- group: other
  href: https://artifacts.apis.io/odds-api/overlays/odds-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/odds-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/odds-api/mcp/odds-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/odds-api-mcp.yml
- group: auth
  href: https://artifacts.apis.io/odds-api/security/odds-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odds-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odds-api/security/odds-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odds-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/odds-api/authentication/odds-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odds-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/odds-api/security/odds-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/odds-api-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/odds-api/well-known/odds-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odds-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/odds-api/well-known/odds-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odds-api-security.txt
- group: agent
  href: https://artifacts.apis.io/odds-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odds-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://odds-api.net/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odds-api.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odds-api.net/privacy
- group: company
  title: ''
  type: Website
  url: https://odds-api.net/
- group: commercial
  href: https://artifacts.apis.io/odds-api/terms/odds-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/odds-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/odds-api/privacy/odds-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/odds-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/odds-api/eligibility/odds-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/odds-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/odds-api/ai-preferences/odds-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/odds-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/odds-api/data-license/odds-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/odds-api-data-license.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://odds-api.net/sla-status-support
created: '2026-09-17'
description: OpenAPI-first sports betting odds API (odds-api.net) providing bookmaker odds, odds comparison, arbitrage, positive EV, line movement, and racing/sports coverage via REST plus SSE and WebSocket streaming. Agent-native with an MCP server, llms.txt, and agent instruction files, plus TypeScript and Python SDKs.
finops:
- has_sources: true
  method: derived
  name: Odds API Finops
  primary_unit: subscription
  service_category: ''
  slug: odds-api-finops
  template: false
image: https://raw.githubusercontent.com/odds-api/odds-api/main/assets/odds-api-hero.svg
layout: provider
mcp_servers:
- description: Official MCP server for sports and racing odds workflows. Distributed as a locally-run stdio package (npx @odds-api/mcp); wraps the Odds API REST V1 contract as agent tools, including bookmaker compar
  name: Odds API MCP Server
  slug: odds-api-mcp-server
modified: '2026-09-17'
name: Odds API
nav: Providers
network: true
overview: 'Odds API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Betting opportunities API, Catalog API, and 10 more. Tagged areas include Sports, Sports Betting, Betting Odds, Bookmaker Odds, and Live Odds.


  The Odds API catalog on APIs.io includes 1 Spectral governance ruleset.


  Odds API''s developer surface includes pricing, authentication, and 23 more developer resources.'
plans:
- name: Odds API Plans Pricing
  plan_count: 5
  slug: odds-api-plans-pricing
- name: Odds API Price Estimates
  plan_count: 0
  slug: odds-api-price-estimates
random_paper: 25
rate_limits:
- limit_count: 5
  name: Odds API Rate Limits
  slug: odds-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Odds API API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 10
  slug: odds-api-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 63.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.19
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 65.6
    developer_ergonomics: 62.1
    discoverability: 81.7
    operational_transparency: 61.9
  previous_composite: 66.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/odds-api/odds-api-2026-10-11T111805.png
security:
- kind: authentication
  name: Odds API Authentication
  slug: odds-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Odds API Domain Security
  slug: odds-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Odds API Vulnerability Disclosure
  slug: odds-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Odds API arbitrage scanner
  slug: odds-api-arbitrage-scanner
  url: https://artifacts.apis.io/odds-api/skills/odds-api-arbitrage-scanner.md
- name: Odds API line movement tracker
  slug: odds-api-line-movement
  url: https://artifacts.apis.io/odds-api/skills/odds-api-line-movement.md
- name: Odds API positive EV scanner
  slug: odds-api-positive-ev-scanner
  url: https://artifacts.apis.io/odds-api/skills/odds-api-positive-ev-scanner.md
- name: odds-api
  slug: odds-api-provider-skill
  url: https://artifacts.apis.io/odds-api/skills/odds-api-provider-skill.md
slug: odds-api
tags:
- Sports
- Sports Betting
- Betting Odds
- Bookmaker Odds
- Live Odds
- Sportsbook
- Racing
- REST
- Server-Sent Events
- WebSocket
- OpenAPI
- MCP
- Agent-Native
- llms.txt
- SDK
- Postman
website: https://odds-api.net/
---
