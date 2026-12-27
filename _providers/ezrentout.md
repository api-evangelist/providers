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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: EZRentOut Agentic Access
  operation_count: 71
  slug: ezrentout-agentic-access
  summary_line: 71 operations · 40 acting
api_count: 1
apis:
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Serialized fixed (rentable) assets and GPS location tracking.
  name: EZRentOut Assets API
  slug: ezrentout-assets-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Booked dates and per-location quantity for scheduling.
  name: EZRentOut Availability API
  slug: ezrentout-availability-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Reusable kits of assets and inventory rented together.
  name: EZRentOut Bundles API
  slug: ezrentout-bundles-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Customers, businesses, and business contacts, with addresses.
  name: EZRentOut Customers API
  slug: ezrentout-customers-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Volatile assets (inventory) and asset stock, with per-location stock.
  name: EZRentOut Inventory API
  slug: ezrentout-inventory-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Warehouses / branches that hold assets and inventory.
  name: EZRentOut Locations API
  slug: ezrentout-locations-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Service records and work orders (tasks) to keep equipment serviceable.
  name: EZRentOut Maintenance API
  slug: ezrentout-maintenance-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Staff members (users) of the rental account.
  name: EZRentOut Members API
  slug: ezrentout-members-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Rental orders, called baskets - draft, reserve, check out, and check in.
  name: EZRentOut Orders API
  slug: ezrentout-orders-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Order payments, taxes, coupons, and damage charges (invoicing).
  name: EZRentOut Payments API
  slug: ezrentout-payments-api
- baseURL: https://{subdomain}.ezrentout.com
  baseurl_source: declared
  description: Procurement - purchase orders and vendors.
  name: EZRentOut Purchase Orders API
  slug: ezrentout-purchase-orders-api
artifact_total: 32
collections:
- collection_type: open
  name: EZRentOut Assets API
  slug: open-ezrentout-assets-api
- collection_type: open
  name: EZRentOut Assets Availability API
  slug: open-ezrentout-availability-api
- collection_type: open
  name: EZRentOut Assets Bundles API
  slug: open-ezrentout-bundles-api
- collection_type: open
  name: EZRentOut Assets Customers API
  slug: open-ezrentout-customers-api
- collection_type: open
  name: EZRentOut Assets Inventory API
  slug: open-ezrentout-inventory-api
- collection_type: open
  name: EZRentOut Assets Locations API
  slug: open-ezrentout-locations-api
- collection_type: open
  name: EZRentOut Assets Maintenance API
  slug: open-ezrentout-maintenance-api
- collection_type: open
  name: EZRentOut Assets Members API
  slug: open-ezrentout-members-api
- collection_type: open
  name: EZRentOut Assets Orders API
  slug: open-ezrentout-orders-api
- collection_type: open
  name: EZRentOut Assets Payments API
  slug: open-ezrentout-payments-api
- collection_type: open
  name: EZRentOut Assets Purchase Orders API
  slug: open-ezrentout-purchase-orders-api
- collection_type: open
  name: EZRentOut API
  slug: open-ezrentout
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://ezo.io/ezrentout/pricing/
- group: other
  href: https://artifacts.apis.io/ezrentout/capabilities/ezrentout-capability-edges.yml
  title: EZRentOut Business Capability Map
  type: CapabilityMap
  url: capabilities/ezrentout-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ezrentout/agentic-access/ezrentout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ezrentout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ezrentout/security/ezrentout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ezrentout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ezrentout/security/ezrentout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezrentout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ezrentout/authentication/ezrentout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezrentout-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/ezrentout/
- group: company
  title: ''
  type: Website
  url: https://ezo.io/ezrentout/
- group: docs
  title: ''
  type: Documentation
  url: https://ezo.io/ezrentout/developers/
- group: commercial
  href: https://artifacts.apis.io/ezrentout/plans/ezrentout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezrentout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ezrentout/rate-limits/ezrentout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezrentout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ezrentout/finops/ezrentout-finops.yml
  title: ''
  type: FinOps
  url: finops/ezrentout-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://ezo.io/ezrentout/blog/feed/
- group: other
  href: https://artifacts.apis.io/ezrentout/compliance/ezrentout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ezrentout-compliance.yml
created: '2026-07-03'
description: EZRentOut is cloud-based equipment rental management software from EZO (the company behind EZOfficeInventory) for rental businesses to manage orders, fixed and inventory assets, bundles, customers, members, locations, purchase orders, and maintenance. Its REST API is made available to paying customers for custom integrations - each request is authenticated with a per-company access token sent in a token header over HTTPS, endpoints are namespaced with a .api suffix, and calls are scoped to the customer's own {subdomain}.ezrentout.com tenant. The API covers orders (baskets), assets, inventory and stock assets, bundles, customers and businesses, members, locations, availability, payments and invoicing, purchase orders, and service/work-order maintenance.
finops:
- has_sources: true
  method: generated
  name: EZRentOut Finops
  primary_unit: ''
  service_category: Business Application Software (Rental Management)
  slug: ezrentout-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ezrentout.png
layout: provider
modified: '2026-07-03'
name: EZRentOut
nav: Providers
network: true
overview: 'EZRentOut publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assets API, Availability API, Bundles API, and 8 more. Tagged areas include Equipment Rental, Rental Management, Asset Tracking, Inventory, and Order Management.


  The EZRentOut catalog on APIs.io includes 1 Spectral governance ruleset.


  EZRentOut''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: EZRentOut Plans Pricing
  plan_count: 3
  slug: ezrentout-plans-pricing
- name: EZRentOut Price Estimates
  plan_count: 0
  slug: ezrentout-price-estimates
random_paper: 8
rate_limits:
- limit_count: 1
  name: EZRentOut Rate Limits
  slug: ezrentout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: EZRentOut API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: ezrentout-rules
score:
  band: thin
  composite: 37.0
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
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 37.0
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ezrentout/ezrentout-2026-07-25T214101.png
security:
- kind: authentication
  name: EZRentOut Authentication
  slug: ezrentout-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EZRentOut Domain Security
  slug: ezrentout-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: EZRentOut Trust Center
  slug: ezrentout-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: ezrentout
tags:
- Equipment Rental
- Rental Management
- Asset Tracking
- Inventory
- Order Management
- EZO
website: https://ezo.io/ezrentout/
---
