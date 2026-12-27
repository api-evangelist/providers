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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: OddsJam Agentic Access
  operation_count: 38
  slug: oddsjam-agentic-access
  summary_line: 38 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Fixtures API from OddsJam — 11 operation(s) for fixtures.
  name: OddsJam Fixtures API
  slug: oddsjam-fixtures-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Futures API from OddsJam — 2 operation(s) for futures.
  name: OddsJam Futures API
  slug: oddsjam-futures-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Grader API from OddsJam — 3 operation(s) for grader.
  name: OddsJam Grader API
  slug: oddsjam-grader-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Injuries API from OddsJam — 2 operation(s) for injuries.
  name: OddsJam Injuries API
  slug: oddsjam-injuries-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Leagues API from OddsJam — 2 operation(s) for leagues.
  name: OddsJam Leagues API
  slug: oddsjam-leagues-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Markets API from OddsJam — 4 operation(s) for markets.
  name: OddsJam Markets API
  slug: oddsjam-markets-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Players API from OddsJam — 1 operation(s) for players.
  name: OddsJam Players API
  slug: oddsjam-players-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Sports API from OddsJam — 2 operation(s) for sports.
  name: OddsJam Sports API
  slug: oddsjam-sports-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Sportsbooks API from OddsJam — 3 operation(s) for sportsbooks.
  name: OddsJam Sportsbooks API
  slug: oddsjam-sportsbooks-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Streaming API from OddsJam — 3 operation(s) for streaming.
  name: OddsJam Streaming API
  slug: oddsjam-streaming-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Teams API from OddsJam — 3 operation(s) for teams.
  name: OddsJam Teams API
  slug: oddsjam-teams-api
- baseURL: https://api.opticodds.com/api/v3
  baseurl_source: spec
  description: The Tournaments API from OddsJam — 2 operation(s) for tournaments.
  name: OddsJam Tournaments API
  slug: oddsjam-tournaments-api
artifact_total: 34
asyncapis:
- description: 'Real-time streaming surface for the OddsJam / OpticOdds Sports Betting API. Two delivery mechanisms are publicly documented: 1. Server-Sent Events (SSE) over long-lived HTTPS connections for odds, res'
  name: OddsJam (OpticOdds) Streaming API
  slug: oddsjam-asyncapi
collections:
- collection_type: open
  name: OddsJam Fixtures API
  slug: open-oddsjam-fixtures-api
- collection_type: open
  name: OddsJam Fixtures Futures API
  slug: open-oddsjam-futures-api
- collection_type: open
  name: OddsJam Fixtures Grader API
  slug: open-oddsjam-grader-api
- collection_type: open
  name: OddsJam Fixtures Injuries API
  slug: open-oddsjam-injuries-api
- collection_type: open
  name: OddsJam Fixtures Leagues API
  slug: open-oddsjam-leagues-api
- collection_type: open
  name: OddsJam Fixtures Markets API
  slug: open-oddsjam-markets-api
- collection_type: open
  name: OddsJam Fixtures Players API
  slug: open-oddsjam-players-api
- collection_type: open
  name: OddsJam Fixtures Sports API
  slug: open-oddsjam-sports-api
- collection_type: open
  name: OddsJam Fixtures Sportsbooks API
  slug: open-oddsjam-sportsbooks-api
- collection_type: open
  name: OddsJam Fixtures Streaming API
  slug: open-oddsjam-streaming-api
- collection_type: open
  name: OddsJam Fixtures Teams API
  slug: open-oddsjam-teams-api
- collection_type: open
  name: OddsJam Fixtures Tournaments API
  slug: open-oddsjam-tournaments-api
- collection_type: open
  name: OddsJam API
  slug: open-oddsjam
common:
- group: commercial
  href: https://artifacts.apis.io/oddsjam/plans/oddsjam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oddsjam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oddsjam/rate-limits/oddsjam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oddsjam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oddsjam/finops/oddsjam-finops.yml
  title: ''
  type: FinOps
  url: finops/oddsjam-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://oddsjam.com/press
- group: agent
  href: https://artifacts.apis.io/oddsjam/agentic-access/oddsjam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oddsjam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oddsjam/security/oddsjam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oddsjam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oddsjam/security/oddsjam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddsjam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oddsjam/authentication/oddsjam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddsjam-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oddsjam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oddsjam-inc
- group: company
  title: ''
  type: Website
  url: https://oddsjam.com/
- group: build
  title: ''
  type: Integrations
  url: https://oddsjam.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://oddsjam.com/llms.txt
created: '2025-02-08'
description: OddsJam's Sports Betting API offers real-time betting odds from 100+ sportsbooks including player props, alternate markets, injury data, schedules, rankings, and scores for sports betting applications.
finops:
- has_sources: false
  method: generated
  name: OddsJam Finops
  primary_unit: request
  service_category: API
  slug: oddsjam-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oddsjam.png
layout: provider
modified: '2026-10-06'
name: OddsJam
nav: Providers
network: true
overview: 'OddsJam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Fixtures API, Futures API, Grader API, and 9 more. Tagged areas include Odds, Sports Betting, Sportsbook, Real-Time, and Sports.


  The OddsJam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OddsJam''s developer surface includes engineering blog, authentication, and 11 more developer resources.'
plans:
- name: OddsJam Plans Pricing
  plan_count: 3
  slug: oddsjam-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: OddsJam Rate Limits
  slug: oddsjam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: OddsJam — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 8
  slug: oddsjam-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 52.8
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oddsjam/oddsjam-2026-06-20T190620.png
security:
- kind: authentication
  name: OddsJam Authentication
  slug: oddsjam-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: OddsJam Domain Security
  slug: oddsjam-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OddsJam Vulnerability Disclosure
  slug: oddsjam-vulnerability-disclosure
  summary_line: no policy recorded
slug: oddsjam
tags:
- Odds
- Sports Betting
- Sportsbook
- Real-Time
- Sports
website: https://oddsjam.com/
---
