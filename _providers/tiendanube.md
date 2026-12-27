---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: partial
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Tiendanube Agentic Access
  operation_count: 38
  slug: tiendanube-agentic-access
  summary_line: 38 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Categories API from Tiendanube — 2 operation(s) for categories.
  name: Tiendanube Categories API
  slug: tiendanube-categories-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Coupons API from Tiendanube — 2 operation(s) for coupons.
  name: Tiendanube Coupons API
  slug: tiendanube-coupons-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Customers API from Tiendanube — 2 operation(s) for customers.
  name: Tiendanube Customers API
  slug: tiendanube-customers-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Fulfillment Orders API from Tiendanube — 2 operation(s) for fulfillment orders.
  name: Tiendanube Fulfillment Orders API
  slug: tiendanube-fulfillment-orders-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Orders API from Tiendanube — 4 operation(s) for orders.
  name: Tiendanube Orders API
  slug: tiendanube-orders-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Payment Providers API from Tiendanube — 1 operation(s) for payment providers.
  name: Tiendanube Payment Providers API
  slug: tiendanube-payment-providers-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Product Images API from Tiendanube — 1 operation(s) for product images.
  name: Tiendanube Product Images API
  slug: tiendanube-product-images-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Product Variants API from Tiendanube — 2 operation(s) for product variants.
  name: Tiendanube Product Variants API
  slug: tiendanube-product-variants-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Products API from Tiendanube — 2 operation(s) for products.
  name: Tiendanube Products API
  slug: tiendanube-products-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Scripts API from Tiendanube — 1 operation(s) for scripts.
  name: Tiendanube Scripts API
  slug: tiendanube-scripts-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Shipping Carriers API from Tiendanube — 1 operation(s) for shipping carriers.
  name: Tiendanube Shipping Carriers API
  slug: tiendanube-shipping-carriers-api
- baseURL: https://api.tiendanube.com/v1/{store_id}
  baseurl_source: declared
  description: The Webhooks API from Tiendanube — 2 operation(s) for webhooks.
  name: Tiendanube Webhooks API
  slug: tiendanube-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: Tiendanube / Nuvemshop Categories API
  slug: open-tiendanube-categories-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Coupons API
  slug: open-tiendanube-coupons-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Customers API
  slug: open-tiendanube-customers-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Fulfillment Orders API
  slug: open-tiendanube-fulfillment-orders-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Orders API
  slug: open-tiendanube-orders-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Payment Providers API
  slug: open-tiendanube-payment-providers-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Product Images API
  slug: open-tiendanube-product-images-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Product Variants API
  slug: open-tiendanube-product-variants-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Products API
  slug: open-tiendanube-products-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Scripts API
  slug: open-tiendanube-scripts-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Shipping Carriers API
  slug: open-tiendanube-shipping-carriers-api
- collection_type: open
  name: Tiendanube / Nuvemshop Categories Webhooks API
  slug: open-tiendanube-webhooks-api
- collection_type: open
  name: Tiendanube / Nuvemshop API
  slug: open-tiendanube
common:
- group: other
  href: https://artifacts.apis.io/tiendanube/capabilities/tiendanube-capability-edges.yml
  title: Tiendanube Business Capability Map
  type: CapabilityMap
  url: capabilities/tiendanube-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tiendanube/agentic-access/tiendanube-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiendanube-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tiendanube/security/tiendanube-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiendanube-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tiendanube/security/tiendanube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiendanube-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tiendanube/authentication/tiendanube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiendanube-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TiendaNube
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiendanube
- group: company
  title: ''
  type: Website
  url: https://www.tiendanube.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tiendanube.github.io/api-documentation/
- group: commercial
  href: https://artifacts.apis.io/tiendanube/plans/tiendanube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiendanube-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiendanube/rate-limits/tiendanube-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiendanube-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiendanube/finops/tiendanube-finops.yml
  title: ''
  type: FinOps
  url: finops/tiendanube-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tiendanube.com/blog
created: '2026-07-01'
description: Tiendanube (branded Nuvemshop in Brazil) is the leading e-commerce platform for small and medium-sized businesses across Latin America. Its REST API lets partner applications manage a merchant's store data - products, variants, categories, orders, customers, coupons, webhooks, scripts, fulfillment orders, and payment/shipping providers - using OAuth 2.0 and a per-store authentication token.
finops:
- has_sources: true
  method: generated
  name: Tiendanube Finops
  primary_unit: ''
  service_category: E-commerce Platform
  slug: tiendanube-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiendanube.png
layout: provider
modified: '2026-07-01'
name: Tiendanube
nav: Providers
network: true
overview: 'Tiendanube publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Categories API, Coupons API, Customers API, and 9 more. Tagged areas include E-Commerce, Retail, Latin America, Storefront, and Product.


  The Tiendanube catalog on APIs.io includes 1 Spectral governance ruleset.


  Tiendanube''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Tiendanube Plans Pricing
  plan_count: 5
  slug: tiendanube-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Tiendanube Rate Limits
  slug: tiendanube-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Tiendanube API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: tiendanube-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.63
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tiendanube/tiendanube-2026-09-02T163724.png
security:
- kind: authentication
  name: Tiendanube Authentication
  slug: tiendanube-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tiendanube Domain Security
  slug: tiendanube-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tiendanube Vulnerability Disclosure
  slug: tiendanube-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tiendanube
tags:
- E-Commerce
- Retail
- Latin America
- Storefront
- Product
- Order
website: https://www.tiendanube.com/
---
