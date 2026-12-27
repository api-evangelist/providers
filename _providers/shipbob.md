---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - finops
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: ShipBob Agentic Access
  operation_count: 72
  slug: shipbob-agentic-access
  summary_line: 72 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_billing API from ShipBob — 4 operation(s) for subpackage_billing.
  name: ShipBob Subpackage Billing API
  phrasing_intents:
  - id: search-transactions
    intent: Search billing transactions
    question: How do I find the fees charged on my invoices?
  - id: get-invoices
    intent: List invoices
    question: What invoices have been issued for my account?
  - id: get-transactions-by-invoice-id
    intent: List transactions on an invoice
    question: Which transactions made up a particular invoice?
  - id: get-transaction-fees
    intent: List transaction fees
    question: What fee types can be charged on my account?
  phrasing_ops: 4
  slug: shipbob-subpackage-billing-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_channels API from ShipBob — 1 operation(s) for subpackage_channels.
  name: ShipBob Subpackage Channels API
  phrasing_intents:
  - id: get-channels
    intent: List channels I can access
    question: Which channels can I see with my access token?
  phrasing_ops: 1
  slug: shipbob-subpackage-channels-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_inventory API from ShipBob — 9 operation(s) for subpackage_inventory.
  name: ShipBob Subpackage Inventory API
  phrasing_intents:
  - id: get-all-inventory-levels
    intent: Get total inventory levels across all locations
    question: What is the total on-hand quantity of each inventory item across every location?
  - id: get-inventory-levels
    intent: Get aggregated inventory levels for one item
    question: How much of a single inventory item is on hand across all locations combined?
  - id: get-inventory
    intent: Get a product's details and variants
    question: What product details and variant information are stored for an inventory item?
  - id: get-all-inventories
    intent: List all inventory items
    question: Which products are in my inventory, with their tags and attributes?
  - id: query-inventory-history-events
    intent: Query inventory movement events
    question: What inventory movements happened at a fulfillment center over a date range?
  - id: get-all-inventory-levels-grouped-by-fulfillment-center
    intent: Get inventory levels per fulfillment center
    question: How much of each product is held at every fulfillment center?
  - id: get-inventory-levels-grouped-by-fulfillment-center
    intent: See how much of an item is in each fulfillment center
    question: How do I split an inventory item's stock across fulfillment centers?
  - id: get-all-inventory-levels-grouped-by-lot
    intent: Get inventory levels per lot
    question: Which lots of a product are in stock and when do they expire?
  phrasing_ops: 9
  slug: shipbob-subpackage-inventory-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_locations API from ShipBob — 1 operation(s) for subpackage_locations.
  name: ShipBob Subpackage Locations API
  phrasing_intents:
  - id: get-locations
    intent: List fulfillment network locations
    question: Which ShipBob fulfillment centers are active and receiving inventory?
  phrasing_ops: 1
  slug: shipbob-subpackage-locations-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_orders API from ShipBob — 21 operation(s) for subpackage_orders.
  name: ShipBob Subpackage Orders API
  phrasing_intents:
  - id: create-order
    intent: Create an order
    question: How do I create a new order in ShipBob from my store?
  - id: get-orders
    intent: List orders in ShipBob
    question: How do I pull all the orders from my ShipBob account?
  - id: get-order
    intent: Get an order
    question: What is the status of a specific order?
  - id: get-shipment
    intent: Get a shipment
    question: What is the tracking status of a shipment?
  - id: get-shipment-timeline
    intent: Get a shipment's status timeline
    question: When did a shipment change status over time?
  - id: batch-cancel-shipments
    intent: Cancel several shipments at once
    question: Can I cancel multiple shipments in one request?
  - id: mark-tracking-uploaded
    intent: Mark shipments' tracking as uploaded
    question: How do I tell ShipBob tracking was synced to my system?
  - id: update-shipment-address
    intent: Update a shipment's shipping address
    question: Can I correct the shipping address on a shipment?
  phrasing_ops: 22
  slug: shipbob-subpackage-orders-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_products API from ShipBob — 11 operation(s) for subpackage_products.
  name: ShipBob Subpackage Products API
  phrasing_intents:
  - id: create-product
    intent: Create a product with variants
    question: How do I create a new product with several variants?
  - id: get-products
    intent: List products
    question: How do I find products by SKU or barcode?
  - id: get-product
    intent: Get a product and its variants
    question: How do I see every variant of one product?
  - id: update-product
    intent: Update a product
    question: How do I rename a product or change its taxonomy?
  - id: delete-product-bundle
    intent: Delete a bundle product
    question: Can I delete a bundle product by its ID?
  - id: get-product-variants
    intent: List a product's variants
    question: What variants exist for a given product?
  - id: add-product-variants
    intent: Add variants to an existing product
    question: How do I add new variants to a product that already exists in my catalog?
  - id: update-product-variants
    intent: Update a product's variants
    question: How do I change the weight or name of an existing variant?
  phrasing_ops: 16
  slug: shipbob-subpackage-products-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_receiving API from ShipBob — 8 operation(s) for subpackage_receiving.
  name: ShipBob Subpackage Receiving API
  phrasing_intents:
  - id: create-warehouse-receiving-order
    intent: Create a warehouse receiving order
    question: How do I create a receiving order for boxes arriving at a fulfillment center?
  - id: get-multiple-warehouse-receiving-orders
    intent: List warehouse receiving orders
    question: Which warehouse receiving orders are still pending or in progress?
  - id: get-warehouse-receiving-order
    intent: Get a warehouse receiving order
    question: What are the details of one receiving order?
  - id: get-fulfillment-centers
    intent: List fulfillment centers
    question: Which fulfillment centers can I receive inventory at?
  - id: get-warehouse-receiving-order-boxes
    intent: List boxes in a receiving order
    question: What boxes and inventory items are in a receiving order?
  - id: get-warehouse-receiving-order-box-labels
    intent: Download box labels for a receiving order
    question: Can I print box labels for a receiving order?
  - id: cancel-warehouse-receiving-order
    intent: Cancel a warehouse receiving order
    question: Can I cancel a receiving order that hasn't arrived yet?
  - id: set-external-sync-flag-for-wros
    intent: Set the external sync flag on receiving orders
    question: Can I mark receiving orders as external sync enabled or disabled?
  phrasing_ops: 9
  slug: shipbob-subpackage-receiving-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_returns API from ShipBob — 3 operation(s) for subpackage_returns.
  name: ShipBob Subpackage Returns API
  phrasing_intents:
  - id: create-return-order
    intent: Create a return order
    question: How do I open a return for a customer's order?
  - id: get-return-orders
    intent: List return orders
    question: Which customer returns have arrived at my fulfillment centers?
  - id: get-return-order
    intent: Get a return order
    question: What is the status and processing history of one return order?
  - id: edit-return-order
    intent: Update a return order
    question: Can I change the items or action on a return order I already created?
  - id: cancel-return-order
    intent: Cancel a return order
    question: How do I cancel a return order that hasn't arrived yet?
  phrasing_ops: 5
  slug: shipbob-subpackage-returns-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_simulations API from ShipBob — 2 operation(s) for subpackage_simulations.
  name: ShipBob Subpackage Simulations API
  phrasing_intents:
  - id: simulates-shipment
    intent: Simulate a shipment in sandbox
    question: How do I simulate a shipment in the sandbox?
  - id: get-simulation-status
    intent: Check a sandbox simulation
    question: Has my sandbox simulation finished?
  phrasing_ops: 2
  slug: shipbob-subpackage-simulations-api
- baseURL: https://api.shipbob.com
  baseurl_source: declared
  description: The subpackage_webhooks API from ShipBob — 2 operation(s) for subpackage_webhooks.
  name: ShipBob Subpackage Webhooks API
  phrasing_intents:
  - id: create-subscription
    intent: Subscribe a URL to webhook topics
    question: How do I get ShipBob events pushed to my server?
  - id: get-subscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my account?
  - id: delete-subscription
    intent: Delete a webhook subscription
    question: How do I stop ShipBob from sending webhooks to a URL?
  phrasing_ops: 3
  slug: shipbob-subpackage-webhooks-api
artifact_total: 31
asyncapis:
- description: AsyncAPI 2.6 specification modeling the ShipBob webhook event surface. ShipBob webhooks allow applications to subscribe to events that occur in a ShipBob merchant account (order shipments, returns, wa
  name: ShipBob Webhooks
  slug: shipbob-webhooks-asyncapi
collections:
- collection_type: open
  name: API Reference subpackage_billing API
  slug: open-shipbob-subpackage-billing-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_channels API
  slug: open-shipbob-subpackage-channels-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_inventory API
  slug: open-shipbob-subpackage-inventory-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_locations API
  slug: open-shipbob-subpackage-locations-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_orders API
  slug: open-shipbob-subpackage-orders-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_products API
  slug: open-shipbob-subpackage-products-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_receiving API
  slug: open-shipbob-subpackage-receiving-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_returns API
  slug: open-shipbob-subpackage-returns-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_simulations API
  slug: open-shipbob-subpackage-simulations-api
- collection_type: open
  name: API Reference subpackage_billing subpackage_webhooks API
  slug: open-shipbob-subpackage-webhooks-api
- collection_type: open
  name: API Reference
  slug: open-shipbob
common:
- group: other
  href: https://artifacts.apis.io/shipbob/capabilities/shipbob-capability-edges.yml
  title: ShipBob Business Capability Map
  type: CapabilityMap
  url: capabilities/shipbob-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipbob/agentic-access/shipbob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipbob-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shipbob/security/shipbob-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shipbob-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shipbob/security/shipbob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipbob-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shipbob/authentication/shipbob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipbob-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipbob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shipbob.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipbob.com/pricing/
- group: other
  title: ''
  type: AppStore
  url: https://www.shipbob.com/integrations/
- group: start
  title: ''
  type: SupportPortal
  url: https://support.shipbob.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShipBob
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipbob
- group: commercial
  href: https://artifacts.apis.io/shipbob/plans/shipbob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipbob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipbob/rate-limits/shipbob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipbob-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipbob/finops/shipbob-finops.yml
  title: ''
  type: FinOps
  url: finops/shipbob-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.shipbob.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.shipbob.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/shipbob/compliance/shipbob-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shipbob-compliance.yml
created: '2026-05-08'
description: ShipBob is a Chicago-based global ecommerce fulfillment network and 3PL operating 60+ fulfillment centers, providing distributed warehousing, inventory, B2B/EDI, and shipping operations for direct-to-consumer brands with a developer-friendly REST API.
finops:
- has_sources: true
  method: generated
  name: ShipBob Finops
  primary_unit: ''
  service_category: Logistics
  slug: shipbob-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipbob.png
layout: provider
mcp_servers:
- description: Remote MCP server at sandbox-api.shipbob.com over HTTP.
  name: ShipBob MCP Server
  slug: shipbob
modified: '2026-05-30'
name: ShipBob
nav: Providers
network: true
overview: 'ShipBob publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Subpackage Billing API, Subpackage Channels API, Subpackage Inventory API, and 7 more. Tagged areas include Logistics, Fulfillment, 3PL, E-Commerce, and Inventory.


  The ShipBob catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShipBob''s developer surface includes authentication, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: ShipBob Plans Pricing
  plan_count: 0
  slug: shipbob-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: ShipBob Rate Limits
  slug: shipbob-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: ShipBob — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: shipbob-asyncapi-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 11.4
    contract_quality: 58.5
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipbob/shipbob-2026-06-20T193812.png
security:
- kind: authentication
  name: ShipBob Authentication
  slug: shipbob-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ShipBob Domain Security
  slug: shipbob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ShipBob Trust Center
  slug: shipbob-trust-center
  summary_line: SOC 2, ISO 27001
slug: shipbob
tags:
- Logistics
- Fulfillment
- 3PL
- E-Commerce
- Inventory
- Warehousing
- Shipping
- Direct to Consumer
website: https://www.shipbob.com/
---
