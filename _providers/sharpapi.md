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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: SharpAPI Agentic Access
  operation_count: 36
  slug: sharpapi-agentic-access
  summary_line: 36 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Account info, usage, and key management
  name: SharpAPI Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: What tier am I on and what limits apply to my account?
  - id: getAccountUsage
    intent: Check my usage and rate limits
    question: How many requests have I used this billing period?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys do I have access to?
  - id: createApiKey
    intent: Create a new API key
    question: How do I generate a new API key?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I permanently revoke an API key?
  - id: rotateApiKey
    intent: Rotate an API key
    question: How do I rotate an API key and keep the old one valid for a while?
  phrasing_ops: 6
  slug: sharpapi-account-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Public betting splits — handle % and bet % from DraftKings (recreational) and Circa Sports (sharp-friendly), plus ticket-only percentages derived from BetMGM. Splits are a fixed three-source feature a
  name: SharpAPI Betting Splits API
  phrasing_intents:
  - id: listSplits
    intent: List public betting splits
    question: What handle and bet percentages are public sharps getting on every tracked event?
  - id: getSplitsHistory
    intent: Get splits history for an event
    question: How have public splits on an event changed over the last 48 hours?
  phrasing_ops: 2
  slug: sharpapi-betting-splits-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Sportsbook deep link generation
  name: SharpAPI Deep Links API
  phrasing_intents:
  - id: batchDeepLinks
    intent: Look up deep links for many IDs at once
    question: How do I get redirect paths for a batch of odds IDs in one call?
  - id: redirectDeepLink
    intent: Get a single sportsbook deep link
    question: How do I get a direct link to a sportsbook for a betting opportunity?
  phrasing_ops: 2
  slug: sharpapi-deep-links-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Event discovery and details
  name: SharpAPI Events API
  phrasing_intents:
  - id: listEvents
    intent: List sports events with odds
    question: Which upcoming games have the best odds across sportsbooks?
  - id: getEvent
    intent: Get an event's details
    question: What are the details of a specific event?
  - id: getEventMarkets
    intent: List market types for an event
    question: What market types are available for a game?
  - id: getEventOdds
    intent: Get odds for an event
    question: What odds are available for a game?
  phrasing_ops: 4
  slug: sharpapi-events-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Futures markets and odds
  name: SharpAPI Futures API
  phrasing_intents:
  - id: listFuturesMarkets
    intent: List futures markets across sportsbooks
    question: Which futures markets are available across all sportsbooks?
  - id: listFuturesOdds
    intent: Get cross-book odds for a futures market
    question: Where can I compare futures odds across sportsbooks?
  phrasing_ops: 2
  slug: sharpapi-futures-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Live game state data (Game State add-on or Enterprise)
  name: SharpAPI Game State API
  phrasing_intents:
  - id: listAllGameState
    intent: Get live game state across all sports
    question: What are the live scores and clocks across every sport right now?
  - id: getGameStateForSport
    intent: Get live game state for one sport
    question: How do I get live scores and clocks for a single sport?
  phrasing_ops: 2
  slug: sharpapi-game-state-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Service health and status
  name: SharpAPI Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service health and odds freshness
    question: Is the service up and how fresh is its odds data?
  phrasing_ops: 1
  slug: sharpapi-health-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Odds snapshots, comparisons, batch, and deltas
  name: SharpAPI Odds API
  phrasing_intents:
  - id: listOdds
    intent: List odds across sportsbooks
    question: What odds are available across all sportsbooks for a given event?
  - id: getBestOdds
    intent: Get the best odds per selection
    question: What is the best available odds for each selection across all sportsbooks?
  - id: compareOdds
    intent: Compare odds side by side across books
    question: How do I compare the odds a specific event offers across sportsbooks?
  - id: batchOdds
    intent: Look up odds for many events at once
    question: Can I fetch odds for a batch of events in one request?
  - id: getOddsDelta
    intent: Get odds that changed since a timestamp
    question: Which odds changed since a given timestamp?
  phrasing_ops: 5
  slug: sharpapi-odds-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: +EV, arbitrage, middles, and low-hold opportunities
  name: SharpAPI Opportunities API
  phrasing_intents:
  - id: listEVOpportunities
    intent: List positive expected value betting opportunities
    question: Which sportsbooks offer +EV bets on a given game?
  - id: listArbitrageOpportunities
    intent: List arbitrage opportunities
    question: Where can I find sure-bet opportunities across sportsbooks?
  - id: listMiddleOpportunities
    intent: List middle betting opportunities
    question: What middle bets exist where both sides can win?
  - id: getMiddleOpportunity
    intent: Get a middle opportunity
    question: What are the details of one middle opportunity?
  - id: getMiddlesSummary
    intent: Summarize middle opportunities by sport and league
    question: How many middle opportunities are there in each sport?
  - id: listLowHoldOpportunities
    intent: List markets with low bookmaker hold
    question: Which markets have unusually low vig?
  phrasing_ops: 6
  slug: sharpapi-opportunities-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Sports, leagues, sportsbooks, markets, and teams
  name: SharpAPI Reference Data API
  phrasing_intents:
  - id: listSports
    intent: List sports with events and live counts
    question: Which sports are available to bet on, with how many events each?
  - id: listLeagues
    intent: List leagues with event counts
    question: What leagues exist within a given sport?
  - id: listSportsbooks
    intent: List sportsbooks with status and event counts
    question: Which sportsbooks are available, and how many events do they carry?
  - id: listMarkets
    intent: List market types with descriptions
    question: What kinds of betting markets are available?
  - id: listTeams
    intent: List teams from current odds snapshots
    question: Which teams are showing up in the current odds?
  phrasing_ops: 5
  slug: sharpapi-reference-data-api
- baseURL: https://api.sharpapi.io/api/v1
  baseurl_source: declared
  description: Real-time SSE streaming
  name: SharpAPI Streaming API
  phrasing_intents:
  - id: stream
    intent: Stream real-time betting opportunities
    question: Can I get live arbitrage and middles as they happen?
  phrasing_ops: 1
  slug: sharpapi-streaming-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/sharpapi/capabilities/sharpapi-capability-edges.yml
  title: SharpAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/sharpapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sharpapi/agentic-access/sharpapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sharpapi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sharpapi/plans/sharpapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharpapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/rules/sharpapi-rules.yml
  title: ''
  type: Spectral
  url: rules/sharpapi-rules.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/json-ld/sharpapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharpapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharpapi/vocabulary/sharpapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharpapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sharpapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/data-model/sharpapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharpapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/conventions/sharpapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sharpapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sharpapi/authentication/sharpapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharpapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/errors/sharpapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sharpapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sharpapi/conformance/sharpapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharpapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharpapi/llms/sharpapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharpapi-llms.txt
- group: other
  href: https://artifacts.apis.io/sharpapi/hosts/sharpapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharpapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharpapi/vendors/sharpapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sharpapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/sharpapi/packages/sharpapi-packages.yml
  title: ''
  type: SDKs
  url: packages/sharpapi-packages.yml
- group: build
  href: https://artifacts.apis.io/sharpapi/packages/sharpapi-packages.yml
  title: ''
  type: Packages
  url: packages/sharpapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharpapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharpapi.io/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sharpapi.io\\\
- group: auth
  href: https://artifacts.apis.io/sharpapi/security/sharpapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharpapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharpapi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sharpapi.io
- group: commercial
  title: ''
  type: Pricing
  url: https://sharpapi.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sharpapi.io/sign-up
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sharpapi.io/en/api-reference/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sharpapi.io/en/quickstart/
- group: other
  title: ''
  type: Image
  url: https://sharpapi.io/favicon.ico
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sharp-API
- group: other
  href: https://artifacts.apis.io/sharpapi/privacy/sharpapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sharpapi-privacy-policy.yml
created: '2026-10-14'
description: SharpAPI provides real-time sports betting odds with built-in expected value (EV) and arbitrage data across major US sportsbooks. Their API delivers over 47 million odds daily, supporting multiple sports and leagues, and offers free tier access for developers to integrate betting data, odds comparison, and EV calculations into applications.
finops:
- has_sources: true
  method: derived
  name: SharpAPI Finops
  primary_unit: subscription
  service_category: ''
  slug: sharpapi-finops
  template: false
image: https://sharpapi.io/og-image.png
json_schemas:
- name: Account
  property_count: 5
  slug: sharpapi-account
- name: ApiKey
  property_count: 7
  slug: sharpapi-api-key
- name: DataEnvelope
  property_count: 2
  slug: sharpapi-data-envelope
- name: EventGameState
  property_count: 40
  slug: sharpapi-event-game-state
- name: EVOpportunity
  property_count: 38
  slug: sharpapi-evopportunity
- name: FutureMarket
  property_count: 7
  slug: sharpapi-future-market
- name: FutureOdds
  property_count: 13
  slug: sharpapi-future-odds
- name: League
  property_count: 5
  slug: sharpapi-league
- name: Market
  property_count: 7
  slug: sharpapi-market
- name: MiddleOpportunity
  property_count: 36
  slug: sharpapi-middle-opportunity
- name: Odds
  property_count: 39
  slug: sharpapi-odds
- name: PaginatedEnvelope
  property_count: 3
  slug: sharpapi-paginated-envelope
- name: SplitsGame
  property_count: 11
  slug: sharpapi-splits-game
- name: Sport
  property_count: 5
  slug: sharpapi-sport
- name: Sportsbook
  property_count: 13
  slug: sharpapi-sportsbook
- name: StoreReadiness
  property_count: 7
  slug: sharpapi-store-readiness
- name: Team
  property_count: 7
  slug: sharpapi-team
- name: Usage
  property_count: 3
  slug: sharpapi-usage
jsonld:
- class_count: 30
  name: Sharpapi Context
  property_count: 192
  slug: sharpapi-context
layout: provider
modified: '2026-10-14'
name: SharpAPI
nav: Providers
network: true
overview: 'SharpAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Betting Splits API, Deep Links API, and 8 more. Tagged areas include Company, Sports Betting, Real-Time Data, and Gambling.


  The SharpAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SharpAPI''s developer surface includes authentication, documentation, pricing, signup flow, API reference, getting-started guide, and 24 more developer resources.'
plans:
- name: SharpAPI Plans Pricing
  plan_count: 5
  slug: sharpapi-plans-pricing
- name: SharpAPI Price Estimates
  plan_count: 0
  slug: sharpapi-price-estimates
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: SharpAPI API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: sharpapi-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.25
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 52.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sharpapi/sharpapi-2026-11-03T143110.png
security:
- kind: authentication
  name: SharpAPI Authentication
  slug: sharpapi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SharpAPI Domain Security
  slug: sharpapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: sharpapi-compare-odds
  slug: sharpapi-compare-odds
  url: https://artifacts.apis.io/sharpapi/skills/sharpapi-compare-odds.md
- name: sharpapi-manage-api-keys
  slug: sharpapi-manage-api-keys
  url: https://artifacts.apis.io/sharpapi/skills/sharpapi-manage-api-keys.md
slug: sharpapi
tags:
- Company
- Sports Betting
- Real-Time Data
- Gambling
website: https://sharpapi.io
---
