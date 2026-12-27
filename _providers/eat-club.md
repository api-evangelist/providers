---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/eat-club/plans/eat-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eat-club-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eat-club/rate-limits/eat-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eat-club-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eatclub.com/blog/
- group: auth
  href: https://artifacts.apis.io/eat-club/security/eat-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eat-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eatclub.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eatclub
- group: operate
  title: ''
  type: Support
  url: https://www.eatclub.com/faq
- group: start
  title: ''
  type: Login
  url: https://www.eatclub.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eatclub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eatclub.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eat-club
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/eat-club_stock/
- group: agent
  href: https://artifacts.apis.io/eat-club/llms/eat-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eat-club-llms.txt
coverage:
  checked: '2026-08-12'
  detail: 'EAT Club ships only an end-user ordering product: every developer-shaped host (api., developer., developers., docs., app., portal., admin.eatclub.com) is NXDOMAIN, all seven /.well-known/ paths and every spec path on www.eatclub.com return the application''s own 404 page, and the sole JSON surface — the undocumented, session-authenticated backend of the "aphrodite" ordering SPA at https://www.eatclub.com/api/v3/ — rejects unauthenticated calls with "Unauthenticated user with no location in session" and has no reference, no key issuance and no terms covering programmatic access, so there is no developer program to profile.'
  evidence:
  - status: 404
    url: https://www.eatclub.com/openapi.json
  - status: 404
    url: https://www.eatclub.com/swagger.json
  - status: 404
    url: https://www.eatclub.com/graphql
  - status: 404
    url: https://www.eatclub.com/.well-known/security.txt
  - status: 404
    url: https://www.eatclub.com/.well-known/agent-card.json
  - status: 404
    url: https://www.eatclub.com/.well-known/agent.json
  - status: 404
    url: https://www.eatclub.com/llms.txt
  - status: 400
    url: https://www.eatclub.com/api/v3/menu-dates/
  - status: 404
    url: https://www.eatclub.com/pricing
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: EAT Club is a corporate meal-delivery platform founded in 2010 in Redwood City, California by Kevin Yang and Rodrigo Santibanez, built around the idea of a "virtual cafeteria" for offices with no on-site dining. Instead of tray-style catering, each employee picks an individually packaged meal from a rotating daily menu produced by EAT Club's own kitchens and restaurant partners, and every order for a building arrives in one synchronized delivery. The company markets the program as an employee lunch benefit and reports 21 million meals delivered to roughly 1,145 companies across nine cities. Compass Group USA acquired EAT Club in October 2020 and folded its ordering, production and delivery technology into Compass Digital Labs, where it now underpins workplace, education and healthcare dining accounts across the US and Canada. The consumer-facing product is a React ordering app served from www.eatclub.com; EAT Club publishes no developer program, no API reference, no SDK and
  no machine-readable contract of any kind.
image: https://cdn.prod.website-files.com/6324aa1c42c9fa2cf506f5fb/6324c038b740701b09ee39c6_EATClub-logo.png
layout: provider
modified: '2026-10-06'
name: EAT Club
nav: Providers
network: true
overview: 'EAT Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Corporate Catering, Meal Delivery, and Food Tech.


  EAT Club''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: EAT Club Plans Pricing
  plan_count: 0
  slug: eat-club-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: EAT Club Rate Limits
  slug: eat-club-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eat-club/eat-club-2026-09-02T145321.png
security:
- kind: domain-security
  name: EAT Club Domain Security
  slug: eat-club-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: eat-club
tags:
- Company
- Food Service
- Corporate Catering
- Meal Delivery
- Food Tech
- Workplace
- Employee Benefits
- Logistics
- Hospitality
website: https://www.eatclub.com/
---
