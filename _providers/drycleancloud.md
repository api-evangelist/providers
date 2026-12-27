---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: na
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: CleanCloud Agentic Access
  operation_count: 44
  slug: drycleancloud-agentic-access
  summary_line: 44 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Business accounts, reporting, photos, groups, and referrals.
  name: CleanCloud Business and Reporting API
  slug: drycleancloud-business-and-reporting-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Customer accounts, authentication, and password reset.
  name: CleanCloud Customers API
  slug: drycleancloud-customers-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Customer/store messaging and push notification tokens.
  name: CleanCloud Messaging API
  slug: drycleancloud-messaging-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Orders and the garments within them.
  name: CleanCloud Orders API
  slug: drycleancloud-orders-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Payments, cards, subscriptions, invoices, promotions, and loyalty.
  name: CleanCloud Payments API
  slug: drycleancloud-payments-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Recurring pickups, routing, scheduling, and driver location.
  name: CleanCloud Pickup and Delivery API
  slug: drycleancloud-pickup-and-delivery-api
- baseURL: https://cleancloudapp.com/api
  baseurl_source: declared
  description: Products, price lists, and inventory.
  name: CleanCloud Products API
  slug: drycleancloud-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CleanCloud Business and Reporting API
  slug: open-drycleancloud-business-and-reporting-api
- collection_type: open
  name: CleanCloud Business and Reporting Customers API
  slug: open-drycleancloud-customers-api
- collection_type: open
  name: CleanCloud Business and Reporting Messaging API
  slug: open-drycleancloud-messaging-api
- collection_type: open
  name: CleanCloud Business and Reporting Orders API
  slug: open-drycleancloud-orders-api
- collection_type: open
  name: CleanCloud Business and Reporting Payments API
  slug: open-drycleancloud-payments-api
- collection_type: open
  name: CleanCloud Business and Reporting Pickup and Delivery API
  slug: open-drycleancloud-pickup-and-delivery-api
- collection_type: open
  name: CleanCloud Business and Reporting Products API
  slug: open-drycleancloud-products-api
- collection_type: open
  name: CleanCloud API
  slug: open-drycleancloud
common:
- group: other
  href: https://artifacts.apis.io/drycleancloud/capabilities/drycleancloud-capability-edges.yml
  title: CleanCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/drycleancloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/drycleancloud/agentic-access/drycleancloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drycleancloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/drycleancloud/security/drycleancloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drycleancloud-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleancloud
- group: company
  title: ''
  type: Website
  url: https://cleancloudapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://cleancloudapp.com/api
- group: commercial
  href: https://artifacts.apis.io/drycleancloud/plans/drycleancloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drycleancloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/drycleancloud/rate-limits/drycleancloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drycleancloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drycleancloud/finops/drycleancloud-finops.yml
  title: ''
  type: FinOps
  url: finops/drycleancloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cleancloudapp.com/blog
created: '2026-07-04'
description: CleanCloud is cloud-based point-of-sale (POS) and business management software for dry cleaners, laundromats, laundry services, and shoe repair businesses. It handles orders, garment tracking, customers, pickup and delivery routing, payments, inventory, marketing, and reporting. CleanCloud exposes a documented public REST API (base https://cleancloudapp.com/api) for programmatic access to customers, orders, garments, products, price lists, inventory, pickup and delivery scheduling, payments, subscriptions, invoices, promotions, and reporting, plus outbound Webhooks for order and customer events. API access is available on the Grow and Grow+ subscription tiers, authenticated with a per-account API token and metered at 50,000 requests per month (max 3 requests per second).
finops:
- has_sources: true
  method: generated
  name: CleanCloud Finops
  primary_unit: ''
  service_category: Business Applications
  slug: drycleancloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drycleancloud.png
layout: provider
modified: '2026-07-04'
name: CleanCloud
nav: Providers
network: true
overview: 'CleanCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Business and Reporting API, Customers API, Messaging API, and 4 more. Tagged areas include Dry Cleaning, Laundry, Point-of-Sale, Field Service Management, and Pickup and Delivery.


  The CleanCloud catalog on APIs.io includes 1 Spectral governance ruleset.


  CleanCloud''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: CleanCloud Plans Pricing
  plan_count: 4
  slug: drycleancloud-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: CleanCloud Rate Limits
  slug: drycleancloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CleanCloud API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: drycleancloud-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.6
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/drycleancloud/drycleancloud-2026-07-25T212430.png
security:
- kind: domain-security
  name: CleanCloud Domain Security
  slug: drycleancloud-domain-security
  summary_line: TLSv1.2 · DMARC
slug: drycleancloud
tags:
- Dry Cleaning
- Laundry
- Point-of-Sale
- Field Service Management
- Pickup and Delivery
- Small Business
website: https://cleancloudapp.com
---
