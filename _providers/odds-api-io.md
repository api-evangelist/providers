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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Odds-API.io Agentic Access
  operation_count: 33
  slug: odds-api-io-agentic-access
  summary_line: 33 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Arbitrage Bets API from Odds-API.io — 1 operation(s) for arbitrage bets.
  name: Odds-API.io Arbitrage Bets API
  slug: odds-api-io-arbitrage-bets-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Bookmakers API from Odds-API.io — 4 operation(s) for bookmakers.
  name: Odds-API.io Bookmakers API
  slug: odds-api-io-bookmakers-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Dropping Odds API from Odds-API.io — 1 operation(s) for dropping odds.
  name: Odds-API.io Dropping Odds API
  slug: odds-api-io-dropping-odds-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Events API from Odds-API.io — 4 operation(s) for events.
  name: Odds-API.io Events API
  slug: odds-api-io-events-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Historical API from Odds-API.io — 4 operation(s) for historical.
  name: Odds-API.io Historical API
  slug: odds-api-io-historical-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Leagues API from Odds-API.io — 1 operation(s) for leagues.
  name: Odds-API.io Leagues API
  slug: odds-api-io-leagues-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Mappings API from Odds-API.io — 1 operation(s) for mappings.
  name: Odds-API.io Mappings API
  slug: odds-api-io-mappings-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Markets API from Odds-API.io — 1 operation(s) for markets.
  name: Odds-API.io Markets API
  slug: odds-api-io-markets-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Odds API from Odds-API.io — 6 operation(s) for odds.
  name: Odds-API.io Odds API
  slug: odds-api-io-odds-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Outrights API from Odds-API.io — 3 operation(s) for outrights.
  name: Odds-API.io Outrights API
  slug: odds-api-io-outrights-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Participants API from Odds-API.io — 3 operation(s) for participants.
  name: Odds-API.io Participants API
  slug: odds-api-io-participants-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Settlement API from Odds-API.io — 2 operation(s) for settlement.
  name: Odds-API.io Settlement API
  slug: odds-api-io-settlement-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Sports API from Odds-API.io — 1 operation(s) for sports.
  name: Odds-API.io Sports API
  slug: odds-api-io-sports-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Value Bets API from Odds-API.io — 1 operation(s) for value bets.
  name: Odds-API.io Value Bets API
  slug: odds-api-io-value-bets-api
- baseURL: https://api.odds-api.io/v3
  baseurl_source: declared
  description: The Same Game Parlays API from Odds-API.io, for same game parlays.
  name: Odds-API.io Same Game Parlays API
  slug: odds-api-io-same-game-parlays-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/odds-api-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/odds-api-io/cli/odds-api-io-cli.yml
  title: ''
  type: CLI
  url: cli/odds-api-io-cli.yml
- group: other
  href: https://artifacts.apis.io/odds-api-io/capabilities/odds-api-io-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/odds-api-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/odds-api-io/agentic-access/odds-api-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odds-api-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/odds-api-io/rate-limits/odds-api-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/odds-api-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/odds-api-io/plans/odds-api-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odds-api-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/odds-api-io/rules/odds-api-io-rules.yml
  title: ''
  type: Spectral
  url: rules/odds-api-io-rules.yml
- group: design
  href: https://artifacts.apis.io/odds-api-io/json-ld/odds-api-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/odds-api-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/odds-api-io/vocabulary/odds-api-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/odds-api-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/odds-api-io/data-model/odds-api-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/odds-api-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/odds-api-io/authentication/odds-api-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odds-api-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/odds-api-io/errors/odds-api-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/odds-api-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/odds-api-io/conformance/odds-api-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/odds-api-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/odds-api-io/llms/odds-api-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odds-api-io-llms.txt
- group: other
  href: https://artifacts.apis.io/odds-api-io/a2a/odds-api-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/odds-api-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/odds-api-io/mcp/odds-api-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/odds-api-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/odds-api-io/mcp/odds-api-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/odds-api-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/odds-api-io/well-known/odds-api-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odds-api-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/odds-api-io/hosts/odds-api-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odds-api-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/odds-api-io/vendors/odds-api-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odds-api-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/odds-api-io/packages/odds-api-io-packages.yml
  title: ''
  type: SDKs
  url: packages/odds-api-io-packages.yml
- group: build
  href: https://artifacts.apis.io/odds-api-io/packages/odds-api-io-packages.yml
  title: ''
  type: Packages
  url: packages/odds-api-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.odds-api.io/changelog
- group: auth
  href: https://artifacts.apis.io/odds-api-io/security/odds-api-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odds-api-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odds-api.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.odds-api.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.odds-api.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.odds-api.io/index
- group: operate
  title: ''
  type: Support
  url: https://status.odds-api.io
- group: company
  title: ''
  type: Blog
  url: https://odds-api.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odds-api-io
- group: commercial
  title: ''
  type: Pricing
  url: https://odds-api.io/pricing
- group: other
  title: ''
  type: APIsJSON
  url: https://odds-api.io/apis.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odds-api.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odds-api.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://odds-api.io/pricing
- group: commercial
  href: https://artifacts.apis.io/odds-api-io/terms/odds-api-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/odds-api-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/odds-api-io/privacy/odds-api-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/odds-api-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/odds-api-io/eligibility/odds-api-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/odds-api-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/odds-api-io/ai-preferences/odds-api-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/odds-api-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/odds-api-io/data-license/odds-api-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/odds-api-io-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/odds-api-io/odds-api-mcp-server
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.odds-api.io/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.odds-api.io/.well-known/skills/index.json
created: '2026-11-06'
description: Odds-API.io provides real-time and historical sports betting odds from 500+ bookmakers across 37 sports, including betting exchanges (Betfair Exchange, Sharp Exchange) and prediction markets (Polymarket, Kalshi), over REST, WebSocket and an MCP server. It delivers pre-match and live odds, player props, outrights, scores and bet settlement, odds movement history, value-bet, arbitrage and dropping-odds detection, and native ID mappings to bookmaker and prediction-market identifiers, with published pricing plans, rate limits and SDKs for Node.js, Python, PHP, Go and R.
image: https://odds-api.io/og-image-v2.png
json_schemas:
- name: controllers.EventResponse
  property_count: 13
  slug: odds-api-io-controllers-event-response
- name: controllers.GradeRequest
  property_count: 1
  slug: odds-api-io-controllers-grade-request
- name: controllers.GradesResponse
  property_count: 1
  slug: odds-api-io-controllers-grades-response
- name: controllers.LeagueResponse
  property_count: 3
  slug: odds-api-io-controllers-league-response
- name: controllers.MarketsResponse
  property_count: 2
  slug: odds-api-io-controllers-markets-response
- name: controllers.NativeIDMappingPage
  property_count: 2
  slug: odds-api-io-controllers-native-idmapping-page
- name: controllers.SettlementsResponse
  property_count: 2
  slug: odds-api-io-controllers-settlements-response
- name: controllers.SgpBookmaker
  property_count: 4
  slug: odds-api-io-controllers-sgp-bookmaker
- name: controllers.SgpLegsResponse
  property_count: 6
  slug: odds-api-io-controllers-sgp-legs-response
- name: controllers.SgpQuoteRequest
  property_count: 3
  slug: odds-api-io-controllers-sgp-quote-request
- name: controllers.SgpQuoteResponse
  property_count: 2
  slug: odds-api-io-controllers-sgp-quote-response
- name: controllers.SportResponse
  property_count: 2
  slug: odds-api-io-controllers-sport-response
- name: dto.ArbitrageOpportunity
  property_count: 11
  slug: odds-api-io-dto-arbitrage-opportunity
- name: dto.DroppingOddsEntry
  property_count: 7
  slug: odds-api-io-dto-dropping-odds-entry
- name: dto.EventValueBet
  property_count: 11
  slug: odds-api-io-dto-event-value-bet
- name: dto.OutrightDto
  property_count: 7
  slug: odds-api-io-dto-outright-dto
- name: dto.ParticipantDto
  property_count: 5
  slug: odds-api-io-dto-participant-dto
- name: dto.SimpleEventDto
  property_count: 13
  slug: odds-api-io-dto-simple-event-dto
- name: models.Bookmaker
  property_count: 5
  slug: odds-api-io-models-bookmaker
jsonld:
- class_count: 58
  name: Odds Api Io Context
  property_count: 166
  slug: odds-api-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.odds-api.io.
  name: Odds-API.io MCP Server
  slug: odds-api-io-mcp-yml
modified: '2026-11-06'
name: Odds-API.io
nav: Providers
network: true
overview: 'Odds-API.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Arbitrage Bets API, Bookmakers API, Dropping Odds API, and 12 more. Tagged areas include Sports, Odds, Betting, Real-Time, and Data.


  The Odds-API.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Odds-API.io''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Odds-API.io Plans Pricing
  plan_count: 5
  slug: odds-api-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Odds-API.io Rate Limits
  slug: odds-api-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Odds-API.io API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: odds-api-io-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.4
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 66.7
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Odds-API.io Authentication
  slug: odds-api-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Odds-API.io Domain Security
  slug: odds-api-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: get-odds
  slug: odds-api-io-get-odds
- name: odds-api-io-settlement-grade
  slug: odds-api-io-settlement-grade
slug: odds-api-io
tags:
- Sports
- Odds
- Betting
- Real-Time
- Data
website: https://odds-api.io
---
