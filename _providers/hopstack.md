---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 6
apis:
- description: Programmatic access to sales/fulfillment orders - create and manage orders that flow into Hopstack's omnichannel order management and picking, packing, and shipping workflows. Orders is one of the cor
  name: Hopstack Orders API
  slug: hopstack-orders-api
- description: Programmatic access to consignments - the inbound/receiving records that bring stock into a Hopstack-managed warehouse. Consignments is explicitly called out alongside orders as a core resource expose
  name: Hopstack Consignments API
  slug: hopstack-consignments-api
- description: Inventory and stock-ledger operations for Hopstack's inventory management module - tracking on-hand quantities, locations, and stock movements across warehouses. Modeled from Hopstack's documented WMS
  name: Hopstack Inventory API
  slug: hopstack-inventory-api
- description: Shipment creation and management tied to Hopstack's picking, packing, and shipping workflows and its multi-carrier integrations (FedEx, UPS, DHL, EasyPost, Shippo, and others). Modeled from Hopstack's
  name: Hopstack Shipments API
  slug: hopstack-shipments-api
- description: Product and SKU catalog management underpinning inventory and orders in Hopstack. Modeled from Hopstack's documented WMS data model; specific API endpoints are not confirmed in the public reference (e
  name: Hopstack Products API
  slug: hopstack-products-api
- description: Warehouse and location configuration for multi-warehouse, multi-client (3PL) operations. Modeled from Hopstack's documented warehouse management module; specific API endpoints are not confirmed in the
  name: Hopstack Warehouses API
  slug: hopstack-warehouses-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hopstack.io/blogs
- group: auth
  href: https://artifacts.apis.io/hopstack/security/hopstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hopstack.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hopstack
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.hopstack.io/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.hopstack.io/reference
- group: docs
  title: ''
  type: Documentation
  url: https://help.hopstack.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.hopstack.io/integrations
- group: commercial
  href: https://artifacts.apis.io/hopstack/plans/hopstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hopstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hopstack/rate-limits/hopstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hopstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hopstack/finops/hopstack-finops.yml
  title: ''
  type: FinOps
  url: finops/hopstack-finops.yml
created: '2026-07-05'
description: Hopstack is an AI-native, cloud-based warehouse management system (WMS) and fulfillment operations platform that helps warehouses, 3PLs, and e-commerce operators optimize inbound logistics, inventory, order processing, picking, packing, shipping, and returns across channels. Hopstack exposes a documented RESTful API (referenced at apidocs.hopstack.io) for programmatic access to core resources such as orders and consignments, secured with a per-user X-API-Key generated from the Hopstack Dashboard. API access is gated - a customer must contact Hopstack Support to enable API-key generation in the UI - and the full endpoint surface, base URL, and machine-readable specification are published behind that account/partner reference rather than as a fully open catalog.
finops:
- has_sources: true
  method: generated
  name: Hopstack Finops
  primary_unit: ''
  service_category: Warehouse Management and Fulfillment
  slug: hopstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hopstack.png
layout: provider
modified: '2026-10-06'
name: Hopstack
nav: Providers
network: true
overview: 'Hopstack is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Warehouse Management, WMS, Fulfillment, Logistics, and Supply Chain.


  Hopstack''s developer surface includes engineering blog, documentation, API reference, and 8 more developer resources.'
plans:
- name: Hopstack Plans Pricing
  plan_count: 1
  slug: hopstack-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Hopstack Rate Limits
  slug: hopstack-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/hopstack/hopstack-2026-07-25T221422.png
security:
- kind: domain-security
  name: Hopstack Domain Security
  slug: hopstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hopstack
tags:
- Warehouse Management
- WMS
- Fulfillment
- Logistics
- Supply Chain
- Inventory
- 3PL
- E-Commerce
website: https://www.hopstack.io/
---
