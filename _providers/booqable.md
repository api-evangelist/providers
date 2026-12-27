---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: verified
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
    pagination_ratio: paginated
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Booqable Agentic Access
  operation_count: 60
  slug: booqable-agentic-access
  summary_line: 60 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Inventory availability, levels, and plannings.
  name: Booqable Availability API
  slug: booqable-availability-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Merchandising groups and store collections.
  name: Booqable Bundles & Collections API
  slug: booqable-bundles-collections-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: People and companies that place orders.
  name: Booqable Customers API
  slug: booqable-customers-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Invoices, quotes, contracts, and payments.
  name: Booqable Documents API
  slug: booqable-documents-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Booking, starting, stopping, and transitioning orders and their lines.
  name: Booqable Order Fulfillment API
  slug: booqable-order-fulfillment-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Rental orders and their lifecycle.
  name: Booqable Orders API
  slug: booqable-orders-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Parent records grouping product variations.
  name: Booqable Product Groups API
  slug: booqable-product-groups-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Rentable and sellable catalog products.
  name: Booqable Products API
  slug: booqable-products-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Locations, tax rates, coupons, employees, and notes.
  name: Booqable Settings API
  slug: booqable-settings-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Individually identifiable units of trackable products.
  name: Booqable Stock Items API
  slug: booqable-stock-items-api
- baseURL: https://{company}.booqable.com/api/4
  baseurl_source: declared
  description: Event subscriptions delivering HTTPS callbacks.
  name: Booqable Webhooks API
  slug: booqable-webhooks-api
artifact_total: 31
collections:
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability API
  slug: open-booqable-availability-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Bundles & Collections API
  slug: open-booqable-bundles-collections-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Customers API
  slug: open-booqable-customers-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Documents API
  slug: open-booqable-documents-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Order Fulfillment API
  slug: open-booqable-order-fulfillment-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Orders API
  slug: open-booqable-orders-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Product Groups API
  slug: open-booqable-product-groups-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Products API
  slug: open-booqable-products-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Settings API
  slug: open-booqable-settings-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Stock Items API
  slug: open-booqable-stock-items-api
- collection_type: open
  name: Booqable API (v4 "Boomerang") Availability Webhooks API
  slug: open-booqable-webhooks-api
- collection_type: open
  name: Booqable API (v4 Boomerang)
  slug: open-booqable
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://booqable.com/feed.xml
- group: other
  href: https://artifacts.apis.io/booqable/capabilities/booqable-capability-edges.yml
  title: Booqable Business Capability Map
  type: CapabilityMap
  url: capabilities/booqable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/booqable/agentic-access/booqable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/booqable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/booqable/security/booqable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/booqable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/booqable/security/booqable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booqable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/booqable/authentication/booqable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/booqable-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/booqable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/booqable
- group: company
  title: ''
  type: Website
  url: https://booqable.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.booqable.com/
- group: commercial
  href: https://artifacts.apis.io/booqable/plans/booqable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/booqable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/booqable/rate-limits/booqable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/booqable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/booqable/finops/booqable-finops.yml
  title: ''
  type: FinOps
  url: finops/booqable-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://booqable.com/blog/
created: '2026-07-03'
description: Booqable is equipment and inventory rental management software for rental businesses - it handles online bookings, product and stock-item inventory, orders, scheduling and availability, documents and invoicing, payments, and a customer-facing online store. Booqable exposes a documented REST API (v4, "Boomerang") that follows the JSON:API specification. Requests are directed to a company-specific host, https://{company}.booqable.com/api/4, and authenticated with an access token (Bearer) or a signed single-use request. A legacy v1 API remains documented. The API lets developers manage orders, products, product groups, customers, stock items, availability and plannings, documents, payments, and webhooks.
finops:
- has_sources: true
  method: generated
  name: Booqable Finops
  primary_unit: ''
  service_category: Business Applications
  slug: booqable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/booqable.png
layout: provider
modified: '2026-10-06'
name: Booqable
nav: Providers
network: true
overview: 'Booqable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Availability API, Bundles & Collections API, Customers API, and 8 more. Tagged areas include Rental Management, Inventory, Equipment Rental, Booking, and Order.


  The Booqable catalog on APIs.io includes 1 Spectral governance ruleset.


  Booqable''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Booqable Plans Pricing
  plan_count: 4
  slug: booqable-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Booqable Rate Limits
  slug: booqable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Booqable API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: booqable-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 52.2
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/booqable/booqable-2026-07-25T203619.png
security:
- kind: authentication
  name: Booqable Authentication
  slug: booqable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Booqable Domain Security
  slug: booqable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Booqable Trust Center
  slug: booqable-trust-center
  summary_line: SOC 2, ISO 27001
slug: booqable
tags:
- Rental Management
- Inventory
- Equipment Rental
- Booking
- Order
- E-Commerce
- JSON:API
website: https://booqable.com
---
