---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RuhAN exposes two HTTP endpoints under https://www.ruhan.co/api and publishes no contract for either. GET /api/health returns 200 application/json and is named in the provider's own llms.txt; on 2026-
  name: RuhAN Platform
  slug: ruhan-platform
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.ruhan.co
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ruhan.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ruhan.co/onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ruhan.co/legal/kullanim-kosullari
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ruhan.co/legal/gizlilik
- group: auth
  href: https://artifacts.apis.io/ruhan/security/ruhan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruhan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ruhan/authentication/ruhan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ruhan-authentication.yml
- group: design
  href: https://artifacts.apis.io/ruhan/conventions/ruhan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ruhan-conventions.yml
- group: design
  href: https://artifacts.apis.io/ruhan/lifecycle/ruhan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ruhan-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ruhan/rate-limits/ruhan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ruhan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ruhan/plans/ruhan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruhan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ruhan/conformance/ruhan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ruhan-conformance.yml
- group: build
  href: https://artifacts.apis.io/ruhan/packages/ruhan-packages.yml
  title: ''
  type: Packages
  url: packages/ruhan-packages.yml
created: '2026-07-26'
description: 'RuhAN (ruhan.co) is a Turkish mining and underground-sciences platform covering mining licence workflows, MAPEG and Turkish mining legislation, tender and field reports, geology and mineral exploration, geophysics data processing, GIS and remote sensing, and the YTK, CED (EIA), technical-supervisor, drilling and field-service market, plus a marketplace for sites, ore, equipment, jobs and expert services. It is a Next.js application on Vercel and is pre-launch: its own /api/health endpoint reports that the Supabase and Gemini backends are not configured, the iyzico payment integration is not live, and all seven commerce and privacy documents under /legal are labelled draft text. RuhAN publishes no OpenAPI, AsyncAPI, GraphQL SDL, MCP server or agent card. Its only machine-readable document is an llms.txt, and its only reachable HTTP surface is two undocumented endpoints -- GET /api/health and POST /api/lead.'
image: https://www.ruhan.co/brand/ruhan-crystal-mark.png
layout: provider
modified: '2026-08-27'
name: RuhAN
nav: Providers
network: true
overview: 'RuhAN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Geology, Geophysics, GIS, and Remote Sensing.


  RuhAN''s developer surface includes pricing, signup flow, authentication, and 10 more developer resources.'
plans:
- name: RuhAN Plans Pricing
  plan_count: 3
  slug: ruhan-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: RuhAN Rate Limits
  slug: ruhan-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 16.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ruhan/ruhan-2026-09-02T154200.png
security:
- kind: authentication
  name: RuhAN Authentication
  slug: ruhan-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: RuhAN Domain Security
  slug: ruhan-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ruhan
tags:
- Mining
- Geology
- Geophysics
- GIS
- Remote Sensing
- Mining Licensing
- Marketplace
- Turkey
website: https://www.ruhan.co
---
