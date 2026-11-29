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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CricAPI Agentic Access
  operation_count: 11
  slug: cricapi-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 3
  description: Fantasy cricket squad, scorecard, and points
  name: CricAPI Fantasy API
  slug: cricapi-fantasy-api
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Generic helper data (countries, flags)
  name: CricAPI Generic API
  slug: cricapi-generic-api
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 3
  description: Detailed info endpoints for series, matches, and players
  name: CricAPI Info API
  slug: cricapi-info-api
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 2
  description: All matches and current live matches
  name: CricAPI Matches API
  slug: cricapi-matches-api
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Player listing and search
  name: CricAPI Players API
  slug: cricapi-players-api
- baseURL: https://api.cricapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Cricket series list and search
  name: CricAPI Series API
  slug: cricapi-series-api
artifact_total: 26
collections:
- collection_type: open
  name: CricAPI Cricket Data Fantasy API
  slug: open-cricapi-fantasy-api
- collection_type: open
  name: CricAPI Cricket Data Fantasy Generic API
  slug: open-cricapi-generic-api
- collection_type: open
  name: CricAPI Cricket Data Fantasy Info API
  slug: open-cricapi-info-api
- collection_type: open
  name: CricAPI Cricket Data Fantasy Matches API
  slug: open-cricapi-matches-api
- collection_type: open
  name: CricAPI Cricket Data Fantasy Players API
  slug: open-cricapi-players-api
- collection_type: open
  name: CricAPI Cricket Data Fantasy Series API
  slug: open-cricapi-series-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cricapi/overview
- group: agent
  href: https://artifacts.apis.io/cricapi/agentic-access/cricapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cricapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cricapi/security/cricapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cricapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cricapi/authentication/cricapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cricapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cricapi.com/
- group: company
  title: ''
  type: Website
  url: https://cricketdata.org/
- group: docs
  title: ''
  type: Documentation
  url: https://cricketdata.org/how-to-use-cricket-data-api.aspx
- group: commercial
  title: ''
  type: Pricing
  url: https://cricketdata.org/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cricketdata.org/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/PpnXLf0Mpm
- group: other
  title: ''
  type: X
  url: https://twitter.com/cricapi
- group: operate
  title: ''
  type: Contact
  url: https://cricketdata.org/contact/
- group: operate
  title: ''
  type: Forums
  url: https://cricketdata.org/forum/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cricapi/refs/heads/main/plans/cricapi-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cricapi/refs/heads/main/rate-limits/cricapi-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cricapi/refs/heads/main/finops/cricapi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://raw.githubusercontent.com/api-evangelist/cricapi/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/cricapi/refs/heads/main/json-ld/cricapi-context.jsonld
created: '2026-06-12'
description: CricAPI (now operating as CricketData.org) is a cricket data API platform that has provided free, high-performance cricket data since September 2015. The API delivers live scores, ball-by-ball updates, match details, player statistics, team rankings, schedules, and fantasy cricket scorecard data for international and domestic tournaments including ICC, IPL, T20, BBL, and PSL. Developers can access historical match data going back to 2000, widgets for website integration, and a fantasy cricket API designed for league operators. The platform is ISO 9001:2015 certified and uses its own AI engine with human data entry rather than scraping third-party sources.
examples:
- key_count: 3
  name: CricAPI Match Example
  slug: cricapi-match-example
- key_count: 3
  name: CricAPI Player Example
  slug: cricapi-player-example
- key_count: 3
  name: CricAPI Series Example
  slug: cricapi-series-example
finops:
- has_sources: false
  method: generated
  name: CricAPI Finops
  primary_unit: ''
  service_category: ''
  slug: cricapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cricapi.png
json_schemas:
- name: CricAPI Match
  property_count: 11
  slug: cricapi-match
- name: CricAPI Player
  property_count: 8
  slug: cricapi-player
- name: CricAPI Series
  property_count: 9
  slug: cricapi-series
jsonld:
- class_count: 35
  name: Cricapi Context
  property_count: 7
  slug: cricapi-context
layout: provider
modified: '2026-06-12'
name: CricAPI
nav: Providers
network: true
overview: 'CricAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Fantasy API, Generic API, Info API, and 3 more. Tagged areas include Cricket, Sports, Live Scores, Player Statistics, and Match Data.


  The CricAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CricAPI''s developer surface includes authentication, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: CricAPI Plans Pricing
  plan_count: 5
  slug: cricapi-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: CricAPI Rate Limits
  slug: cricapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CricAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cricapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 38.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 68.9
    developer_ergonomics: 29.8
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cricapi/cricapi-2026-06-20T175236.png
security:
- kind: authentication
  name: CricAPI Authentication
  slug: cricapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CricAPI Domain Security
  slug: cricapi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cricapi
tags:
- Cricket
- Sports
- Live Scores
- Player Statistics
- Match Data
- Fantasy Cricket
- Ball-By-Ball
- Team Rankings
- Schedule
- Sports Data
website: https://www.cricapi.com/
---
