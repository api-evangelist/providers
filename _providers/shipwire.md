---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 9
apis:
- description: Create new orders and update, cancel, or get information about existing outbound B2C orders. Includes shipment details such as shipping box dimensions, contents, and tracking information.
  name: Shipwire Order API
  slug: shipwire-order-api
- description: Track inventory levels and stock across Shipwire fulfillment centers in real time.
  name: Shipwire Stock API
  slug: shipwire-stock-api
- description: Manage inbound inventory arrivals and create Advanced Shipping Notices (ASNs) to suppliers to streamline warehouse receiving operations.
  name: Shipwire Receiving API
  slug: shipwire-receiving-api
- description: Generate return labels, postage, and return tracking information by notifying the Shipwire Platform when an order is being returned by a customer.
  name: Shipwire Returns API
  slug: shipwire-returns-api
- description: Compare real-time shipping quotes across carriers and service levels, or by warehouse, to select the optimal carrier for each shipment.
  name: Shipwire Rate API
  slug: shipwire-rate-api
- description: Manage product catalogs, marketing inserts, and product kits within the Shipwire fulfillment platform.
  name: Shipwire Product API
  slug: shipwire-product-api
- description: Create, edit, and cancel purchase orders in the Shipwire system for B2B fulfillment workflows. POs can be approved to generate fulfillment orders.
  name: Shipwire Purchase Order API
  slug: shipwire-purchase-order-api
- description: Subscribe to real-time push notifications for various fulfillment events to trigger workflows in external systems when order, shipment, or inventory events occur.
  name: Shipwire Webhooks API
  slug: shipwire-webhooks-api
- description: Validate shipping addresses before submitting orders to reduce failed deliveries and improve fulfillment accuracy.
  name: Shipwire Address Validation API
  slug: shipwire-address-validation-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/shipwire/security/shipwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipwire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipwire.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.shipwire.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shipwire.com/developers/getting-started/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/shipwire
- group: company
  title: ''
  type: Blog
  url: https://www.shipwire.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipwire.com/support/policy-fees-minimum-balance-and-ancillary-charges/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipwire.com
- group: other
  title: ''
  type: X
  url: https://x.com/shipwire
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipwire-inc-
- group: commercial
  href: https://artifacts.apis.io/shipwire/plans/shipwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipwire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipwire/rate-limits/shipwire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipwire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipwire/finops/shipwire-finops.yml
  title: ''
  type: FinOps
  url: finops/shipwire-finops.yml
- group: build
  title: ''
  type: ClientLibraries
  url: https://www.shipwire.com/developers/client-libraries/
- group: start
  title: ''
  type: Sandbox
  url: https://api.beta.shipwire.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.shipwire.com/platform/empower-developers/
created: '2026-06-13'
description: Shipwire is a global fulfillment and third-party logistics (3PL) platform providing a REST API for managing orders, inventory, warehousing, shipments, returns, and carrier selection across a worldwide network of fulfillment centers. The platform serves eCommerce brands with nine distinct RESTful APIs covering order management, stock tracking, receiving, returns, rate shopping, product catalogs, purchase orders, webhooks, and address validation, enabling fully automated fulfillment workflows.
finops:
- has_sources: false
  method: generated
  name: Shipwire Finops
  primary_unit: ''
  service_category: ''
  slug: shipwire-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipwire.png
layout: provider
modified: '2026-06-13'
name: Shipwire
nav: Providers
network: true
overview: 'Shipwire is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fulfillment, Logistics, 3PL, E-Commerce, and Shipping.


  Shipwire''s developer surface includes documentation, getting-started guide, engineering blog, pricing, sandbox, and 11 more developer resources.'
plans:
- name: Shipwire Plans Pricing
  plan_count: 1
  slug: shipwire-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Shipwire Rate Limits
  slug: shipwire-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 18.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shipwire/shipwire-2026-06-20T193825.png
security:
- kind: domain-security
  name: Shipwire Domain Security
  slug: shipwire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shipwire
tags:
- Fulfillment
- Logistics
- 3PL
- E-Commerce
- Shipping
- Warehousing
- Inventory
- Order
- Returns
- Carrier
website: https://www.shipwire.com/
---
