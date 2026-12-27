---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DataSportsAPI Agentic Access
  operation_count: 118
  slug: datasportsapi-agentic-access
  summary_line: 118 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Catalog
  name: DataSportsAPI Catalog API
  slug: datasportsapi-catalog-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: 'Discovery. Starting points for finding ids: world rankings, plus the full set of a sport’s leagues by country or by category.'
  name: DataSportsAPI Discovery API
  slug: datasportsapi-discovery-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: 'Bulk exports. For the Business and Enterprise plans. Get a whole league season as files: create an export, poll its status, then download. Exports are generated in the background from the same data th'
  name: DataSportsAPI Exports API
  slug: datasportsapi-exports-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Fixtures. Look up fixtures by date, or fetch one match together with its detail sub-resources.
  name: DataSportsAPI Fixtures API
  slug: datasportsapi-fixtures-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Leagues
  name: DataSportsAPI Leagues API
  slug: datasportsapi-leagues-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: 'Live scores. Fixtures that are in play right now. If you are building a live feature, the WebSocket is the better fit: it delivers the same objects and then pushes deltas.'
  name: DataSportsAPI Livescores API
  slug: datasportsapi-livescores-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Betting odds. Prices are those of a single bookmaker, before kick-off and in play, and reach DataSportsAPI through its data source with no bookmaker named; available since 2026-11-04. Odds live exclus
  name: DataSportsAPI Odds API
  slug: datasportsapi-odds-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Referees & managers. Fixture.referee carries referee ids; TeamDetail.manager and Fixture.homeManager / awayManager carry manager ids. Both kinds can also be found through /v2/search.
  name: DataSportsAPI People API
  slug: datasportsapi-people-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Players
  name: DataSportsAPI Players API
  slug: datasportsapi-players-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Race sports. Motorsport and cycling — the sports with kind races in /v2/sports. Here a series takes the place of a league (Formula 1, MotoGP; in cycling, the full men’s or women’s calendar). Each race
  name: DataSportsAPI Races API
  slug: datasportsapi-races-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Search
  name: DataSportsAPI Search API
  slug: datasportsapi-search-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Teams
  name: DataSportsAPI Teams API
  slug: datasportsapi-teams-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Tracking data. Positional data for a match, available since 2026-11-12 with history back to 2026-11-07. Football gets a live ball track and live events — goals, shots, cards, substitutions and set pie
  name: DataSportsAPI Tracking API
  slug: datasportsapi-tracking-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: Venues. Venue ids appear on Fixture.venue and TeamDetail.venue, and /v2/search can look venues up too.
  name: DataSportsAPI Venues API
  slug: datasportsapi-venues-api
- baseURL: https://api.datasportsapi.com
  baseurl_source: declared
  description: WebSocket. Live deltas for scores and statuses. Obtain a single-use ticket via REST and then open the connection, so your API key never appears in a WebSocket URL. Offered on Business (three simultane
  name: DataSportsAPI WebSocket API
  slug: datasportsapi-websocket-api
artifact_total: 31
asyncapis:
- description: ''
  name: Datasportsapi Webhooks
  slug: datasportsapi-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://datasportsapi.com/blog/
- group: operate
  href: https://artifacts.apis.io/datasportsapi/rate-limits/datasportsapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datasportsapi-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/datasportsapi/mcp/datasportsapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/datasportsapi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datasportsapi/mcp/datasportsapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datasportsapi-mcp.yml
- group: other
  href: https://artifacts.apis.io/datasportsapi/capabilities/datasportsapi-capability-edges.yml
  title: DataSportsAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/datasportsapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datasportsapi/well-known/datasportsapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datasportsapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/datasportsapi/vendors/datasportsapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datasportsapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/datasportsapi/packages/datasportsapi-packages.yml
  title: ''
  type: Packages
  url: packages/datasportsapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datasportsapi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datasportsapi.com/privacy/
- group: agent
  href: https://artifacts.apis.io/datasportsapi/agentic-access/datasportsapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datasportsapi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datasportsapi/plans/datasportsapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datasportsapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/rules/datasportsapi-rules.yml
  title: ''
  type: Spectral
  url: rules/datasportsapi-rules.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/json-ld/datasportsapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datasportsapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/datasportsapi/vocabulary/datasportsapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datasportsapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datasportsapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/asyncapi/datasportsapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/datasportsapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/data-model/datasportsapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datasportsapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/errors/datasportsapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datasportsapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datasportsapi/conformance/datasportsapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datasportsapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datasportsapi/llms/datasportsapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datasportsapi-llms.txt
- group: other
  href: https://artifacts.apis.io/datasportsapi/hosts/datasportsapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datasportsapi-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://datasportsapi.com/playground/
- group: build
  title: ''
  type: SDKs
  url: https://datasportsapi.com/sdks/
- group: company
  title: ''
  type: Newsroom
  url: https://datasportsapi.com/use-cases/media/
- group: start
  title: ''
  type: Login
  url: https://datasportsapi.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://datasportsapi.com/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.datasportsapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://datasportsapi.com/docs/reference/
- group: auth
  href: https://artifacts.apis.io/datasportsapi/authentication/datasportsapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datasportsapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datasportsapi/security/datasportsapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datasportsapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datasportsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://datasportsapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://datasportsapi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://datasportsapi.com/contact
created: '2026-11-12'
description: DataSportsAPI provides live sports data across 26 sports, offering real-time scores, fixtures, lineups, statistics and standings via a simple JSON API and WebSocket streams. The platform supports football, tennis, basketball, ice hockey, esports, volleyball, handball, baseball, American football, rugby, cricket, MMA, table tennis, darts, snooker, futsal, badminton, water polo, cycling, motorsport, beach volleyball and more, enabling developers to build live score apps, media integrations, fantasy platforms, AI data products, and website widgets.
image: https://datasportsapi.com/icon/512
json_schemas:
- name: FighterCareerStatistics
  property_count: 50
  slug: datasportsapi-fighter-career-statistics
- name: Fixture
  property_count: 45
  slug: datasportsapi-fixture
- name: Incident
  property_count: 23
  slug: datasportsapi-incident
- name: PlayerFixture
  property_count: 46
  slug: datasportsapi-player-fixture
- name: RaceResult
  property_count: 24
  slug: datasportsapi-race-result
- name: TrackedEvent
  property_count: 21
  slug: datasportsapi-tracked-event
jsonld:
- class_count: 120
  name: Datasportsapi Context
  property_count: 418
  slug: datasportsapi-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datasportsapi.com requiring an API key; 12 tools listed.
  name: DataSportsAPI MCP Server
  slug: datasportsapi-mcp-server
modified: '2026-12-07'
name: DataSportsAPI
nav: Providers
network: true
overview: 'DataSportsAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Catalog API, Discovery API, Exports API, and 12 more. Tagged areas include Sports, Live Data, Real-Time, and JSON.


  The DataSportsAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DataSportsAPI''s developer surface includes engineering blog, sandbox, changelog, API reference, authentication, documentation, pricing, and 28 more developer resources.'
plans:
- name: DataSportsAPI Plans Pricing
  plan_count: 5
  slug: datasportsapi-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 10
  name: DataSportsAPI Rate Limits
  slug: datasportsapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: DataSportsAPI API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 4
  slug: datasportsapi-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 55.2
    discoverability: 68.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DataSportsAPI Authentication
  slug: datasportsapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataSportsAPI Domain Security
  slug: datasportsapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: datasportsapi-exports-workflow
  slug: datasportsapi-exports-workflow
  url: https://artifacts.apis.io/datasportsapi/skills/datasportsapi-exports-workflow.md
slug: datasportsapi
tags:
- Sports
- Live Data
- Real-Time
- JSON
website: https://datasportsapi.com
---
