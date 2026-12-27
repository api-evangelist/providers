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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: MealMe Agentic Access
  operation_count: 36
  slug: mealme-agentic-access
  summary_line: 36 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Cart creation, retrieval, and item management.
  name: MealMe Carts API
  slug: mealme-carts-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: MealMe Connect account linking and ordering.
  name: MealMe Connect Accounts API
  slug: mealme-connect-accounts-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Address geocoding and reverse geocoding.
  name: MealMe Geocoding API
  slug: mealme-geocoding-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Order creation, finalization, and history.
  name: MealMe Orders API
  slug: mealme-orders-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Payment method management and payment intents.
  name: MealMe Payments API
  slug: mealme-payments-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Store, product, and place search.
  name: MealMe Search API
  slug: mealme-search-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Store lookup, inventory, and product details.
  name: MealMe Stores API
  slug: mealme-stores-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Customer support chat.
  name: MealMe Support Chat API
  slug: mealme-support-chat-api
- baseURL: https://api.mealme.ai
  baseurl_source: declared
  description: Order tracking webhooks.
  name: MealMe Tracking API
  slug: mealme-tracking-api
artifact_total: 55
collections:
- collection_type: open
  name: MealMe Food Ordering Carts API
  slug: open-mealme-carts-api
- collection_type: open
  name: MealMe Food Ordering Carts Connect Accounts API
  slug: open-mealme-connect-accounts-api
- collection_type: open
  name: MealMe Food Ordering Carts Geocoding API
  slug: open-mealme-geocoding-api
- collection_type: open
  name: MealMe Food Ordering Carts Orders API
  slug: open-mealme-orders-api
- collection_type: open
  name: MealMe Food Ordering Carts Payments API
  slug: open-mealme-payments-api
- collection_type: open
  name: MealMe Food Ordering Carts Search API
  slug: open-mealme-search-api
- collection_type: open
  name: MealMe Food Ordering Carts Stores API
  slug: open-mealme-stores-api
- collection_type: open
  name: MealMe Food Ordering Carts Support Chat API
  slug: open-mealme-support-chat-api
- collection_type: open
  name: MealMe Food Ordering Carts Tracking API
  slug: open-mealme-tracking-api
- collection_type: open
  name: MealMe Food Ordering API
  slug: open-mealme
common:
- group: company
  title: ''
  type: Website
  url: https://www.mealme.ai/
- group: other
  href: https://artifacts.apis.io/mealme/capabilities/mealme-capability-edges.yml
  title: MealMe Business Capability Map
  type: CapabilityMap
  url: capabilities/mealme-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mealme/agentic-access/mealme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mealme-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mealme/security/mealme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mealme-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mealme/authentication/mealme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mealme-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mealme.ai/blog-feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MealMe-Ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mealme
- group: start
  title: ''
  type: Portal
  url: https://www.mealme.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mealme.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://api.mealme.ai/llms.txt
- group: design
  href: https://artifacts.apis.io/mealme/rules/mealme-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mealme-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mealme/vocabulary/mealme-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/mealme-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/mealme/json-ld/mealme-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mealme-api-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/mealme/plans/mealme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mealme-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mealme/rate-limits/mealme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mealme-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mealme/finops/mealme-finops.yml
  title: ''
  type: FinOps
  url: finops/mealme-finops.yml
created: '2025-03-01'
description: MealMe provides the largest food ordering API, enabling developers to get menus, inventory, and send orders to the point of sale at over 1 million restaurants and grocery stores for pickup or delivery. Includes a Food Search API, Menu API, and Grocery Ordering API.
examples:
- key_count: 4
  name: MealMe Api Cart Example
  slug: mealme-api-cart-example
- key_count: 5
  name: MealMe Api Cart Item Example
  slug: mealme-api-cart-item-example
- key_count: 21
  name: MealMe Api Cart Request Example
  slug: mealme-api-cart-request-example
- key_count: 4
  name: MealMe Api Order Example
  slug: mealme-api-order-example
- key_count: 29
  name: MealMe Api Order Request Example
  slug: mealme-api-order-request-example
- key_count: 3
  name: MealMe Api Payment Method Create Request Example
  slug: mealme-api-payment-method-create-request-example
- key_count: 3
  name: MealMe Api Payment Method Example
  slug: mealme-api-payment-method-example
- key_count: 6
  name: MealMe Api Product Example
  slug: mealme-api-product-example
- key_count: 10
  name: MealMe Api Store Example
  slug: mealme-api-store-example
finops:
- has_sources: false
  method: generated
  name: MealMe Finops
  primary_unit: request
  service_category: API
  slug: mealme-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mealme.png
json_schemas:
- name: CartItem
  property_count: 5
  slug: mealme-api-cart-item
- name: CartRequest
  property_count: 21
  slug: mealme-api-cart-request
- name: Cart
  property_count: 4
  slug: mealme-api-cart
- name: OrderRequest
  property_count: 29
  slug: mealme-api-order-request
- name: Order
  property_count: 4
  slug: mealme-api-order
- name: PaymentMethodCreateRequest
  property_count: 3
  slug: mealme-api-payment-method-create-request
- name: PaymentMethod
  property_count: 3
  slug: mealme-api-payment-method
- name: Product
  property_count: 6
  slug: mealme-api-product
- name: Store
  property_count: 10
  slug: mealme-api-store
json_structures:
- name: MealMe Api Cart Item Structure
  property_count: 5
  slug: mealme-api-cart-item-structure
- name: MealMe Api Cart Request Structure
  property_count: 21
  slug: mealme-api-cart-request-structure
- name: MealMe Api Cart Structure
  property_count: 4
  slug: mealme-api-cart-structure
- name: MealMe Api Order Request Structure
  property_count: 29
  slug: mealme-api-order-request-structure
- name: MealMe Api Order Structure
  property_count: 4
  slug: mealme-api-order-structure
- name: MealMe Api Payment Method Create Request Structure
  property_count: 3
  slug: mealme-api-payment-method-create-request-structure
- name: MealMe Api Payment Method Structure
  property_count: 3
  slug: mealme-api-payment-method-structure
- name: MealMe Api Product Structure
  property_count: 6
  slug: mealme-api-product-structure
- name: MealMe Api Store Structure
  property_count: 10
  slug: mealme-api-store-structure
jsonld:
- class_count: 9
  name: Mealme Api Context
  property_count: 56
  slug: mealme-api-context
layout: provider
modified: '2026-06-02'
name: MealMe
nav: Providers
network: true
overview: 'MealMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carts API, Connect Accounts API, Geocoding API, and 6 more. Tagged areas include Delivery, Food, Grocery, Ordering, and Restaurant.


  The MealMe catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  MealMe''s developer surface includes authentication, engineering blog, developer portal, documentation, and 13 more developer resources.'
plans:
- name: MealMe Plans Pricing
  plan_count: 3
  slug: mealme-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: MealMe Rate Limits
  slug: mealme-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MealMe — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mealme-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: MealMe API Rules
  rule_count: 39
  severity_counts:
    error: 7
    hint: 0
    info: 9
    warn: 23
  slug: mealme-spectral-rules
score:
  band: developing
  composite: 39.7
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
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 68.6
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/mealme/mealme-2026-06-20T185111.png
security:
- kind: authentication
  name: MealMe Authentication
  slug: mealme-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MealMe Domain Security
  slug: mealme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mealme
tags:
- Delivery
- Food
- Grocery
- Ordering
- Restaurant
website: https://www.mealme.ai/
---
