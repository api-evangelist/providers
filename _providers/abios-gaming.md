---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Atlas is the Abios REST and WebSocket data API delivering fixtures, live match state, historical stats, players, teams, tournaments, and series across covered esports titles. Designed as a developer-f
  name: Abios Atlas API
  slug: atlas-api
- description: Pre-match and live esports odds feed including player props and live betting markets, packaged for sportsbook integration alongside the Atlas data feed.
  name: Abios Esports Odds
  slug: odds-api
- description: Embeddable esports widgets (live scoreboards, event feeds, statistics displays) backed by the Atlas data feed for media and sportsbook front-ends.
  name: Abios Esports Widgets
  slug: widgets-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/abios-gaming/plans/abios-gaming-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abios-gaming-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abios-gaming/rate-limits/abios-gaming-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abios-gaming-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abios-gaming/finops/abios-gaming-finops.yml
  title: ''
  type: FinOps
  url: finops/abios-gaming-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://abiosgaming.com/press
- group: company
  title: ''
  type: BlogRSS
  url: https://abiosgaming.com/press/feed/
- group: auth
  href: https://artifacts.apis.io/abios-gaming/security/abios-gaming-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abios-gaming-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abiosgaming.com/
- group: docs
  title: ''
  type: Documentation
  url: https://abiosgaming.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://abiosgaming.com/api-reference/atlas
- group: build
  title: ''
  type: GitHub
  url: https://github.com/AbiosGaming
- group: company
  title: ''
  type: Careers
  url: https://jobs.abiosgaming.com/
- group: other
  title: Sportradar (parent company)
  type: Parent
  url: https://sportradar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abiosgaming.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abiosgaming.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://abiosgaming.com/contact
- group: agent
  title: ''
  type: LlmsText
  url: https://jobs.abiosgaming.com/llms.txt
created: '2026-05-23'
description: Abios, a Sportradar company headquartered in Stockholm, provides enterprise-scale esports data, odds, and engagement products for sportsbooks and media platforms. The Abios Atlas API delivers REST and WebSocket access to fixtures, live statistics, odds, and player props across 60,000+ yearly matches and 50 billion+ data points spanning major esports titles plus traditional sports coverage via Sportradar integration.
finops:
- has_sources: false
  method: generated
  name: Abios (Sportradar) Finops
  primary_unit: ''
  service_category: API
  slug: abios-gaming-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abios-gaming.png
layout: provider
modified: '2026-10-06'
name: Abios (Sportradar)
nav: Providers
network: true
overview: 'Abios (Sportradar) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Esports, Sports Data, Odds, Widgets, and Live Data.


  Abios (Sportradar)''s developer surface includes engineering blog, documentation, API reference, GitHub presence, and 12 more developer resources.'
plans:
- name: Abios (Sportradar) Plans Pricing
  plan_count: 1
  slug: abios-gaming-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Abios (Sportradar) Rate Limits
  slug: abios-gaming-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abios-gaming/abios-gaming-2026-06-20T163209.png
security:
- kind: domain-security
  name: Abios (Sportradar) Domain Security
  slug: abios-gaming-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: abios-gaming
tags:
- Esports
- Sports Data
- Odds
- Widgets
- Live Data
- WebSocket
- REST
- Sportradar
website: https://abiosgaming.com/
---
