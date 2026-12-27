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
- acting_count: 22
  human_in_the_loop: 0
  name: Skimmer Agentic Access
  operation_count: 50
  slug: skimmer-pool-agentic-access
  summary_line: 50 operations · 22 acting
api_count: 1
apis:
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Pools and other bodies of water Skimmer services.
  name: Skimmer Bodies of Water API
  slug: skimmer-pool-bodies-of-water-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Pool-service customers and their activity logs.
  name: Skimmer Customers API
  slug: skimmer-pool-customers-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Invoices and billable service activity.
  name: Skimmer Invoices API
  slug: skimmer-pool-invoices-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Product catalog, categories, and prices.
  name: Skimmer Products API
  slug: skimmer-pool-products-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Sales quotes / estimates.
  name: Skimmer Quotes API
  slug: skimmer-pool-quotes-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Technician routes of service stops by date.
  name: Skimmer Routes API
  slug: skimmer-pool-routes-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Physical service sites; the unit Skimmer bills on.
  name: Skimmer Service Locations API
  slug: skimmer-pool-service-locations-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Account users - owners, admins, and technicians.
  name: Skimmer Users API
  slug: skimmer-pool-users-api
- baseURL: https://publicapi.getskimmer.com
  baseurl_source: declared
  description: Repair and service jobs, and work order types.
  name: Skimmer Work Orders API
  slug: skimmer-pool-work-orders-api
artifact_total: 25
collections:
- collection_type: open
  name: Skimmer Public Bodies of Water API
  slug: open-skimmer-pool-bodies-of-water-api
- collection_type: open
  name: Skimmer Public Bodies of Water Customers API
  slug: open-skimmer-pool-customers-api
- collection_type: open
  name: Skimmer Public Bodies of Water Invoices API
  slug: open-skimmer-pool-invoices-api
- collection_type: open
  name: Skimmer Public Bodies of Water Products API
  slug: open-skimmer-pool-products-api
- collection_type: open
  name: Skimmer Public Bodies of Water Quotes API
  slug: open-skimmer-pool-quotes-api
- collection_type: open
  name: Skimmer Public Bodies of Water Routes API
  slug: open-skimmer-pool-routes-api
- collection_type: open
  name: Skimmer Public Bodies of Water Service Locations API
  slug: open-skimmer-pool-service-locations-api
- collection_type: open
  name: Skimmer Public Bodies of Water Users API
  slug: open-skimmer-pool-users-api
- collection_type: open
  name: Skimmer Public Bodies of Water Work Orders API
  slug: open-skimmer-pool-work-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.getskimmer.com/blog
- group: other
  href: https://artifacts.apis.io/skimmer-pool/capabilities/skimmer-pool-capability-edges.yml
  title: Skimmer Business Capability Map
  type: CapabilityMap
  url: capabilities/skimmer-pool-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skimmer-pool/agentic-access/skimmer-pool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skimmer-pool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skimmer-pool/security/skimmer-pool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skimmer-pool-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/skimmer-pool/authentication/skimmer-pool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skimmer-pool-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.getskimmer.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skimmer-pool-service-software
- group: docs
  title: ''
  type: Documentation
  url: https://devportal.getskimmer.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://devportal.getskimmer.com/api
- group: start
  title: ''
  type: SignUp
  url: https://www.getskimmer.com/enterprise
- group: commercial
  href: https://artifacts.apis.io/skimmer-pool/plans/skimmer-pool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skimmer-pool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skimmer-pool/rate-limits/skimmer-pool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skimmer-pool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skimmer-pool/finops/skimmer-pool-finops.yml
  title: ''
  type: FinOps
  url: finops/skimmer-pool-finops.yml
created: '2026-07-04'
description: Skimmer is pool-service business management software (customers, bodies of water, service stops and routes, work orders, quotes, invoices, and billing) used by residential and commercial pool-service companies. Skimmer exposes a real, documented public REST API at https://publicapi.getskimmer.com, with a Zudoku-based developer portal at https://devportal.getskimmer.com. The API is enterprise-oriented and access is sales-led - it is available only on Skimmer's top ("Owning the Market" / Enterprise) tier and provisioned through Skimmer's sales team rather than self-service signup. Authentication is via a per-account skimmer-api-key request header, and the API is rate limited to 500 requests per minute per key.
finops:
- has_sources: true
  method: generated
  name: Skimmer Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: skimmer-pool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skimmer-pool.png
layout: provider
modified: '2026-10-06'
name: Skimmer
nav: Providers
network: true
overview: 'Skimmer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bodies of Water API, Customers API, Invoices API, and 6 more. Tagged areas include Pool Service, Field Service Management, Pool Maintenance, Scheduling, and Routes.


  The Skimmer catalog on APIs.io includes 1 Spectral governance ruleset.


  Skimmer''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, and 8 more developer resources.'
plans:
- name: Skimmer Plans Pricing
  plan_count: 3
  slug: skimmer-pool-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Skimmer Rate Limits
  slug: skimmer-pool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Skimmer API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: skimmer-pool-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skimmer-pool/skimmer-pool-2026-09-02T155727.png
security:
- kind: authentication
  name: Skimmer Authentication
  slug: skimmer-pool-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Skimmer Domain Security
  slug: skimmer-pool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skimmer-pool
tags:
- Pool Service
- Field Service Management
- Pool Maintenance
- Scheduling
- Routes
- Work Orders
- Invoicing
- Vertical SaaS
website: https://www.getskimmer.com
---
