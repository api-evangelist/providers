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
    error_semantics: derived
    event_surface_described: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: birdieapi-com Agentic Access
  operation_count: 14
  slug: birdieapi-com-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://mcp.birdieapi.com
  baseurl_source: declared
  description: The Basic lookup API from birdieapi-com — 4 operation(s) for basic lookup.
  name: birdieapi-com Basic lookup API
  phrasing_intents:
  - id: get_leaderboard
    intent: Get a tournament leaderboard
    question: How did every player finish a tournament, in order?
  - id: get_course
    intent: Get a course's scoring data for a tournament
    question: How did each hole play in a tournament?
  - id: get_scorecard
    intent: Get one player's hole-by-hole scorecard
    question: How did a player score hole by hole in a tournament?
  - id: get_ratings
    intent: Get strokes-versus-field ratings
    question: Who is playing best right now?
  phrasing_ops: 4
  slug: birdieapi-com-basic-lookup-api
- baseURL: https://mcp.birdieapi.com
  baseurl_source: declared
  description: The Static reference API from birdieapi-com — 3 operation(s) for static reference.
  name: birdieapi-com Static reference API
  phrasing_intents:
  - id: list_tournaments
    intent: List golf tournaments
    question: Which tournaments are scheduled this season?
  - id: get_schedule
    intent: Show tournaments on now or coming up
    question: What tournaments are in progress or starting soon?
  - id: search_players
    intent: Find a player by name
    question: How do I find a golfer's id from their name?
  phrasing_ops: 3
  slug: birdieapi-com-static-reference-api
- baseURL: https://mcp.birdieapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from birdieapi-com — 6 operation(s) for stats + aggregation.
  name: birdieapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_player
    intent: Get a player's overview
    question: How do I get a player's profile and career totals?
  - id: get_player_results
    intent: Get a player's tournament results
    question: How do I see a player's finishes, scores and earnings in each tournament?
  - id: get_player_stats
    intent: Get a player's season stats
    question: How do I get a player's scoring average and strokes versus the field for a season?
  - id: get_course_history
    intent: Get a player's record at a course
    question: How do I see a player's record at a course across the years?
  - id: get_head_to_head
    intent: Compare two players head to head
    question: How do I compare two players' finishes in the tournaments they both played?
  - id: get_leaders
    intent: List the season leaders in a stat
    question: Who led the tour in scoring average this season?
  phrasing_ops: 6
  slug: birdieapi-com-stats-aggregation-api
- baseURL: https://mcp.birdieapi.com
  baseurl_source: declared
  description: The Time-series API from birdieapi-com — 1 operation(s) for time-series.
  name: birdieapi-com Time Series API
  phrasing_intents:
  - id: get_winner_odds
    intent: Get pre-tournament winner odds for majors
    question: What were the opening and latest winner prices for each major?
  phrasing_ops: 1
  slug: birdieapi-com-time-series-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/birdieapi-com/capabilities/birdieapi-com-capability-edges.yml
  title: birdieapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/birdieapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/birdieapi-com/agentic-access/birdieapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/birdieapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/birdieapi-com/plans/birdieapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/birdieapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/birdieapi-com/rules/birdieapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/birdieapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/birdieapi-com/vocabulary/birdieapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/birdieapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/birdieapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/birdieapi-com/errors/birdieapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/birdieapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/birdieapi-com/conformance/birdieapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/birdieapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/birdieapi-com/llms/birdieapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/birdieapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/birdieapi-com/well-known/birdieapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/birdieapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/birdieapi-com/hosts/birdieapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/birdieapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/birdieapi-com/vendors/birdieapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/birdieapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://birdieapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://birdieapi.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://birdieapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://birdieapi.com/dashboard/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://birdieapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://birdieapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://birdieapi.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://birdieapi.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://birdieapi.com/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://birdieapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/birdieapi-com/authentication/birdieapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/birdieapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/birdieapi-com/security/birdieapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birdieapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://birdieapi.com/
- group: commercial
  href: https://artifacts.apis.io/birdieapi-com/terms/birdieapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/birdieapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/birdieapi-com/privacy/birdieapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birdieapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/birdieapi-com/eligibility/birdieapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/birdieapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/birdieapi-com/ai-preferences/birdieapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/birdieapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/birdieapi-com/data-license/birdieapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/birdieapi-com-data-license.yml
created: '2026-10-30'
description: BirdieAPI offers a comprehensive golf data API providing historical and current PGA Tour, LPGA, and other professional golf tournament statistics. The service includes leaderboards, hole-by-hole scores, player performance metrics, course ratings, and odds for major winners. With tiered pricing, free credits, and detailed documentation, developers can integrate real-time golf data into apps, analytics platforms, and fantasy sports services. The API emphasizes reliability, extensive coverage of tours, and clear rate‑limit policies.
finops:
- has_sources: true
  method: derived
  name: birdieapi-com Finops
  primary_unit: subscription
  service_category: ''
  slug: birdieapi-com-finops
  template: false
image: https://birdieapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
modified: '2026-10-30'
name: birdieapi-com
nav: Providers
network: true
overview: 'birdieapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Basic lookup API, Static reference API, Stats + aggregation API, and 1 more. Tagged areas include Company, Bird Tracking, Migration Analytics, Open Data, and Conservation.


  The birdieapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  birdieapi-com''s developer surface includes support, sandbox, pricing, documentation, API reference, authentication, and 24 more developer resources.'
plans:
- name: birdieapi-com Plans Pricing
  plan_count: 4
  slug: birdieapi-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: birdieapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: birdieapi-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.14
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/birdieapi-com/birdieapi-com-2026-11-03T121743.png
security:
- kind: authentication
  name: birdieapi-com Authentication
  slug: birdieapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: birdieapi-com Domain Security
  slug: birdieapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-tournaments
  slug: birdieapi-com-list_tournaments
  url: https://artifacts.apis.io/birdieapi-com/skills/birdieapi-com-list_tournaments.md
slug: birdieapi-com
tags:
- Company
- Bird Tracking
- Migration Analytics
- Open Data
- Conservation
website: https://birdieapi.com/
---
