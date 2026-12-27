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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Gooten Agentic Access
  operation_count: 17
  slug: gooten-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.print.io/api/v/5/source/api
  baseurl_source: declared
  description: Submit, retrieve, search, and update manufacturing orders.
  name: Gooten Orders API
  slug: gooten-orders-api
- baseURL: https://api.print.io/api/v/5/source/api
  baseurl_source: declared
  description: Product templates and print-ready product (PRP) management.
  name: Gooten Print Assets API
  slug: gooten-print-assets-api
- baseURL: https://api.print.io/api/v/5/source/api
  baseurl_source: declared
  description: Catalog products, per-region SKUs, supported countries and currencies.
  name: Gooten Products API
  slug: gooten-products-api
- baseURL: https://api.print.io/api/v/5/source/api
  baseurl_source: declared
  description: Shipping option lookup and order price estimates for a cart.
  name: Gooten Shipping API
  slug: gooten-shipping-api
artifact_total: 16
collections:
- collection_type: open
  name: Gooten Orders API
  slug: open-gooten-orders-api
- collection_type: open
  name: Gooten Orders Print Assets API
  slug: open-gooten-print-assets-api
- collection_type: open
  name: Gooten Orders Products API
  slug: open-gooten-products-api
- collection_type: open
  name: Gooten Orders Shipping API
  slug: open-gooten-shipping-api
- collection_type: open
  name: Gooten API
  slug: open-gooten
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gooten.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/gooten/capabilities/gooten-capability-edges.yml
  title: Gooten Business Capability Map
  type: CapabilityMap
  url: capabilities/gooten-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gooten/agentic-access/gooten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gooten-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gooten/security/gooten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gooten-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gooten/authentication/gooten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gooten-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gooten.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gooten
- group: docs
  title: ''
  type: Documentation
  url: https://www.gooten.com/api-documentation/getting-started/
- group: operate
  title: ''
  type: SupportCenter
  url: https://help.gooten.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/gooten/plans/gooten-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gooten-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gooten/rate-limits/gooten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gooten-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gooten/finops/gooten-finops.yml
  title: ''
  type: FinOps
  url: finops/gooten-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gooten.com/blog/
created: '2026-07-11'
description: Gooten is a print-on-demand and global manufacturing and fulfillment platform for custom products - apparel, wall art, drinkware, home goods, and more. Its REST API (hosted at api.print.io, the platform Gooten was built on) lets ecommerce brands and developers browse the product catalog and per-region SKUs, retrieve print templates, create print-ready products from artwork, quote shipping and order prices, and submit and manage manufacturing orders routed across Gooten's distributed vendor network. Requests are authenticated with a public RecipeID and, for order and billing operations, a private PartnerBillingKey. There are no setup or monthly fees - you pay the per-order production and shipping cost only when an item is manufactured and shipped.
finops:
- has_sources: true
  method: generated
  name: Gooten Finops
  primary_unit: ''
  service_category: Manufacturing and Fulfillment
  slug: gooten-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gooten.png
layout: provider
modified: '2026-10-06'
name: Gooten
nav: Providers
network: true
overview: 'Gooten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Orders API, Print Assets API, Products API, and 1 more. Tagged areas include Print on Demand, Fulfillment, Manufacturing, E-Commerce, and Dropshipping.


  The Gooten catalog on APIs.io includes 1 Spectral governance ruleset.


  Gooten''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Gooten Plans Pricing
  plan_count: 2
  slug: gooten-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Gooten Rate Limits
  slug: gooten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Gooten API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: gooten-rules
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
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 31.4
    discoverability: 73.2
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
screenshot: https://apis.io/screenshots/gooten/gooten-2026-07-25T220114.png
security:
- kind: authentication
  name: Gooten Authentication
  slug: gooten-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gooten Domain Security
  slug: gooten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gooten
tags:
- Print on Demand
- Fulfillment
- Manufacturing
- E-Commerce
- Dropshipping
- Custom Products
website: https://www.gooten.com
---
