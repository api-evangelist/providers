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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only real-time cricket data API. 51 operations on the apiv5 tier (30 on apiv3), all reads, served from https://apicricketchampion.in/apiv{3|4|5}/ with an opaque API token as the final path segmen
  name: Cricket Live Line API
  slug: cricket-live-line-api
artifact_total: 7
collections:
- collection_type: postman
  name: 'API : Cricket Live Line V3'
  slug: postman-latiyalinfotech-cricket-live-line-v3
- collection_type: postman
  name: 'API : Cricket Live Line V4 & V5'
  slug: postman-latiyalinfotech-cricket-live-line-v4-v5
common:
- group: commercial
  href: https://artifacts.apis.io/latiyalinfotech/plans/latiyalinfotech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latiyalinfotech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/latiyalinfotech/rate-limits/latiyalinfotech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/latiyalinfotech-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.latiyalinfotech.com/
- group: auth
  href: https://artifacts.apis.io/latiyalinfotech/security/latiyalinfotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latiyalinfotech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/latiyalinfotech/llms/latiyalinfotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latiyalinfotech-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://latiyalinfotech.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://latiyalinfotech.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://latiyalinfotech.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latiyalinfotech.com/terms-of-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latiyalinfotech.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://latiyalinfotech.com/cricket-live-line-api-pricing/
- group: commercial
  href: https://artifacts.apis.io/latiyalinfotech/terms/latiyalinfotech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latiyalinfotech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latiyalinfotech/privacy/latiyalinfotech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latiyalinfotech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latiyalinfotech/eligibility/latiyalinfotech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latiyalinfotech-eligibility.yml
created: '2026-08-31'
description: 'Latiyal Infotech Private Limited (CIN U72200RJ2022PTC084893) is a software development company in Kuchera, Rajasthan, India that builds mobile and web applications and sells one API product of its own: the Cricket Live Line API. The feed covers 108+ cricket leagues -- international, women''s, franchise league, domestic, T10 and local -- and returns ball-by-ball live match state, scorecards, commentary, playing XI and impact players, squads, points tables, over-by-over and probability history, player and team rankings, venue scoring patterns and cricket news. It is a read-only, poll-driven REST feed hosted at apicricketchampion.in and sold in four monthly INR tiers direct or in four USD tiers through RapidAPI. The published machine-readable contract is a pair of first-party Postman collections; there is no OpenAPI, no event surface and no agent surface.'
image: https://latiyalinfotech.com/wp-content/uploads/2023/06/cropped-favicon-270x270.png
layout: provider
modified: '2026-09-01'
name: Latiyal Infotech
nav: Providers
network: true
overview: 'Latiyal Infotech is listed with 1 API on the [APIs.io](https://apis.io/) network: Cricket Live Line API. Tagged areas include Cricket, Sports, Live Scores, Sports Data, and Odds.


  Latiyal Infotech''s developer surface includes engineering blog, support, pricing, and 11 more developer resources.'
plans:
- name: Latiyal Infotech Plans Pricing
  plan_count: 8
  slug: latiyalinfotech-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Latiyal Infotech Rate Limits
  slug: latiyalinfotech-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.36
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 32.4
  provenance:
    conformance: derived
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latiyalinfotech/latiyalinfotech-2026-09-02T150217.png
security:
- kind: authentication
  name: Latiyal Infotech Authentication
  slug: latiyalinfotech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Latiyal Infotech Domain Security
  slug: latiyalinfotech-domain-security
  summary_line: TLSv1.3
slug: latiyalinfotech
tags:
- Cricket
- Sports
- Live Scores
- Sports Data
- Odds
- Fantasy Sports
- Real-Time Data
- Cricket API
- India
- Postman
website: https://www.latiyalinfotech.com/
---
