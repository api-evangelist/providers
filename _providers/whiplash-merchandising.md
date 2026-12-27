---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Bundle Items are components that make up a bundle, defining the quantity and relationship of items within product bundles.
  name: Whiplash Merchandising Bundle Items API
  slug: whiplash-merchandising-bundle-items-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: A ConsumerReturn represents goods coming back from an end consumer. It is a special form of Shipnotice, and is processed in much the same way.
  name: Whiplash Merchandising Consumer Returns API
  slug: whiplash-merchandising-consumer-returns-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Customers are Whiplash clients, not the End Consumer. Most Whiplash resources are owned by a Customer (or belong to resources that are).
  name: Whiplash Merchandising Customers API
  slug: whiplash-merchandising-customers-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Documents are imported files and exported reports. We store a record in your account of every file you import, as well as every report you've run, so they're easy to search and access.
  name: Whiplash Merchandising Documents API
  slug: whiplash-merchandising-documents-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Items are probably the most fundamental entity in the Whiplash system. An item is simply a 'shippable unit'. So, it's not a Whiplash T-Shirt; it's a Small Whiplash T-Shirt, for instance. Most commerce
  name: Whiplash Merchandising Items API
  slug: whiplash-merchandising-items-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: The load_scacs API from Whiplash Merchandising — 2 operation(s) for load_scacs.
  name: Whiplash Merchandising Load Scacs API
  slug: whiplash-merchandising-load-scacs-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: System event definitions for notifications.
  name: Whiplash Merchandising Notification Events API
  slug: whiplash-merchandising-notification-events-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: User notification preferences and subscriptions.
  name: Whiplash Merchandising Notification Subscriptions API
  slug: whiplash-merchandising-notification-subscriptions-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Order-related documentation and paperwork.
  name: Whiplash Merchandising Order Documents API
  slug: whiplash-merchandising-order-documents-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: An OrderItem represents an Item with a quantity in an Order.
  name: Whiplash Merchandising Order Items API
  slug: whiplash-merchandising-order-items-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Order picking container management.
  name: Whiplash Merchandising Order Totes API
  slug: whiplash-merchandising-order-totes-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Orders are end consumer requests for Items. An Order is comprised of OrderItems. Orders represent outgoing stock.
  name: Whiplash Merchandising Orders API
  slug: whiplash-merchandising-orders-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Originators are e-commerce, API, or ERP representations of an Item, Order, OrderItem, ConsumerReturn, Shipnotice, or ShipnoticeItem. They contain your system's ID and, optionally, details. You can use
  name: Whiplash Merchandising Originators API
  slug: whiplash-merchandising-originators-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Shipment package details and tracking.
  name: Whiplash Merchandising Packages API
  slug: whiplash-merchandising-packages-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Project management and organization.
  name: Whiplash Merchandising Projects API
  slug: whiplash-merchandising-projects-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Barcode management and processing.
  name: Whiplash Merchandising Scancodes API
  slug: whiplash-merchandising-scancodes-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Similar to an OrderItem, ShipnoticeItem represents an Item with a quantity in a Shipnotice. quantity refers to the quantity expected to arrive, and the quantity actually received is quantity_good.
  name: Whiplash Merchandising Shipnotice Items API
  slug: whiplash-merchandising-shipnotice-items-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: A Shipnotice is the opposite of an order, and are notifications by the client of inventory that is expected to arrive at a warehouse. Shipnotices represent incoming stock.
  name: Whiplash Merchandising Shipnotices API
  slug: whiplash-merchandising-shipnotices-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: (Sandbox Only) Simulate Order and Ship Notice processing, since these are staff-only operations.
  name: Whiplash Merchandising Simulate API
  slug: whiplash-merchandising-simulate-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: Templates allow you to customize packing slips, email confirmations, order inserts, etc.
  name: Whiplash Merchandising Templates API
  slug: whiplash-merchandising-templates-api
- baseURL: https://www.getwhiplash.com/api/v2
  baseurl_source: declared
  description: The wholesale_items API from Whiplash Merchandising — 2 operation(s) for wholesale_items.
  name: Whiplash Merchandising Wholesale Items API
  slug: whiplash-merchandising-wholesale-items-api
artifact_total: 50
asyncapis:
- description: ''
  name: Whiplash Merchandising Notifications Webhooks
  slug: whiplash-merchandising-notifications-webhooks
collections:
- collection_type: open
  name: Rydership bundle_items API
  slug: open-whiplash-merchandising-bundle-items-api
- collection_type: open
  name: Rydership bundle_items consumer_returns API
  slug: open-whiplash-merchandising-consumer-returns-api
- collection_type: open
  name: Rydership bundle_items customers API
  slug: open-whiplash-merchandising-customers-api
- collection_type: open
  name: Rydership bundle_items documents API
  slug: open-whiplash-merchandising-documents-api
- collection_type: open
  name: Rydership bundle_items items API
  slug: open-whiplash-merchandising-items-api
- collection_type: open
  name: Rydership bundle_items load_scacs API
  slug: open-whiplash-merchandising-load-scacs-api
- collection_type: open
  name: Rydership bundle_items notification_events API
  slug: open-whiplash-merchandising-notification-events-api
- collection_type: open
  name: Rydership bundle_items notification_subscriptions API
  slug: open-whiplash-merchandising-notification-subscriptions-api
- collection_type: open
  name: Rydership bundle_items order_documents API
  slug: open-whiplash-merchandising-order-documents-api
- collection_type: open
  name: Rydership bundle_items order_items API
  slug: open-whiplash-merchandising-order-items-api
- collection_type: open
  name: Rydership bundle_items order_totes API
  slug: open-whiplash-merchandising-order-totes-api
- collection_type: open
  name: Rydership bundle_items orders API
  slug: open-whiplash-merchandising-orders-api
- collection_type: open
  name: Rydership bundle_items originators API
  slug: open-whiplash-merchandising-originators-api
- collection_type: open
  name: Rydership bundle_items packages API
  slug: open-whiplash-merchandising-packages-api
- collection_type: open
  name: Rydership bundle_items projects API
  slug: open-whiplash-merchandising-projects-api
- collection_type: open
  name: Rydership bundle_items scancodes API
  slug: open-whiplash-merchandising-scancodes-api
- collection_type: open
  name: Rydership bundle_items shipnotice_items API
  slug: open-whiplash-merchandising-shipnotice-items-api
- collection_type: open
  name: Rydership bundle_items shipnotices API
  slug: open-whiplash-merchandising-shipnotices-api
- collection_type: open
  name: Rydership bundle_items simulate API
  slug: open-whiplash-merchandising-simulate-api
- collection_type: open
  name: Rydership bundle_items templates API
  slug: open-whiplash-merchandising-templates-api
- collection_type: open
  name: Rydership bundle_items wholesale_items API
  slug: open-whiplash-merchandising-wholesale-items-api
common:
- group: other
  title: Ryder System
  type: ParentCompany
  url: https://apis.io/providers/ryder-system/
- group: other
  href: https://artifacts.apis.io/whiplash-merchandising/capabilities/whiplash-merchandising-capability-edges.yml
  title: Whiplash Merchandising Business Capability Map
  type: CapabilityMap
  url: capabilities/whiplash-merchandising-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/whiplash-merchandising/security/whiplash-merchandising-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whiplash-merchandising-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whiplash.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getwhiplash.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getwhiplash.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getwhiplash.com
- group: operate
  title: ''
  type: Support
  url: https://help.whiplash.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getwhiplash.com
- group: start
  title: ''
  type: Login
  url: https://www.getwhiplash.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://whiplash.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ryder.com/en-us/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whiplashmerch
- group: auth
  href: https://artifacts.apis.io/whiplash-merchandising/authentication/whiplash-merchandising-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whiplash-merchandising-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whiplash-merchandising/well-known/whiplash-merchandising-oauth-authorization-server.json
  title: ''
  type: OAuthAuthorizationServer
  url: well-known/whiplash-merchandising-oauth-authorization-server.json
- group: agent
  href: https://artifacts.apis.io/whiplash-merchandising/well-known/whiplash-merchandising-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whiplash-merchandising-well-known.yml
- group: build
  href: https://artifacts.apis.io/whiplash-merchandising/packages/whiplash-merchandising-packages.yml
  title: ''
  type: Packages
  url: packages/whiplash-merchandising-packages.yml
- group: build
  href: https://artifacts.apis.io/whiplash-merchandising/packages/whiplash-merchandising-packages.yml
  title: ''
  type: SDKs
  url: packages/whiplash-merchandising-packages.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/components/whiplash-merchandising-components.yml
  title: ''
  type: Components
  url: components/whiplash-merchandising-components.yml
- group: agent
  href: https://artifacts.apis.io/whiplash-merchandising/mcp/whiplash-merchandising-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/whiplash-merchandising-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whiplash-merchandising/llms/whiplash-merchandising-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whiplash-merchandising-llms.txt
- group: other
  href: https://artifacts.apis.io/whiplash-merchandising/overlays/whiplash-merchandising-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whiplash-merchandising-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/conformance/whiplash-merchandising-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whiplash-merchandising-conformance.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/errors/whiplash-merchandising-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whiplash-merchandising-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/lifecycle/whiplash-merchandising-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whiplash-merchandising-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/conventions/whiplash-merchandising-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whiplash-merchandising-conventions.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/data-model/whiplash-merchandising-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whiplash-merchandising-data-model.yml
- group: design
  href: https://artifacts.apis.io/whiplash-merchandising/asyncapi/whiplash-merchandising-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whiplash-merchandising-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/whiplash-merchandising/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Whiplash (now Ryder E-commerce by Whiplash) is an order-fulfillment and third-party logistics (3PL) platform for direct-to-consumer and ecommerce brands. It runs a network of fulfillment centers offering pick-pack-ship, warehousing, inventory management, kitting, omnichannel order routing, and returns processing. The company exposes the Rydership V2 REST API (formerly the Whiplash API) so merchants and platforms can programmatically manage items, orders, order items, shipments (ship notices), consumer returns, customers, documents, and webhook notification subscriptions across the fulfillment lifecycle. Whiplash was founded in 2011, backed by 500 Global, and acquired by Ryder System in 2021.
image: https://wl-s3-assets.s3.amazonaws.com/rydership/RyderShip-horizontal-safe-padding.svg
layout: provider
modified: '2026-07-21'
name: Whiplash Merchandising
nav: Providers
network: true
overview: 'Whiplash Merchandising publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Bundle Items API, Consumer Returns API, Customers API, and 18 more. Tagged areas include Company, Fulfillment, Logistics, E-Commerce, and Shipping.


  The Whiplash Merchandising catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Whiplash Merchandising''s developer surface includes documentation, API reference, support, pricing, authentication, and 24 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Whiplash Merchandising API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 7
  slug: whiplash-merchandising-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 40.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whiplash-merchandising/whiplash-merchandising-2026-08-17T082956.png
security:
- kind: authentication
  name: Whiplash Merchandising Authentication
  slug: whiplash-merchandising-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Whiplash Merchandising Domain Security
  slug: whiplash-merchandising-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: Create and fulfill an order
  slug: whiplash-merchandising-create-and-fulfill-order
  url: https://artifacts.apis.io/whiplash-merchandising/skills/whiplash-merchandising-create-and-fulfill-order.md
- name: Manage inventory and inbound shipments
  slug: whiplash-merchandising-manage-inventory
  url: https://artifacts.apis.io/whiplash-merchandising/skills/whiplash-merchandising-manage-inventory.md
- name: Process a consumer return
  slug: whiplash-merchandising-process-consumer-return
  url: https://artifacts.apis.io/whiplash-merchandising/skills/whiplash-merchandising-process-consumer-return.md
- name: Subscribe to fulfillment webhooks
  slug: whiplash-merchandising-subscribe-webhooks
  url: https://artifacts.apis.io/whiplash-merchandising/skills/whiplash-merchandising-subscribe-webhooks.md
slug: whiplash-merchandising
tags:
- Company
- Fulfillment
- Logistics
- E-Commerce
- Shipping
- Warehousing
- Inventory
- 3PL
- Order Management
- Returns
- Supply Chain
website: https://whiplash.com
---
