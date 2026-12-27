---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bloomin-brands/security/bloomin-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomin-brands-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloominbrands.com
- group: other
  title: ''
  type: Company
  url: https://www.bloominbrands.com/our-company
- group: other
  title: ''
  type: Brands
  url: https://www.bloominbrands.com/our-brands
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.bloominbrands.com
- group: company
  title: ''
  type: Press
  url: https://www.bloominbrands.com/newsroom/news-releases
- group: company
  title: ''
  type: Careers
  url: https://www.bloominbrands.com/careers
- group: other
  title: ''
  type: Franchise
  url: https://franchise.bloominbrands.com
- group: other
  title: ''
  type: Suppliers
  url: https://bbiconnect.org
- group: other
  title: ''
  type: Loyalty
  url: https://www.outback.com/rewards
- group: company
  title: Outback Steakhouse
  type: BrandWebsite
  url: https://www.outback.com
- group: other
  title: Outback Steakhouse Ordering
  type: OnlineOrdering
  url: https://www.outback.com/order
- group: other
  title: Outback Steakhouse (iOS)
  type: MobileApp
  url: https://apps.apple.com/us/app/outback-steakhouse/id1035361376
- group: other
  title: Outback Steakhouse (Android)
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.outback.tampa
- group: company
  title: Carrabba's Italian Grill
  type: BrandWebsite
  url: https://www.carrabbas.com
- group: company
  title: Bonefish Grill
  type: BrandWebsite
  url: https://www.bonefishgrill.com
- group: company
  title: Fleming's Prime Steakhouse & Wine Bar
  type: BrandWebsite
  url: https://www.flemingssteakhouse.com
created: '2024-01-01'
description: 'Bloomin'' Brands, Inc. (NASDAQ: BLMN) is one of the largest casual dining restaurant companies in the world, headquartered in Tampa, Florida and founded in 1988. It owns and operates four restaurant concepts — Outback Steakhouse, Carrabba''s Italian Grill, Bonefish Grill, and Fleming''s Prime Steakhouse & Wine Bar — across the United States and internationally (Brazil, South Korea, Hong Kong, and China). The company''s consumer technology centers on the Web-based Dine Rewards loyalty program, per-brand mobile apps (iOS/Android) for online ordering, curbside takeaway, delivery, table payment, reservations, and waitlist, and corporate supplier portals (BBI Connect). Bloomin'' Brands does not currently publish a public developer API, SDKs, or a developer portal; the apis collection below is intentionally empty.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomin-brands.png
layout: provider
modified: '2026-06-02'
name: Bloomin' Brands
nav: Providers
network: true
overview: Bloomin' Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Dining, Hospitality, Loyalty, and Food.
press:
- date: ''
  title: Bloomin' Brands expects Q2 U.S. comparable sales of 1% ...
  url: https://seekingalpha.com/news/4587853-bloomin-brands-expects-q2-u-s-comparable-sales-of-1-percent-to-2-percent-while-targeting-to
- date: ''
  title: Form 10-K for Bloomin Brands INC filed 02/26/2025 - Investors
  url: https://investors.bloominbrands.com/static-files/9a8f273a-02f6-4a63-a67c-e7f0d7cbe4fb
- date: ''
  title: 'Q1 Earnings Roundup: Bloomin'' Brands (NASDAQ:BLMN) ...'
  url: https://www.theglobeandmail.com/investing/markets/stocks/BLMN-Q/pressreleases/2059409/q1-earnings-roundup-bloomin-brands-nasdaqblmn-and-the-rest-of-the-sit-down-dining-segment/
- date: ''
  title: DecisionNext Announces New Partnership with Bloomin ...
  url: https://decisionnext.com/decisionnext-announces-new-partnership-with-bloomin-brands/
- date: ''
  title: Bloomin' Brands
  url: https://www.opentext.com/ca/customers/bloomin-brands
random_paper: 31
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomin-brands/bloomin-brands-2026-06-20T173518.png
security:
- kind: domain-security
  name: Bloomin' Brands Domain Security
  slug: bloomin-brands-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloomin-brands
tags:
- Restaurant
- Dining
- Hospitality
- Loyalty
- Food
- Casual Dining
- Online Ordering
- Mobile App
website: https://www.bloominbrands.com
---
