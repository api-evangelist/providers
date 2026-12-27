---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Manhattan Associates Agentic Access
  operation_count: 17
  slug: manhattan-associates-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 2
apis:
- description: Manhattan Active Platform APIs provide core platform capabilities for authentication, tenant configuration, and integration with Manhattan Active solutions. REST APIs follow OAuth client credentials f
  name: Manhattan Active Platform API
  slug: manhattan-active-platform-api
- description: Manhattan Active Supply Chain Planning APIs provide demand forecasting, inventory optimization, and replenishment planning capabilities to optimize stock levels and reduce carrying costs across supply
  name: Manhattan Active Supply Chain Planning API
  slug: manhattan-active-supply-chain-planning-api
- description: Manhattan Associates provides warehouse management (WMS) and transportation management (TMS) APIs for supply chain execution. APIs enable order management, inventory tracking, shipment planning, labor
  name: Manhattan Associates TMS/WMS API
  slug: manhattan-associates-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: ASN and receipt management
  name: manhattan-associates Inbound API
  slug: manhattan-associates-inbound-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: Real-time inventory positions and ATP
  name: manhattan-associates Inventory API
  slug: manhattan-associates-inventory-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: Order lifecycle and management
  name: manhattan-associates Orders API
  slug: manhattan-associates-orders-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: Outbound order fulfillment and shipment
  name: manhattan-associates Outbound API
  slug: manhattan-associates-outbound-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: Order promising and delivery date estimation
  name: manhattan-associates Promising API
  slug: manhattan-associates-promising-api
- baseURL: https://api.developer.manh.com
  baseurl_source: declared
  description: Return and exchange processing
  name: manhattan-associates Returns API
  slug: manhattan-associates-returns-api
artifact_total: 60
collections:
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound API
  slug: open-manhattan-associates-inbound-api
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound Inventory API
  slug: open-manhattan-associates-inventory-api
- collection_type: open
  name: Manhattan Active Omni Order Management API
  slug: open-manhattan-associates-omni
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound Orders API
  slug: open-manhattan-associates-orders-api
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound Outbound API
  slug: open-manhattan-associates-outbound-api
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound Promising API
  slug: open-manhattan-associates-promising-api
- collection_type: open
  name: Manhattan Active Omni Order Management Inbound Returns API
  slug: open-manhattan-associates-returns-api
- collection_type: open
  name: Manhattan Active Supply Chain (WMS) API
  slug: open-manhattan-associates-wms
common:
- group: commercial
  href: https://artifacts.apis.io/manhattan-associates/plans/manhattan-associates-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manhattan-associates-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/manhattan-associates/rate-limits/manhattan-associates-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manhattan-associates-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manhattan-associates/finops/manhattan-associates-finops.yml
  title: ''
  type: FinOps
  url: finops/manhattan-associates-finops.yml
- group: other
  href: https://artifacts.apis.io/manhattan-associates/capabilities/manhattan-associates-capability-edges.yml
  title: Manhattan Associates Business Capability Map
  type: CapabilityMap
  url: capabilities/manhattan-associates-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/manhattan-associates/agentic-access/manhattan-associates-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manhattan-associates-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/manhattan-associates/security/manhattan-associates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manhattan-associates-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/manhattan-associates/authentication/manhattan-associates-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manhattan-associates-authentication.yml
- group: auth
  href: https://artifacts.apis.io/manhattan-associates/scopes/manhattan-associates-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/manhattan-associates-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manhattan-associates
- group: start
  title: ''
  type: Portal
  url: https://developer.manh.com/
- group: company
  title: ''
  type: Website
  url: https://www.manh.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.manh.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.manh.com/docs/how-to/rest-api/
- group: docs
  title: ''
  type: Documentation
  url: https://api.developer.manh.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manh.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manh.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.manh.com/our-insights/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.manh.com/trust-center
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/manhattan-associates/refs/heads/main/openapi/manhattan-associates-omni-openapi.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/manhattan-associates/refs/heads/main/openapi/manhattan-associates-wms-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/manhattan-associates/refs/heads/main/json-schema/manhattan-associates-order-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/manhattan-associates/refs/heads/main/json-ld/manhattan-associates-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.manh.com/about-us/partners
- group: commercial
  href: https://artifacts.apis.io/manhattan-associates/terms/manhattan-associates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/manhattan-associates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/manhattan-associates/privacy/manhattan-associates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/manhattan-associates-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/manhattan-associates/data-license/manhattan-associates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/manhattan-associates-data-license.yml
description: Manhattan Associates is a leading provider of supply chain commerce solutions, enabling unified commerce across stores, warehouses, and inventory across the supply chain.
finops:
- has_sources: true
  method: generated
  name: Manhattan Associates Finops
  primary_unit: ''
  service_category: Supply Chain Software
  slug: manhattan-associates-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manhattan-associates.png
json_schemas:
- name: Address
  property_count: 9
  slug: manhattan-associates-address
- name: AvailabilityRequest
  property_count: 3
  slug: manhattan-associates-availabilityrequest
- name: AvailabilityResponse
  property_count: 1
  slug: manhattan-associates-availabilityresponse
- name: ErrorResponse
  property_count: 3
  slug: manhattan-associates-errorresponse
- name: Fulfillment
  property_count: 9
  slug: manhattan-associates-fulfillment
- name: InventoryPosition
  property_count: 8
  slug: manhattan-associates-inventoryposition
- name: InventoryPositionListResponse
  property_count: 2
  slug: manhattan-associates-inventorypositionlistresponse
- name: Manhattan Active Order
  property_count: 13
  slug: manhattan-associates-order
- name: OrderCreateRequest
  property_count: 8
  slug: manhattan-associates-ordercreaterequest
- name: OrderLine
  property_count: 9
  slug: manhattan-associates-orderline
- name: OrderLineRequest
  property_count: 5
  slug: manhattan-associates-orderlinerequest
- name: OrderListResponse
  property_count: 4
  slug: manhattan-associates-orderlistresponse
- name: OrderTotals
  property_count: 6
  slug: manhattan-associates-ordertotals
- name: OrderUpdateRequest
  property_count: 4
  slug: manhattan-associates-orderupdaterequest
- name: OutboundLine
  property_count: 7
  slug: manhattan-associates-outboundline
- name: OutboundOrder
  property_count: 10
  slug: manhattan-associates-outboundorder
- name: OutboundOrderCreateRequest
  property_count: 6
  slug: manhattan-associates-outboundordercreaterequest
- name: OutboundOrderListResponse
  property_count: 2
  slug: manhattan-associates-outboundorderlistresponse
- name: PromiseRequest
  property_count: 4
  slug: manhattan-associates-promiserequest
- name: PromiseResponse
  property_count: 1
  slug: manhattan-associates-promiseresponse
- name: Receipt
  property_count: 8
  slug: manhattan-associates-receipt
- name: ReceiptCreateRequest
  property_count: 5
  slug: manhattan-associates-receiptcreaterequest
- name: ReceiptLine
  property_count: 7
  slug: manhattan-associates-receiptline
- name: ReceiptLineRequest
  property_count: 4
  slug: manhattan-associates-receiptlinerequest
- name: ReceiptListResponse
  property_count: 2
  slug: manhattan-associates-receiptlistresponse
- name: Return
  property_count: 6
  slug: manhattan-associates-return
- name: ReturnRequest
  property_count: 3
  slug: manhattan-associates-returnrequest
- name: ShipAddress
  property_count: 8
  slug: manhattan-associates-shipaddress
- name: ShipmentConfirmRequest
  property_count: 5
  slug: manhattan-associates-shipmentconfirmrequest
- name: Transfer
  property_count: 7
  slug: manhattan-associates-transfer
- name: TransferRequest
  property_count: 4
  slug: manhattan-associates-transferrequest
- name: WarehouseInventoryRecord
  property_count: 11
  slug: manhattan-associates-warehouseinventoryrecord
- name: WarehouseInventoryResponse
  property_count: 2
  slug: manhattan-associates-warehouseinventoryresponse
json_structures:
- name: Manhattan Associates Structure
  property_count: 0
  slug: manhattan-associates-structure
jsonld:
- class_count: 22
  name: Manhattan Associates Context
  property_count: 13
  slug: manhattan-associates-context
layout: provider
modified: '2026-09-16'
name: Manhattan Associates
nav: Providers
network: true
overview: 'Manhattan Associates publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including manhattan-associates Inbound API, manhattan-associates Inventory API, manhattan-associates Orders API, and 6 more. Tagged areas include Logistics, Supply Chain, Platform, Software-as-a-Service, and Transportation.


  The Manhattan Associates catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Manhattan Associates'' developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: Manhattan Associates Plans Pricing
  plan_count: 2
  slug: manhattan-associates-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Manhattan Associates Rate Limits
  slug: manhattan-associates-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Manhattan Associates — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: manhattan-associates-jsonschema-spectral-rules
scopes:
- name: Manhattan Associates Scopes
  scope_count: 5
  slug: manhattan-associates-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.7
    catalog_earned_first_party: 0.0
    catalog_gap: 62.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 69.3
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/manhattan-associates/manhattan-associates-2026-06-20T184920.png
security:
- kind: authentication
  name: Manhattan Associates Authentication
  slug: manhattan-associates-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Manhattan Associates Domain Security
  slug: manhattan-associates-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: manhattan-associates
tags:
- Logistics
- Supply Chain
- Platform
- Software-as-a-Service
- Transportation
website: https://www.manh.com/
---
