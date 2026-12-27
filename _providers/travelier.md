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
api_count: 2
apis:
- description: Travelier Connect is the group's partner distribution API — marketed on travelier.com/partners as "the largest ground & sea transportation GDS", aggregating 12,000+ intercity transport operators acros
  name: Travelier Connect
  slug: travelier-connect
- description: SeatOS is Travelier's SaaS transportation management system for ground and sea operators (built for APAC operators, sibling to Sisorg in Latin America). Its marketing site publishes a single documente
  name: SeatOS API
  slug: seatos-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/travelier/security/travelier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.travelier.com/
- group: operate
  title: ''
  type: Support
  url: https://www.travelier.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Travelier
- group: commercial
  href: https://artifacts.apis.io/travelier/plans/travelier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travelier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/travelier/rate-limits/travelier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travelier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/travelier/lifecycle/travelier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/travelier-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/travelier/packages/travelier-packages.yml
  title: ''
  type: Packages
  url: packages/travelier-packages.yml
- group: agent
  href: https://artifacts.apis.io/travelier/llms/travelier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelier-llms.txt
coverage:
  checked: '2026-08-30'
  detail: 'Travelier markets two APIs — Travelier Connect ("the largest ground & sea transportation GDS") and the SeatOS operator API — but publishes neither a developer portal nor a reference: both partner pages terminate in a "Let''s Talk" / "Request API docs" contact form, docs.seatos.com and api.seatos.com serve the SeatOS login SPA, and api.travelier.com answers every path with HTTP 403 {"message":"Missing Authentication Token"}.'
  evidence:
  - status: 200
    url: https://www.travelier.com/partners/
  - status: 200
    url: https://www.seatos.com/
  - status: 200
    url: https://docs.seatos.com/
  - status: 403
    url: https://api.travelier.com/
  - status: 403
    url: https://api.12go.asia/openapi.json
  - status: 404
    url: https://www.travelier.com/.well-known/agent-card.json
  - status: 404
    url: https://www.bookaway.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-08-30'
description: 'Travelier (founded 2016, formerly Bookaway Group, headquartered in Tel Aviv, Israel) is a travel technology group digitizing ground and sea transportation — the segment of travel that is still largely sold offline. The group operates seven consumer and operator brands: Bookaway, 12Go, Plataforma10, DeOnibus, Traveling.com, Sisorg and SeatOS, together reaching more than 120 countries and roughly 14 million monthly visitors. Its commercial developer surface is Travelier Connect, a single partner API that the company markets as the largest ground and sea transportation GDS — 12,000+ operators across 122 countries and around 500,000 routes for buses, ferries, trains and shuttles — alongside the SeatOS transportation management system, which exposes the same inventory to OTAs, GDSs, resellers and agent networks through one API connection. Both are partner integrations: as of this profile no public developer portal, API reference or machine-readable contract is published, and access
  runs through a sales contact form.'
image: https://www.travelier.com/wp-content/uploads/2024/01/T_Icon_square.png
layout: provider
modified: '2026-08-30'
name: Travelier
nav: Providers
network: true
overview: 'Travelier is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Transportation, Ground Transportation, and Ferries.


  Travelier''s developer surface includes support and 8 more developer resources.'
plans:
- name: Travelier Plans Pricing
  plan_count: 0
  slug: travelier-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Travelier Rate Limits
  slug: travelier-rate-limits
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/travelier/travelier-2026-09-02T164142.png
security:
- kind: domain-security
  name: Travelier Domain Security
  slug: travelier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travelier
tags:
- Company
- Travel
- Transportation
- Ground Transportation
- Ferries
- Bus
- Trains
- Booking
- Marketplace
- Distribution
website: https://www.travelier.com/
---
