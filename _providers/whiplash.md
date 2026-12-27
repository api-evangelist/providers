---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Whiplash Agentic Access
  operation_count: 86
  slug: whiplash-agentic-access
  summary_line: 86 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Components defining quantity and relationships within product bundles — retrieve, update quantity, and destroy
  name: Whiplash Bundle Items API
  slug: whiplash-bundle-items-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Goods returning from end consumers — list, create (single/bulk), count, retrieve, update, destroy, and meta fields
  name: Whiplash Consumer Returns API
  slug: whiplash-consumer-returns-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Customer management — list, count, retrieve, update, and available actions
  name: Whiplash Customers API
  slug: whiplash-customers-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Document handling — list, create, retrieve, destroy, and actions
  name: Whiplash Documents API
  slug: whiplash-documents-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Inventory item management — list, create, count, retrieve, update, archive, bundles, actions, locations, meta fields, originators, scancodes, history, and stock by warehouse
  name: Whiplash Items API
  slug: whiplash-items-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Event tracking — list and retrieve
  name: Whiplash Notification Events API
  slug: whiplash-notification-events-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Webhook subscription management — list, create, count, retrieve, update, delete, and test
  name: Whiplash Notification Subscriptions API
  slug: whiplash-notification-subscriptions-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Order processing — full CRUD, bulk creation, actions, customs info, history, documents, items, serial numbers, shipping details, and wholesale
  name: Whiplash Orders API
  slug: whiplash-orders-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Incoming inventory shipments — list, create, bulk operations, count, retrieve, update, destroy, items, and meta fields
  name: Whiplash Shipnotices API
  slug: whiplash-shipnotices-api
- baseURL: https://api.getwhiplash.com
  baseurl_source: declared
  description: Simulation endpoints for testing order, consumer return, and shipnotice processing in sandbox environments
  name: Whiplash Simulate API
  slug: whiplash-simulate-api
artifact_total: 38
collections:
- collection_type: open
  name: Whiplash (Rydership) Bundle Items API
  slug: open-whiplash-bundle-items-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Consumer Returns API
  slug: open-whiplash-consumer-returns-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Customers API
  slug: open-whiplash-customers-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Documents API
  slug: open-whiplash-documents-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items API
  slug: open-whiplash-items-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Notification Events API
  slug: open-whiplash-notification-events-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Notification Subscriptions API
  slug: open-whiplash-notification-subscriptions-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Orders API
  slug: open-whiplash-orders-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Shipnotices API
  slug: open-whiplash-shipnotices-api
- collection_type: open
  name: Whiplash (Rydership) Bundle Items Simulate API
  slug: open-whiplash-simulate-api
common:
- group: other
  href: https://artifacts.apis.io/whiplash/capabilities/whiplash-capability-edges.yml
  title: Whiplash Business Capability Map
  type: CapabilityMap
  url: capabilities/whiplash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whiplash/agentic-access/whiplash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whiplash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whiplash/security/whiplash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whiplash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whiplash/authentication/whiplash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whiplash-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.getwhiplash.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.whiplash.com/hc/en-us/categories/13378954544411-Whiplash-Application-Developers
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/whiplashmerch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whiplash-merchandising-logistics
- group: company
  title: ''
  type: Blog
  url: https://www.getwhiplash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getwhiplash.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getwhiplash.com
- group: other
  title: ''
  type: X
  url: https://x.com/getwhiplash
- group: commercial
  href: https://artifacts.apis.io/whiplash/plans/whiplash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whiplash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whiplash/rate-limits/whiplash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whiplash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whiplash/finops/whiplash-finops.yml
  title: ''
  type: FinOps
  url: finops/whiplash-finops.yml
created: '2026-06-13'
description: Whiplash is a multichannel order fulfillment and third-party logistics (3PL) platform providing a REST API for managing orders, SKUs, inventory levels, shipments, and returns across warehouse locations. Now operating as RyderShip under Ryder System, the platform offers pre-built integrations with leading ecommerce platforms including Shopify, and supports omnichannel fulfillment for DTC, retail, and wholesale brands.
examples:
- key_count: 4
  name: Whiplash Create Order Example
  slug: whiplash-create-order-example
- key_count: 4
  name: Whiplash Create Shipnotice Example
  slug: whiplash-create-shipnotice-example
- key_count: 4
  name: Whiplash Webhook Subscription Example
  slug: whiplash-webhook-subscription-example
finops:
- has_sources: false
  method: generated
  name: Whiplash Finops
  primary_unit: ''
  service_category: ''
  slug: whiplash-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whiplash.png
json_schemas:
- name: Customer
  property_count: 15
  slug: whiplash-customer
- name: Fulfillment
  property_count: 23
  slug: whiplash-fulfillment
- name: Inventory
  property_count: 6
  slug: whiplash-inventory
- name: Order
  property_count: 31
  slug: whiplash-order
- name: Product Variant
  property_count: 24
  slug: whiplash-product-variant
- name: Product
  property_count: 16
  slug: whiplash-product
- name: Return
  property_count: 35
  slug: whiplash-return
jsonld:
- class_count: 39
  name: Whiplash Context
  property_count: 2
  slug: whiplash-context
layout: provider
modified: '2026-06-13'
name: Whiplash
nav: Providers
network: true
overview: 'Whiplash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bundle Items API, Consumer Returns API, Customers API, and 7 more. Tagged areas include Fulfillment, 3PL, Logistics, E-Commerce, and Order.


  The Whiplash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whiplash''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Whiplash Plans Pricing
  plan_count: 1
  slug: whiplash-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Whiplash Rate Limits
  slug: whiplash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whiplash — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: whiplash-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 56.5
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whiplash/whiplash-2026-08-17T130420.png
security:
- kind: authentication
  name: Whiplash Authentication
  slug: whiplash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Whiplash Domain Security
  slug: whiplash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: whiplash
tags:
- Fulfillment
- 3PL
- Logistics
- E-Commerce
- Order
- Inventory
- Shipments
- Returns
- Warehousing
website: https://www.getwhiplash.com
---
