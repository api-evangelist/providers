---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    openapi_examples: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: DecoNetwork Agentic Access
  operation_count: 8
  slug: deconetwork-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.deconetwork.com/api/json/manage_orders
  baseurl_source: declared
  description: The Inventory API from DecoNetwork — 2 operation(s) for inventory.
  name: DecoNetwork Inventory API
  slug: deconetwork-inventory-api
- baseURL: https://www.deconetwork.com/api/json/manage_orders
  baseurl_source: declared
  description: The Orders API from DecoNetwork — 2 operation(s) for orders.
  name: DecoNetwork Orders API
  slug: deconetwork-orders-api
- baseURL: https://www.deconetwork.com/api/json/manage_orders
  baseurl_source: declared
  description: The Products API from DecoNetwork — 2 operation(s) for products.
  name: DecoNetwork Products API
  slug: deconetwork-products-api
- baseURL: https://www.deconetwork.com/api/json/manage_orders
  baseurl_source: declared
  description: The Purchase Orders API from DecoNetwork — 2 operation(s) for purchase orders.
  name: DecoNetwork Purchase Orders API
  slug: deconetwork-purchase-orders-api
artifact_total: 15
collections:
- collection_type: open
  name: DecoNetwork JSON Inventory API
  slug: open-deconetwork-inventory-api
- collection_type: open
  name: DecoNetwork JSON Inventory Orders API
  slug: open-deconetwork-orders-api
- collection_type: open
  name: DecoNetwork JSON Inventory Products API
  slug: open-deconetwork-products-api
- collection_type: open
  name: DecoNetwork JSON Inventory Purchase Orders API
  slug: open-deconetwork-purchase-orders-api
common:
- group: other
  href: https://artifacts.apis.io/deconetwork/capabilities/deconetwork-capability-edges.yml
  title: DecoNetwork Business Capability Map
  type: CapabilityMap
  url: capabilities/deconetwork-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deconetwork/agentic-access/deconetwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deconetwork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deconetwork/security/deconetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deconetwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deconetwork/authentication/deconetwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deconetwork-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deconetwork
- group: company
  title: ''
  type: Website
  url: https://www.deconetwork.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.deconetwork.com/developer-resources/
- group: start
  title: ''
  type: SignUp
  url: https://www.deconetwork.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/deconetwork/plans/deconetwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deconetwork-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deconetwork/rate-limits/deconetwork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deconetwork-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deconetwork/finops/deconetwork-finops.yml
  title: ''
  type: FinOps
  url: finops/deconetwork-finops.yml
created: '2026-07-11'
description: DecoNetwork is web-to-print and business-management software for custom apparel decorators and print shops - screen printing, embroidery, direct-to-garment, and promotional products - combining branded online stores, quoting, order and artwork management, purchasing, inventory, and production workflow in one platform. For Enterprise subscribers DecoNetwork exposes a documented public JSON API over HTTPS to search and update orders, manage products, manage inventory, and manage purchase orders, letting shops integrate DecoNetwork with external carts, ERP/CRM systems, and custom production automation. Each request is authenticated with account username and password fields; the API is request/response REST returning JSON, and API access is included only on the Enterprise plan.
finops:
- has_sources: true
  method: generated
  name: DecoNetwork Finops
  primary_unit: ''
  service_category: Business Management Software
  slug: deconetwork-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deconetwork.png
layout: provider
modified: '2026-07-11'
name: DecoNetwork
nav: Providers
network: true
overview: 'DecoNetwork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Inventory API, Orders API, Products API, and 1 more. Tagged areas include Custom Apparel, Web-to-Print, Print Shop Management, Order, and Product.


  The DecoNetwork catalog on APIs.io includes 1 Spectral governance ruleset.


  DecoNetwork''s developer surface includes authentication, documentation, signup flow, and 8 more developer resources.'
plans:
- name: DecoNetwork Plans Pricing
  plan_count: 3
  slug: deconetwork-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: DecoNetwork Rate Limits
  slug: deconetwork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: DecoNetwork API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: deconetwork-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deconetwork/deconetwork-2026-07-25T211529.png
security:
- kind: authentication
  name: DecoNetwork Authentication
  slug: deconetwork-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DecoNetwork Domain Security
  slug: deconetwork-domain-security
  summary_line: TLSv1.3
slug: deconetwork
tags:
- Custom Apparel
- Web-to-Print
- Print Shop Management
- Order
- Product
- Inventory
- Production Workflow
- E-Commerce
website: https://www.deconetwork.com
---
