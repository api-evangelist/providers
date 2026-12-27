---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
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
    pagination_ratio: na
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: FinditParts Agentic Access
  operation_count: 38
  slug: finditparts-agentic-access
  summary_line: 38 operations · 23 acting
api_count: 1
apis:
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Shipping and billing address book for a user-specific session.
  name: FinditParts Addresses API
  slug: finditparts-addresses-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: 'Draft-order (cart) lifecycle: line items, addresses, shipping method, coupon, PO number and checkout.'
  name: FinditParts Carts API
  slug: finditparts-carts-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Order listing, search and detail for a user-specific session.
  name: FinditParts Orders API
  slug: finditparts-orders-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Partner API-key surface for white-label shipping quotes and order placement.
  name: FinditParts Partners API
  slug: finditparts-partners-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Part search, part-number lookup and product/variant detail across the FinditParts catalog.
  name: FinditParts Products API
  slug: finditparts-products-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Hosted USER_SETUP and NEW_ORDER sessions returned as a finditparts.com redirect_url for iframe embedding or redirect.
  name: FinditParts Reseller Customer Sessions API
  slug: finditparts-reseller-customer-sessions-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Sub-users created on a reseller master account and addressed by customer_reference.
  name: FinditParts Reseller Customers API
  slug: finditparts-reseller-customers-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: User-specific JWT session creation, refresh, inspection and destruction.
  name: FinditParts Sessions API
  slug: finditparts-sessions-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Shipping method quoting and estimated cost for a proposed set of line items and an address.
  name: FinditParts Shipping API
  slug: finditparts-shipping-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Direct FinditParts user creation for API-key clients.
  name: FinditParts Users API
  slug: finditparts-users-api
- baseURL: https://finditparts.com/api/v1
  baseurl_source: declared
  description: Variant-level price, quantity, cutoff and core lookups.
  name: FinditParts Variants API
  slug: finditparts-variants-api
artifact_total: 61
collections:
- collection_type: open
  name: FinditParts Reseller API
  slug: open-finditparts-reseller-api
common:
- group: other
  href: https://artifacts.apis.io/finditparts/capabilities/finditparts-capability-edges.yml
  title: FinditParts Business Capability Map
  type: CapabilityMap
  url: capabilities/finditparts-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/finditparts/overlays/finditparts-reseller-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finditparts-reseller-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.finditparts.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.finditparts.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.finditparts.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.finditparts.com/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/12847304/TVReeWcY
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinditParts
- group: company
  title: ''
  type: Blog
  url: https://www.finditparts.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.finditparts.com/support
- group: operate
  title: ''
  type: Contact
  url: https://www.finditparts.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.finditparts.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.finditparts.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finditparts.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finditparts.com/privacy
- group: build
  href: https://artifacts.apis.io/finditparts/packages/finditparts-packages.yml
  title: ''
  type: Packages
  url: packages/finditparts-packages.yml
- group: agent
  href: https://artifacts.apis.io/finditparts/llms/finditparts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finditparts-llms.txt
- group: auth
  href: https://artifacts.apis.io/finditparts/authentication/finditparts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finditparts-authentication.yml
- group: design
  href: https://artifacts.apis.io/finditparts/errors/finditparts-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/finditparts-error-codes.yml
- group: design
  href: https://artifacts.apis.io/finditparts/conventions/finditparts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finditparts-conventions.yml
- group: design
  href: https://artifacts.apis.io/finditparts/conformance/finditparts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finditparts-conformance.yml
- group: design
  href: https://artifacts.apis.io/finditparts/lifecycle/finditparts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finditparts-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/finditparts/security/finditparts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finditparts-domain-security.yml
- group: design
  href: https://artifacts.apis.io/finditparts/data-model/finditparts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finditparts-data-model.yml
- group: design
  href: https://artifacts.apis.io/finditparts/components/finditparts-components.yml
  title: ''
  type: Components
  url: components/finditparts-components.yml
- group: commercial
  href: https://artifacts.apis.io/finditparts/plans/finditparts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finditparts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finditparts/rate-limits/finditparts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finditparts-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/finditparts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/finditparts/agentic-access/finditparts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finditparts-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/finditparts/mcp/finditparts-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/finditparts-mcp.yml
- group: build
  href: https://artifacts.apis.io/finditparts/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: commercial
  href: https://artifacts.apis.io/finditparts/terms/finditparts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finditparts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finditparts/privacy/finditparts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finditparts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finditparts/eligibility/finditparts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finditparts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finditparts/ai-preferences/finditparts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finditparts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finditparts/data-license/finditparts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finditparts-data-license.yml
created: '2026-08-12'
description: FinditParts is a Los Angeles-based online marketplace for heavy-duty truck, trailer, fleet and industrial replacement parts, selling OE, aftermarket and remanufactured components to owner-operators, fleet parts managers and mechanics nationwide. Its developer surface is the FinditParts Reseller API — a partner and reseller integration that lets shop-management platforms, e-commerce sites and fleet applications search the parts catalog with account-specific pricing, look parts up by part number and cross-reference, quote real-time shipping, create and link FinditParts customer accounts through hosted embeddable sessions, build carts and place orders on a linked customer's behalf, and read back order status and shipments.
examples:
- key_count: 2
  name: FinditParts Add Cart Line Item 200
  slug: finditparts-add-cart-line-item-200
- key_count: 2
  name: FinditParts Cancel Reseller Customer Session 200
  slug: finditparts-cancel-reseller-customer-session-200
- key_count: 2
  name: FinditParts Change Cart Line Items 200
  slug: finditparts-change-cart-line-items-200
- key_count: 2
  name: FinditParts Complete Cart With Corporate Billing 200
  slug: finditparts-complete-cart-with-corporate-billing-200
- key_count: 2
  name: FinditParts Complete Cart With Credit Card 200
  slug: finditparts-complete-cart-with-credit-card-200
- key_count: 2
  name: FinditParts Create Address 200
  slug: finditparts-create-address-200
- key_count: 2
  name: FinditParts Create Cart 200
  slug: finditparts-create-cart-200
- key_count: 2
  name: FinditParts Create Reseller Customer 200
  slug: finditparts-create-reseller-customer-200
- key_count: 2
  name: FinditParts Create Reseller Customer Session 200
  slug: finditparts-create-reseller-customer-session-200
- key_count: 3
  name: FinditParts Create Session 200
  slug: finditparts-create-session-200
- key_count: 3
  name: FinditParts Create User 200
  slug: finditparts-create-user-200
- key_count: 2
  name: FinditParts Delete Address 200
  slug: finditparts-delete-address-200
- key_count: 2
  name: FinditParts Destroy Sessions 200
  slug: finditparts-destroy-sessions-200
- key_count: 2
  name: FinditParts Get Cart 200
  slug: finditparts-get-cart-200
- key_count: 2
  name: FinditParts Get Cart Shipping Methods 200
  slug: finditparts-get-cart-shipping-methods-200
- key_count: 2
  name: FinditParts Get Current Session 200
  slug: finditparts-get-current-session-200
- key_count: 2
  name: FinditParts Get Order 200
  slug: finditparts-get-order-200
- key_count: 2
  name: FinditParts Get Product 200
  slug: finditparts-get-product-200
- key_count: 2
  name: FinditParts Get Products Multi 200
  slug: finditparts-get-products-multi-200
- key_count: 2
  name: FinditParts Get Reseller Customer Session 200
  slug: finditparts-get-reseller-customer-session-200
- key_count: 2
  name: FinditParts List Addresses 200
  slug: finditparts-list-addresses-200
- key_count: 3
  name: FinditParts List Orders 200
  slug: finditparts-list-orders-200
- key_count: 3
  name: FinditParts List Reseller Customers 200
  slug: finditparts-list-reseller-customers-200
- key_count: 3
  name: FinditParts Lookup Product By Part Number 200
  slug: finditparts-lookup-product-by-part-number-200
- key_count: 2
  name: FinditParts Partners Place Order 200
  slug: finditparts-partners-place-order-200
- key_count: 2
  name: FinditParts Partners Shipping Methods 200
  slug: finditparts-partners-shipping-methods-200
- key_count: 4
  name: FinditParts Product Search 200
  slug: finditparts-product-search-200
- key_count: 3
  name: FinditParts Refresh Session 200
  slug: finditparts-refresh-session-200
- key_count: 3
  name: FinditParts Search Orders 200
  slug: finditparts-search-orders-200
- key_count: 2
  name: FinditParts Select Cart Shipping Method 200
  slug: finditparts-select-cart-shipping-method-200
- key_count: 2
  name: FinditParts Set Cart Billing Address 200
  slug: finditparts-set-cart-billing-address-200
- key_count: 2
  name: FinditParts Set Cart Coupon 200
  slug: finditparts-set-cart-coupon-200
- key_count: 2
  name: FinditParts Set Cart Po Number 200
  slug: finditparts-set-cart-po-number-200
- key_count: 2
  name: FinditParts Set Cart Shipping Address 200
  slug: finditparts-set-cart-shipping-address-200
- key_count: 2
  name: FinditParts Set Default Address 200
  slug: finditparts-set-default-address-200
- key_count: 2
  name: FinditParts Shipping Methods 200
  slug: finditparts-shipping-methods-200
- key_count: 2
  name: FinditParts Update Address 200
  slug: finditparts-update-address-200
- key_count: 2
  name: FinditParts Variant Lookup 200
  slug: finditparts-variant-lookup-200
finops:
- has_sources: true
  method: derived
  name: FinditParts Finops
  primary_unit: ''
  service_category: ''
  slug: finditparts-finops
  template: true
image: https://d2jocyn8o0ggnq.cloudfront.net/logos/finditparts.png
layout: provider
modified: '2026-08-12'
name: FinditParts
nav: Providers
network: true
overview: 'FinditParts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Addresses API, Carts API, Orders API, and 8 more. Tagged areas include Company, E-Commerce, Marketplace, Automotive, and Parts.


  The FinditParts catalog on APIs.io includes 1 Spectral governance ruleset.


  FinditParts'' developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, code examples, and 29 more developer resources.'
plans:
- name: FinditParts Plans Pricing
  plan_count: 0
  slug: finditparts-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: FinditParts Rate Limits
  slug: finditparts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: FinditParts API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: finditparts-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.48
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finditparts/finditparts-2026-08-17T080926.png
security:
- kind: authentication
  name: FinditParts Authentication
  slug: finditparts-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: FinditParts Domain Security
  slug: finditparts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Build a cart and check out on FinditParts
  slug: finditparts-cart-checkout
  url: https://artifacts.apis.io/finditparts/skills/finditparts-cart-checkout.md
- name: Find a heavy-duty part on FinditParts
  slug: finditparts-find-a-part
  url: https://artifacts.apis.io/finditparts/skills/finditparts-find-a-part.md
- name: Onboard and order for a reseller customer on FinditParts
  slug: finditparts-onboard-a-reseller-customer
  url: https://artifacts.apis.io/finditparts/skills/finditparts-onboard-a-reseller-customer.md
- name: Quote shipping for a FinditParts order
  slug: finditparts-quote-shipping
  url: https://artifacts.apis.io/finditparts/skills/finditparts-quote-shipping.md
slug: finditparts
tags:
- Company
- E-Commerce
- Marketplace
- Automotive
- Parts
- Heavy Duty Trucking
- Fleet Management
- Logistics
- Commerce
- Catalog
- Order
- Shipping
website: https://www.finditparts.com/
---
