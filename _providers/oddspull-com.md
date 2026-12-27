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
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OddsPull Agentic Access
  operation_count: 25
  slug: oddspull-com-agentic-access
  summary_line: 25 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Account API from OddsPull, for account.
  name: OddsPull Account API
  slug: oddspull-com-account-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Books API from OddsPull, for books.
  name: OddsPull Books API
  slug: oddspull-com-books-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Changes API from OddsPull, for changes.
  name: OddsPull Changes API
  slug: oddspull-com-changes-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Events API from OddsPull, for events.
  name: OddsPull Events API
  slug: oddspull-com-events-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Health API from OddsPull, for health.
  name: OddsPull Health API
  slug: oddspull-com-health-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The History API from OddsPull, for history.
  name: OddsPull History API
  slug: oddspull-com-history-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Leagues API from OddsPull, for leagues.
  name: OddsPull Leagues API
  slug: oddspull-com-leagues-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Markets API from OddsPull, for markets.
  name: OddsPull Markets API
  slug: oddspull-com-markets-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The mcp API from OddsPull, for mcp.
  name: OddsPull MCP API
  slug: oddspull-com-mcp-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Odds API from OddsPull, for odds.
  name: OddsPull Odds API
  slug: oddspull-com-odds-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Participants API from OddsPull, for participants.
  name: OddsPull Participants API
  slug: oddspull-com-participants-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Scores API from OddsPull, for scores.
  name: OddsPull Scores API
  slug: oddspull-com-scores-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Sport Keys API from OddsPull, for sport keys.
  name: OddsPull Sport Keys API
  slug: oddspull-com-sport-keys-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Sports API from OddsPull, for sports.
  name: OddsPull Sports API
  slug: oddspull-com-sports-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The Status API from OddsPull, for status.
  name: OddsPull Status API
  slug: oddspull-com-status-api
- baseURL: https://api.oddspull.com
  baseurl_source: declared
  description: The stream API from OddsPull, for stream.
  name: OddsPull Stream API
  slug: oddspull-com-stream-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/oddspull-com/agentic-access/oddspull-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oddspull-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oddspull-com/plans/oddspull-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oddspull-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oddspull-com/rules/oddspull-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oddspull-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oddspull-com/json-ld/oddspull-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oddspull-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oddspull-com/vocabulary/oddspull-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oddspull-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oddspull-com/data-model/oddspull-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oddspull-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oddspull-com/changelog/oddspull-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oddspull-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/oddspull-com/errors/oddspull-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddspull-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oddspull-com/conformance/oddspull-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oddspull-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oddspull-com/llms/oddspull-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddspull-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oddspull-com/mcp/oddspull-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oddspull-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oddspull-com/well-known/oddspull-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oddspull-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oddspull-com/hosts/oddspull-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oddspull-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oddspull-com/vendors/oddspull-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oddspull-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://oddspull.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://oddspull.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://oddspull.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.oddspull.com</code
- group: auth
  href: https://artifacts.apis.io/oddspull-com/authentication/oddspull-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddspull-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oddspull-com/security/oddspull-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddspull-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oddspull.com
- group: docs
  title: ''
  type: Documentation
  url: https://oddspull.com/docs
created: '2026-12-12'
description: OddsPull provides a comprehensive Sports Odds API delivering real-time odds, line history, and prop data across 50+ sportsbooks, exchanges, and DFS platforms. The service aggregates sharp books, exchange depth, and full player prop ladders, offering timestamped price changes and closing line values. Users can retrieve extensive market coverage for over 40 sports, with detailed event-level data in a single request. OddsPull aims to simplify integration for developers building betting, analytics, or fantasy applications, offering free API keys for trial and tiered pricing for production use.
json_schemas:
- name: BookSummary
  property_count: 22
  slug: oddspull-com-book-summary
- name: ChangesResponse
  property_count: 9
  slug: oddspull-com-changes-response
- name: OddsEvent
  property_count: 12
  slug: oddspull-com-odds-event
- name: OddsListResponse
  property_count: 9
  slug: oddspull-com-odds-list-response
- name: V2Book
  property_count: 8
  slug: oddspull-com-v2-book
- name: V2Event
  property_count: 13
  slug: oddspull-com-v2-event
jsonld:
- class_count: 51
  name: Oddspull Com Context
  property_count: 183
  slug: oddspull-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.oddspull.com requiring an API key.
  name: OddsPull MCP Server
  slug: oddspull-com-mcp-yml
modified: '2026-12-12'
name: OddsPull
nav: Providers
network: true
overview: 'OddsPull publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Books API, Changes API, and 13 more. Tagged areas include Company, Sports, Odds, and Betting.


  The OddsPull catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OddsPull''s developer surface includes changelog, pricing, authentication, documentation, and 18 more developer resources.'
plans:
- name: OddsPull Plans Pricing
  plan_count: 6
  slug: oddspull-com-plans-pricing
- name: OddsPull Plans
  plan_count: 1
  slug: oddspull-com-plans
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: OddsPull API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 6
  slug: oddspull-com-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 64.7
    developer_ergonomics: 30.2
    discoverability: 63.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OddsPull Authentication
  slug: oddspull-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OddsPull Domain Security
  slug: oddspull-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oddspull-com
tags:
- Company
- Sports
- Odds
- Betting
website: https://oddspull.com
---
