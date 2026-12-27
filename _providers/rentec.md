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
- description: The Rentec Direct Open API v3 provides RESTful access to property management data including properties, tenants, leases, payments, maintenance requests, contacts, and messaging. Available to Pro and P
  name: Rentec Direct Open API
  slug: rentec-direct-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://rentecdirect.com
- group: auth
  href: https://artifacts.apis.io/rentec/security/rentec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentec-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentecdirect.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rentecdirect.com/blog/
- group: operate
  title: ''
  type: Status
  url: https://status.rentecdirect.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentecdirect.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentecdirect.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.rentecdirect.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.rentecdirect.com/contact/
- group: company
  title: ''
  type: BlogPosts
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/json-ld/rentec-direct.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/rentec/refs/heads/main/json-ld/rentec-direct-api.json
created: '2026-06-13'
description: Rentec Direct provides property management software with a REST API for managing rental properties, tenant screening, online payments, maintenance requests, and financial reporting. The Open API (v3) is available to all Pro and PM plan subscribers at no additional cost, enabling workflow automation, data analysis, and custom application development.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rentec.png
layout: provider
modified: '2026-09-16'
name: Rentec Direct
nav: Providers
network: true
overview: 'Rentec Direct is listed with 1 API on the [APIs.io](https://apis.io/) network: Open API. Tagged areas include Property Management, Real Estate, Rentals, Tenant Screening, and Payments.


  Rentec Direct''s developer surface includes pricing, engineering blog, status page, support, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 1
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 20.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rentec/rentec-2026-06-20T192855.png
security:
- kind: domain-security
  name: Rentec Direct Domain Security
  slug: rentec-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rentec
tags:
- Property Management
- Real Estate
- Rentals
- Tenant Screening
- Payments
- Maintenance
- Financial Reporting
website: https://rentecdirect.com
---
