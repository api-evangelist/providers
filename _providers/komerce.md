---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Komerce Agentic Access
  operation_count: 25
  slug: komerce-agentic-access
  summary_line: 25 operations · 9 acting
api_count: 4
apis:
- baseURL: https://rajaongkir.komerce.id/api/v1
  baseurl_source: declared
  description: Shipping cost calculation
  name: Komerce Cost API
  phrasing_intents:
  - id: calculateDomesticCost
    intent: Estimate domestic shipping cost
    question: How much will it cost to ship a package from one Indonesian city to another?
  - id: calculateInternationalCost
    intent: Estimate international shipping cost
    question: What does it cost to ship a package from Indonesia to a country overseas?
  - id: calculateDistrictDomesticCost
    intent: Estimate shipping cost by district
    question: Can I calculate domestic shipping cost using subdistrict IDs?
  - id: calculateDeliveryPrice
    intent: Get grouped shipping cost estimates
    question: What are the regular, cargo and instant courier costs for a package?
  phrasing_ops: 4
  slug: komerce-cost-api
- baseURL: https://rajaongkir.komerce.id/api/v1
  baseurl_source: declared
  description: Destination and administrative-region lookup
  name: Komerce Destinations API
  phrasing_intents:
  - id: searchDomesticDestination
    intent: Find Indonesian delivery destinations
    question: How do I find the destination ID for a city or zip code in Indonesia?
  - id: searchInternationalDestination
    intent: Find a destination worldwide
    question: How do I get the destination ID for a city outside Indonesia?
  - id: listProvinces
    intent: List Indonesian provinces
    question: What provinces are available for shipping in Indonesia?
  - id: listCities
    intent: List cities in a province
    question: Which cities are in a given Indonesian province?
  - id: listDistricts
    intent: List districts in a city
    question: Which districts are in a particular Indonesian city?
  - id: listSubdistricts
    intent: List subdistricts in a district
    question: Which subdistricts are in a given district?
  - id: searchDeliveryDestination
    intent: Find a destination region ID for shipping
    question: How do I get the region ID for a city, district or postal code?
  phrasing_ops: 7
  slug: komerce-destinations-api
- baseURL: https://api.collaborator.komerce.id
  baseurl_source: contract
  description: The Orders API from Komerce — 4 operation(s) for orders.
  name: Komerce Orders API
  phrasing_intents:
  - id: storeOrder
    intent: Create a delivery order
    question: How do I create a delivery order for a customer?
  - id: cancelOrder
    intent: Cancel a delivery order
    question: How do I cancel a delivery order?
  - id: getOrderDetail
    intent: Get a delivery order's details
    question: What are the details of a delivery order?
  - id: printOrderLabel
    intent: Print a delivery order label
    question: How do I print a label for a delivery order?
  phrasing_ops: 4
  slug: komerce-orders-api
- baseURL: https://api.collaborator.komerce.id/user
  baseurl_source: contract
  description: The Payments API from Komerce — 4 operation(s) for payments.
  name: Komerce Payments API
  phrasing_intents:
  - id: getPaymentMethods
    intent: List available payment methods
    question: Which banks and QRIS channels can I accept payments through?
  - id: createPayment
    intent: Create a payment transaction
    question: How do I create a Virtual Account or QRIS payment for a customer?
  - id: getPaymentStatus
    intent: Check a payment's status
    question: Has the customer paid for a payment ID yet?
  - id: cancelPayment
    intent: Cancel a Virtual Account payment
    question: How do I cancel a Virtual Account payment that hasn't been paid?
  phrasing_ops: 4
  slug: komerce-payments-api
- baseURL: https://api.collaborator.komerce.id
  baseurl_source: contract
  description: The Pickup API from Komerce — 1 operation(s) for pickup.
  name: Komerce Pickup API
  phrasing_intents:
  - id: requestPickup
    intent: Request a pickup for an order
    question: How do I schedule a pickup for an order?
  phrasing_ops: 1
  slug: komerce-pickup-api
- baseURL: https://api.collaborator.komerce.id/user
  baseurl_source: contract
  description: The QRIS API from Komerce — 3 operation(s) for qris.
  name: Komerce QRIS API
  phrasing_intents:
  - id: uploadQris
    intent: Upload a static QRIS image
    question: How do I upload my merchant QRIS image so it can be used for dynamic codes?
  - id: generateQris
    intent: Generate a dynamic QRIS for a payment
    question: How do I generate a dynamic QRIS code for a specific amount?
  - id: getQrisPaymentStatus
    intent: Check a dynamic QRIS payment
    question: Has the payment scanned from my dynamic QRIS been received?
  phrasing_ops: 3
  slug: komerce-qris-api
- baseURL: https://rajaongkir.komerce.id/api/v1
  baseurl_source: declared
  description: Airway bill tracking
  name: Komerce Tracking API
  phrasing_intents:
  - id: trackWaybill
    intent: Track an airway bill
    question: Where is my airway bill right now?
  - id: getAirwayBillHistory
    intent: Get airway bill history
    question: What has happened to an airway bill over time?
  phrasing_ops: 2
  slug: komerce-tracking-api
artifact_total: 34
asyncapis:
- description: ''
  name: Komerce Webhooks
  slug: komerce-webhooks
collections:
- collection_type: postman
  name: Komerce Payment Service Cost API
  slug: postman-komerce-cost-api
- collection_type: postman
  name: Komerce Payment Service Cost Destinations API
  slug: postman-komerce-destinations-api
- collection_type: postman
  name: Komerce Payment Service Cost Orders API
  slug: postman-komerce-orders-api
- collection_type: postman
  name: Komerce Payment Service Cost Payments API
  slug: postman-komerce-payments-api
- collection_type: postman
  name: Komerce Payment Service Cost Pickup API
  slug: postman-komerce-pickup-api
- collection_type: postman
  name: Komerce Payment Service Cost QRIS API
  slug: postman-komerce-qris-api
- collection_type: postman
  name: Komerce Payment Service Cost Tracking API
  slug: postman-komerce-tracking-api
- collection_type: open
  name: Komerce Payment Service Cost API
  slug: open-komerce-cost-api
- collection_type: open
  name: Komerce Payment Service Cost Destinations API
  slug: open-komerce-destinations-api
- collection_type: open
  name: Komerce Payment Service Cost Orders API
  slug: open-komerce-orders-api
- collection_type: open
  name: Komerce Payment Service Cost Payments API
  slug: open-komerce-payments-api
- collection_type: open
  name: Komerce Payment Service Cost Pickup API
  slug: open-komerce-pickup-api
- collection_type: open
  name: Komerce Payment Service Cost QRIS API
  slug: open-komerce-qris-api
- collection_type: open
  name: Komerce Payment Service Cost Tracking API
  slug: open-komerce-tracking-api
common:
- group: company
  title: ''
  type: Blog
  url: https://komerce.id/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://komerce.id/blog/feed/
- group: other
  href: https://artifacts.apis.io/komerce/overlays/komerce-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/komerce-payment-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/komerce/overview
- group: agent
  href: https://artifacts.apis.io/komerce/agentic-access/komerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/komerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/komerce/security/komerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://komerce.id
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rajaongkir.com
- group: docs
  title: ''
  type: Documentation
  url: https://rajaongkir.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rajaongkir.com/docs/shipping-cost/getting_started/endpoint
- group: start
  title: ''
  type: GettingStarted
  url: https://rajaongkir.com/docs/introduction/register
- group: start
  title: ''
  type: SignUp
  url: https://collaborator.komerce.id/registration
- group: start
  title: ''
  type: Login
  url: https://collaborator.komerce.id/login
- group: commercial
  title: ''
  type: Pricing
  url: https://rajaongkir.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@rajaongkir.com
- group: company
  title: ''
  type: Blog
  url: https://komerce.id/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://komerce.id/syarat-ketentuan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://komerce.id/kebijakan-privasi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rajaongkir.com
- group: build
  title: ''
  type: Postman
  url: https://rajaongkir.com/docs/shipping-cost/getting_started/postman_collection
- group: auth
  href: https://artifacts.apis.io/komerce/authentication/komerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/komerce-authentication.yml
- group: design
  href: https://artifacts.apis.io/komerce/conventions/komerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/komerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/komerce/errors/komerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/komerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/komerce/errors/komerce-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/komerce-error-codes.yml
- group: design
  href: https://artifacts.apis.io/komerce/lifecycle/komerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/komerce-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/komerce/sandbox/komerce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/komerce-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/komerce/rate-limits/komerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/komerce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/komerce/plans/komerce-plans.yml
  title: ''
  type: Plans
  url: plans/komerce-plans.yml
- group: design
  href: https://artifacts.apis.io/komerce/asyncapi/komerce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/komerce-webhooks.yml
- group: build
  href: https://artifacts.apis.io/komerce/packages/komerce-packages.yml
  title: ''
  type: Packages
  url: packages/komerce-packages.yml
- group: design
  href: https://artifacts.apis.io/komerce/components/komerce-components.yml
  title: ''
  type: Components
  url: components/komerce-components.yml
- group: design
  href: https://artifacts.apis.io/komerce/vocabulary/komerce-couriers.yml
  title: ''
  type: Vocabulary
  url: vocabulary/komerce-couriers.yml
- group: design
  href: https://artifacts.apis.io/komerce/data-model/komerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/komerce-data-model.yml
- group: design
  href: https://artifacts.apis.io/komerce/conformance/komerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/komerce-conformance.yml
- group: build
  href: https://artifacts.apis.io/komerce/examples/komerce-examples.yml
  title: ''
  type: Examples
  url: examples/komerce-examples.yml
- group: agent
  href: https://artifacts.apis.io/komerce/mcp/komerce-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/komerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/komerce/llms/komerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/komerce-llms.txt
- group: agent
  href: https://artifacts.apis.io/komerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/komerce/terms/komerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/komerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/komerce/privacy/komerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/komerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/komerce/eligibility/komerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/komerce-eligibility.yml
created: '2026-07-17'
description: 'Komerce is an Indonesian end-to-end e-commerce enabler serving more than 50,000 online sellers and SMEs with an integrated suite covering fulfilment, logistics, marketplace operations, CRM, advertising and payments — Komship, Kompack, Komplace, Komchat, Komcards, Komtim, Komads and Komclass. Its developer surface is published under the RajaOngkir brand and exposes four APIs: Shipping Cost (Cek Ongkir) for domestic and international rate lookup and airway-bill tracking across 17 Indonesian couriers, Shipping Delivery (Komship) for creating orders, requesting pickup, printing labels and tracking shipments, Payment Service for Virtual Account and QRIS transactions with signed callbacks, and QRISLY for turning a static QRIS into dynamic per-transaction QRIS codes. All four authenticate with a per-product header API key issued from the Collaborator dashboard, and the delivery, payment and QRIS products run a full isolated sandbox.'
finops:
- has_sources: true
  method: derived
  name: Komerce Finops
  primary_unit: transaction amount
  service_category: ''
  slug: komerce-finops
  template: false
image: https://komerce.id/img/komerce.png
layout: provider
modified: '2026-10-06'
name: Komerce
nav: Providers
network: true
overview: 'Komerce publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cost API, Destinations API, Orders API, and 4 more. Tagged areas include Company, Shipping, Logistics, E-Commerce, and Payments.


  The Komerce catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Komerce''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 34 more developer resources.'
plans:
- name: Komerce Plans
  plan_count: 4
  slug: komerce-plans
- name: Komerce Price Estimates
  plan_count: 0
  slug: komerce-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: Komerce Rate Limits
  slug: komerce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Komerce API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: komerce-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.04
  coverage:
    artifact_dirs: 41
    catalog_earned: 76.5
    catalog_earned_first_party: 29.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 33.3
    contract_quality: 23.7
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/komerce/komerce-2026-07-25T224133.png
security:
- kind: authentication
  name: Komerce Authentication
  slug: komerce-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Komerce Domain Security
  slug: komerce-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Collect a payment with the Komerce Payment Service
  slug: komerce-collect-payment
  url: https://artifacts.apis.io/komerce/skills/komerce-collect-payment.md
- name: Create a Komship delivery order and ship it
  slug: komerce-create-and-ship-order
  url: https://artifacts.apis.io/komerce/skills/komerce-create-and-ship-order.md
- name: Generate a dynamic QRIS with QRISLY
  slug: komerce-generate-dynamic-qris
  url: https://artifacts.apis.io/komerce/skills/komerce-generate-dynamic-qris.md
- name: Quote domestic shipping with RajaOngkir
  slug: komerce-quote-domestic-shipping
  url: https://artifacts.apis.io/komerce/skills/komerce-quote-domestic-shipping.md
slug: komerce
tags:
- Company
- Shipping
- Logistics
- E-Commerce
- Payments
- QRIS
- Indonesia
- Couriers
- Tracking
- Fulfillment
website: https://komerce.id
---
