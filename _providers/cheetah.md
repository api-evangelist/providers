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
artifact_total: 17
common:
- group: auth
  href: https://artifacts.apis.io/cheetah/security/cheetah-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheetah-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocheetah.com/
- group: company
  title: ''
  type: About
  url: https://gocheetah.com/about/
- group: company
  title: ''
  type: Blog
  url: https://gocheetah.com/blog/
- group: company
  title: ''
  type: Press
  url: https://gocheetah.com/press/
- group: start
  title: Become a Supplier
  type: Signup
  url: https://gocheetah.com/become-a-supplier/
- group: operate
  title: ''
  type: Support
  url: https://gocheetah.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gocheetah
created: '2026-06-02'
description: Cheetah (Cheetah Technologies, with its software platform also marketed as Kimelo) is an AI-enabled, app-based restaurant supply and wholesale ordering marketplace launched in 2015 to bridge the digital gap in foodservice. Its eCommerce platform gives small to medium-sized food distributors and restaurants tools for online ordering, process automation, delivery route optimization, supply chain management, and customer retention, with next-day delivery of daily supplies. In June 2024 the company divested its physical distribution business (Pleasanton, CA) to Palo Alto Foods to focus on commercializing its software platform nationwide. The platform provides digital product catalogs, personalized purchasing insights, integrated payment processing, routing management, and automated inventory tracking, and lets distributors integrate directly with their ERP or inventory management and point-of-sale systems to automate order placement. Cheetah does not appear to publish a public developer
  API or developer portal; integration is offered through direct ERP, inventory, and POS system connections arranged with the company rather than self-service documented endpoints.
features:
- description: Mobile eCommerce app letting restaurants and foodservice operators browse a digital catalog of thousands of products with transparent pricing and place orders for next-day delivery.
  name: App-Based Online Ordering
- description: Searchable, merchandised catalog of daily foodservice supplies that distributors can market and sell directly to their customer base.
  name: Digital Product Catalog
- description: AI-assisted capture of orders from existing channels to reduce manual entry and errors for distributors and sales representatives.
  name: AI Order Transcription
- description: Automation of order processing and back-office workflows to streamline operations for small and medium-sized food distributors.
  name: Process Automation
- description: Routing and logistics management that optimizes delivery routes to cut cost and improve on-time delivery of daily supplies.
  name: Delivery Route Optimization
- description: Inventory tracking and supply chain visibility connecting supply-side systems with in-house sales software.
  name: Automated Inventory Tracking
- description: Built-in payment processing integrated into the ordering and fulfillment workflow.
  name: Integrated Payment Processing
- description: Data analytics and purchasing algorithms that surface personalized recommendations and demand insight to grow basket value.
  name: Personalized Purchasing Insights
- description: Intelligent customer retention strategies and tooling to help distributors acquire and keep foodservice customers.
  name: Customer Retention Tools
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cheetah.png
integrations:
- description: Direct integration with a distributor's existing ERP system to automate order placement and synchronize operations.
  name: ERP Systems
- description: Direct integration with inventory management systems for automated stock and order tracking.
  name: Inventory Management Systems
- description: Point-of-sale integration connecting in-store/operator systems with the ordering platform.
  name: Point-of-Sale Systems
layout: provider
modified: '2026-06-02'
name: Cheetah
nav: Providers
network: true
overview: 'Cheetah is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Wholesale, Ordering, Food Distribution, and Supply Chain.


  Cheetah''s developer surface includes engineering blog, signup flow, support, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheetah/cheetah-2026-06-20T174249.png
security:
- kind: domain-security
  name: Cheetah Domain Security
  slug: cheetah-domain-security
  summary_line: TLSv1.3
slug: cheetah
tags:
- Restaurant
- Wholesale
- Ordering
- Food Distribution
- Supply Chain
- E-Commerce
- ERP Integration
- Food Service
- Marketplace
use_cases:
- description: Small to medium-sized food distributors digitize their ordering experience with an app-based storefront instead of phone, fax, and spreadsheet ordering.
  name: Distributor eCommerce Enablement
- description: Restaurants and foodservice operators across 60+ cuisine types order daily supplies online with next-day delivery.
  name: Restaurant Supply Procurement
- description: Sales reps use the platform to acquire new customers and grow basket value, with reported gains of roughly ten new customers per rep per month and up to 20% higher basket value.
  name: Sales Representative Productivity
- description: Distributors reduce food waste and improve efficiency through demand prediction, route optimization, and automated inventory tracking.
  name: Supply Chain Optimization
website: https://gocheetah.com/
---
