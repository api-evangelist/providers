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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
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
artifact_total: 27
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
- group: commercial
  href: https://artifacts.apis.io/cricapi/finops/cricapi-finops.yml
  title: ''
  type: FinOps
  url: finops/cricapi-finops.yml
- group: operate
  href: https://artifacts.apis.io/cricapi/rate-limits/cricapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cricapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cricapi/plans/cricapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cricapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cricapi/rules/cricapi-rules.yml
  title: ''
  type: Spectral
  url: rules/cricapi-rules.yml
- group: design
  href: https://artifacts.apis.io/cricapi/rules/cricapi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cricapi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cricapi/json-ld/cricapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cricapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/cricapi/vocabulary/cricapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cricapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cricapi/data-model/cricapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cricapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/cricapi/errors/cricapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cricapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cricapi/conformance/cricapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cricapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/cricapi/overlays/cricapi-fantasy-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cricapi-fantasy-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cricapi/hosts/cricapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cricapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/cricapi/packages/cricapi-packages.yml
  title: ''
  type: SDKs
  url: packages/cricapi-packages.yml
- group: build
  href: https://artifacts.apis.io/cricapi/packages/cricapi-packages.yml
  title: ''
  type: Packages
  url: packages/cricapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cricapi.com/terms.aspx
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
  type: Forums
  url: https://cricketdata.org/forum/
coverage:
  checked: '2026-12-08'
  detail: 'Identity guard (roadmap#1203): the record names CricAPI, but the body the pass wrote describes a different business -- the recorded name ''CricAPI'' was replaced with ''CricketData.org'', which shares nothing with it'
  evidence:
  - status: null
    url: https://www.cricapi.com/
  reason: domain-reassigned
  state: none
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


  The CricAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CricAPI''s developer surface includes authentication, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: CricAPI Plans Pricing
  plan_count: 5
  slug: cricapi-plans-pricing
random_paper: 11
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
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: CricAPI API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: cricapi-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 42.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
