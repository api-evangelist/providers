---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dailydeal.de/feed/
- group: auth
  href: https://artifacts.apis.io/dailydealde/security/dailydealde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailydealde-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dailydeal.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dailydeal.de/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://www.dailydeal.de/kontakt/
- group: company
  title: ''
  type: Blog
  url: https://www.dailydeal.de/magazin
- group: other
  href: https://artifacts.apis.io/dailydealde/privacy/dailydealde-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dailydealde-privacy-policy.yml
created: '2026-07-17'
description: DailyDeal.de is a German consumer deals, coupons, and discounts platform ("Deals, Gutscheine & Schnäppchen") that aggregates daily deals across categories including electronics, fashion, home and garden, beauty, kids, sports, and free-to-try product samples ("gratis testen"). Shoppers browse discounted products, brand vouchers, and shop-specific coupon codes, and read shopping guides in the site's Magazin. Originally founded in Berlin in 2009 and briefly owned by Google, DailyDeal today operates as a WordPress-based consumer commerce and content site and publishes no public developer API program. It was added to the API Evangelist network as an Insight Partners portfolio lead.
image: https://www.dailydeal.de/wp-content/themes/dealtheme/assets/frontend/images/dailydeal-logo-white.svg
layout: provider
modified: '2026-10-06'
name: DailyDeal.de
nav: Providers
network: true
overview: 'DailyDeal.de is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deals, Coupons, Discounts, and E-Commerce.


  DailyDeal.de''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dailydealde/dailydealde-2026-07-25T211137.png
security:
- kind: domain-security
  name: DailyDeal.de Domain Security
  slug: dailydealde-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dailydealde
tags:
- Company
- Deals
- Coupons
- Discounts
- E-Commerce
- Consumer
- Retail
- Vouchers
- Shopping
- Germany
website: https://www.dailydeal.de/
---
