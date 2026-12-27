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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Uber Eats Agentic Access
  operation_count: 17
  slug: uber-eats-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 2
apis:
- description: The Integration Activation API suite onboards merchant stores onto a partner's Uber Eats integration, connecting Uber store identifiers to a partner platform and enabling subsequent menu, order, and s
  name: Uber Eats Integration Activation API
  slug: integration-activation
- description: The Menu API suite lets integrations retrieve and upsert full menus for a store and update individual menu items, modifier groups, prices, suspensions, and availability windows.
  name: Uber Eats Menu API
  slug: menu-api
- description: The Order API suite handles inbound Uber Eats orders, including order accept/deny, status updates, item-level adjustments, and cancellation flows. Orders are typically delivered to integrations via we
  name: Uber Eats Order API
  slug: order-api
- description: The Delivery Partner API suite handles delivery fulfillment by Uber couriers for Uber Eats orders, including courier assignment, tracking, and status updates surfaced back to the merchant integration.
  name: Uber Eats Delivery Partner API
  slug: delivery-partner
- description: The Delivery BYOC ("Bring Your Own Courier") API suite supports merchants and marketplace partners that use their own delivery fleet, exchanging assignment, status, and proof-of-delivery information w
  name: Uber Eats Delivery BYOC API
  slug: delivery-byoc
- description: The Promotions API suite creates and manages marketing campaigns and discounts on Uber Eats stores, including campaign lifecycle, targeting, and reporting.
  name: Uber Eats Promotions API
  slug: promotions
- description: The Reporting API suite returns transactional, financial, and performance reports for Uber Eats stores, used by merchants and marketplace partners for reconciliation and analytics.
  name: Uber Eats Reporting API
  slug: reporting
- description: The Organizations API lets Uber Direct partners manage parent organizations and child accounts (e.g. multi-tenant merchants), including provisioning of API credentials and store-level access.
  name: Uber Direct Organizations API
  slug: uber-direct-organizations
- description: The Courier Pick & Pack API supports shop-and-pay style deliveries where the courier shops on behalf of the customer, including item lists, substitutions, and shopping progress events.
  name: Uber Direct Courier Pick & Pack API
  slug: uber-direct-pick-and-pack
- description: The Refund API supports refund requests on completed Uber Direct deliveries, including the corresponding webhook events that notify merchants of refund outcomes.
  name: Uber Direct Refund API
  slug: uber-direct-refund
- description: The Business Location Management API administers physical pickup locations associated with Uber Direct accounts, used for routing and dispatch.
  name: Uber Direct Business Location Management API
  slug: uber-direct-business-locations
- description: Both Uber Eats and Uber Direct send webhook events for order lifecycle, courier updates, refunds, shopping progress, and delivery status. Partners register webhook URLs in the Uber Developer Portal an
  name: Uber Eats & Direct Webhooks
  slug: webhooks
- description: Uber APIs are authenticated using OAuth 2.0. Server-to-server integrations use the client_credentials grant; user-facing integrations use the authorization_code grant with PKCE. Tokens are obtained fr
  name: Uber OAuth 2.0
  slug: oauth
- baseURL: https://api.uber.com
  baseurl_source: declared
  description: The Customers API from Uber Eats — 5 operation(s) for customers.
  name: Uber Eats Customers API
  phrasing_intents:
  - id: createQuote
    intent: Get a delivery quote between two addresses
    question: How much will it cost to deliver an order from my store to a customer's address?
  - id: createDelivery
    intent: Place a delivery between two addresses
    question: How do I place a delivery from my store to a customer's address?
  - id: listDeliveries
    intent: List a customer's deliveries
    question: Which deliveries have I placed for a customer?
  - id: getDelivery
    intent: Get a delivery's status and details
    question: What is the current status of a delivery I placed?
  - id: updateDelivery
    intent: Change a delivery's instructions or tip
    question: Can I change the delivery drop-off notes or add a new tip?
  - id: cancelDelivery
    intent: Cancel a delivery
    question: How do I cancel a delivery that is still pending or underway?
  - id: getProofOfDelivery
    intent: Get a delivery's proof of delivery
    question: Where do I get proof that a delivery was completed?
  phrasing_ops: 7
  slug: uber-eats-customers-api
- baseURL: https://api.uber.com
  baseurl_source: declared
  description: The Eats API from Uber Eats — 9 operation(s) for eats.
  name: Uber Eats API
  phrasing_intents:
  - id: getStores
    intent: List stores on the marketplace
    question: Which stores are onboarded to Uber Eats?
  - id: getStore
    intent: Get a store's details
    question: What are the details of a specific store?
  - id: setStoreStatus
    intent: Set a store's status
    question: How do I close a store temporarily?
  - id: getMenu
    intent: Get a store's menu
    question: What does a store's menu look like?
  - id: upsertMenu
    intent: Replace a store's menu
    question: How do I upload a new menu for a store?
  - id: updateMenuItem
    intent: Update a menu item
    question: How do I change a menu item's price?
  - id: getCreatedOrders
    intent: List orders created for a store
    question: Which orders has a store created for itself?
  - id: getOrder
    intent: Get an order's details
    question: What are the details of a specific order?
  phrasing_ops: 10
  slug: uber-eats-eats-api
artifact_total: 84
asyncapis:
- description: ''
  name: Uber Eats Webhooks
  slug: uber-eats-webhooks
collections:
- collection_type: open
  name: Uber Direct (DaaS) API
  slug: open-uber-direct
- collection_type: open
  name: Uber Direct (DaaS) Customers API
  slug: open-uber-eats-customers-api
- collection_type: open
  name: Uber Direct (DaaS) Customers Eats API
  slug: open-uber-eats-eats-api
- collection_type: open
  name: Uber Eats Marketplace API
  slug: open-uber-eats
common:
- group: design
  href: https://artifacts.apis.io/uber-eats/asyncapi/uber-eats-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uber-eats-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/uber-eats/changelog/uber-eats-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uber-eats-changelog.yml
- group: start
  href: https://artifacts.apis.io/uber-eats/sandbox/uber-eats-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uber-eats-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.uber.com/docs/eats/versioning
- group: design
  href: https://artifacts.apis.io/uber-eats/lifecycle/uber-eats-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uber-eats-lifecycle.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.uber.com/docs/eats/guides/getting-started
- group: design
  href: https://artifacts.apis.io/uber-eats/rules/uber-eats-rules.yml
  title: ''
  type: Spectral
  url: rules/uber-eats-rules.yml
- group: design
  href: https://artifacts.apis.io/uber-eats/rules/uber-eats-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/uber-eats-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/uber-eats/json-ld/uber-eats-uber-direct-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uber-eats-uber-direct-context.jsonld
- group: design
  href: https://artifacts.apis.io/uber-eats/json-ld/uber-eats-eats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uber-eats-eats-context.jsonld
- group: design
  href: https://artifacts.apis.io/uber-eats/json-ld/uber-eats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uber-eats-context.jsonld
- group: agent
  href: https://artifacts.apis.io/uber-eats/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uber-eats/data-model/uber-eats-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uber-eats-data-model.yml
- group: design
  href: https://artifacts.apis.io/uber-eats/conformance/uber-eats-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uber-eats-conformance.yml
- group: other
  href: https://artifacts.apis.io/uber-eats/overlays/uber-eats-customers-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uber-eats-customers-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/uber-eats/well-known/uber-eats-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uber-eats-well-known.yml
- group: other
  href: https://artifacts.apis.io/uber-eats/hosts/uber-eats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uber-eats-hosts.yml
- group: build
  href: https://artifacts.apis.io/uber-eats/integrations/uber-eats-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/uber-eats-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uber-eats/vendors/uber-eats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uber-eats-vendors.yml
- group: build
  href: https://artifacts.apis.io/uber-eats/packages/uber-eats-packages.yml
  title: ''
  type: Packages
  url: packages/uber-eats-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.ubereats.com/
- group: start
  title: ''
  type: SignUp
  url: https://merchants.ubereats.com/s/signup/
- group: other
  href: https://artifacts.apis.io/uber-eats/capabilities/uber-eats-capability-edges.yml
  title: Uber Eats Business Capability Map
  type: CapabilityMap
  url: capabilities/uber-eats-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uber-eats/agentic-access/uber-eats-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uber-eats-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uber-eats/security/uber-eats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uber-eats-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uber-eats/authentication/uber-eats-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uber-eats-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uber-eats/scopes/uber-eats-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uber-eats-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.ubereats.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uber
- group: build
  title: Uber Direct JavaScript/TypeScript SDK
  type: SDKs
  url: https://github.com/uber/uber-direct-sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.uber.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uber.com/docs
- group: docs
  title: ''
  type: UberEatsDocs
  url: https://developer.uber.com/docs/eats/introduction
- group: docs
  title: ''
  type: UberDirectDocs
  url: https://developer.uber.com/docs/deliveries/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developer.uber.com/docs/eats/guides/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://developer.uber.com/docs/eats/guides/webhooks
- group: other
  title: ''
  type: Dashboard
  url: https://developer.uber.com/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.uber.com/docs/riders/policies/legal
- group: company
  title: ''
  type: Blog
  url: https://www.uber.com/newsroom/
- group: operate
  title: ''
  type: Status
  url: https://status.uber.com/
- group: design
  href: https://artifacts.apis.io/uber-eats/rules/uber-eats-rules.yml
  title: ''
  type: SpectralRules
  url: rules/uber-eats-rules.yml
- group: design
  href: https://artifacts.apis.io/uber-eats/vocabulary/uber-eats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uber-eats-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/uber-eats/plans/uber-eats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uber-eats-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uber-eats/rate-limits/uber-eats-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-eats-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uber-eats/finops/uber-eats-finops.yml
  title: ''
  type: FinOps
  url: finops/uber-eats-finops.yml
coverage:
  checked: '2026-12-13'
  detail: GraphQL and MCP endpoints on developer.uber.com return 403, blocking access to machine-readable contracts.
  evidence:
  - status: 403
    url: https://developer.uber.com/graphql
  reason: auth-required
  state: gated
created: '2026-05-23'
description: Uber Eats exposes a family of developer APIs through the Uber Developer Portal that let restaurants, marketplace platforms, POS providers, and logistics partners integrate directly with Uber Eats and Uber Direct. The Uber Eats Marketplace APIs cover store onboarding, store status and hours, menu management, order ingestion and fulfillment, delivery fulfillment (Uber-courier and BYOC), promotions, and reporting. Uber Direct (Deliveries) exposes Uber's courier network for on-demand same-day delivery — quotes, deliveries, courier tracking, proof of delivery, refunds, pick-and-pack, and webhook notifications. All APIs are RESTful, JSON, and gated by OAuth 2.0 client credentials issued from the Uber Developer Portal.
examples:
- key_count: 4
  name: Eats Menu Example
  slug: eats-menu-example
- key_count: 5
  name: Eats Menu Item Example
  slug: eats-menu-item-example
- key_count: 9
  name: Eats Order Example
  slug: eats-order-example
- key_count: 7
  name: Eats Store Example
  slug: eats-store-example
- key_count: 3
  name: Eats Store Status Example
  slug: eats-store-status-example
- key_count: 14
  name: Uber Direct Delivery Quote Req Example
  slug: uber-direct-delivery-quote-req-example
- key_count: 10
  name: Uber Direct Delivery Quote Resp Example
  slug: uber-direct-delivery-quote-resp-example
- key_count: 18
  name: Uber Direct Delivery Req Example
  slug: uber-direct-delivery-req-example
- key_count: 19
  name: Uber Direct Delivery Resp Example
  slug: uber-direct-delivery-resp-example
- key_count: 7
  name: Uber Direct Manifest Item Example
  slug: uber-direct-manifest-item-example
- key_count: 2
  name: Uber Direct Podreq Example
  slug: uber-direct-podreq-example
- key_count: 1
  name: Uber Direct Podresp Example
  slug: uber-direct-podresp-example
- key_count: 8
  name: Uber Direct Update Delivery Req Example
  slug: uber-direct-update-delivery-req-example
finops:
- has_sources: false
  method: generated
  name: Uber Eats Finops
  primary_unit: ''
  service_category: API
  slug: uber-eats-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uber-eats.png
json_schemas:
- name: MenuItem
  property_count: 5
  slug: eats-menu-item
- name: Menu
  property_count: 4
  slug: eats-menu
- name: Order
  property_count: 9
  slug: eats-order
- name: Store
  property_count: 7
  slug: eats-store
- name: StoreStatus
  property_count: 3
  slug: eats-store-status
- name: DeliveryQuoteReq
  property_count: 14
  slug: uber-direct-delivery-quote-req
- name: DeliveryQuoteResp
  property_count: 10
  slug: uber-direct-delivery-quote-resp
- name: DeliveryReq
  property_count: 18
  slug: uber-direct-delivery-req
- name: DeliveryResp
  property_count: 19
  slug: uber-direct-delivery-resp
- name: ManifestItem
  property_count: 7
  slug: uber-direct-manifest-item
- name: PODReq
  property_count: 2
  slug: uber-direct-podreq
- name: PODResp
  property_count: 1
  slug: uber-direct-podresp
- name: UpdateDeliveryReq
  property_count: 8
  slug: uber-direct-update-delivery-req
- name: DeliveryQuoteReq
  property_count: 14
  slug: uber-eats-delivery-quote-req
- name: DeliveryQuoteResp
  property_count: 10
  slug: uber-eats-delivery-quote-resp
- name: DeliveryReq
  property_count: 18
  slug: uber-eats-delivery-req
- name: DeliveryResp
  property_count: 19
  slug: uber-eats-delivery-resp
- name: MenuItem
  property_count: 5
  slug: uber-eats-menu-item
- name: Menu
  property_count: 4
  slug: uber-eats-menu
- name: Order
  property_count: 9
  slug: uber-eats-order
- name: PODReq
  property_count: 2
  slug: uber-eats-podreq
- name: Store
  property_count: 7
  slug: uber-eats-store
- name: StoreStatus
  property_count: 3
  slug: uber-eats-store-status
- name: UpdateDeliveryReq
  property_count: 8
  slug: uber-eats-update-delivery-req
json_structures:
- name: Eats Menu Item Structure
  property_count: 5
  slug: eats-menu-item-structure
- name: Eats Menu Structure
  property_count: 4
  slug: eats-menu-structure
- name: Eats Order Structure
  property_count: 9
  slug: eats-order-structure
- name: Eats Store Status Structure
  property_count: 3
  slug: eats-store-status-structure
- name: Eats Store Structure
  property_count: 7
  slug: eats-store-structure
- name: Uber Direct Delivery Quote Req Structure
  property_count: 14
  slug: uber-direct-delivery-quote-req-structure
- name: Uber Direct Delivery Quote Resp Structure
  property_count: 10
  slug: uber-direct-delivery-quote-resp-structure
- name: Uber Direct Delivery Req Structure
  property_count: 18
  slug: uber-direct-delivery-req-structure
- name: Uber Direct Delivery Resp Structure
  property_count: 19
  slug: uber-direct-delivery-resp-structure
- name: Uber Direct Manifest Item Structure
  property_count: 7
  slug: uber-direct-manifest-item-structure
- name: Uber Direct Podreq Structure
  property_count: 2
  slug: uber-direct-podreq-structure
- name: Uber Direct Podresp Structure
  property_count: 1
  slug: uber-direct-podresp-structure
- name: Uber Direct Update Delivery Req Structure
  property_count: 8
  slug: uber-direct-update-delivery-req-structure
jsonld:
- class_count: 13
  name: Uber Eats Context
  property_count: 81
  slug: uber-eats-context
- class_count: 5
  name: Uber Eats Eats Context
  property_count: 26
  slug: uber-eats-eats-context
- class_count: 8
  name: Uber Eats Uber Direct Context
  property_count: 58
  slug: uber-eats-uber-direct-context
layout: provider
modified: '2026-09-16'
name: Uber Eats
nav: Providers
network: true
overview: 'Uber Eats publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Customers API, and 14 more. Tagged areas include Uber Eats, Uber Direct, Food Delivery, Last Mile Delivery, and Restaurant.


  The Uber Eats catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  Uber Eats'' developer surface includes changelog, sandbox, getting-started guide, support, signup flow, authentication, documentation, and 38 more developer resources.'
plans:
- name: Uber Eats Plans Pricing
  plan_count: 6
  slug: uber-eats-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Uber Eats Rate Limits
  slug: uber-eats-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Uber Eats — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: uber-eats-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 27
  extends: []
  name: Uber Eats API Rules
  rule_count: 27
  severity_counts:
    error: 7
    hint: 0
    info: 4
    warn: 16
  slug: uber-eats-rules
scopes:
- name: Uber Eats Scopes
  scope_count: 8
  slug: uber-eats-scopes
  summary_line: 8 scopes · clientCredentials
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.01
  coverage:
    artifact_dirs: 38
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 76.7
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/uber-eats/uber-eats-2026-06-20T195931.png
security:
- kind: authentication
  name: Uber Eats Authentication
  slug: uber-eats-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Uber Eats Domain Security
  slug: uber-eats-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: uber-eats-create-delivery-with-proof
  slug: uber-eats-create-delivery-with-proof
  url: https://artifacts.apis.io/uber-eats/skills/uber-eats-create-delivery-with-proof.md
- name: uber-eats-manage-store-menu
  slug: uber-eats-manage-store-menu
  url: https://artifacts.apis.io/uber-eats/skills/uber-eats-manage-store-menu.md
slug: uber-eats
tags:
- Uber Eats
- Uber Direct
- Food Delivery
- Last Mile Delivery
- Restaurant
- Menus
- Order
- Fulfillment
- Couriers
- OAuth
- Delivery
- Authentication
website: https://www.ubereats.com/
---
