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
api_count: 5
apis:
- description: Import and query customer (sales) orders for fulfillment. Modeled from Deposco integration references - PUT /import/{businessUnit}/customerOrder/{orderNumber} to create or update an order, and GET /se
  name: Deposco Customer Orders API
  slug: deposco-customer-orders-api
- description: Create and search purchase orders for inbound inventory. Modeled from Deposco integration references - PUT /orders/Purchase Order/{orderNumber}, POST /orders, and GET /search/Order?otherReferenceNumbe
  name: Deposco Purchase Orders API
  slug: deposco-purchase-orders-api
- description: Create and update item (SKU) master data. Modeled from Deposco integration references - PUT /items/{itemNumber} for a single item and POST /items for bulk item imports. Endpoints are modeled from publ
  name: Deposco Items API
  slug: deposco-items-api
- description: Retrieve real-time inventory by facility and location. Modeled from Deposco integration references - GET /inventory/facility/{facilityNumber}/location/{locationNumber} and GET /inventory/{businessUnit
  name: Deposco Inventory API
  slug: deposco-inventory-api
- description: Search outbound shipments produced by fulfillment. Modeled from Deposco integration references - GET /search/shipment?orderHeaders.customerOrderNumber={orderNumber} to retrieve shipment and tracking d
  name: Deposco Shipments API
  slug: deposco-shipments-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://deposco.com/blog/
- group: auth
  href: https://artifacts.apis.io/deposco/security/deposco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deposco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deposco
- group: company
  title: ''
  type: Website
  url: https://deposco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.deposco.com/
- group: commercial
  href: https://artifacts.apis.io/deposco/plans/deposco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deposco-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.deposco.com/
created: '2026-07-04'
description: Deposco is a cloud supply chain execution platform combining order management (OMS) and warehouse management (WMS) for retailers, brands, 3PLs, and DTC ecommerce sellers. Its Bright Suite gives real-time visibility into inventory, orders, and shipments across the fulfillment lifecycle - receiving, putaway, picking, packing, and shipping. Deposco integrates through a REST API exposed on its Developer Portal (developer.deposco.com) using resource paths under /integration/{code}/, secured with OAuth 2.0 / per-merchant API credentials and scoped by tenant code and business unit. API access is provisioned per customer through a Deposco account manager rather than through open self-service signup, and Deposco also ships 150+ pre-built connectors and EDI integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deposco.png
layout: provider
modified: '2026-10-06'
name: Deposco
nav: Providers
network: true
overview: 'Deposco is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Warehouse Management, WMS, Order Management, and OMS.


  Deposco''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
plans:
- name: Deposco Plans Pricing
  plan_count: 1
  slug: deposco-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 7.2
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
screenshot: https://apis.io/screenshots/deposco/deposco-2026-07-25T211736.png
security:
- kind: domain-security
  name: Deposco Domain Security
  slug: deposco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deposco
tags:
- Supply Chain
- Warehouse Management
- WMS
- Order Management
- OMS
- Fulfillment
- Inventory
- Logistics
- E-Commerce
- 3PL
website: https://deposco.com/
---
