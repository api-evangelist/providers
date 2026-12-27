---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Order Desk Agentic Access
  operation_count: 26
  slug: orderdesk-agentic-access
  summary_line: 26 operations · 16 acting
api_count: 1
apis:
- baseURL: https://app.orderdesk.me/api/v2
  baseurl_source: declared
  description: Maintain the store's inventory catalog.
  name: Order Desk Inventory Items API
  slug: orderdesk-inventory-items-api
- baseURL: https://app.orderdesk.me/api/v2
  baseurl_source: declared
  description: Manage line items within an order.
  name: Order Desk Order Items API
  slug: orderdesk-order-items-api
- baseURL: https://app.orderdesk.me/api/v2
  baseurl_source: declared
  description: Create, retrieve, search, update, and delete orders.
  name: Order Desk Orders API
  slug: orderdesk-orders-api
- baseURL: https://app.orderdesk.me/api/v2
  baseurl_source: declared
  description: Record and manage shipments and tracking against an order.
  name: Order Desk Shipments API
  slug: orderdesk-shipments-api
- baseURL: https://app.orderdesk.me/api/v2
  baseurl_source: declared
  description: Store settings, folder structure, and connectivity test.
  name: Order Desk Store API
  slug: orderdesk-store-api
artifact_total: 19
collections:
- collection_type: open
  name: Order Desk Inventory Items API
  slug: open-orderdesk-inventory-items-api
- collection_type: open
  name: Order Desk Inventory Items Order Items API
  slug: open-orderdesk-order-items-api
- collection_type: open
  name: Order Desk Inventory Items Orders API
  slug: open-orderdesk-orders-api
- collection_type: open
  name: Order Desk Inventory Items Shipments API
  slug: open-orderdesk-shipments-api
- collection_type: open
  name: Order Desk Inventory Items Store API
  slug: open-orderdesk-store-api
- collection_type: open
  name: Order Desk API
  slug: open-orderdesk
common:
- group: company
  title: ''
  type: Blog
  url: https://www.orderdesk.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.orderdesk.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orderdesk.com/pricing/
- group: other
  href: https://artifacts.apis.io/orderdesk/capabilities/orderdesk-capability-edges.yml
  title: Order Desk Business Capability Map
  type: CapabilityMap
  url: capabilities/orderdesk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orderdesk/agentic-access/orderdesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orderdesk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orderdesk/security/orderdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderdesk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orderdesk/authentication/orderdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderdesk-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/order-desk
- group: company
  title: ''
  type: Website
  url: https://www.orderdesk.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.orderdesk.com/
- group: commercial
  href: https://artifacts.apis.io/orderdesk/plans/orderdesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orderdesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orderdesk/rate-limits/orderdesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orderdesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orderdesk/finops/orderdesk-finops.yml
  title: ''
  type: FinOps
  url: finops/orderdesk-finops.yml
created: '2026-07-11'
description: Order Desk is an ecommerce order management and fulfillment routing platform that centralizes orders from shopping carts and marketplaces, then automates routing to print-on-demand, dropshipping, warehouse, and shipping providers via a rule builder and 300-plus integrations. Its public REST API (base https://app.orderdesk.me/api/v2, authenticated with store-id and api-key headers) exposes Orders, Order Items, Shipments, Inventory Items, and Store settings so developers can create and update orders, manage line items, record shipments and tracking, and sync inventory programmatically.
finops:
- has_sources: true
  method: generated
  name: Order Desk Finops
  primary_unit: ''
  service_category: Ecommerce and Order Management
  slug: orderdesk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orderdesk.png
layout: provider
modified: '2026-10-06'
name: Order Desk
nav: Providers
network: true
overview: 'Order Desk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Inventory Items API, Order Items API, Orders API, and 2 more. Tagged areas include E-Commerce, Order Management, Fulfillment, Dropshipping, and Inventory.


  The Order Desk catalog on APIs.io includes 1 Spectral governance ruleset.


  Order Desk''s developer surface includes engineering blog, pricing, authentication, documentation, and 9 more developer resources.'
plans:
- name: Order Desk Plans Pricing
  plan_count: 3
  slug: orderdesk-plans-pricing
- name: Order Desk Price Estimates
  plan_count: 0
  slug: orderdesk-price-estimates
random_paper: 3
rate_limits:
- limit_count: 3
  name: Order Desk Rate Limits
  slug: orderdesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Order Desk API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: orderdesk-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orderdesk/orderdesk-2026-08-07T190910.png
security:
- kind: authentication
  name: Order Desk Authentication
  slug: orderdesk-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Order Desk Domain Security
  slug: orderdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orderdesk
tags:
- E-Commerce
- Order Management
- Fulfillment
- Dropshipping
- Inventory
- Shipping
website: https://www.orderdesk.com
---
