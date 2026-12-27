---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Entrata API provides programmatic access to the Entrata property management platform, enabling integration partners to read and write property, resident, lease, maintenance, payment, and financial
  name: Entrata API
  slug: entrata-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/entrata/security/entrata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entrata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entrata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.entrata.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/entrata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entratasoftware
- group: company
  title: ''
  type: Blog
  url: https://www.entrata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.entrata.com/partners
- group: operate
  title: ''
  type: StatusPage
  url: https://status.entrata.com/
- group: other
  title: ''
  type: X
  url: https://x.com/entrata
- group: commercial
  href: https://artifacts.apis.io/entrata/plans/entrata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entrata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/entrata/rate-limits/entrata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entrata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/entrata/finops/entrata-finops.yml
  title: ''
  type: FinOps
  url: finops/entrata-finops.yml
- group: commercial
  href: https://artifacts.apis.io/entrata/terms/entrata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entrata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entrata/eligibility/entrata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entrata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/entrata/ai-preferences/entrata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/entrata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/entrata/data-license/entrata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entrata-data-license.yml
created: '2026-06-13'
description: Entrata is a property management platform for multifamily housing that provides an all-in-one operating system for autonomous property management. Its REST API enables integration partners to access and manage properties, residents, leases, maintenance, payments, and reporting data in near real-time. API access requires a signed Developer Interface Agreement and is available only to approved partners with shared clients.
finops:
- has_sources: false
  method: generated
  name: Entrata Finops
  primary_unit: ''
  service_category: ''
  slug: entrata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/entrata.png
layout: provider
modified: '2026-06-13'
name: Entrata
nav: Providers
network: true
overview: 'Entrata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Multifamily Housing, Real Estate, Resident Management, and Leasing.


  Entrata''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Entrata Plans Pricing
  plan_count: 1
  slug: entrata-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Entrata Rate Limits
  slug: entrata-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/entrata/entrata-2026-06-20T180733.png
security:
- kind: domain-security
  name: Entrata Domain Security
  slug: entrata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entrata
tags:
- Property Management
- Multifamily Housing
- Real Estate
- Resident Management
- Leasing
- Maintenance
- Payments
- Accounting
website: https://www.entrata.com/
---
