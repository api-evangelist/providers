---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 47
common:
- group: auth
  href: https://artifacts.apis.io/touchbistro/security/touchbistro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/touchbistro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/touchbistro/security/touchbistro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchbistro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.touchbistro.com/
- group: other
  title: ''
  type: Developer
  url: https://www.touchbistro.com/features/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TouchBistro
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/touchbistro
- group: commercial
  title: ''
  type: Pricing
  url: https://www.touchbistro.com/pricing/
- group: operate
  title: ''
  type: Help
  url: https://www.touchbistro.com/help/
- group: commercial
  href: https://artifacts.apis.io/touchbistro/plans/touchbistro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/touchbistro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/touchbistro/rate-limits/touchbistro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/touchbistro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/touchbistro/finops/touchbistro-finops.yml
  title: ''
  type: FinOps
  url: finops/touchbistro-finops.yml
created: '2026-05-08'
description: TouchBistro is an iPad-based restaurant point-of-sale (POS) and management platform covering payments, online ordering, reservations, loyalty, gift cards, marketing, inventory, labor, and reporting. TouchBistro does not publish an open, self-serve developer API or a public developer portal; it exposes a private, partner-only integration API. The CEO has publicly confirmed an API exists but is not openly promoted. Third-party software providers must apply to the integration partner program, be approved, and are issued monitored API keys under negotiated commercial terms (contact integratedpartners@touchbistro.com).
features:
- description: Cloud-based iPad POS that is the core engine of restaurant operations.
  name: Point of Sale
- description: TouchBistro Payments plus integrated processing via Chase, Worldpay, and Moneris.
  name: Payment Processing
- description: Mobile POS for capturing orders, upsells, and split checks at the table.
  name: Tableside Ordering
- description: Connects front and back of house for timely order fulfillment.
  name: Kitchen Display System
- description: Direct online ordering through the restaurant's own channels.
  name: Online Ordering
- description: Capacity management, waitlists, and VIP guest handling.
  name: Reservations
- description: Rewards program and modern digital gift cards to drive repeat business.
  name: Loyalty and Gift Cards
- description: Automated, data-driven guest marketing campaigns.
  name: Marketing
- description: Stock tracking to minimize waste and reduce food costs.
  name: Inventory Management
- description: Staff scheduling and payroll cost monitoring.
  name: Labor Management
- description: Cloud reports accessible remotely for data-driven decisions.
  name: Reporting and Analytics
- description: Build menus and design floor layouts, sections, and table status.
  name: Menu and Floor Plan Management
finops:
- has_sources: true
  method: generated
  name: TouchBistro Finops
  primary_unit: ''
  service_category: Payments & POS
  slug: touchbistro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/touchbistro.png
integrations:
- description: Payment processing partner.
  name: Chase
- description: Payment processing partner.
  name: Worldpay
- description: Payment processing partner.
  name: Moneris
- description: Accounting integration.
  name: QuickBooks
- description: Accounting integration.
  name: Xero
- description: Accounting integration.
  name: Sage Intacct
- description: Accounting and inventory integration.
  name: Restaurant365
- description: Accounting, analytics, and inventory integration.
  name: MarginEdge
- description: Accounting automation integration.
  name: Shogo
- description: Sales tax automation integration.
  name: DAVO by Avalara
- description: Business analytics integration.
  name: Avero
- description: Inventory management integration.
  name: WISK.ai
- description: Inventory management integration.
  name: MarketMan
- description: Inventory management integration.
  name: Optimum Control
- description: Inventory management integration.
  name: Craftable
- description: Staff scheduling and labor management integration.
  name: 7shifts
- description: Scheduling and payroll integration.
  name: Push Operations
- description: Online ordering integration.
  name: DoorDash
- description: Delivery aggregator integration.
  name: Deliverect
- description: Delivery aggregator integration.
  name: UrbanPiper
- description: Business insurance integration.
  name: Coverdash
layout: provider
modified: '2026-07-25'
name: TouchBistro
nav: Providers
network: true
overview: 'TouchBistro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Restaurant, Hospitality, Payments, and Integration.


  TouchBistro''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: TouchBistro Plans Pricing
  plan_count: 1
  slug: touchbistro-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: TouchBistro Rate Limits
  slug: touchbistro-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 19.5
      score: 14.2
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/touchbistro/touchbistro-2026-06-20T195504.png
security:
- kind: domain-security
  name: TouchBistro Domain Security
  slug: touchbistro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TouchBistro Vulnerability Disclosure
  slug: touchbistro-vulnerability-disclosure
  summary_line: no policy recorded
slug: touchbistro
solutions:
- description: POS and management for full-service dining.
  name: Full-Service Restaurants
- description: Fast ordering and payment for QSR and counter formats.
  name: Quick-Service and Counter Service
- description: Tab management, fast reorders, and floor management for bars.
  name: Bars and Breweries
- description: Quick checkout and loyalty for cafes.
  name: Cafes and Coffee Shops
tags:
- Point-of-Sale
- Restaurant
- Hospitality
- Payments
- Integration
use_cases:
- description: Process in-person and online card payments through integrated processors.
  name: Payment Acceptance
- description: Push sales and labor data to accounting platforms for reconciliation.
  name: Accounting Sync
- description: Sync menu and sales data with inventory tools to manage food cost and waste.
  name: Inventory and Cost Control
- description: Route third-party delivery and online orders into the POS.
  name: Delivery and Online Ordering
- description: Connect labor data to scheduling and payroll providers.
  name: Staff Scheduling and Payroll
website: https://www.touchbistro.com/
---
