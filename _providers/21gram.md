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
  href: https://artifacts.apis.io/21gram/plans/21gram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/21gram-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/21gram/rate-limits/21gram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/21gram-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/21gram/security/21gram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/21gram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://21gram.co.kr/
- group: operate
  title: ''
  type: Support
  url: https://21gram.co.kr/customercenter
- group: operate
  title: ''
  type: FAQ
  url: https://21gram.co.kr/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://21gram.co.kr/pricing
- group: company
  title: ''
  type: Blog
  url: https://21gram.co.kr/notice
- group: agent
  href: https://artifacts.apis.io/21gram/llms/21gram-llms.yml
  title: ''
  type: LLMsTxt
  url: llms/21gram-llms.yml
coverage:
  checked: '2026-09-05'
  detail: 21gram is a Korean pet funeral operator whose only digital product is a consumer booking and consultation site built on the hosted imweb site builder; its 138-URL sitemap contains no developer, API or docs page, the api./developer./docs. subdomains do not resolve, and every named /.well-known/, /openapi.json and /apis.json path 404s.
  evidence:
  - status: 200
    url: https://21gram.co.kr/sitemap.xml
  - status: 404
    url: https://21gram.co.kr/openapi.json
  - status: 404
    url: https://21gram.co.kr/.well-known/api-catalog
  - status: 200
    url: https://21gram.co.kr/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: 21gram (21그램) is a South Korean pet end-of-life care company that operates pet funeral homes and an online booking and consultation platform for pet funerals. Founded in Seoul and led by Kwon Shin-gu, it began as an online brokerage letting owners find licensed pet funeral homes nationwide and book a service with 24-hour consultation, reservation and payment, then moved into operating its own facilities — acquiring Korea's first pet funeral hall, Arongi Cheonguk, in Gwangju, Gyeonggi Province — and now runs branches including Gwangju, Namyangju and Cheonan plus a large charnel house. Its consumer surface covers funeral procedures and pricing, cremation, memorial jewelry, hearse and non-attending funeral options, urns, flowers, temporary storage and scattering, and grief-support classes. It is venture-backed and trades on secondary markets. It publishes no developer program, API documentation, or machine-readable API contract; its website runs on the hosted imweb site builder.
image: https://cdn.imweb.me/upload/S202007224b857e097fd31/ebc3471148994.png
layout: provider
modified: '2026-09-05'
name: 21gram
nav: Providers
network: true
overview: '21gram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Pet Loss, Funeral Services, and Consumer Services.


  21gram''s developer surface includes support, FAQ, pricing, engineering blog, and 5 more developer resources.'
plans:
- name: 21gram Plans Pricing
  plan_count: 0
  slug: 21gram-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: 21gram Rate Limits
  slug: 21gram-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.5
  provenance: null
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
screenshot: https://apis.io/screenshots/21gram/21gram-2026-10-11T092024.png
security:
- kind: domain-security
  name: 21gram Domain Security
  slug: 21gram-domain-security
  summary_line: TLSv1.3
slug: 21gram
tags:
- Company
- Pet Care
- Pet Loss
- Funeral Services
- Consumer Services
- Booking
- Marketplace
- South Korea
website: https://21gram.co.kr/
---
