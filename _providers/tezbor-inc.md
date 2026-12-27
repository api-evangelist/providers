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
api_count: 1
apis:
- description: Tezbor's integration API lets e-commerce platforms and custom applications create and track delivery orders for documents, parcels, and cargo across Uzbekistan. Documented integration paths include re
  name: Tezbor Delivery Integration API
  slug: tezbor-delivery-integration-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://tezbor.uz/blog/
- group: auth
  href: https://artifacts.apis.io/tezbor-inc/security/tezbor-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tezbor-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tezbor.uz
- group: docs
  title: ''
  type: Documentation
  url: https://tezbor.uz/en/integration
- group: start
  title: ''
  type: SignUp
  url: https://tezbor.uz/en/login
- group: company
  title: ''
  type: LinkedIn
  url: https://uz.linkedin.com/company/tezbor
created: '2026-07-17'
description: Tezbor is a Tashkent, Uzbekistan based courier and last-mile logistics company that automates the delivery of documents, parcels, and cargo across Uzbekistan. Beyond its consumer and business courier service, Tezbor operates a technology platform that exposes delivery ordering and tracking through an integration API, ready-made e-commerce plugins (WooCommerce, OpenCart, Magento), mobile apps, dashboards, and Telegram bots, so that any online store can automatically generate a Tezbor delivery order from each purchase. The company is backed by 500 Global, Activat, and StartupBase, and counts brands such as Beeline, Ozon, and OQ among its delivery clients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tezbor-inc.png
layout: provider
modified: '2026-10-06'
name: Tezbor
nav: Providers
network: true
overview: 'Tezbor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Delivery, Couriers, and Shipping.


  Tezbor''s developer surface includes engineering blog, documentation, signup flow, and 3 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.97
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/tezbor-inc/tezbor-inc-2026-09-02T163310.png
security:
- kind: domain-security
  name: Tezbor Domain Security
  slug: tezbor-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tezbor-inc
tags:
- Company
- Logistics
- Delivery
- Couriers
- Shipping
- Last Mile Delivery
- E-Commerce
- Uzbekistan
website: https://tezbor.uz
---
