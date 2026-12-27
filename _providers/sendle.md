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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Sendle Agentic Access
  operation_count: 17
  slug: sendle-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.sendle.com/api
  baseurl_source: declared
  description: Create, view, cancel, and return parcel orders. Supports domestic AU / US / CA orders plus international from AU and US (DAP and DDP Price Guaranteed) and from CA to US. Returns label URLs, tracking U
  name: Sendle Orders API
  phrasing_intents:
  - id: createOrder
    intent: Ship a parcel to a recipient
    question: How do I ship a package to a customer's address?
  - id: viewOrder
    intent: Check an order's status and tracking link
    question: Has my parcel been collected yet?
  - id: cancelOrder
    intent: Cancel an order before it is collected
    question: Can I cancel an order that hasn't been picked up yet?
  - id: returnOrder
    intent: Create a return label for a parcel
    question: How do I give a customer a way to return a parcel?
  - id: viewReturnOrder
    intent: View a return label for an order
    question: Where do I get the return label for a customer's parcel?
  phrasing_ops: 5
  slug: sendle-orders-api
- baseURL: https://api.sendle.com/api
  baseurl_source: declared
  description: Get one quote per shipping product for a given route. GET /products handles domestic and DAP international; POST /products adds DDP Price Guaranteed (duties + taxes included). Each quote includes plan
  name: Sendle Products & Quoting API
  phrasing_intents:
  - id: getProducts
    intent: Get shipping product quotes for a route
    question: Which Sendle shipping products are available for my route?
  - id: postProducts
    intent: Quote shipping products for a parcel
    question: How much does it cost to ship a parcel with a given sender, receiver and weight?
  - id: getQuote
    intent: Get a legacy parcel quote (deprecated)
    question: Is the old GET /quote endpoint still supported for a legacy quote?
  phrasing_ops: 3
  slug: sendle-products-api
- baseURL: https://api.sendle.com/api
  baseurl_source: declared
  description: 'Retrieve all tracking events for a parcel by Sendle reference, or subscribe a parcel to webhook tracking updates. Webhooks deliver per-event JSON payloads to the account-level callback URL configured '
  name: Sendle Tracking API
  phrasing_intents:
  - id: trackParcel
    intent: Track a parcel's delivery
    question: Where is a specific parcel on its way?
  - id: subscribeToTrackingEvents
    intent: Subscribe to tracking webhooks for a parcel
    question: How do I get webhook notifications when a parcel is scanned?
  - id: unsubscribeFromTrackingEvents
    intent: Stop webhook notifications for a parcel
    question: How do I stop the tracking webhooks for one parcel?
  phrasing_ops: 3
  slug: sendle-tracking-api
- baseURL: https://api.sendle.com/api
  baseurl_source: declared
  description: Create, list, download (PDF), and inspect USPS SCAN Form shipping manifests so a driver can pick up many US Domestic Sendle orders with a single barcode scan. Orders must be created the same day as th
  name: Sendle Shipping Manifests API
  phrasing_intents:
  - id: createShippingManifest
    intent: Create a shipping manifest
    question: How do I group several orders onto one manifest for my driver?
  - id: getShippingManifests
    intent: List shipping manifests
    question: Which shipping manifests have I created for my drivers?
  - id: downloadShippingManifest
    intent: Download a shipping manifest as PDF
    question: Can I print the barcode manifest for my driver?
  - id: getShippingManifestOrders
    intent: List orders on a manifest
    question: Which orders are on a particular manifest?
  - id: getShippingManifestStatus
    intent: Get a manifest's status
    question: Is my manifest ready to send to the driver?
  phrasing_ops: 5
  slug: sendle-manifests-api
- baseURL: https://api.sendle.com/api
  baseurl_source: declared
  description: Connectivity and credential testing
  name: Sendle Utility API
  phrasing_intents:
  - id: ping
    intent: Test API credentials and idempotency keys
    question: Does my API key work when I call a simple endpoint?
  phrasing_ops: 1
  slug: sendle-utility-api
artifact_total: 38
asyncapis:
- description: Sendle pushes parcel tracking events to a callback URL configured in the account Settings -> API page. Subscriptions are created per parcel via the Tracking API. Sendle expects 2xx responses; failed d
  name: Sendle Tracking Webhooks
  slug: sendle-tracking-asyncapi
collections:
- collection_type: postman
  name: Sendle Shipping Manifests API
  slug: postman-sendle-manifests-api
- collection_type: postman
  name: Sendle Shipping Manifests Orders API
  slug: postman-sendle-orders-api
- collection_type: postman
  name: Sendle Shipping Manifests Products API
  slug: postman-sendle-products-api
- collection_type: postman
  name: Sendle Shipping Manifests Tracking API
  slug: postman-sendle-tracking-api
- collection_type: postman
  name: Sendle Shipping Manifests Utility API
  slug: postman-sendle-utility-api
- collection_type: open
  name: Sendle Shipping Manifests API
  slug: open-sendle-manifests-api
- collection_type: open
  name: Sendle Shipping Manifests Orders API
  slug: open-sendle-orders-api
- collection_type: open
  name: Sendle Ping API
  slug: open-sendle-ping-api
- collection_type: open
  name: Sendle Shipping Manifests Products API
  slug: open-sendle-products-api
- collection_type: open
  name: Sendle Shipping Manifests Tracking API
  slug: open-sendle-tracking-api
- collection_type: open
  name: Sendle Shipping Manifests Utility API
  slug: open-sendle-utility-api
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sendle.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendle.com/privacy
- group: start
  title: ''
  type: Login
  url: https://order.sendle.com/auth/login
- group: design
  href: https://artifacts.apis.io/sendle/rules/sendle-rules.yml
  title: ''
  type: Spectral
  url: rules/sendle-rules.yml
- group: design
  href: https://artifacts.apis.io/sendle/rules/sendle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sendle-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sendle/rules/sendle-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sendle-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/sendle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/sendle/sandbox/sendle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendle-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendle.com
- group: other
  href: https://artifacts.apis.io/sendle/hosts/sendle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendle-hosts.yml
- group: build
  href: https://artifacts.apis.io/sendle/integrations/sendle-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sendle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sendle/vendors/sendle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendle-vendors.yml
- group: other
  href: https://artifacts.apis.io/sendle/capabilities/sendle-capability-edges.yml
  title: Sendle Business Capability Map
  type: CapabilityMap
  url: capabilities/sendle-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sendle/overview
- group: agent
  href: https://artifacts.apis.io/sendle/agentic-access/sendle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sendle/security/sendle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sendle/authentication/sendle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendle-authentication.yml
- group: company
  title: Sendle
  type: Website
  url: https://www.sendle.com
- group: build
  title: Sendle on GitHub
  type: GitHub
  url: https://github.com/sendle
- group: company
  title: Sendle on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/sendle
- group: commercial
  href: https://artifacts.apis.io/sendle/plans/sendle-plans-pricing.yml
  title: Sendle Plans
  type: Plans
  url: plans/sendle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendle/rate-limits/sendle-rate-limits.yml
  title: Sendle Rate Limits
  type: RateLimits
  url: rate-limits/sendle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendle/finops/sendle-finops.yml
  title: Sendle FinOps Mapping
  type: FinOps
  url: finops/sendle-finops.yml
- group: design
  href: https://artifacts.apis.io/sendle/vocabulary/sendle-vocabulary.yml
  title: Sendle Vocabulary
  type: Vocabulary
  url: vocabulary/sendle-vocabulary.yml
- group: operate
  title: Sendle API Support
  type: Support
  url: mailto:api@sendle.com
- group: build
  href: https://artifacts.apis.io/sendle/packages/sendle-packages.yml
  title: Sendle Client Libraries (community)
  type: Packages
  url: packages/sendle-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendle/llms/sendle-llms.txt
  title: Sendle llms.txt
  type: LLMsTxt
  url: llms/sendle-llms.txt
- group: design
  href: https://artifacts.apis.io/sendle/conventions/sendle-conventions.yml
  title: Sendle API Conventions
  type: Conventions
  url: conventions/sendle-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendle/conventions/sendle-conventions.yml
  title: Sendle Idempotency (Idempotency-Key on order creation)
  type: Idempotency
  url: conventions/sendle-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendle/data-model/sendle-data-model.yml
  title: Sendle Data Model
  type: DataModel
  url: data-model/sendle-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendle/errors/sendle-problem-types.yml
  title: Sendle Error Catalog
  type: ErrorCatalog
  url: errors/sendle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendle/lifecycle/sendle-lifecycle.yml
  title: Sendle API Lifecycle (retired)
  type: Lifecycle
  url: lifecycle/sendle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendle/conformance/sendle-conformance.yml
  title: Sendle Standards Conformance
  type: Conformance
  url: conformance/sendle-conformance.yml
coverage:
  checked: '2026-12-12'
  detail: Sendle's current website provides no public OpenAPI or other contract; existing specs are for the prior operator and do not belong to the relaunched company.
  evidence:
  - status: 200
    url: https://www.sendle.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Sendle is a parcel delivery service built for small businesses, best known for 100%-carbon-neutral door-to-door shipping in Australia, the United States and Canada. The original operator, Sendle Pty Ltd, ceased trading in January 2026 and entered liquidation, and its API host, developer hub, sandbox and status page were withdrawn from DNS. In July 2026 McKenna Worldwide Services, an Australian logistics company with Quantium Solutions heritage, bought the Sendle brand, domain names and trademarks from the liquidators (not the company or its debts) and relaunched it, debuting the new Sendle at Online Retailer in Sydney on 22-23 July with operations expected by September 2026; Quantium Solutions handles the deliveries behind the customer-facing brand. As of 3 October 2026 www.sendle.com answers again, but api.sendle.com and developers.sendle.com still do not resolve, so no API from the relaunched Sendle has been confirmed. The five OpenAPI definitions in this repository describe
  the original operator's API (quoting, orders, labels, tracking, USPS SCAN-Form manifests and tracking webhooks over HTTP Basic Authentication) and are kept as the record of that contract.
examples:
- key_count: 2
  name: Sendle Create Order Example
  slug: sendle-create-order-example
- key_count: 2
  name: Sendle Track Parcel Example
  slug: sendle-track-parcel-example
- key_count: 3
  name: Sendle Tracking Webhook Example
  slug: sendle-tracking-webhook-example
finops:
- has_sources: true
  method: derived
  name: Sendle Finops
  primary_unit: ''
  service_category: ''
  slug: sendle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendle.png
json_schemas:
- name: Manifest
  property_count: 7
  slug: sendle-manifest
- name: Sendle Order
  property_count: 17
  slug: sendle-order
- name: ProductQuote
  property_count: 9
  slug: sendle-product-quote
- name: ProductsRequest
  property_count: 8
  slug: sendle-products-request
- name: Sendle Tracking Event
  property_count: 13
  slug: sendle-tracking-event
jsonld:
- class_count: 5
  name: Sendle Context
  property_count: 23
  slug: sendle-context
layout: provider
modified: '2026-08-26'
name: Sendle
nav: Providers
network: true
overview: 'Sendle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Orders API, Products & Quoting API, Tracking API, and 2 more. Tagged areas include Shipping, Logistics, Last Mile Delivery, Parcel, and E-Commerce.


  The Sendle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Sendle''s developer surface includes documentation, sandbox, authentication, GitHub presence, support, and 29 more developer resources.'
plans:
- name: Sendle Plans Pricing
  plan_count: 3
  slug: sendle-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Sendle Rate Limits
  slug: sendle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Sendle — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: sendle-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sendle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sendle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sendle API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: sendle-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.0
  coverage:
    artifact_dirs: 44
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 72.0
    developer_ergonomics: 35.5
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
    - north-america
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendle/sendle-2026-06-20T193655.png
security:
- kind: authentication
  name: Sendle Authentication
  slug: sendle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sendle Domain Security
  slug: sendle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: sendle-create-and-view-order
  slug: sendle-create-and-view-order
  url: https://artifacts.apis.io/sendle/skills/sendle-create-and-view-order.md
- name: sendle-manifests-create-and-download
  slug: sendle-manifests-create-and-download
  url: https://artifacts.apis.io/sendle/skills/sendle-manifests-create-and-download.md
- name: sendle-tracking-workflow
  slug: sendle-tracking-workflow
  url: https://artifacts.apis.io/sendle/skills/sendle-tracking-workflow.md
slug: sendle
tags:
- Shipping
- Logistics
- Last Mile Delivery
- Parcel
- E-Commerce
- Carbon Neutral
- Small Business
- Australia
- United States
- Canada
website: https://www.sendle.com
---
