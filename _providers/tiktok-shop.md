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
- description: RESTful Open API for managing TikTok Shop seller accounts, products, orders, fulfillment, returns and refunds, logistics, finance, and promotions. Authentication uses OAuth 2.0 with App ID and app sec
  name: TikTok Shop Open API
  slug: open-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tiktok-shop/security/tiktok-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiktok-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shop.tiktok.com
- group: docs
  title: ''
  type: Documentation
  url: https://partner.tiktokshop.com/docv2/page/main
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partner.tiktokshop.com
- group: start
  title: ''
  type: Signup
  url: https://seller-us.tiktok.com/account/register
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tiktok-shop-open
- group: operate
  title: ''
  type: Support
  url: https://seller-us.tiktok.com/university/help
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/tiktok-shop/
created: '2026-05-11'
description: TikTok Shop is TikTok's integrated e-commerce platform that lets sellers, creators, and partners list products, manage inventory and fulfillment, and sell directly within TikTok's live streams, short videos, and shop tabs. The TikTok Shop Open API (open-api.tiktokglobalshop.com) is a RESTful API that uses OAuth 2.0 authentication and enables developers to programmatically manage products, orders, fulfillment, returns, finance, promotions, and seller authorization across TikTok Shop's global marketplaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiktok-shop.png
layout: provider
modified: '2026-05-11'
name: TikTok Shop API
nav: Providers
network: true
overview: 'TikTok Shop API is listed with 1 API on the [APIs.io](https://apis.io/) network: TikTok Shop Open API. Tagged areas include E-Commerce, Marketplace, Social Commerce, Order Management, and Product Catalog.


  TikTok Shop API''s developer surface includes documentation, signup flow, support, and 5 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/tiktok-shop/tiktok-shop-2026-06-20T195350.png
security:
- kind: domain-security
  name: TikTok Shop API Domain Security
  slug: tiktok-shop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiktok-shop
tags:
- E-Commerce
- Marketplace
- Social Commerce
- Order Management
- Product Catalog
- Fulfillment
website: https://shop.tiktok.com
---
