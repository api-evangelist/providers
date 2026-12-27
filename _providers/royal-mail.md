---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    pagination_ratio: false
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Royal Mail Agentic Access
  operation_count: 14
  slug: royal-mail-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- description: 'A fully RESTful service enabling account customers to create domestic and international shipments, produce shipping labels, print customs documents, manifest shipments, pre-allocate tracking numbers, '
  name: Royal Mail API Shipping V2 (REST)
  slug: royal-mail-api-shipping-v2-rest
- description: Allows account customers to receive track-and-trace information for mail items, including current status, delivery history, and proof of delivery for single or multiple items. Intended for server-side
  name: Royal Mail Tracking V2 (REST)
  slug: royal-mail-tracking-v2-rest
- description: A RESTful web service that enables API consumers to request a pre-allocated range of Royal Mail barcodes for offline use in shipping processes. No usage costs to customers; development costs are cover
  name: Royal Mail Barcode Allocation V1 (REST)
  slug: royal-mail-barcode-allocation-v1-rest
- description: Enables customers to benefit from Click and Collect delivery options by retrieving current lists of participating Post Offices and Royal Mail Customer Service Points where tracked and special delivery
  name: Royal Mail Local Collect V3 (REST)
  slug: royal-mail-local-collect-v3-rest
- description: Enables Royal Mail customers to obtain details of the delivery office dedicated to a provided postcode, including location name, address, available facilities, and opening hours.
  name: Royal Mail Delivery Office Finder V1 (REST)
  slug: royal-mail-delivery-office-finder-v1-rest
- baseURL: https://api.royalmail.net/shipping/v2
  baseurl_source: declared
  description: The Labels API from Royal Mail — 1 operation(s) for labels.
  name: Royal Mail Labels API
  phrasing_intents:
  - id: GetOrdersLabelAsync
    intent: Print a label for an order
    question: Can I print a Royal Mail label for an order?
  phrasing_ops: 1
  slug: royal-mail-labels-api
- baseURL: https://api.royalmail.net/shipping/v2
  baseurl_source: declared
  description: The Manifests API from Royal Mail — 3 operation(s) for manifests.
  name: Royal Mail Manifests API
  phrasing_intents:
  - id: ManifestEligibleAsync
    intent: Manifest eligible orders for Royal Mail
    question: How do I get Royal Mail manifest paperwork for my shipped orders?
  - id: RetryManifestAsync
    intent: Retry a manifest that failed
    question: My manifest failed to process, can I retry it?
  - id: GetManifestAsync
    intent: Get Royal Mail manifest paperwork
    question: Where do I download the Royal Mail manifest paperwork?
  phrasing_ops: 3
  slug: royal-mail-manifests-api
- baseURL: https://api.royalmail.net/shipping/v2
  baseurl_source: declared
  description: The Orders API from Royal Mail — 5 operation(s) for orders.
  name: Royal Mail Orders API
  phrasing_intents:
  - id: GetSpecificOrdersAsync
    intent: Retrieve specific orders
    question: How do I fetch a few orders by their identifiers?
  - id: DeleteOrdersAsync
    intent: Delete orders
    question: Can I delete orders I no longer need?
  - id: UpdateOrdersStatusAsync
    intent: Set the status of orders
    question: How do I update the status of several orders at once?
  - id: GetSpecificOrdersWithDetailsAsync
    intent: Get full details of specific orders
    question: Can I get full details of specific orders?
  - id: GetOrdersAsync
    intent: List orders
    question: Which orders have been created since a date?
  - id: CreateOrdersAsync
    intent: Create orders
    question: How do I import new orders into Royal Mail?
  - id: GetOrdersWithDetailsAsync
    intent: List orders with full details
    question: Can I get full details for all my orders?
  phrasing_ops: 7
  slug: royal-mail-orders-api
- baseURL: https://api.royalmail.net/shipping/v2
  baseurl_source: declared
  description: Reserved for OBA customers only.
  name: Royal Mail Returns API
  phrasing_intents:
  - id: getReturnsServices
    intent: List return services
    question: Which return services can I use to send back goods?
  - id: postReturns
    intent: Create a return shipment
    question: How do I create a return label for a customer's returned item?
  phrasing_ops: 2
  slug: royal-mail-returns-api
- baseURL: https://api.royalmail.net/shipping/v2
  baseurl_source: declared
  description: The Version API from Royal Mail — 1 operation(s) for version.
  name: Royal Mail Version API
  phrasing_intents:
  - id: GetVersionAsync
    intent: Get the API version
    question: Which version of the Royal Mail API is this?
  phrasing_ops: 1
  slug: royal-mail-version-api
artifact_total: 28
collections:
- collection_type: open
  name: ChannelShipper & Royal Mail Public Labels API
  slug: open-royal-mail-labels-api
- collection_type: open
  name: ChannelShipper & Royal Mail Public Labels Manifests API
  slug: open-royal-mail-manifests-api
- collection_type: open
  name: ChannelShipper & Royal Mail Public Labels Orders API
  slug: open-royal-mail-orders-api
- collection_type: open
  name: ChannelShipper & Royal Mail Public Labels Returns API
  slug: open-royal-mail-returns-api
- collection_type: open
  name: ChannelShipper & Royal Mail Public Labels Version API
  slug: open-royal-mail-version-api
common:
- group: commercial
  href: https://artifacts.apis.io/royal-mail/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://royalmail.net
- group: other
  href: https://artifacts.apis.io/royal-mail/capabilities/royal-mail-capability-edges.yml
  title: Royal Mail Business Capability Map
  type: CapabilityMap
  url: capabilities/royal-mail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/royal-mail/agentic-access/royal-mail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/royal-mail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/royal-mail/security/royal-mail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royal-mail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/royal-mail/authentication/royal-mail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/royal-mail-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.royalmail.net/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.royalmail.net/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.royalmail.net/start
- group: operate
  title: ''
  type: Support
  url: https://developer.royalmail.net/help
- group: commercial
  title: ''
  type: Plans
  url: https://developer.royalmail.net/product
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.royalmail.net/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.royalmail.net/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.royalmail.net/start
- group: operate
  title: ''
  type: Contact
  url: https://developer.royalmail.net/help
created: '2026-06-13'
description: Royal Mail provides a suite of REST APIs for businesses to integrate shipping, tracking, label generation, barcode allocation, and Click & Drop order management directly into their fulfilment systems. APIs cover domestic and international shipment creation, label printing, manifest submission, pre-allocated tracking numbers, offline barcode ranges, local collect options, and delivery office lookup.
examples:
- key_count: 4
  name: Create Order
  slug: create-order
- key_count: 4
  name: Create Return
  slug: create-return
- key_count: 5
  name: Manifest Orders
  slug: manifest-orders
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/royal-mail.png
json_schemas:
- name: CreateOrderRequest
  property_count: 19
  slug: create-order-request
- name: CreateOrdersResponse
  property_count: 4
  slug: create-order-response
jsonld:
- class_count: 25
  name: Royal Mail Context
  property_count: 12
  slug: royal-mail
layout: provider
modified: '2026-09-16'
name: Royal Mail
nav: Providers
network: true
overview: 'Royal Mail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Labels API, Manifests API, Orders API, and 7 more. Tagged areas include Shipping, Postal Services, Labels, Tracking, and Logistics.


  The Royal Mail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Royal Mail''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, and 10 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 15
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Royal Mail — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: royal-mail-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 53.5
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/royal-mail/royal-mail-2026-06-20T193236.png
security:
- kind: authentication
  name: Royal Mail Authentication
  slug: royal-mail-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Royal Mail Domain Security
  slug: royal-mail-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: royal-mail
tags:
- Shipping
- Postal Services
- Labels
- Tracking
- Logistics
- Barcodes
- Click and Drop
- United Kingdom
website: https://royalmail.net
---
