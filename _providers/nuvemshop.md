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
    error_semantics: verified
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Nuvemshop / Tiendanube Agentic Access
  operation_count: 56
  slug: nuvemshop-agentic-access
  summary_line: 56 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Hierarchical catalog categories.
  name: Nuvemshop / Tiendanube Categories API
  slug: nuvemshop-categories-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Discount coupons.
  name: Nuvemshop / Tiendanube Coupons API
  slug: nuvemshop-coupons-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Registered customer accounts.
  name: Nuvemshop / Tiendanube Customers API
  slug: nuvemshop-customers-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Customer purchases and their lifecycle.
  name: Nuvemshop / Tiendanube Orders API
  slug: nuvemshop-orders-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Images attached to a product.
  name: Nuvemshop / Tiendanube Product Images API
  slug: nuvemshop-product-images-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Option combinations (size, color, etc.) owned by a product.
  name: Nuvemshop / Tiendanube Product Variants API
  slug: nuvemshop-product-variants-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Items for sale in the store.
  name: Nuvemshop / Tiendanube Products API
  slug: nuvemshop-products-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Custom JavaScript injected into the storefront.
  name: Nuvemshop / Tiendanube Scripts API
  slug: nuvemshop-scripts-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Store settings and metadata.
  name: Nuvemshop / Tiendanube Store API
  slug: nuvemshop-store-api
- baseURL: https://api.tiendanube.com/2025-03/{store_id}
  baseurl_source: declared
  description: Event notification subscriptions.
  name: Nuvemshop / Tiendanube Webhooks API
  slug: nuvemshop-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories API
  slug: open-nuvemshop-categories-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Coupons API
  slug: open-nuvemshop-coupons-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Customers API
  slug: open-nuvemshop-customers-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Orders API
  slug: open-nuvemshop-orders-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Product Images API
  slug: open-nuvemshop-product-images-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Product Variants API
  slug: open-nuvemshop-product-variants-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Products API
  slug: open-nuvemshop-products-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Scripts API
  slug: open-nuvemshop-scripts-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Store API
  slug: open-nuvemshop-store-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin Categories Webhooks API
  slug: open-nuvemshop-webhooks-api
- collection_type: open
  name: Nuvemshop / Tiendanube Admin API
  slug: open-nuvemshop
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tiendanube.com/blog/
- group: other
  href: https://artifacts.apis.io/nuvemshop/capabilities/nuvemshop-capability-edges.yml
  title: Nuvemshop / Tiendanube Business Capability Map
  type: CapabilityMap
  url: capabilities/nuvemshop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuvemshop/agentic-access/nuvemshop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuvemshop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuvemshop/security/nuvemshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuvemshop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuvemshop/authentication/nuvemshop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuvemshop-authentication.yml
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
  url: https://www.tiendanube.com
- group: docs
  title: ''
  type: Documentation
  url: https://tiendanube.github.io/api-documentation/
- group: commercial
  href: https://artifacts.apis.io/nuvemshop/plans/nuvemshop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuvemshop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuvemshop/rate-limits/nuvemshop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuvemshop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuvemshop/finops/nuvemshop-finops.yml
  title: ''
  type: FinOps
  url: finops/nuvemshop-finops.yml
created: '2026-07-12'
description: Nuvemshop (Tiendanube in Spanish-speaking markets) is the leading Latin American e-commerce platform, powering online stores for merchants across Brazil, Argentina, Mexico, Chile, and Colombia. Its public REST Admin API lets apps and integrations manage products, variants, images, categories, orders, customers, coupons, scripts, webhooks, and store settings on a per-store basis. Apps authenticate with OAuth 2 (authorization code grant) and pass a non-expiring access token in a non-standard `Authentication` header (lowercase bearer prefix) along with a required `User-Agent`. The API is store-scoped - every path is prefixed with the store id - and is rate limited with a per-store leaky bucket.
finops:
- has_sources: true
  method: generated
  name: Nuvemshop / Tiendanube Finops
  primary_unit: ''
  service_category: E-commerce Platform (SaaS)
  slug: nuvemshop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuvemshop.png
layout: provider
modified: '2026-10-06'
name: Nuvemshop / Tiendanube
nav: Providers
network: true
overview: 'Nuvemshop / Tiendanube publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Categories API, Coupons API, Customers API, and 7 more. Tagged areas include E-Commerce, Online Store, Latin America, Brazil, and Argentina.


  The Nuvemshop / Tiendanube catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuvemshop / Tiendanube''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Nuvemshop / Tiendanube Plans Pricing
  plan_count: 6
  slug: nuvemshop-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Nuvemshop / Tiendanube Rate Limits
  slug: nuvemshop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Nuvemshop / Tiendanube API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 3
  slug: nuvemshop-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuvemshop/nuvemshop-2026-08-07T185802.png
security:
- kind: authentication
  name: Nuvemshop / Tiendanube Authentication
  slug: nuvemshop-authentication
  summary_line: apiKey/oauth2 · 1 scheme
- kind: domain-security
  name: Nuvemshop / Tiendanube Domain Security
  slug: nuvemshop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nuvemshop
tags:
- E-Commerce
- Online Store
- Latin America
- Brazil
- Argentina
- Storefront
- Product
- Order
- Merchants
- Webhook
- Software-as-a-Service
website: https://www.tiendanube.com
---
