---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.teesnap.com/feed/
- group: auth
  href: https://artifacts.apis.io/teesnap/security/teesnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teesnap-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teesnap
- group: company
  title: ''
  type: Website
  url: https://www.teesnap.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.teesnap.com
- group: commercial
  href: https://artifacts.apis.io/teesnap/plans/teesnap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teesnap-plans-pricing.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.teesnap.com/partners-integrations/
- group: other
  title: ''
  type: ProductPage
  url: https://www.teesnap.com/our-platform/
- group: other
  title: ''
  type: ProductPage
  url: https://www.teesnap.com/point-of-sale/
created: '2026-07-11'
description: Teesnap is an all-in-one golf course management platform and point-of-sale system for golf operators, founded in 2013 and based in Las Vegas, Nevada. Its cloud software suite covers a tee sheet and tee-time booking engine, golf and food-and-beverage point of sale, customer and membership management, an online store, websites, payments, and a marketing and reporting system. Teesnap connects to the wider golf ecosystem through partner integrations - GolfNow (its official online tee-time distribution partner via NBC Sports Next), Priswing dynamic pricing, Golf Genius tournament management, QuickBooks Online accounting, Gallus mobile apps, Heartland payment processing, and range hardware from eRange and Select Pi. As of this catalog's review date Teesnap does not publish a public, self-service developer API or developer portal; integrations are delivered through partner-gated, business-development relationships. The APIs listed here are honestly modeled from Teesnap's public product
  surface and are not sourced from published API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teesnap.png
layout: provider
modified: '2026-10-06'
name: Teesnap
nav: Providers
network: true
overview: 'Teesnap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Point-of-Sale, Tee Times, Golf Course Management, and Booking.


  Teesnap''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Teesnap Plans Pricing
  plan_count: 1
  slug: teesnap-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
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
screenshot: https://apis.io/screenshots/teesnap/teesnap-2026-09-02T162717.png
security:
- kind: domain-security
  name: Teesnap Domain Security
  slug: teesnap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teesnap
tags:
- Golf
- Point-of-Sale
- Tee Times
- Golf Course Management
- Booking
website: https://www.teesnap.com
---
