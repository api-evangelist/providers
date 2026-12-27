---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: UrbanPiper Agentic Access
  operation_count: 16
  slug: urbanpiper-agentic-access
  summary_line: 16 operations · 14 acting
api_count: 1
apis:
- baseURL: https://pos-int.urbanpiper.com
  baseurl_source: declared
  description: Aggregator-specific feature actions.
  name: UrbanPiper Aggregator API
  slug: urbanpiper-aggregator-api
- baseURL: https://pos-int.urbanpiper.com
  baseurl_source: declared
  description: Catalogue push and item/option availability.
  name: UrbanPiper Menu API
  slug: urbanpiper-menu-api
- baseURL: https://pos-int.urbanpiper.com
  baseurl_source: declared
  description: Order status updates and stock-out on active orders.
  name: UrbanPiper Orders API
  slug: urbanpiper-orders-api
- baseURL: https://pos-int.urbanpiper.com
  baseurl_source: declared
  description: Create, update and toggle stores/locations.
  name: UrbanPiper Stores API
  slug: urbanpiper-stores-api
- baseURL: https://pos-int.urbanpiper.com
  baseurl_source: declared
  description: Register and manage outbound webhook endpoints.
  name: UrbanPiper Webhooks API
  slug: urbanpiper-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: UrbanPiper POS Integration Aggregator API
  slug: open-urbanpiper-aggregator-api
- collection_type: open
  name: UrbanPiper POS Integration Aggregator Menu API
  slug: open-urbanpiper-menu-api
- collection_type: open
  name: UrbanPiper POS Integration Aggregator Orders API
  slug: open-urbanpiper-orders-api
- collection_type: open
  name: UrbanPiper POS Integration Aggregator Stores API
  slug: open-urbanpiper-stores-api
- collection_type: open
  name: UrbanPiper POS Integration Aggregator Webhooks API
  slug: open-urbanpiper-webhooks-api
- collection_type: open
  name: Urbanpiper
  slug: open-urbanpiper
common:
- group: company
  title: ''
  type: Blog
  url: https://www.urbanpiper.com/blog
- group: other
  href: https://artifacts.apis.io/urbanpiper/capabilities/urbanpiper-capability-edges.yml
  title: UrbanPiper Business Capability Map
  type: CapabilityMap
  url: capabilities/urbanpiper-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/urbanpiper/agentic-access/urbanpiper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urbanpiper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/urbanpiper/security/urbanpiper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbanpiper-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/urbanpiper/authentication/urbanpiper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urbanpiper-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbanpiper
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/urbanpiper
- group: company
  title: ''
  type: Website
  url: https://www.urbanpiper.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.urbanpiper.com/downstream/
- group: commercial
  href: https://artifacts.apis.io/urbanpiper/plans/urbanpiper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbanpiper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/urbanpiper/rate-limits/urbanpiper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/urbanpiper-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/urbanpiper/finops/urbanpiper-finops.yml
  title: ''
  type: FinOps
  url: finops/urbanpiper-finops.yml
created: '2026-06-21'
description: UrbanPiper is a restaurant commerce platform whose POS-integration API connects a restaurant's POS/ERP to online ordering aggregators (Swiggy, Zomato, UberEats, DoorDash, Deliveroo, Talabat, Amazon, Careem and more). The REST API covers catalogue/menu management, store and item/option availability, order relay and order status updates, and outbound webhooks, powering the Prime, Hub and Atlas products.
finops:
- has_sources: true
  method: generated
  name: UrbanPiper Finops
  primary_unit: ''
  service_category: Restaurant Commerce Platform
  slug: urbanpiper-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urbanpiper.png
layout: provider
modified: '2026-10-06'
name: UrbanPiper
nav: Providers
network: true
overview: 'UrbanPiper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Aggregator API, Menu API, Orders API, and 2 more. Tagged areas include Restaurant, Food Delivery, Ordering, Point-of-Sale, and Aggregators.


  The UrbanPiper catalog on APIs.io includes 1 Spectral governance ruleset.


  UrbanPiper''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: UrbanPiper Plans Pricing
  plan_count: 4
  slug: urbanpiper-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: UrbanPiper Rate Limits
  slug: urbanpiper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: UrbanPiper API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 1
  slug: urbanpiper-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.27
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
    contract_quality: 54.3
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/urbanpiper/urbanpiper-2026-09-02T165211.png
security:
- kind: authentication
  name: UrbanPiper Authentication
  slug: urbanpiper-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UrbanPiper Domain Security
  slug: urbanpiper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbanpiper
tags:
- Restaurant
- Food Delivery
- Ordering
- Point-of-Sale
- Aggregators
- Commerce
website: https://www.urbanpiper.com
---
