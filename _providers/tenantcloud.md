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
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing rental properties, tenants, leases, maintenance requests, accounting, and online rent payment processing on the TenantCloud platform.
  name: TenantCloud API
  slug: tenantcloud-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.tenantcloud.com/
- group: auth
  href: https://artifacts.apis.io/tenantcloud/security/tenantcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenantcloud-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/tenantcloud/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/tenantcloud/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/tenantcloud/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tenantcloud.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tenantcloud.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tenantcloud.com/blog
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://support.tenantcloud.com/product_updates
- group: operate
  title: ''
  type: Support
  url: https://support.tenantcloud.com/
- group: start
  title: ''
  type: Signup
  url: https://app.tenantcloud.com/register
- group: start
  title: ''
  type: Login
  url: https://app.tenantcloud.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.tenantcloud.com/
created: '2026-06-13'
description: Cloud-based property management platform with a REST API for managing rentals, tenants, leases, maintenance, accounting, and online rent payment processing. The API enables landlords, property managers, and developers to automate daily tasks and build integrations on top of the TenantCloud platform.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenantcloud.png
layout: provider
modified: '2026-06-13'
name: TenantCloud
nav: Providers
network: true
overview: 'TenantCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Real Estate, Rentals, Tenant Management, and Lease Management.


  TenantCloud''s developer surface includes pricing, engineering blog, release notes, support, signup flow, getting-started guide, and 7 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 25
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 28.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenantcloud/tenantcloud-2026-06-20T195109.png
security:
- kind: domain-security
  name: TenantCloud Domain Security
  slug: tenantcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tenantcloud
tags:
- Property Management
- Real Estate
- Rentals
- Tenant Management
- Lease Management
- Maintenance
- Accounting
- Rent Payments
website: https://www.tenantcloud.com/
---
