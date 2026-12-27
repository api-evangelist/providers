---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 25
common:
- group: company
  title: ''
  type: Website
  url: https://www.chownow.com/
- group: auth
  href: https://artifacts.apis.io/chownow/security/chownow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chownow-domain-security.yml
- group: start
  title: Website
  type: Portal
  url: https://get.chownow.com
- group: other
  title: ''
  type: Marketplace
  url: https://www.chownow.com
- group: other
  title: Products
  type: Resources
  url: https://get.chownow.com/products/
- group: build
  title: ''
  type: Integrations
  url: https://get.chownow.com/integrations/all/
- group: commercial
  title: ''
  type: Pricing
  url: https://get.chownow.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/chownow/plans/chownow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chownow-plans-pricing.yml
- group: other
  title: Demo
  type: Resources
  url: https://get.chownow.com/demo/
- group: company
  title: ''
  type: Blog
  url: https://get.chownow.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.chownow.com
- group: other
  title: About
  type: Resources
  url: https://get.chownow.com/about/
- group: other
  title: Careers
  type: Resources
  url: https://chownow.com/careers
- group: company
  title: Partner Program
  type: Partners
  url: https://get.chownow.com/affiliates/partner-signup/
- group: other
  title: Refer A Restaurant
  type: Resources
  url: https://get.chownow.com/refer-a-restaurant/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChowNow
- group: other
  title: ''
  type: X
  url: https://twitter.com/ChowNow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chownow
- group: other
  title: Facebook
  type: Resources
  url: https://www.facebook.com/ChowNow
- group: other
  title: Instagram
  type: Resources
  url: https://www.instagram.com/chownow
created: '2026-05-25'
description: ChowNow is a Playa Vista, Los Angeles-based restaurant technology company providing commission-free online ordering, branded mobile apps, marketing tools, and operational software purpose-built for independent restaurants. Founded in 2011, ChowNow powers ordering websites, native iOS/Android apps, QR-code dine-in ordering, catering, email and SMS marketing, a rewards program, Flex Delivery, order aggregation, and centralized menu management for 20,000+ restaurants. The platform integrates with 20+ point-of-sale systems including Toast, Square, Revel, Clover, Lightspeed, Heartland Genius, Skytab, and PosiTouch, and syndicates restaurant menus through a Discovery Network spanning Google, Apple Maps, Yelp, and other channels, with optional hand-off to DoorDash, UberEats, and Grubhub for last-mile delivery. ChowNow's business model is flat-fee software-as-a-service for restaurants rather than per-order commissions, and the company does not publish a public developer API, SDK, OpenAPI
  specification, webhooks reference, or open developer portal. Third-party integration is handled through pre-built connectors managed inside the restaurant dashboard and a private partnerships program; prospective POS, delivery, and technology partners apply through a partnerships form rather than self-serve API documentation. The company's public GitHub presence consists primarily of forks of open-source Python/JavaScript tooling and archived internal libraries, with no SDK, client library, or specification repositories.
features:
- description: Commission-free direct online ordering for restaurant websites, replacing per-order marketplace commissions with flat-fee SaaS.
  name: Online Ordering
- description: Custom-branded native iOS and Android ordering apps published under the restaurant's own identity.
  name: Branded Mobile Apps
- description: Restaurant website creation with integrated direct ordering.
  name: Website Builder
- description: ChowNow's aggregated consumer ordering marketplace that surfaces member restaurants to diners.
  name: Marketplace
- description: Menu and ordering syndication across Google, Apple Maps, Yelp, Tripadvisor, Snap, and other discovery channels.
  name: Discovery Network
- description: Scan-to-order experience for on-premise dine-in service.
  name: QR Code Dine-In Ordering
- description: Specialized catering and large-order management.
  name: Catering
- description: Customer communication campaigns with contact slots and email/SMS credits scaled by plan tier.
  name: Email And Text Marketing
- description: Customer loyalty and rewards program to drive repeat ordering.
  name: Rewards Program
- description: Flexible last-mile delivery with optional hand-off to DoorDash, UberEats, and Grubhub, billed per delivery order.
  name: Flex Delivery
- description: Consolidation of orders from multiple ordering channels into a single stream sent to the POS or printer.
  name: Order Aggregation
- description: Business analytics, payment insights, and operational reporting.
  name: Advanced Reporting
- description: Pre-built connectors to 20+ point-of-sale systems for direct order injection.
  name: POS Integrations
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chownow.png
integrations:
- description: Auphan, Brink, Clover Connect, Curv, Dinerware, EPOSnow, Givex, Genius for Restaurants, InTouch POS, Lavu, Lightspeed, Maitre'D, Oracle MICROS, PixelPoint, POSitouch, Revel, Silverware, Skytab, Square, Stream, Toast, Universal POS, Verona, and Volante.
  name: Point Of Sale Systems
- description: DoorDash, Grubhub, Skip, and Uber Eats for last-mile delivery hand-off.
  name: Delivery Apps
- description: Apple Maps, Google, Snap, Tripadvisor, and Yelp.
  name: Discovery Networks
- description: Epson and Star Micronics receipt printers and kitchen display systems.
  name: Printers And KDS
- description: Card processing through ChowNow's transaction-fee model, with payment insights surfaced via Stripe.
  name: Payments
layout: provider
modified: '2026-06-02'
name: ChowNow
nav: Providers
network: true
overview: 'ChowNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Online Ordering, Food and Beverage, Restaurant Technology, and Point-of-Sale.


  ChowNow''s developer surface includes developer portal, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: ChowNow Plans Pricing
  plan_count: 4
  slug: chownow-plans-pricing
random_paper: 13
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.0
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
screenshot: https://apis.io/screenshots/chownow/chownow-2026-06-20T174325.png
security:
- kind: domain-security
  name: ChowNow Domain Security
  slug: chownow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chownow
tags:
- Restaurant
- Online Ordering
- Food and Beverage
- Restaurant Technology
- Point-of-Sale
- Delivery
- Catering
- Marketing
- Mobile App
- Independent Restaurants
- Commission-Free
use_cases:
- description: Independent restaurants take online orders on their own site and apps without paying per-order commissions to marketplaces.
  name: Commission-Free Direct Ordering
- description: Restaurants retain customer contact data and use built-in marketing to drive repeat business rather than renting access from aggregators.
  name: Owning The Customer Relationship
- description: Order aggregation routes web, app, dine-in QR, and third-party delivery orders into one POS or printer workflow.
  name: Unifying Multi-Channel Orders
- description: Syndicating menus and ordering through Google, Apple Maps, and Yelp to capture demand without ceding margin.
  name: Expanding Discovery Reach
- description: Using Flex Delivery to offer last-mile fulfillment on a per-order fee basis instead of marketplace commission tiers.
  name: Adding Delivery Without Commission Lock-In
website: https://www.chownow.com/
---
