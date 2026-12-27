---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: OpenCart Agentic Access
  operation_count: 16
  slug: opencart-agentic-access
  summary_line: 16 operations · 12 acting
api_count: 1
apis:
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Affiliate session management
  name: OpenCart Affiliates API
  slug: opencart-affiliates-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: API login and session token management
  name: OpenCart Authentication API
  slug: opencart-authentication-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Shopping cart product management
  name: OpenCart Cart API
  slug: opencart-cart-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Customer session and profile management
  name: OpenCart Customer API
  slug: opencart-customer-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Order creation, confirmation, and history
  name: OpenCart Orders API
  slug: opencart-orders-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Billing address management
  name: OpenCart Payment Address API
  slug: opencart-payment-address-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Available payment method retrieval and selection
  name: OpenCart Payment Methods API
  slug: opencart-payment-methods-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Shipping address management
  name: OpenCart Shipping Address API
  slug: opencart-shipping-address-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Available shipping method retrieval and selection
  name: OpenCart Shipping Methods API
  slug: opencart-shipping-methods-api
- baseURL: https://yourstore.com/api
  baseurl_source: declared
  description: Subscription order management
  name: OpenCart Subscriptions API
  slug: opencart-subscriptions-api
artifact_total: 37
collections:
- collection_type: open
  name: OpenCart REST Affiliates API
  slug: open-opencart-affiliates-api
- collection_type: open
  name: OpenCart REST Affiliates Authentication API
  slug: open-opencart-authentication-api
- collection_type: open
  name: OpenCart REST Affiliates Cart API
  slug: open-opencart-cart-api
- collection_type: open
  name: OpenCart REST Affiliates Customer API
  slug: open-opencart-customer-api
- collection_type: open
  name: OpenCart REST Affiliates Orders API
  slug: open-opencart-orders-api
- collection_type: open
  name: OpenCart REST Affiliates Payment Address API
  slug: open-opencart-payment-address-api
- collection_type: open
  name: OpenCart REST Affiliates Payment Methods API
  slug: open-opencart-payment-methods-api
- collection_type: open
  name: OpenCart REST Affiliates Shipping Address API
  slug: open-opencart-shipping-address-api
- collection_type: open
  name: OpenCart REST Affiliates Shipping Methods API
  slug: open-opencart-shipping-methods-api
- collection_type: open
  name: OpenCart REST Affiliates Subscriptions API
  slug: open-opencart-subscriptions-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opencart/opencart/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opencart/opencart/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/opencart/opencart/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/opencart/agentic-access/opencart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opencart/security/opencart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opencart/authentication/opencart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencart-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.opencart.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opencart.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/opencart
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/5224021/
- group: company
  title: ''
  type: Blog
  url: https://www.opencart.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opencart.com/index.php?route=cms/download
- group: other
  title: ''
  type: X
  url: https://twitter.com/opencart
- group: operate
  title: ''
  type: Forums
  url: https://forum.opencart.com
- group: other
  title: ''
  type: Marketplace
  url: https://www.opencart.com/index.php?route=marketplace/extension
- group: commercial
  href: https://artifacts.apis.io/opencart/plans/opencart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opencart/rate-limits/opencart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opencart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opencart/finops/opencart-finops.yml
  title: ''
  type: FinOps
  url: finops/opencart-finops.yml
created: 2026-06-13
description: OpenCart is a free, open-source eCommerce platform providing a REST API for managing products, categories, orders, customers, returns, and store configuration in self-hosted environments. Built on PHP and MySQL, OpenCart powers over 470,000 online stores worldwide and offers token-based API authentication with IP-allowlist security controls.
examples:
- key_count: 4
  name: Add Product To Cart Request
  slug: add-product-to-cart-request
- key_count: 1
  name: Add Product To Cart Response
  slug: add-product-to-cart-response
- key_count: 4
  name: Confirm Order Response
  slug: confirm-order-response
- key_count: 2
  name: Login Request
  slug: login-request
- key_count: 2
  name: Login Response
  slug: login-response
- key_count: 8
  name: Set Customer Request
  slug: set-customer-request
finops:
- has_sources: false
  method: generated
  name: OpenCart Finops
  primary_unit: ''
  service_category: ''
  slug: opencart-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opencart.png
json_schemas:
- name: Address
  property_count: 17
  slug: address
- name: CartProduct
  property_count: 10
  slug: cart-product
- name: Order
  property_count: 4
  slug: order
jsonld:
- class_count: 15
  name: Opencart Context
  property_count: 0
  slug: opencart-context
layout: provider
modified: '2026-06-13'
name: OpenCart
nav: Providers
network: true
overview: 'OpenCart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Affiliates API, Authentication API, Cart API, and 7 more. Tagged areas include E-Commerce, Shopping Cart, Open Source, Self-Hosted, and Product.


  The OpenCart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenCart''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: OpenCart Plans Pricing
  plan_count: 2
  slug: opencart-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: OpenCart Rate Limits
  slug: opencart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenCart — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: opencart-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 58.5
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opencart/opencart-2026-06-20T190918.png
security:
- kind: authentication
  name: OpenCart Authentication
  slug: opencart-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenCart Domain Security
  slug: opencart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencart
tags:
- E-Commerce
- Shopping Cart
- Open Source
- Self-Hosted
- Product
- Order
- Customers
- Categories
website: https://www.opencart.com
---
