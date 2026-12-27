---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The ATP Tennis API from Swish Analytics — 3 operation(s) for atp tennis.
  name: Swish Analytics ATP Tennis API
  slug: swish-analytics-atp-tennis-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The Bet Request API from Swish Analytics — 3 operation(s) for bet request.
  name: Swish Analytics Bet Request API
  slug: swish-analytics-bet-request-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The MLB API from Swish Analytics — 12 operation(s) for mlb.
  name: Swish Analytics MLB API
  slug: swish-analytics-mlb-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The NBA API from Swish Analytics — 10 operation(s) for nba.
  name: Swish Analytics NBA API
  slug: swish-analytics-nba-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The NCAA Basketball API from Swish Analytics — 4 operation(s) for ncaa basketball.
  name: Swish Analytics NCAA Basketball API
  slug: swish-analytics-ncaa-basketball-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The NCAA Football API from Swish Analytics — 6 operation(s) for ncaa football.
  name: Swish Analytics NCAA Football API
  slug: swish-analytics-ncaa-football-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The NFL API from Swish Analytics — 12 operation(s) for nfl.
  name: Swish Analytics NFL API
  slug: swish-analytics-nfl-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The NHL API from Swish Analytics — 5 operation(s) for nhl.
  name: Swish Analytics NHL API
  slug: swish-analytics-nhl-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The Soccer API from Swish Analytics — 8 operation(s) for soccer.
  name: Swish Analytics Soccer API
  slug: swish-analytics-soccer-api
- baseURL: https://api.swishanalytics.com
  baseurl_source: declared
  description: The WTA Tennis API from Swish Analytics — 3 operation(s) for wta tennis.
  name: Swish Analytics WTA Tennis API
  slug: swish-analytics-wta-tennis-api
artifact_total: 26
collections:
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis API
  slug: open-swish-analytics-atp-tennis-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis Bet Request API
  slug: open-swish-analytics-bet-request-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis MLB API
  slug: open-swish-analytics-mlb-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis NBA API
  slug: open-swish-analytics-nba-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis NCAA Basketball API
  slug: open-swish-analytics-ncaa-basketball-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis NCAA Football API
  slug: open-swish-analytics-ncaa-football-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis NFL API
  slug: open-swish-analytics-nfl-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis NHL API
  slug: open-swish-analytics-nhl-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis Soccer API
  slug: open-swish-analytics-soccer-api
- collection_type: open
  name: Swish Analytics Sportsbook ATP Tennis WTA Tennis API
  slug: open-swish-analytics-wta-tennis-api
common:
- group: other
  href: https://artifacts.apis.io/swish-analytics/overlays/swish-analytics-sportsbook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swish-analytics-sportsbook-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/swish-analytics/security/swish-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swish-analytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swish-analytics/authentication/swish-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swish-analytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/conventions/swish-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swish-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/errors/swish-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swish-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/lifecycle/swish-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swish-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/conformance/swish-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swish-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swish-analytics/mcp/swish-analytics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swish-analytics-mcp.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/data-model/swish-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swish-analytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/swish-analytics/vocabulary/swish-analytics-reference.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swish-analytics-reference.yml
- group: agent
  href: https://artifacts.apis.io/swish-analytics/well-known/swish-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swish-analytics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/swish-analytics/llms/swish-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swish-analytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/swish-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.swishanalytics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swishanalytics.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.swishanalytics.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.swishanalytics.com/guides
- group: operate
  title: ''
  type: Support
  url: https://docs.swishanalytics.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://docs.swishanalytics.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SwishAnalytics
- group: company
  title: ''
  type: Website
  url: https://swishanalytics.com
created: '2026-07-17'
description: Swish Analytics is a machine-learning sports analytics company that prices and originates sportsbook markets. Its B2B API delivers hyper-accurate player-prop pricing, pre-match and in-play match/team markets, single and parlay (accumulator) bet-request pricing, and market results across NFL, NBA, MLB, NHL, NCAA basketball and football, ATP and WTA tennis, and soccer. The read-only JSON API is authenticated with an ApiKey header, supports multi-value filtering and incremental delta sync via a modifiedAtGreater timestamp, and is documented at docs.swishanalytics.com. Swish positions itself as a global leader in player-props pricing and odds origination, risk-management and trading software for U.S. sportsbooks.
image: https://swish-assets.s3-us-west-2.amazonaws.com/imgs/spawn/api-logo-2023-full-black.png
layout: provider
modified: '2026-07-21'
name: Swish Analytics
nav: Providers
network: true
overview: 'Swish Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including ATP Tennis API, Bet Request API, MLB API, and 7 more. Tagged areas include Company, Sports, Sports Betting, Sportsbook, and Analytics.


  The Swish Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Swish Analytics'' developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, and 15 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Swish Analytics API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: swish-analytics-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 18.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 5.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 33.3
    contract_quality: 15.6
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/swish-analytics/swish-analytics-2026-09-02T161411.png
security:
- kind: authentication
  name: Swish Analytics Authentication
  slug: swish-analytics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Swish Analytics Domain Security
  slug: swish-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Poll live player props from Swish Analytics
  slug: swish-analytics-live-player-props
  url: https://artifacts.apis.io/swish-analytics/skills/swish-analytics-live-player-props.md
- name: Load pre-match match/team markets from Swish Analytics
  slug: swish-analytics-prematch-markets
  url: https://artifacts.apis.io/swish-analytics/skills/swish-analytics-prematch-markets.md
- name: Price a bet or parlay with Swish Analytics
  slug: swish-analytics-price-a-bet
  url: https://artifacts.apis.io/swish-analytics/skills/swish-analytics-price-a-bet.md
slug: swish-analytics
tags:
- Company
- Sports
- Sports Betting
- Sportsbook
- Analytics
- Machine Learning
- Odds
- Player Props
- Data
- Predictions
website: https://swishanalytics.com
---
