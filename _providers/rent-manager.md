---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Rent Manager Web API (WAPI12) is a RESTful API that provides both read and write access to the Rent Manager Online (RMO) database. It supports property management operations including tenants, lea
  name: Rent Manager Web API
  slug: rent-manager-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/rent-manager/security/rent-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rent-manager-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentmanager.com
- group: docs
  title: ''
  type: Documentation
  url: https://uprop.api.rentmanager.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.rentmanager.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentmanager.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lcs.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rentmanager
- group: other
  title: ''
  type: X
  url: https://x.com/RentManager
- group: build
  title: ''
  type: Integrations
  url: https://www.rentmanager.com/integrations/
- group: operate
  title: ''
  type: Support
  url: https://www.rentmanager.com/support/
- group: operate
  title: ''
  type: APISupport
  url: https://www.rentmanager.com/submit-api-support-request/
- group: commercial
  href: https://artifacts.apis.io/rent-manager/plans/rent-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rent-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rent-manager/rate-limits/rent-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rent-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rent-manager/finops/rent-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/rent-manager-finops.yml
created: '2026-06-13'
description: Rent Manager is property management software with a REST API (WAPI12) for managing properties, tenants, leases, work orders, accounting, billing, and maintenance workflows for residential and commercial portfolios. The API provides both read and write access to the Rent Manager Online (RMO) database, enabling integration with 200+ PropTech partner solutions.
finops:
- has_sources: false
  method: generated
  name: Rent Manager Finops
  primary_unit: ''
  service_category: ''
  slug: rent-manager-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rent-manager.png
jsonld:
- class_count: 0
  name: Rent Manager Context
  property_count: 8
  slug: rent-manager-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rentmanager.com over HTTP.
  name: Rent Manager MCP Server
  slug: rent-manager
modified: '2026-06-13'
name: Rent Manager
nav: Providers
network: true
overview: 'Rent Manager is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Real Estate, Tenants, Leases, and Work Orders.


  The Rent Manager catalog on APIs.io includes 1 JSON-LD context.


  Rent Manager''s developer surface includes documentation, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Rent Manager Plans Pricing
  plan_count: 5
  slug: rent-manager-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rent Manager Rate Limits
  slug: rent-manager-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 15.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rent-manager/rent-manager-2026-06-20T192855.png
security:
- kind: domain-security
  name: Rent Manager Domain Security
  slug: rent-manager-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rent-manager
tags:
- Property Management
- Real Estate
- Tenants
- Leases
- Work Orders
- Accounting
- Maintenance
- Residential
- Commercial
- HOA
- Multifamily
website: https://www.rentmanager.com
---
